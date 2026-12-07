"""Issue a pregame public preview against one contemporaneous market-list response per game market."""
import argparse
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from capture_board import API, SERIES, Source, atomic, catalog, encode, hash_bytes, now, schedule_check, select, terms, utc
from public_score_lookup import lookup_forecast

PACIFIC = ZoneInfo("America/Los_Angeles")


def price(market, side):
    value = market.get(side + "_ask_dollars")
    if isinstance(value, str) and re.fullmatch(r"\d+(?:\.\d+)?", value) and 0 < Fraction(value) < 1:
        return value
    return None


def active(market, stamp):
    return max(utc(market["open_time"]), utc(market["created_time"])) <= stamp < utc(market["close_time"])


def observe(source, game, kind, event):
    known, _ = catalog(source, game, kind, event)
    response, receipt = source.get(API + "/markets", event_ticker=event, limit=1000)
    seen_at = utc(receipt["observed_utc"])
    if seen_at >= utc(game["scheduled_start_utc"]):
        raise ValueError("Pregame preview window closed")
    listed = {m["ticker"]: m for m in response["markets"]}
    if response["cursor"] or len(listed) != len(response["markets"]) or any(k not in listed for k, m in known.items() if active(m, seen_at)):
        raise ValueError("Open contracts span multiple responses or the live list omitted a known member")
    rows = []
    for ticker, m in sorted(listed.items()):
        if m["event_ticker"] != event or not ticker.startswith(event + "-"):
            raise ValueError("Market-list event changed")
        if not active(m, seen_at):
            continue
        if m["status"] in {"inactive", "closed", "determined", "settled", "finalized"}:
            continue
        if m["status"] != "active":
            raise ValueError("Native listing status requires review")
        line = terms(game, kind, m)
        line.update(yes_ask=price(m, "yes"), no_ask=price(m, "no"))
        if line["yes_ask"] and line["no_ask"] and sum(Fraction(line[s]) for s in ("yes_ask", "no_ask")) < 1:
            raise ValueError("Crossed purchase asks")
        rows.append(line)
    candidate = select(game, kind, event, rows, seen_at)
    observation = dict(kind=kind, event_ticker=event, target_id=candidate["target_id"], menu_members=len(rows), menu=rows,
                       quote_observed_utc=receipt["observed_utc"], source_sha256=receipt["sha256"],
                       server_date=receipt["server_date"], source_url=receipt["url"],
                       preview_status=candidate["status"])
    if candidate["status"] == "selected":
        # Use only the immutable score distribution. The live preview has its own quote clock.
        line = {k: v for k, v in candidate.items() if k not in ("cutoff_utc", "target_sha256", "catalog_evidence")}
        issue = lookup_forecast(game, line)
        observation.update(pick=issue["pick"], side=issue["side"], pick_probability=issue["pick_probability"],
                           ticker=line["ticker"], yes_ask=line["yes_ask"], no_ask=line["no_ask"],
                           purchase_ask=line[issue["side"].lower() + "_ask"], ranking_tuple=line["ranking_tuple"],
                           d_yes=line["d_yes"], d_no=line["d_no"])
    return observation


def local(time):
    return utc(time).astimezone(PACIFIC).strftime("%b %d %I:%M:%S %p %Z")


def report(doc):
    rows = ["# Army–Navy pregame picks", "",
            f"Recorded {local(doc['issued_utc'])} for the December 12 game at noon Pacific. The T−15 decision is 11:45 a.m. Pacific.",
            "", "| Market | Pick | Model probability | Buy ask | Quote observed (Pacific) |", "|---|---|---:|---:|---|"]
    for obs in doc["observations"]:
        if "pick" in obs:
            rows.append(f"| {obs['kind'].title()} | {obs['pick']} {obs.get('availability', '') if obs.get('availability') == 'last known' else ''} | {obs['pick_probability']:.2%} | ${obs['purchase_ask']} | {local(obs['quote_observed_utc']) if obs.get('quote_observed_utc') else '—'} |")
        else:
            rows.append(f"| {obs['kind'].title()} | {obs['preview_status']} | — | — | {local(obs['quote_observed_utc']) if obs.get('quote_observed_utc') else '—'} |")
    rows += ["", "Available rows use a timestamped Kalshi market list and the football distribution recorded December 5. Historical validation uses the separately verified T−15 menu.",
             "", "[Observed asks, timestamped receipts and tickers](latest.json) · [Frozen forecast](../forecast.json) · [Season results](../../../current/README.md)", ""]
    return "\n".join(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--forecasts", required=True, type=Path)
    ap.add_argument("--events", type=Path, default=Path(__file__).with_name("PUBLIC_NATIVE_EVENTS.json"))
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    contents = args.forecasts.read_bytes()
    game = json.loads(contents)
    kickoff = utc(game["scheduled_start_utc"])
    if now() >= kickoff:
        print("Pregame preview window closed")
        return
    events = json.loads(args.events.read_bytes())[str(game["game_id"])]
    if set(events) != set(SERIES):
        raise ValueError("Missing registered event")
    src = Source(args.out)
    previous = {}
    prior_receipts = []
    latest = args.out/"latest.json"
    if latest.is_file():
        old = latest.read_bytes()
        if (args.out/"issues"/(hash_bytes(old) + ".json")).read_bytes() != old:
            raise ValueError("Prior preview does not match its immutable receipt")
        prior = json.loads(old)
        if prior["forecast_sha256"] == hash_bytes(contents):
            previous = {row["kind"]: row for row in prior["observations"]}
            prior_receipts = prior["receipts"]
    schedule_error = None
    try:
        schedule_check(src, game, prior=True)
    except OSError as error:
        if not prior_receipts:
            raise
        schedule_error = error
        src.receipts = [prior_receipts[0]] + src.receipts
    observations = []
    for kind in ("winner", "spread", "total"):
        try:
            if schedule_error is not None:
                raise schedule_error
            observation = observe(src, game, kind, events[kind])
        except (OSError, ValueError, KeyError) as error:
            observation = dict(previous.get(kind, {}))
            if not observation.get("source_sha256"):
                observation = dict(kind=kind, preview_status="market data unavailable")
            observation.update(availability="last known" if observation.get("source_sha256") else "unavailable",
                               refresh_error=str(error)[:160], refresh_attempt_utc=now().isoformat())
            if observation.get("source_sha256"):
                ref = next(r for r in prior_receipts if r["sha256"] == observation["source_sha256"] and
                           utc(r["observed_utc"]) == utc(observation["quote_observed_utc"]))
                src.receipts.append(ref)
        observations.append(observation)
    stamp = now()
    if stamp >= kickoff:
        print("Kickoff passed during refresh; preserved previous pregame issues")
        return
    category = "early_quote_preview" if stamp < utc(game["cutoff_utc"]) else "latest_pregame_preview"
    doc = dict(schema="fbs.preview.three_markets.1", issue_category=category,
               game_id=game["game_id"], kickoff_utc=game["scheduled_start_utc"], cutoff_utc=game["cutoff_utc"],
               forecast_sha256=hash_bytes(contents), score_issued_utc=game["score_precommitted_utc"],
               issued_utc=stamp.isoformat(), observations=observations, receipts=src.receipts)
    raw = encode(doc)
    atomic(args.out/"issues"/(hash_bytes(raw) + ".json"), raw)
    atomic(args.out/"latest.json", raw)
    atomic(args.out/"README.md", report(doc).encode())


if __name__ == "__main__":
    main()
