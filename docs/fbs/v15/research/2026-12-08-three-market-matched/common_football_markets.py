"""Recount the 2026 FBS ballots on identical three-market fixture sets."""
import argparse
import csv
import hashlib
import io
import subprocess
import zipfile
from collections import defaultdict
from datetime import datetime
from pathlib import Path

MARKETS = ("winner", "spread", "total")
SOURCES = {
    "fixture": ("8f3d3e591059726e791286d76705f7a67076b6f9", "owner/season.csv"),
    "price": ("45eb3f473b1452bdbe50f726a66e86bc08daab76", "validation/published/fixture-prices.csv"),
    "vote": ("7125b9aaa58deab2ad9ad95bde6d1bf58186ab99", "validation/published/named-game-results.csv"),
    "fixed": ("9ce780924dd9fae5a10a79610144f416fd8a862a", None),
}
FIELDS = ("group", "market", "model", "graded", "correct", "kalshi", "fixed", "model_only", "kalshi_only")
COUNTS = FIELDS[3:]

def read_source(key, repo, bundle, fixed_ledger=None):
    identity, member = SOURCES[key]
    if key == "fixed" and fixed_ledger is not None:
        data = fixed_ledger.read_bytes()
    elif bundle and member is not None:
        with zipfile.ZipFile(bundle) as archive:
            data = archive.read(member)
    else:
        data = subprocess.check_output(["git", "-C", str(repo), "cat-file", "blob", identity])
    header = f"blob {len(data)}\0".encode()
    if hashlib.sha1(header + data).hexdigest() != identity:
        raise ValueError(f"Source changed: {key}")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))

def write_rows(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def run(repo, output, bundle=None, fixed_ledger=None):
    fixtures = {r["game_id"]: r for r in read_source("fixture", repo, bundle) if r["status"] == "completed"}
    prices = {(r["game_id"], r["market"]): r for r in read_source("price", repo, bundle)}
    votes = read_source("vote", repo, bundle)
    fixed_rows = read_source("fixed", repo, bundle, fixed_ledger)
    fixed = {(r["game_id"], m): r[m + "_active_fixed_correct"]
             for r in fixed_rows if r["status"] == "completed" for m in MARKETS}
    assert len(fixtures) == 901 and len(prices) == 2703 and len(votes) == 4472
    ledger = []
    eligibility = {}
    for game_id, fixture in sorted(fixtures.items()):
        p = {m: prices[game_id, m] for m in MARKETS}
        offered = {m: bool(p[m]["new_ticker"]) for m in MARKETS}
        exact = {"winner": offered["winner"] and p["winner"]["quote_lag_seconds"] == "0"
                 and p["winner"]["source"] in ("cached native exact", "cached native opposing-team book")}
        for m in ("spread", "total"):
            exact[m] = fixture[m + "_certified_status"] == "selected"
            if exact[m]:
                assert p[m]["new_ticker"] == fixture[m + "_certified_ticker"]
                assert p[m]["quote_lag_seconds"] == "0"
        all_offered, all_exact = all(offered.values()), all(exact.values())
        eligibility[game_id] = (exact, all_offered, all_exact)
        ledger.append({"game_id":game_id, "away":fixture["away"], "home":fixture["home"],
                       "kickoff_utc":fixture["scheduled_start_utc"],
                       "three_observed":int(all_offered), "three_exact":int(all_exact),
                       "missing_two_sided":" ".join(m for m in MARKETS if not offered[m]),
                       "missing_exact_proof":" ".join(m for m in MARKETS if not exact[m])})
    assert sum(r["three_observed"] for r in ledger) == 890
    assert sum(r["three_exact"] for r in ledger) == 471
    groups = defaultdict(lambda: dict.fromkeys(COUNTS, 0))
    seen = set()
    for v in votes:
        game_id, market, model = v["game_id"], v["market"], v["model"]
        key = (game_id, market, model)
        assert key not in seen
        seen.add(key)
        price = prices[game_id, market]
        assert (v["ticker"], v["result"], v["kalshi_side"]) == (price["new_ticker"],price["result"],price["kalshi_side"])
        assert v["quote_utc"] == price["new_quote_utc"] and v["snapshot_utc"] == price["new_snapshot_utc"]
        cutoff = datetime.fromisoformat(price["cutoff_utc"])
        age = (cutoff - datetime.fromisoformat(v["quote_utc"])).total_seconds() / 60
        assert age >= 0 and 60 * age == int(price["quote_lag_seconds"])
        assert datetime.fromisoformat(v["snapshot_utc"]) <= cutoff
        correct = int(v["side"] == v["result"])
        kalshi = int(v["kalshi_side"] == v["result"])
        assert (correct,kalshi) == (int(v["model_correct"]),int(v["kalshi_correct"]))
        exact, all_offered, all_exact = eligibility[game_id]
        panels = {
            "observed": True,
            "same fixtures, three markets observed": all_offered,
            "exact proof, per market": exact[market],
            "same fixtures, three markets exact proof": all_exact,
            "cutoff clock agrees, full menu evidence may be incomplete": age == 0,
            "within five minutes, excluding zero": 0 < age <= 5,
            "over five minutes through one hour": 5 < age <= 60,
            "over one hour": age > 60,
        }
        for panel, included in panels.items():
            if included:
                cell = groups[panel, market, model]
                for field, value in zip(COUNTS, (1, correct, kalshi, int(fixed[game_id,market]), correct*(1-kalshi), kalshi*(1-correct))):
                    cell[field] += value
    scorecards = [dict(group=panel, market=market, model=model, **cell)
                  for (panel, market, model), cell in sorted(groups.items())]
    output.mkdir(parents=True, exist_ok=True)
    write_rows(output/"scorecards.csv", FIELDS, scorecards)
    write_rows(output/"cohort-membership.csv", tuple(ledger[0]), ledger)
    return scorecards

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", type=Path, default=Path("."))
    cli.add_argument("--bundle", type=Path)
    cli.add_argument("--fixed-ledger", type=Path)
    cli.add_argument("--output", type=Path, required=True)
    args = cli.parse_args()
    run(args.repo, args.output, args.bundle, args.fixed_ledger)
