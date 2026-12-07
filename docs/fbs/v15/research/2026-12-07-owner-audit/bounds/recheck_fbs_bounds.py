"""Independently recheck V15 fixture-level certificates from retained FBS owner evidence.

Usage: python recheck_fbs_bounds.py --return-dir RETURN --prior-return V159.zip
       --journal-dir V160_JOURNALS --owner V160.pyz --output-dir OUTPUT
All inputs are private. The products contain fixture-level counts and source hashes.
"""
import argparse
import collections
import csv
from datetime import datetime, timedelta
from fractions import Fraction
import gzip
import hashlib
import io
import json
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from zipfile import ZipFile

F = Fraction
FULL = ((F(0), F(1)), (F(0), F(1)))
SERIES = {"spread": "KXNCAAFSPREAD", "total": "KXNCAAFTOTAL"}
BAR_FIELDS = {"yes": "yes_ask", "no": "yes_bid"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(row):
    return json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()


def stamp(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.utcoffset() is None:
        raise ValueError("timezone required")
    return dt


def load_menus(raw):
    return {(row["game_id"], row["kind"]): row for row in map(json.loads, gzip.decompress(raw).splitlines())}


def verified_objects(journals, owner):
    objects = {}
    def ingest(archive):
        for name in archive.namelist():
            if name.startswith("objects/"):
                data = archive.read(name)
                h = name.split("/")[1]
                assert digest(data) == h
                objects[h] = data
    for path in sorted(journals.glob("*.zip")):
        assert digest(path.read_bytes()) == path.stem
        with ZipFile(path) as archive:
            ingest(archive)
    with ZipFile(owner) as code:
        with ZipFile(io.BytesIO(code.read("evidence/native-witnesses.zip"))) as embedded:
            ingest(embedded)
    return objects


def intervals(member):
    spans = member.get("ask_intervals", FULL)
    return tuple(tuple(map(F, p)) for p in spans)


def minimum_tuple(bounds, ticker):
    # In each ordered half of the rectangle, h is the larger purchase ask and l the smaller.
    # A feasible quote requires h >= l and h + l >= 1. Minimize h first, then l.
    possibilities = []
    for (h_low, h_high), (l_low, l_high) in [bounds, bounds[::-1]]:
        h = max(h_low, l_low, F(1, 2), 1 - l_high)
        l = max(l_low, 1 - h)
        if h <= h_high and l <= min(l_high, h) and l_high > 0:
            possibilities.append((h, l, ticker))
    if not possibilities:
        raise ValueError("inconsistent interval or uncertain sentinel")
    return min(possibilities)


def cutoff_bars(menu, audit, objects, counters):
    """Use quote book extrema only at or across cutoff. Never infer continuity from neighboring bars."""
    kind = menu["kind"]
    event = menu.get("event_ticker")
    cut = int(stamp(menu["cutoff_utc"]).timestamp())
    members = {c["ticker"] for c in menu["members"]}
    output = collections.defaultdict(list)
    for ref in audit.get("receipt", {}).get("source_receipts", []):
        counters["native_response_references"] += 1
        uri = urlsplit(ref["url"])
        assert uri.scheme == "https" and uri.hostname in {"api.elections.kalshi.com", "external-api.kalshi.com", "api.kalshi.com"}
        assert ref["http_status"] == 200 and stamp(ref["retrieved_utc"]).timestamp() > cut
        params = parse_qs(uri.query)
        period = int(params["period_interval"][0])
        assert period in (1, 60) and int(params["start_ts"][0]) <= cut <= int(params["end_ts"][0])
        raw = objects.get(ref["sha256"])
        if raw is None:
            counters["response_references_without_local_body"] += 1
            continue
        counters["response_references_with_verified_body"] += 1
        doc = json.loads(raw)
        path = uri.path.removeprefix("/trade-api/v2")
        if path == f"/series/{SERIES[kind]}/events/{event}/candlesticks":
            tickers, records = doc["market_tickers"], doc["market_candlesticks"]
            assert len(tickers) == len(set(tickers)) == len(records)
            groups = zip(tickers, records)
        else:
            ticker = doc.get("ticker") or doc.get("market_ticker")
            assert ticker in members and path in {f"/series/{SERIES[kind]}/markets/{ticker}/candlesticks", f"/historical/markets/{ticker}/candlesticks"}
            groups = [(ticker, doc["candlesticks"])]
        for ticker, bars in groups:
            if ticker not in members:
                continue
            for bar in bars:
                end = bar["end_period_ts"]
                if not end - period * 60 < cut <= end:
                    counters["noncutoff_bars_excluded"] += 1
                    continue
                counters["covering_bars"] += 1
                for side, field in BAR_FIELDS.items():
                    quote = bar.get(field) or bar.get(field + "_dollars") or {}
                    # Restrict to authenticated decimal-dollar fields. Integer-cents and
                    # zero/one sentinels are left to the original native adapter.
                    lo, hi = quote.get("low_dollars", quote.get("low")), quote.get("high_dollars", quote.get("high"))
                    if not isinstance(lo, str) or not isinstance(hi, str):
                        continue
                    lo, hi = F(lo), F(hi)
                    if not 0 < lo <= hi < 1:
                        continue
                    span = (lo, hi) if side == "yes" else (1 - hi, 1 - lo)
                    output[ticker].append((int(side == "no"), span))
    return output


def audit_run(args):
    root, out = args.return_dir, args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    targets_path = root / "targets.jsonl"
    menus_path = root / "menus.jsonl.gz"
    original_targets = targets_path.read_bytes()
    raw_menus = menus_path.read_bytes()
    original_audit = (root / "V160_SOURCE_AUDIT.json").read_bytes()
    source_audit = {(s["game_id"], s["kind"]): s for s in json.loads(original_audit)}
    with ZipFile(args.prior_return) as prior_zip:
        prior = load_menus(prior_zip.read("menus.jsonl.gz"))
    menus = load_menus(raw_menus)
    targets = collections.defaultdict(dict)
    for row in map(json.loads, original_targets.splitlines()):
        if row["season"] == "2026" and row["fixture_status"] == "completed" and row["kind"] in SERIES:
            assert digest(canonical({k:v for k,v in row.items() if k != "target_sha256"})) == row["target_sha256"]
            targets[(row["game_id"], row["kind"])][row["evidence_level"]] = row
    receipts = verified_objects(args.journal_dir, args.owner)
    counts = {k: collections.Counter() for k in SERIES}
    reasons = {k: collections.Counter() for k in SERIES}
    fixture_rows = []
    for key, levels in sorted(targets.items()):
        game, kind = key
        count, evidence = counts[kind], levels["certified"]
        menu = menus[key]
        assert levels["observed"]["menu_sha256"] == evidence["menu_sha256"] == digest(canonical(menu))
        assert menu["cutoff_utc"] == evidence["cutoff_utc"] and menu["schedule_sha256"] == evidence["schedule_sha256"]
        assert stamp(menu["cutoff_utc"]) + timedelta(seconds=900) == stamp(evidence["scheduled_start_utc"])
        count["fixtures"] += 1
        points = []
        missing = []
        old = prior.get(key, {})
        if all(old.get(k) == menu.get(k) for k in ("cutoff_utc","schedule_sha256","event_ticker")):
            previous = {c["ticker"]: c for c in old.get("members", [])}
        else:
            previous = {}
        extras = cutoff_bars(menu, source_audit.get(key, {}), receipts, count)
        assert len(menu["members"]) == len({c["ticker"] for c in menu["members"]})
        for c in menu["members"]:
            count["menu_members"] += 1
            ticker = c["ticker"]
            if c["state"] == "no_offer":
                assert c["receipt"]
                count["affirmative_nonoffers"] += 1
                continue
            bounds = intervals(c)
            if c["state"] == "exact":
                assert c["terms_sha256"] and c["quote_source_sha256"] and stamp(c["quote_utc"]) == stamp(menu["cutoff_utc"])
                y,n = F(c["yes_ask"]),F(c["no_ask"])
                assert y+n >= 1 and 0 < min(y,n) <= max(y,n) <= 1 and bounds == ((y,y),(n,n))
                point = (max(y,n), min(y,n), ticker)
                assert [str(point[0]), str(point[1]), ticker] == c["ranking_tuple"]
                points.append(point)
                count["exact_pairs"] += 1
            else:
                assert c["state"] == "missing"
                count["incomplete_pairs"] += 1
                ordered = minimum_tuple(bounds, ticker)
                assert [str(ordered[0]), str(ordered[1]), ticker] == c["possible_rank"]
                p = previous.get(ticker, {})
                constraints = list(extras.get(ticker, ()))
                if p.get("terms_sha256") and c.get("terms_sha256") == p["terms_sha256"] and p.get("ask_intervals"):
                    constraints.extend(enumerate(intervals(p)))
                refined = list(bounds)
                for i,(l,h) in constraints:
                    low,high = refined[i]
                    refined[i] = max(l,low), min(h,high)
                    if refined[i][0] > refined[i][1]:
                        raise ValueError(f"Conflicting archived bounds for {game} {ticker}")
                rank = minimum_tuple(refined, ticker)
                count["pairs_with_tighter_interval"] += tuple(refined) != bounds
                count["pairs_with_tighter_lexicographic_bound"] += rank > ordered
                missing.append((rank, tuple(refined), ordered, c))
        best = min(points, default=None)
        assert levels["observed"].get("ticker") == (best[2] if best else None)
        if best:
            count["observed_selected"] += 1
        old_decisive = [x for x in missing if best is None or x[2] < best]
        decisive = [x for x in missing if best is None or x[0] < best]
        original_certified = bool(best and menu["complete"] and not old_decisive)
        new_certified = bool(best and menu["complete"] and not decisive)
        assert original_certified == (evidence["status"] == "selected")
        count["certified_before"] += original_certified
        count["certified_after"] += new_certified
        count["certifications_gained"] += new_certified and not original_certified
        count["previously_decisive_rivals"] += len(old_decisive)
        count["still_decisive_rivals"] += len(decisive)
        count["rivals_full_range_both_sides"] += sum(b == FULL for _,b,_,_ in decisive)
        count["rivals_with_exactly_one_native_point_ask"] += sum(sum(c.get(s) is not None for s in ("yes_ask","no_ask"))==1 for _,_,_,c in decisive)
        if new_certified:
            why="market-wide optimum proved"
        elif not menu["complete"]:
            why="incomplete menu"
        elif not best and not missing:
            why="exhaustive menu without a two-sided offer"
        elif not best:
            why="no exact purchase pair"
        else:
            why="better rival remains possible"
        reasons[kind][why] += 1
        fixture_rows.append({"game_id":game,"away":evidence["away"],"home":evidence["home"],"market":kind,
                             "outcome":why,"certified_before":int(original_certified),"certified_after":int(new_certified),
                             "decisive_rivals_before":len(old_decisive),"decisive_rivals_after":len(decisive)})
    with (out/"fbs-bound-audit-fixtures.csv").open("w",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=list(fixture_rows[0]))
        writer.writeheader()
        writer.writerows(fixture_rows)
    summary={"season":"2026","competition":"FBS","scope":"completed fixtures; spread and total tested separately",
             "inputs":{"V160_targets_sha256":digest(original_targets),"V160_menus_gzip_sha256":digest(raw_menus),
                       "V160_source_audit_sha256":digest(original_audit),"V159_return_sha256":digest(args.prior_return.read_bytes()),
                       "V160_executable_sha256":digest(args.owner.read_bytes()),"hash_verified_journal_archives":len(list(args.journal_dir.glob("*.zip"))),
                       "unique_verified_witness_bodies_materialized":len(receipts)},
             "method":"Rank both orientations of every compatible noncrossed pair using exact rationals, retaining both price tie breaks and ticker order. Intersect matching earlier intervals and archived native quote-bar extrema covering the exact cutoff. Extrema only exclude rivals; they do not establish an offer. Unauthenticated boundary values provide no new constraint.",
             "market_counts":counts,"fixture_outcomes":reasons,
             "audit_code_sha256":digest(Path(__file__).read_bytes()),"fixture_audit_sha256":digest((out/"fbs-bound-audit-fixtures.csv").read_bytes())}
    (out/"fbs-bound-audit.json").write_text(json.dumps(summary,sort_keys=True,indent=2)+"\n")
    return summary


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("return-dir", "prior-return", "journal-dir", "owner", "output-dir"):
        parser.add_argument("--"+name,required=True,type=Path)
    print(json.dumps(audit_run(parser.parse_args()),sort_keys=True,indent=2))
