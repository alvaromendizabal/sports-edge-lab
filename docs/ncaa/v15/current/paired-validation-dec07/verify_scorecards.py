"""Verify the published NCAA validation populations, scorecards and all tied leaders."""
import argparse
import csv
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from math import sqrt
from pathlib import Path

EVIDENCE_NAMES = {
    "Verified": "verified",
    "Certified": "certified",
    "Best observed": "observed",
    "Provider": "provider_observed",
}


def records(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="") as handle:
        return list(csv.DictReader(handle))


def candidate_identity(row):
    return (
        row["source"],
        row["policy"],
        row.get("archive_object") or "",
        int(row["matched_direct"]),
        int(row["model_only"]),
        int(row["kalshi_only"]),
    )


def wilson_percent(correct, graded):
    z = 1.95996398454
    rate = correct / graded
    center = rate + z**2 / (2 * graded)
    scale = 1 + z**2 / graded
    radius = z * sqrt(rate * (1 - rate) / graded + z**2 / (4 * graded**2))
    return tuple(round(100 * value / scale, 2) for value in (center - radius, center + radius))


def main():
    base = Path(__file__).resolve().parent
    default_ties = base / "best-observed.json"
    if not default_ties.exists():
        default_ties = base.parent / "best-observed.json"
    parser = argparse.ArgumentParser()
    parser.add_argument("--contracts", type=Path, default=base / "cohorts.csv.gz")
    parser.add_argument("--gaps", type=Path, default=base / "missing-games.csv.gz")
    parser.add_argument("--ties", type=Path, default=default_ties)
    args = parser.parse_args()
    receipt = json.loads((base / "comparison-receipt.json").read_text())
    paths = {
        "cohorts_sha256": args.contracts,
        "missing_sha256": args.gaps,
        "comparisons_sha256": base / "complete-comparisons.csv.gz",
    }
    for field, path in paths.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == receipt[field], path

    panels = defaultdict(dict)
    missing = defaultdict(set)
    for row in records(args.contracts):
        key = row["division"], row["market"], row["evidence"]
        assert row["game_id"] not in panels[key]
        assert all(row[field] for field in ("actual", "kalshi", "contract", "cutoff_utc"))
        panels[key][row["game_id"]] = row["actual"] == row["kalshi"]
    for row in records(args.gaps):
        key = row["division"], row["market"], row["evidence"]
        assert row["game_id"] not in panels[key] and row["game_id"] not in missing[key] and row["reason"]
        missing[key].add(row["game_id"])

    scores = records(paths["comparisons_sha256"])
    groups = defaultdict(list)
    for row in scores:
        key = row["league"], row["market"], row["evidence"]
        correct, control, graded = (int(row[field]) for field in ("c", "control", "n"))
        assert graded == len(panels[key]) and control == sum(panels[key].values())
        assert int(row["matched_direct"]) + int(row["matched_fallback"]) == graded
        assert correct - control == int(row["model_only"]) - int(row["kalshi_only"])
        if row["direct_correct_on_matched"]:
            assert int(row["direct_correct_on_matched"]) + int(row["fallback_correct_on_matched"]) == correct
        groups[key].append(row)

    ties = json.loads(args.ties.read_text())
    assert len(groups) == len(ties) == 16
    best_by_panel = {}
    for panel in ties:
        key = panel["league"], panel["market"], panel["evidence"]
        peak = max(int(row["c"]) for row in groups[key])
        expected = Counter(candidate_identity(row) for row in groups[key] if int(row["c"]) == peak)
        assert expected == Counter(candidate_identity(row) for row in panel["top"])
        assert panel["models_tied"] == sum(expected.values())
        assert panel["complete_comparison_records"] == len(groups[key])
        best_by_panel[key] = panel["top"]

    leaders = records(base / "leaders.csv")
    native = records(base / "native-scorecards.csv")
    assert len(leaders) == 16 and len(native) == 10
    for row in leaders + native:
        league = {"Men": "ncaam", "Women": "ncaaw"}[row["division"]]
        key = league, row["market"].lower(), EVIDENCE_NAMES[row["evidence"]]
        graded = len(panels[key])
        correct = int(row.get("correct") or row["best_correct"])
        assert correct == max(int(score["c"]) for score in groups[key])
        selected = best_by_panel[key][0]
        assert (row["leader_source"], row["leader_policy"]) == (selected["source"], selected["policy"])
        assert len(best_by_panel[key]) == int(row["tied_leader_records"])
        for display, field in (
            ("direct_matched", "matched_direct"),
            ("fallback_matched", "matched_fallback"),
            ("model_only_correct", "model_only"),
            ("kalshi_only_correct", "kalshi_only"),
        ):
            assert int(row[display]) == int(selected[field])
        assert int(row["missing_matched"]) == len(missing[key])
        assert int(row["finals"]) == graded + len(missing[key])
        assert int(row["matched"]) == graded and int(row["kalshi_correct"]) == sum(panels[key].values())
        shortfall = int(row.get("more_correct_for_70") or row["additional_correct_for_70"])
        assert shortfall == max(0, (7 * graded + 9) // 10 - correct)
        assert float(row["accuracy_pct"]) == round(100 * correct / graded, 2)
        interval = float(row["wilson_95_lower_pct"]), float(row["wilson_95_upper_pct"])
        assert interval == wilson_percent(correct, graded)

    comparisons = len(scores)
    matched_rows = sum(map(len, panels.values()))
    named_gaps = sum(map(len, missing.values()))
    assert comparisons == receipt["complete_comparison_records"]
    assert matched_rows == receipt["matched_contract_cohort_rows"]
    assert named_gaps == receipt["missing_contract_cohort_rows"]
    assert Counter(row["source"] for row in scores) == receipt["source_comparison_counts"]
    print(
        f"{comparisons:,} complete comparisons, {len(groups)} populations, "
        f"{matched_rows:,} matched rows and {named_gaps:,} named gaps verified."
    )


if __name__ == "__main__":
    main()
