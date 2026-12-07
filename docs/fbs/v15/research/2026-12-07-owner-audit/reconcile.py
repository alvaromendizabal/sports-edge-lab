"""Reconcile the public FBS 2026 fixture, target, settlement and quote ledgers."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read_csv(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def utc(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def ask_rank(y, n, ticker):
    y, n = Fraction(y), Fraction(n)
    return max(y, n), min(y, n), ticker


def predicted_result(target, game):
    label = target["yes_label"]
    home, away = int(game["home_score"]), int(game["away_score"])
    if target["kind"] == "total":
        direction, threshold = label.split()
        check(direction == "Over", label)
        yes = home + away > Fraction(threshold)
    else:
        team, handicap = label, 0
        if target["kind"] == "spread":
            team, line = label.rsplit(" ", 1)
            handicap = Fraction(line)
        check(team in {game["home"], game["away"]}, team)
        margin = home - away if team == game["home"] else away - home
        yes = margin + handicap > 0
    return "YES" if yes else "NO"


def audit_selection(row, game):
    context = row["target_id"] + " / " + row["game_id"]
    check(utc(row["cutoff_utc"]) == utc(game["scheduled_start_utc"]) - timedelta(seconds=900), context)
    check(row["settlement_status"] == "verified" and utc(row["settlement_ts"]) >= utc(row["cutoff_utc"]), context)
    check(row["result"] == predicted_result(row, game), context)
    check(row["fixed_policy_id"] == "ridge2020_local160" and row["fixed_method"] == "direct", context)
    check(row["fixed_issue_class"] == "retrospective_reprice", context)
    check(row["fixed_side"] == ("YES" if Fraction(row["fixed_probability_yes"]) > Fraction(1, 2) else "NO"), context)
    correct = row["fixed_side"] == row["result"]
    check(correct == (row["fixed_correct"] == "True"), context)
    check(row["fixed_pick"] == row[row["fixed_side"].lower() + "_label"], context)
    check(all(row[key] for key in ("terms_sha256", "menu_sha256", "target_sha256", "settlement_source_sha256")), context)
    control = None
    if row["yes_ask"] or row["no_ask"]:
        y, n = Fraction(row["yes_ask"]), Fraction(row["no_ask"])
        check(0 < y <= 1 and 0 < n <= 1 and y + n >= 1, context)
        check(y * Fraction(row["d_yes"]) == n * Fraction(row["d_no"]) == 1, context)
        check(utc(row["quote_utc"]) == utc(row["cutoff_utc"]) and row["quote_source_sha256"], context)
        check(row["control_side"] == ("YES" if y > n else "NO"), context)
        control = row["control_side"] == row["result"]
        check(control == (row["control_correct"] == "True"), context)
        if row["kind"] != "winner":
            a, b, ticker = json.loads(row["ranking_tuple"])
            check((Fraction(a), Fraction(b), ticker) == ask_rank(y, n, row["ticker"]), context)
    else:
        check(row["kind"] == "winner" and not row["control_correct"] and not row["control_side"], context)
    return correct, control


def summarize(pairs):
    matched = [(model, market) for model, market in pairs if market is not None]
    return {
        "graded": len(pairs), "model_correct": sum(model for model, _ in pairs),
        "matched": len(matched), "model_matched_correct": sum(model for model, _ in matched),
        "kalshi_matched_correct": sum(market for _, market in matched),
        "model_only_correct": sum(model and not market for model, market in matched),
        "kalshi_only_correct": sum(market and not model for model, market in matched),
    }


def example_proof(example):
    verified = {}
    for kind in ("spread", "total"):
        menu = example["native_menus"][kind]
        rows = menu["members"]
        check(menu["complete"] and len({r["ticker"] for r in rows}) == menu["catalog_count"] == len(rows), kind)
        exact = [r for r in rows if r["state"] == "exact"]
        best = min(ask_rank(r["yes_ask"], r["no_ask"], r["ticker"]) for r in exact)
        missing = [r for r in rows if r["state"] == "missing"]
        for row in missing:
            bounds = row["ask_intervals"]
            # A lower bound using only interval endpoints remains valid even if the asks co-vary.
            lower = ask_rank(bounds[0][0], bounds[1][0], row["ticker"])
            check(lower > best, row["ticker"])
        for r in rows:
            check(r["state"] in ("exact", "missing", "no_offer"), r["ticker"])
            if r["state"] == "exact":
                check(utc(r["quote_utc"]) == utc(menu["cutoff_utc"]), r["ticker"])
            elif r["state"] == "no_offer":
                check(r["receipt"] and r["reason"], r["ticker"])
        target = next(r for r in example["targets_and_settlements"][kind] if r["evidence_level"] == "certified")
        check(target["ticker"] == best[-1], kind)
        verified[kind] = {"catalog": len(rows), "exact": len(exact), "bounded": len(missing),
                          "no_offer": len(rows)-len(exact)-len(missing), "ticker": best[-1],
                          "ranking_tuple": [str(best[0]), str(best[1]), best[2]], "settled": target["result"]}
    return verified


def reconcile(current):
    names = ["season.csv", "targets-and-picks.csv.gz", "coverage-gaps.csv.gz", "rival-quote-gaps.csv.gz",
             "coverage.csv", "texas-tech-utah.json", "sync-receipt.json"]
    hashes = {name: hashlib.sha256((current/name).read_bytes()).hexdigest() for name in names}
    fixtures = read_csv(current/"season.csv")
    games = {row["game_id"]: row for row in fixtures}
    check(len(games) == len(fixtures), "duplicate fixture")
    coverage = read_csv(current/"coverage.csv")
    markets = {(r["kind"], r["evidence_level"]) for r in coverage}
    targets = read_csv(current/"targets-and-picks.csv.gz")
    index = {(r["game_id"], r["kind"], r["evidence_level"]): r for r in targets}
    expected = {(g, k, p) for g in games for k, p in markets}
    check(len(index) == len(targets) and expected == set(index), "incomplete five-market ledger")
    grades, gap_ids = {}, set()
    groups = {m: [] for m in markets}
    diagnostics = {m: Counter() for m in markets}
    for key, row in index.items():
        gid, kind, proof = key
        game = games[gid]
        check(row["competition"] == game["competition"] == "FBS" and row["season"] == game["season"] == "2026", key)
        check((game["status"] != "completed") == (row["status"] == "pending"), key)
        if row["status"] == "selected":
            grades[key] = audit_selection(row, game)
            groups[kind,proof].append(grades[key])
            if row["yes_ask"]:
                dq = diagnostics[kind,proof]
                dq["paired_ask"] += 1
                dq["equal_asks"] += row["yes_ask"] == row["no_ask"]
                dq["lower_gross_below_1_86"] += min(Fraction(row["d_yes"]), Fraction(row["d_no"])) < Fraction("1.86")
            if proof == "certified":
                peer = index[gid,kind,"observed"]
                check(peer["status"] == "selected" and all(peer[col] == row[col] for col in
                      ("ticker","terms_sha256","fixed_pick","fixed_side","control_side","result","quote_source_sha256")), key)
        elif row["status"] == "unresolved":
            gap_ids.add(key)
        else:
            check(row["status"] == "pending", key)
    missing = read_csv(current/"coverage-gaps.csv.gz")
    check(gap_ids == {(r["game_id"],r["kind"],r["evidence_level"]) for r in missing} and len(gap_ids)==len(missing), "gap ledger mismatch")
    rivals = read_csv(current/"rival-quote-gaps.csv.gz")
    check(all((r["game_id"],r["kind"],"certified") in gap_ids and r["source_gap"] for r in rivals), "unlinked missing rival")
    locked, common = {}, {}
    for line in coverage:
        m = line["kind"], line["evidence_level"]
        score = summarize(groups[m])
        for key,col in (("graded","graded"), ("model_correct","correct"), ("matched","matched_n"),
                        ("model_matched_correct","matched_model_correct"),("kalshi_matched_correct","matched_market_correct")):
            check(score[key] == int(line[col]), (m,key))
        locked["/".join(m)] = {**score,**diagnostics[m]}
    for level in ("certified","observed"):
        cohort = [( "winner","established"), ("spread",level), ("total",level)]
        gids = sorted(g for g in games if all((g,*m) in grades and grades[g,*m][1] is not None for m in cohort))
        common[level] = {"all_three_matched_fixtures":len(gids), "fixture_ids":gids,
                         "markets":{k:summarize([grades[g,k,p] for g in gids]) for k,p in cohort}}
    sample = json.loads((current/"texas-tech-utah.json").read_text())
    return {"schema":"fbs.v15.published_ledger_audit.1","production":json.loads((current/"sync-receipt.json").read_text()),
            "input_sha256":hashes, "fixture_status":dict(Counter(r["status"] for r in fixtures)),
            "fixture_market_proof_rows":len(index), "selected_rows_regraded":len(grades),
            "unresolved_rows":len(gap_ids), "pending_rows":sum(r["status"]=="pending" for r in targets),
            "rival_ticker_entries":len(rivals), "rival_rows_with_interval_hash":sum(bool(r["interval_source_sha256"]) for r in rivals),
            "market_scores":locked, "all_three_market_intersection":common, "texas_tech_utah":example_proof(sample)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--current", required=True, type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args = parser.parse_args()
    args.out.write_text(json.dumps(reconcile(args.current),indent=2,sort_keys=True)+"\n",encoding="utf-8")
