"""Rebuild the Dec 6 NFL supplement from immutable receipt bytes. No network or writes."""
from __future__ import annotations
import csv
import hashlib
import io
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from zipfile import ZipFile

import t15_source as native
import t15_three_market_source as source
from t15_issued_reprice import instant, price
from t15_official_schedule_parser import parse as parse_schedule


ARCHIVE_SHA256 = "71cd68b96e72e288d7dee67f2e2b72ba4fcb969cc85302a66e1fbea7a2f6a478"
RUN_ID = "20261206T213701Z-e5ea8cceda"
R11_PART1_SHA256 = "4cd3590552022d9ac47d1bf3256ce92af8175f1341d59e68c6c904e35c090f26"
PACKAGE_SHA256 = "f78221abed7bd096636b518347d4b3a350be7cbc2eb6edd3dcb33d80685ffee9"
MARKETS = ("winner", "spread", "total")
CATALOG_ENDPOINTS = ("/markets", "/historical/markets")


def require(value, message):
    if not value:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pinned_files(path, expected):
    with Path(path).open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
        require(digest.hexdigest() == expected, "SUPPLEMENT_ARCHIVE_HASH")
        stream.seek(0)
        with ZipFile(stream) as archive:
            require(len(set(archive.namelist())) == len(archive.namelist()), "SUPPLEMENT_DUPLICATE_MEMBER")
            custody = json.loads(archive.read("CUSTODY.json"))
            require(custody["schema"] == "nfl.supplement/1" and custody["run_id"] == RUN_ID
                    and custody["package_sha256"] == PACKAGE_SHA256, "SUPPLEMENT_IDENTITY")
            expected_files = custody["files"]
            require(set(archive.namelist()) == set(expected_files) | {"CUSTODY.json"}, "SUPPLEMENT_MEMBER_SET")
            files = {}
            for name, expected_hash in expected_files.items():
                data = archive.read(name)
                require(sha(data) == expected_hash, "SUPPLEMENT_MEMBER_HASH " + name)
                files[name] = data
    return files


class ReceiptIndex:
    def __init__(self, files):
        self.receipts = {}
        self.raw = {}
        self.payload = {}
        self.urls = {}
        for name, data in files.items():
            if not name.startswith("requests/"):
                continue
            receipt = json.loads(data)
            proof = receipt["receipt_sha256"]
            inner = {k: v for k, v in receipt.items() if k != "receipt_sha256"}
            require(proof == sha(native.encode(inner)) and name == "requests/" + sha(receipt["url"].encode()), "REQUEST_HASH")
            # recover.py used urllib Request without a method override (HTTP GET).
            require(receipt.get("method", "GET") == "GET" and receipt["http_status"] == 200
                    and receipt["url"].startswith(native.BASE + "/"), "UNVERIFIED_HTTP_RECEIPT")
            key = receipt["raw_sha256"]
            raw = files["objects/" + key]
            require(sha(raw) == key and len(raw) == receipt.get("raw_bytes", len(raw)), "RAW_HTTP_BODY")
            require(proof not in self.receipts and receipt["url"] not in self.urls, "REPEATED_RECEIPT")
            self.receipts[proof] = receipt
            self.urls[receipt["url"]] = receipt
            self.raw[key] = raw
            if key not in self.payload:
                self.payload[key] = json.loads(raw)

    def get(self, proof):
        r = self.receipts[proof]
        return r, self.payload[r["raw_sha256"]]


def endpoint(receipt):
    url = urlsplit(receipt["url"][len(native.BASE):])
    parsed = parse_qs(url.query, strict_parsing=True)
    require(all(len(v) == 1 for v in parsed.values()), "REPEATED_QUERY_PARAMETER")
    return url.path, {k: v[0] for k, v in parsed.items()}


