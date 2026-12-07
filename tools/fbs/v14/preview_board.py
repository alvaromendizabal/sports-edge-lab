"""Issue an early public preview against one contemporaneous market-list response per game market."""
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
    if seen_at >= utc(game["cutoff_utc"]):
        raise ValueError("Early preview window closed")
    listed = {m["ticker"]: m for m in response["markets"]}
    if response["cursor"] or len(listed) != len(response["markets"]) or any(k not in listed for k, m in known.items() if active(m, seen_at)):
        raise ValueError("Open contracts span multiple responses or the live list omitted a known member")
    rows = []
    for ticker, m in sorted(listed.items()):
        if m["event_ticker"] != event or not ticker.startswith(event + "-"):
            raise ValueError("Market-list event changed")
        if not active(m, seen_at):
            continue
        if m["status"] != "active":
            raise ValueError("Native listing status requires review")
        line = terms(game, kind, m)
        line.update(yes_ask=price(m, "yes"), no_ask=price(m, "no"))
        if line["yes_ask"] and line["no_ask"] and sum(Fraction(line[s]) for s in ("yes_ask", "no_ask")) < 1:
            raise ValueError("Crossed purchase asks")
        rows.append(line)
    if not rows:
        raise ValueError("Empty active menu")
    candidate = select(game, kind, event, rows, seen_at)
    observation = dict(kind=kind, target_id=candidate["target_id"], menu_members=len(rows), menu=rows,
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
    rows = ["# Army–Navy early picks", "",
            f"Recorded {local(doc['issued_utc'])} for the December 12 game at noon Pacific. The T−15 decision is 11:45 a.m. Pacific.",
            "", "| Market | Pick | Model probability | Buy ask | Quote observed (Pacific) |", "|---|---|---:|---:|---|"]
    for obs in doc["observations"]:
        if "pick" in obs:
            rows.append(f"| {obs['kind'].title()} | {obs['pick']} | {obs['pick_probability']:.2%} | ${obs['purchase_ask']} | {local(obs['quote_observed_utc'])} |")
        else:
            rows.append(f"| {obs['kind'].title()} | {obs['preview_status']} | — | — | {local(obs['quote_observed_utc'])} |")
    rows += ["", "Each row uses one live Kalshi market-list response for the entire active menu and the football distribution recorded December 5. The final T−15 market and side may change.",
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
    if now() >= utc(game["cutoff_utc"]):
        print("Early preview window closed")
        return
    events = json.loads(args.events.read_bytes())[str(game["game_id"])]
    if set(events) != set(SERIES):
        raise ValueError("Missing registered event")
    src = Source(args.out)
    schedule_check(src, game, prior=True)
    observations = [observe(src, game, kind, events[kind]) for kind in ("winner", "spread", "total")]
    stamp = now()
    if stamp >= utc(game["cutoff_utc"]):
        raise ValueError("Preview issue crossed T−15")
    doc = dict(schema="fbs.preview.three_markets.1", issue_category="early_quote_preview",
               game_id=game["game_id"], kickoff_utc=game["scheduled_start_utc"], cutoff_utc=game["cutoff_utc"],
               forecast_sha256=hash_bytes(contents), score_issued_utc=game["score_precommitted_utc"],
               issued_utc=stamp.isoformat(), observations=observations, receipts=src.receipts)
    raw = encode(doc)
    atomic(args.out/"issues"/(hash_bytes(raw) + ".json"), raw)
    atomic(args.out/"latest.json", raw)
    atomic(args.out/"README.md", report(doc).encode())


if __name__ == "__main__":
    main()
