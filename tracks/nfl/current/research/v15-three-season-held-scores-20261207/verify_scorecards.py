"""Verify every reported 2026 receiving scorecard with only the public weekly counts."""
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent
counts_bytes = gzip.decompress((root / "weekly-counts.csv.gz").read_bytes())
receipt = json.loads((root / "independent-check.json").read_text())
assert hashlib.sha256(counts_bytes).hexdigest() == receipt["weekly_counts_sha256"]
columns = ("market", "population", "panel", "rule")
measures = ("graded", "correct", "control_correct", "exact_native", "exact_correct",
            "exact_control_correct", "model_only", "control_only", "direct", "fallback")
totals = defaultdict(lambda: dict.fromkeys(measures, 0))
weeks = set()
for row in csv.DictReader(io.StringIO(counts_bytes.decode())):
    group = tuple(row[c] for c in columns)
    key = (*group, int(row["week"]))
    assert key not in weeks
    weeks.add(key)
    for field in measures:
        totals[group][field] += int(row[field])
with (root / "scorecards.csv").open(newline="") as f:
    scorecards = list(csv.DictReader(f))
assert len(scorecards) == len(totals) == receipt["checked_scorecards"]
for row in scorecards:
    count = totals[tuple(row[c] for c in columns)]
    assert all(count[k] == int(row[k]) for k in measures)
    assert count["correct"]-count["control_correct"] == count["model_only"]-count["control_only"]
    assert abs(float(row["accuracy"])-count["correct"]/count["graded"]) <= .00000001
    assert int(row["additional_correct_for_70"]) == max(0, (7*count["graded"]+9)//10-count["correct"])
assert len(weeks) == receipt["reconciled_weekly_count_rows"]
print(f"Verified {len(scorecards)}/{len(scorecards)} scorecards from {len(weeks):,} weekly rows.")