def collect_catalog(refs, market, cutoff, index):
    pages = defaultdict(dict)
    batch = None
    event = None
    for proof in refs:
        receipt, data = index.get(proof)
        path, q = endpoint(receipt)
        if path == "/markets/candlesticks":
            require(batch is None, "DUPLICATE_BATCH_REQUEST")
            batch = receipt, data, q
            continue
        require(path in CATALOG_ENDPOINTS and set(q) <= {"event_ticker", "limit", "cursor"}, "CATALOG_ENDPOINT")
        proposed = q["event_ticker"]
        event = event or proposed
        require(event == proposed and event.startswith(source.SERIES[market] + "-"), "EVENT_TICKER")
        cursor = q.get("cursor", "")
        require(cursor not in pages[path], "DUPLICATE_CATALOG_PAGE")
        pages[path][cursor] = receipt, data

    sources = defaultdict(list)
    members = {}
    for path in CATALOG_ENDPOINTS:
        cursor = ""
        visited = set()
        while True:
            require(cursor in pages[path] and cursor not in visited, "CATALOG_INCOMPLETE")
            visited.add(cursor)
            receipt, data = pages[path][cursor]
            for raw in data["markets"]:
                ticker = raw["ticker"]
                require(raw["event_ticker"] == event and ticker.startswith(event + "-"), "FOREIGN_CATALOG_TICKER")
                if native.timestamp(raw["created_time"]) > cutoff:
                    continue
                if ticker in members:
                    identity = ("event_ticker", "market_type", "created_time", "open_time", "close_time", "rules_primary",
                                "rules_secondary", "strike_type", "floor_strike", "cap_strike", "yes_sub_title", "no_sub_title",
                                "mve_collection_ticker", "settlement_bounds_type", "notional_value_dollars")
                    require(all(raw.get(k) == members[ticker].get(k) for k in identity), "CATALOG_CONFLICT")
                members[ticker] = raw
                sources[ticker].append(dict(path=path, raw_response_sha256s=[receipt["raw_sha256"]]))
            cursor = data["cursor"]
            if not cursor:
                break
        require(visited == set(pages[path]), "UNLINKED_CATALOG_PAGE")
    active = {t for t, row in members.items() if native.timestamp(row["open_time"]) <= cutoff < native.timestamp(row["close_time"])}
    quotes = {}
    if active:
        require(batch is not None, "BATCH_ABSENT")
        receipt, data, q = batch
        tickers = q["market_tickers"].split(",")
        require(set(tickers) == active and len(tickers) == len(active), "BATCH_SYMBOL_SET")
        require(q["start_ts"] == str(cutoff-60) and q["end_ts"] == str(cutoff)
                and q["period_interval"] == "1" and q["include_latest_before_start"] == "false", "BATCH_CUTOFF")
        for series in data["markets"]:
            ticker = series["market_ticker"]
            require(ticker in active and ticker not in quotes, "BATCH_RESPONSE_SYMBOL")
            quotes[ticker] = native.exact_quote(dict(ticker=ticker, candlesticks=series["candlesticks"]), ticker, cutoff, receipt)
    return dict(event_ticker=event, series_ticker=source.SERIES[market], cutoff_ts=cutoff, markets=list(members.values()),
                catalog_sources=dict(sources), catalog_enumeration_complete=True, excluded_after_cutoff=[], gaps=[], quotes=quotes)


def rebuild_menu(evidence, family, index):
    fixture, saved_menu = evidence["fixture"], evidence["menu"]
    cutoff = int(native.timestamp(fixture["scheduled_start_utc"])) - 900
    require(native.timestamp(fixture["schedule_known_at_utc"]) <= cutoff == native.timestamp(saved_menu["as_of_utc"]),
            "SUPPLEMENT_SCHEDULE_CLOCK")
    acq = collect_catalog(evidence["receipts"], family, cutoff, index)
    contracts = saved_menu["contracts"]
    for contract in contracts:
        ticker = contract["ticker"]
        quote = contract.get("quote", {})
        if quote.get("status") == "EXACT_PAIRED_ASK" and acq["quotes"].get(ticker) != quote:
            receipt, data = index.get(quote["adapter_receipt_sha256"])
            path, q = endpoint(receipt)
            require(path == f"/series/{source.SERIES[family]}/markets/{ticker}/candlesticks"
                    and int(q["start_ts"]) <= cutoff <= int(q["end_ts"]) and q["period_interval"] == "1"
                    and q["include_latest_before_start"] == "false", "INDIVIDUAL_EXACT_QUOTE")
            acq["quotes"][ticker] = native.exact_quote(data, ticker, cutoff, receipt)
        if "nonqualification_bound" in contract:
            archived = contract["nonqualification_bound"]
            receipt, data = index.get(archived["adapter_receipt_sha256"])
            path, q = endpoint(receipt)
            require(path == f"/series/{source.SERIES[family]}/markets/{ticker}/candlesticks"
                    and int(q["start_ts"]) <= cutoff <= int(q["end_ts"]) and q["period_interval"] == "60"
                    and q["include_latest_before_start"] == "false", "INTERVAL_BOUND_TICKER_OR_CLOCK")
            derive = native.nonqualification_bound if family == "spread" else source.total_interval_floor_bound
            bound = derive(data, ticker, cutoff, receipt, raw_body=index.raw[receipt["raw_sha256"]])
            require(bound == archived, "NONQUALIFICATION_BOUND_CHANGED")
            acq.setdefault("nonqualification_bounds", {})[ticker] = bound
    book = None
    if family != "spread":
        pin = source.RULEBOOKS[family]
        r = index.urls[native.BASE + "/series/" + source.SERIES[family]]
        require(pin["url"] in json.dumps(index.payload[r["raw_sha256"]]), "SERIES_RULEBOOK_BINDING")
        book = dict(pin, series_body_sha256=r["raw_sha256"])
    # Preserve the archived source recipe digest. Every menu constituent is independently reproduced below.
    acq["evidence_sha256"] = saved_menu["source_sha256"]
    rebuilt = source.normalize_three_market_menu(fixture, acq, family, rulebook=book)
    target = source.resolve_three_market_target(fixture, rebuilt, family)
    require(rebuilt == saved_menu and target == evidence["target"], "MENU_OR_TARGET_DIVERGENCE " + fixture["game_id"] + " " + family)
    if target["selected"] or target["status"] == "PROVEN_NO_ELIGIBLE_PAIR":
        require(rebuilt["complete"] is True, "COMPLETE_MENU_REQUIRED")
    return fixture, rebuilt, target


