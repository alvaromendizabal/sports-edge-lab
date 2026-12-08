"""Recount native matched grades; select weekly winners from previously settled forecasts."""
from collections import defaultdict
import csv
import io
from datetime import datetime
import hashlib
import json
import sys
import zipfile

def stamp(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def validate(json_mode):
    with zipfile.ZipFile(sys.argv[0]) as bundle:
        tape = bundle.read("decisions.json")
        if hashlib.sha256(tape).hexdigest() != bundle.read("decisions.sha256").decode().strip():
            raise ValueError("Saved forecast tape failed its SHA-256 check")
        def csv_rows(name):
            with io.TextIOWrapper(bundle.open(name), encoding="utf-8", newline="") as file:
                return list(csv.DictReader(file))
        contracts = csv_rows("weekly-contracts.csv")
        freeze_rows = csv_rows("weekly-freezes.csv")
    data = json.loads(tape)
    rows = data["rows"]
    if not json_mode:
        print(f"[1/4] Checking {len(rows)}/{len(rows)} game contracts")
    seen = set()
    grouped = defaultdict(list)
    for r in rows:
        key = (r["game"], r["market"])
        if key in seen or not r["ticker"] or not (stamp(r["observation"]) <= stamp(r["cutoff"]) < stamp(r["settlement"])):
            raise ValueError(f"Duplicate contract, missing identity or invalid clock at {key}")
        if any(r[k] not in ("YES", "NO") for k in ("control", "saved_pick", "result")):
            raise ValueError(f"Invalid side at {key}")
        seen.add(key)
        grouped[r["market"]].append(r)
    completed = []
    winners = grouped["winner"]
    order = sorted(range(27), key=lambda j: (j != 22, j))
    # Grid 22 is the registered 84-day history, shrinkage 8, multiplier 1.
    for week_str, lock_time in sorted(data["locks"].items(), key=lambda i: int(i[0])):
        week = int(week_str)
        lock = stamp(lock_time)
        history = [r for r in completed if stamp(r["settlement"]) < lock]
        if len(history) < 32:
            candidate = order[0]
        else:
            candidate = max(order, key=lambda j: sum(r["grid"][j] == r["result"][0] for r in history))
        for r in winners:
            if r["week"] == week:
                if not (lock <= stamp(r["cutoff"]) and len(r["grid"]) == len(order)):
                    raise ValueError("Weekly lock or saved candidate set differs")
                r["weekly_pick"] = r["grid"][candidate]
                completed.append(r)
    if len(completed) != len(winners):
        raise ValueError("Incomplete weekly winner coverage")
    freezes = {}
    expected_keys = {(market, week) for market in ("winner", "spread", "total") for week in range(1, 14)}
    for lock in freeze_rows:
        key = lock["market"], int(lock["week"])
        if key in freezes:
            raise ValueError(f"Repeated weekly policy at {key}")
        freeze = stamp(lock["freeze_utc"])
        last = lock["last_training_settlement_utc"]
        if last:
            if stamp(last) >= freeze:
                raise ValueError(f"Training settlement reached or followed the weekly freeze at {key}")
        elif key not in {("spread", 1), ("total", 1)}:
            raise ValueError(f"Prior settlement information missing at {key}")
        freezes[key] = (freeze, lock["policy"])
    if set(freezes) != expected_keys:
        raise ValueError("Expected exactly 39 weekly market locks")
    keyed = {(r["game"], r["market"], r["ticker"]): r for r in rows}
    joined = set()
    for c in contracts:
        key = c["game_id"], c["market"], c["ticker"]
        if key in joined or key not in keyed:
            raise ValueError(f"Weekly prediction has a duplicate or unknown contract at {key}")
        joined.add(key)
        r = keyed[key]
        if int(c["week"]) != r["week"]:
            raise ValueError(f"Week differs at {key}")
        lock, policy = freezes[c["market"], r["week"]]
        quote, cutoff, settlement = map(stamp, (c["quote_utc"], c["cutoff_utc"], c["settlement_utc"]))
        if policy != c["policy"] or lock != stamp(c["freeze_utc"]) or not lock <= quote <= cutoff < settlement:
            raise ValueError(f"Week-frozen policy clocks differ at {key}")
        if (quote, cutoff, settlement) != tuple(stamp(r[f]) for f in ("observation", "cutoff", "settlement")):
            raise ValueError(f"Matched contract observation clocks differ at {key}")
        if (r["control"], r["result"]) != (c["shorter_payout"], c["settled_side"]) or c["weekly_side"] not in ("YES", "NO"):
            raise ValueError(f"Shorter-payout control or native outcome differs at {key}")
        if c["certified"] not in ("True", "False") or c["native_exact"] not in ("True", "False"):
            raise ValueError(f"Unrecognized native proof flag at {key}")
        if r["certified"] != (c["certified"] == "True"):
            raise ValueError(f"Native certification differs at {key}")
        r["exact"] = c["native_exact"] == "True"
        if (r["exact"] and quote != cutoff) or (r["certified"] and not r["exact"]):
            raise ValueError(f"Native exact evidence differs at {key}")
        if r["market"] == "winner" and r["weekly_pick"] != c["weekly_side"][0]:
            raise ValueError(f"Independent earlier-settled winner choice differs at {key}")
        r["weekly_side"] = c["weekly_side"]
    if joined != keyed.keys():
        raise ValueError("Weekly policy coverage differs from the signed contract tape")
    if not json_mode:
        print(f"[2/4] Verified {len(freezes)}/39 policy locks and their prior settlement clocks")
        print(f"[3/4] Matched {len(joined)}/578 weekly sides by game, market and contract")
    results = {}
    for cohort in ("exact", "observed", "certified"):
        for market in ("winner", "spread", "total"):
            subset = [r for r in grouped[market] if cohort == "observed" or r[cohort]]
            n = len(subset)
            best = sum(r["saved_pick"] == r["result"] for r in subset)
            weekly = sum(r["weekly_side"] == r["result"] for r in subset)
            control = sum(r["control"] == r["result"] for r in subset)
            counts = {"best_observed_correct": best, "graded": n, "kalshi_correct": control,
                      "weekly_frozen_correct": weekly,
                      "weekly_additional_correct_needed_for_70": max(0, (7*n+9)//10-weekly),
                      "additional_correct_needed_for_70": max(0, (7*n+9)//10-best)}
            if market == "winner":
                counts["earlier_week_selector_correct"] = weekly
            results[market + "/" + cohort] = counts
    if json_mode:
        print(json.dumps(results, indent=2))
        return
    print("[4/4] Recounted nine matched validation scorecards for the saved Dec 7 panel\n")
    print("Market / population       Weekly frozen       Same-contract Kalshi    Retrospective leader")
    for cohort, r in results.items():
        n = r["graded"]
        def show(k):
            hits = r[k]
            return f"{hits}/{n} ({hits/n:.2%})"
        print(f"{cohort:24}  {show('weekly_frozen_correct'):19} {show('kalshi_correct'):23} {show('best_observed_correct')}")
    print("\nHistorical leaders have selection exposure. The independent forward sample covers one settled fixture.")
