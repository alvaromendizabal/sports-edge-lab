#!/usr/bin/env python3
"""Recount the published NFL V15 grades and matched controls using the Python standard library."""
import csv
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

def csv_rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def utc(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def flag(value):
    if value not in ("True", "False"):
        raise ValueError(f"Expected a recorded binary flag, found {value!r}")
    return value == "True"

def verify(path):
    score_rows = csv_rows(path / "validation.csv")
    official = {(r["season"], r["market"], r["population"]): r for r in score_rows}
    if len(official) != len(score_rows):
        raise ValueError("Duplicate scorecard keys")
    counts = Counter()
    games = set()
    keys = set()
    for file in sorted(path.glob("coverage-*.csv")):
        season = file.stem.split("-")[-1]
        for row in csv_rows(file):
            game, market = row["game_id"], row["market"]
            key = (season, game, market)
            if key in keys or not game.startswith(season + "_") or market not in ("winner", "spread", "total"):
                raise ValueError(f"Invalid fixture or duplicate market {key}")
            keys.add(key)
            games.add((season, game))
            counts[season,market,"assessed"] += 1
            if row["status"] != "graded":
                if not row["primary_gap"]:
                    raise ValueError(f"Missing disposition for {key}")
                continue
            cutoff = utc(row["t_minus_15_utc"])
            quote = utc(row["selected_snapshot_utc"])
            if not row["native_ticker"] or quote > cutoff or (utc(row["official_kickoff_utc"]) - cutoff).total_seconds() != 900:
                raise ValueError(f"Contract or timing failed for {key}")
            for field in ("bookmaker_update_utc", "original_underlying_forecast_issue_utc", "reconstructed_weekly_freeze_utc"):
                if row[field] and utc(row[field]) > quote:
                    raise ValueError(f"Late {field} on {key}")
            if utc(row["native_settlement_utc"]) <= quote:
                raise ValueError(f"Settlement precedes observation on {key}")
            actual = row["native_result"]
            if not all(row[field] in ("YES","NO") for field in ("model_side","shorter_payout_side","native_result")):
                raise ValueError(f"Invalid native side for {key}")
            win = row["model_side"] == actual
            control = row["shorter_payout_side"] == actual
            if win != flag(row["model_correct"]) or control != flag(row["matched_control_correct"]):
                raise ValueError(f"Recorded grade disagrees with sides for {key}")
            exact, certified = flag(row["exact_native_pair"]), flag(row["marketwide_certified"])
            if (exact and quote != cutoff) or (certified and not exact):
                raise ValueError(f"Invalid native certification for {key}")
            for population, eligible in (("observed",True),("exact native observed",exact),("exact native certified",certified)):
                if eligible:
                    for name, value in (("graded",1),("correct",win),("matched_control_correct",control),("model_only",win and not control),("control_only",control and not win)):
                        counts[season, market, population, name] += value
    if len(keys) != 3 * len(games):
        raise ValueError("Season census is missing fixture-market rows")
    for (season, market, pop), row in official.items():
        for col in ("graded","correct","matched_control_correct","model_only","control_only"):
            if int(row[col]) != counts[season,market,pop,col]:
                raise ValueError(f"Score mismatch for {season} {market} {pop} {col}")
        if int(row["registered_fixture_markets"]) != counts[season,market,"assessed"]:
            raise ValueError("Fixture denominator differs")
    if set(official) != {(season,market,pop) for season,_ in games for market in ("winner","spread","total") for pop in ("observed","exact native observed","exact native certified")}:
        raise ValueError("Incomplete scorecard set")
    for (season,market,pop), row in official.items():
        if pop == "observed":
            print(f"{season} {market:<6} model {row['correct']:>3}/{row['graded']:<3}   Kalshi {row['matched_control_correct']:>3}/{row['graded']}")
    n=sum(int(r["graded"]) for r in score_rows if r["population"]=="observed")
    print(f"Verified {len(score_rows)} scorecards, {len(keys):,} fixture-markets, {len(games)} games, {n} observed grades.")
if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