def process_grades(rows, official, index, files, issued_laws, grades):
    for (gid, family), entry in rows.items():
        schedule = official[gid]
        fixture = entry["fixture"]
        require(fixture["teams"] == [schedule["away"], schedule["home"]]
                and native.timestamp(fixture["scheduled_start_utc"]) == native.timestamp(schedule["scheduled_start_utc"]),
                "OFFICIAL_GAME_BINDING")
        target = entry["target"]
        archived = grades[gid, family]
        require(archived["target_status"] == target["status"] and archived["target_id"] == target["target_id"]
                and (archived["target_sha256"] or None) == target["target_sha256"], "ARCHIVED_TARGET_BINDING")
        selected = target["selected"]
        entry.update(settlement=None, model_grade=None, control_grade=None, archived_pick=None, grade_status="NO_SELECTED_TARGET")
        if not selected:
            continue
        ticker = selected["ticker"]
        require(ticker == archived["ticker"] and selected["market_control_side"] == archived["control_side"]
                and selected["terms_source_sha256"] == archived["terms_source_sha256"]
                and selected["quote_source_sha256"] == archived["quote_source_sha256"], "ARCHIVED_PICK_BINDING")
        require(archived["model_side"] in ("YES","NO") and instant(archived["model_issue_utc"]) <= instant(target["cutoff_utc"]),
                "ARCHIVED_ISSUE")
        entry["archived_pick"] = {k:archived[k] for k in ("side_issue_class","model_side","model_pick","model_issue_utc","probability")}
        law = (issued_laws or {}).get((gid, "total" if family=="total" else "margin"))
        prediction = None
        if law is not None:
            require(law["game_id"] == gid and instant(law["forecast_issued_utc"]) == instant(archived["model_issue_utc"])
                    and instant(law["feature_clock_utc"]) <= instant(law["forecast_issued_utc"]), "MODEL_LAW_IDENTITY_OR_CLOCK")
            prediction = price(law,family,selected)
            require(prediction["chosen_side"] == archived["model_side"]
                    and abs(prediction["chosen_probability"]-float(archived["probability"])) <= 0.00000051, "MODEL_REPRICE_DIVERGENCE")
            entry["revalidated_prediction"] = prediction
        outcome = json.loads(files[f"settlements/{gid}.{family}.json"])[ticker]
        result, value, status, raw_hash = outcome
        provenance = index.payload[raw_hash]
        actual = [r for r in provenance["markets"] if r["ticker"] == ticker]
        require(len(actual) == 1 and [actual[0].get("result"),actual[0].get("settlement_value_dollars"),actual[0].get("status")]
                == outcome[:3] and raw_hash in selected.get("terms_source_sha256s", [selected["terms_source_sha256"]]), "NATIVE_SETTLEMENT_BINDING")
        entry["settlement"] = dict(ticker=ticker, raw_sha256=raw_hash, status=status, result=result, settlement_value_dollars=value)
        entry["grade_status"] = "AWAITING_OFFICIAL_FINAL_AND_EXCHANGE_SETTLEMENT"
        if schedule["status"] != "COMPLETED" or status != "finalized" or result not in ("yes","no") or value is None:
            continue
        a,h = (schedule["score"][side] for side in ("away","home"))
        require(type(a) is int and type(h) is int and min(a,h) >= 0 and Fraction(value) == int(result == "yes"), "BINARY_FINAL")
        if family == "winner":
            if a==h:
                entry["grade_status"] = "TIE_RULE_REVIEW"
                continue
            yes = selected["yes_team"] == (schedule["away"] if a>h else schedule["home"])
        elif family == "spread":
            margin = a-h if selected["yes_team"] == schedule["away"] else h-a
            yes = margin+Fraction(selected["yes_handicap"])>0
        else:
            yes = a+h > Fraction(selected["total_threshold"])
        require(yes == (result == "yes"), "OFFICIAL_SCORE_SETTLEMENT_MISMATCH")
        entry.update(score={"away":a,"home":h}, control_grade=int(selected["market_control_side"].lower()==result),
                     grade_status="FINALIZED_NO_REVALIDATED_MODEL_LAW")
        if prediction is not None:
            entry.update(model_grade=int(prediction["chosen_side"].lower()==result), grade_status="GRADED_RETROSPECTIVE_REPRICE")


