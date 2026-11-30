"""Check selected public outputs without private research data."""
import datetime as dt
import json
from pathlib import Path

root = Path(__file__).resolve().parent
rows = json.loads((root / "n218-sunday-midday-issues.json").read_text())
status = json.loads((root / "n218r1-execution-status.json").read_text())
stamp = dt.datetime.fromisoformat
assert len(rows) == len({r["id"] for r in rows}) == 5
assert status["main_owner_launched_by_assistant"] is False
assert status["selection"]["role"] == "EXPOSED_2026_SELECTION"
assert status["previous_run"]["new_fits"] == 0
for row in rows:
    assert stamp(row["availability_clock"]) <= stamp(row["issue"]) < stamp(row["kickoff_utc"])
    assert row["total"] >= abs(row["margin"])
    assert 0 <= row["tie_probability"] <= 1
    assert .5 <= row["win_probability"] <= 1
    for objective in row["picks"].values():
        for target, pick in objective.items():
            assert stamp(pick["quote_utc"]) <= stamp(pick["issued_utc"]) < stamp(row["kickoff_utc"])
            assert .5 <= pick["probability"] <= 1
            assert 0 <= pick["p_push"] <= 1
            assert target in {"margin", "total"}
            assert pick["result"] == "Saved pregame"
    assert row["picks"]["wins"]["margin"]["probability_display_status"] == "ESTIMATE_UNSTABLE"
print("PASS: five pregame issues, roles, clocks, bounds and research status")
