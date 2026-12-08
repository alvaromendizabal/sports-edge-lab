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

SOURCE_FILES = {
    'coverage-2024.csv': ('11df02d5c46041ab3488c9a4436fafc890f5fcff', '51bb5c3d104f460ff87636ef81dfc817d837ad5e4668706c0fafd981422a78e1'),
    'coverage-2025.csv': ('b4f0f5376d29672cf3761a1e833b0a8158f1c54e', 'ca64bf5fcbec596b281870b5d11682e6477dc84433cf9197bca470301ba4719a'),
    'coverage-2026.csv': ('00b208c34ab320dcc17a3656eaf2150c496c98da', '48c7f51e9d5489c918b57022bb0e0b1b9542a89852e551f283759bb3dce7e825'),
    'validation.csv': ('f20fc2b4e5caf9ec1544cdc3e6ad1b8dd01346a6', '1849ec9806eece48d24e294aae2ca8c43d2dbd84a8a83049d1c4f325d4fd2428'),
    'strict-family-leaders.csv': ('0f151117e130a2fc813af4501b2dc66521018dcf', '568d2fcfc94304aa3bbac8418577fc8d0ca2739dd27be23ec9040a36cbc2a7d7'),
}

def load_verified_files(destination):
    import base64
    import hashlib
    import json
    from urllib.request import Request, urlopen
    root = Path(__file__).resolve().parent
    for name, (git_object, expected) in SOURCE_FILES.items():
        local = root / name
        if local.is_file() and hashlib.sha256(local.read_bytes()).hexdigest() == expected:
            data = local.read_bytes()
        else:
            url = "https://api.github.com/repos/alvaromendizabal/sports-edge-lab/git/blobs/" + git_object
            req = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "NFL-V15-grade-audit"})
            with urlopen(req, timeout=30) as response:
                entry = json.load(response)
            if entry["sha"] != git_object or entry["encoding"] != "base64":
                raise ValueError(f"Unexpected GitHub response for {name}")
            data = base64.b64decode(entry["content"])
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"SHA-256 verification failed for {name}")
        (destination / name).write_bytes(data)

def audit():
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as scratch:
        path = Path(scratch)
        load_verified_files(path)
        verify(path)
        rows = csv_rows(path / "strict-family-leaders.csv")
        official = csv_rows(path / "validation.csv")
        print("\n2026 forecast validation")
        print("Market and population     Weekly model   Matched Kalshi   Best observed   Hits to 70%")
        for market, population in (("winner", "observed"), ("spread", "observed"), ("total", "observed"),
                                   ("spread", "certified"), ("total", "certified")):
            matches = [r for r in rows if r["market"] == market and
                       (r["population"] == "observed") == (population == "observed") and
                       r["classification"] != "inverted negative control"]
            key = "observed" if population == "observed" else "exact native certified"
            incumbent = next(r for r in official if (r["season"], r["market"], r["population"]) == ("2026", market, key))
            graded = int(incumbent["graded"])
            if not matches or any(int(r["graded"]) != graded or int(r["matched_kalshi_correct"]) != int(incumbent["matched_control_correct"]) for r in matches):
                raise ValueError("Candidate and incumbent contracts disagree")
            best = max(int(r["correct"]) for r in matches)
            needed = max(0, (7 * graded + 9) // 10 - best)
            label = market.capitalize() + " " + population
            print(f"{label:24} {incumbent['correct']+'/'+str(graded):>11}   {incumbent['matched_control_correct']+'/'+str(graded):>13}   {best:>3}/{graded} {best/graded:5.1%}   {needed:>4}")
        print("\n0 independently settled grades. No proven-best policy.")


if __name__ == "__main__":
    audit()