def load_sunday_supplement(path, expected_sha256=ARCHIVE_SHA256, *, issued_laws=None):
    """Return evidence and grade status per (game_id, market). Supply only independently verified issued laws."""
    files = pinned_files(path, expected_sha256)
    index = ReceiptIndex(files)
    rows = {}
    for name, raw in files.items():
        if name.startswith("refined/") and name.endswith(".json"):
            gid, family = Path(name).name[:-5].split(".")
            fixture, menu, target = rebuild_menu(json.loads(raw), family, index)
            require(fixture["game_id"] == gid and family in MARKETS and (gid, family) not in rows, "REPEATED_OR_FOREIGN_GAME")
            rows[gid, family] = dict(fixture=fixture, menu=menu, target=target)
    gids = {gid for gid, _ in rows}
    require(len(gids) == 11 and set(rows) == {(gid,m) for gid in gids for m in MARKETS}, "CAPTURE_SET")
    # All selections are now sealed. Join independently parsed finals and issued predictions afterwards.
    schedule = parse_schedule(files["nfl-week13-observed.html"], "REG",13)
    official = {r["game_id"]:r for r in schedule["records"]}
    raw_grades = list(csv.DictReader(io.StringIO(files["public/sunday-cutoff-grades.csv"].decode())))
    grades = {(r["game_id"],r["market"]):r for r in raw_grades}
    require(len(grades)==len(raw_grades) and set(grades)==set(rows), "PUBLIC_ROWS_INCOMPLETE")
    process_grades(rows, official, index, files, issued_laws, grades)
    return rows


def verified_issued_laws(source_dir, r11_part1):
    """Load the two archived issue vintages using their existing R11 validators."""
    from t15_issued_reprice import load_bundle
    from t15_retained_reprice import load_issue
    from zipfile import ZipFile

    with Path(r11_part1).open("rb") as stream:
        verify = hashlib.sha256()
        for block in iter(lambda: stream.read(1 << 20), b""):
            verify.update(block)
        require(verify.hexdigest() == R11_PART1_SHA256, "R11_RETURN_PART1_HASH")
        stream.seek(0)
        with ZipFile(stream) as arc:
            retained = json.loads(arc.read("RETAINED_FORWARD_RESULT.json"))
            schedule = json.loads(arc.read("THREE_MARKET_SCHEDULE.json"))["fixtures"]
    cutoff = {r["game_id"]: instant(r["cutoff_utc"]) for r in schedule if (r.get("cutoff_utc") or "").startswith("2026-12-06")}
    raw = Path(source_dir) / "issued_forecast_evidence" / "DEC4_PMF_RECOVERY.json"
    laws = dict(load_bundle(json.loads(raw.read_bytes())))
    for result in retained["results"]:
        if result.get("status") != "ISSUED_RETAINED_INPUT_PREVIEWS" or result.get("qualification_only") is not False:
            continue
        issue, _, _ = load_issue(result)
        for key, law in issue.items():
            issued = instant(law["forecast_issued_utc"])
            if key[0] in cutoff and issued <= cutoff[key[0]] and (key not in laws or issued > instant(laws[key]["forecast_issued_utc"])):
                laws[key] = law
    return laws


if __name__ == "__main__":
    import argparse
    from collections import Counter
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    parser.add_argument("--r11-part1")
    parser.add_argument("--verified-source-dir")
    args = parser.parse_args()
    if bool(args.r11_part1) != bool(args.verified_source_dir):
        parser.error("--r11-part1 and --verified-source-dir are used together")
    laws = verified_issued_laws(args.verified_source_dir, args.r11_part1) if args.r11_part1 else None
    rows = load_sunday_supplement(args.archive, issued_laws=laws)
    report = {}
    for m in MARKETS:
        market = [r for (g, f),r in rows.items() if f == m]
        report[m] = dict(targets=Counter(r["target"]["status"] for r in market),
                         model_graded=sum(r["model_grade"] is not None for r in market),
                         model_correct=sum(r["model_grade"] or 0 for r in market),
                         control_graded=sum(r["control_grade"] is not None for r in market),
                         control_correct=sum(r["control_grade"] or 0 for r in market))
    print(json.dumps(report, indent=2))
