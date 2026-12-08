import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from dashboard import attach_active
from dashboard import display_pick, exact_fixture_target, fixture_target, latest_issue, owner_scorecards, scorecard_table

class DashboardIssueTests(unittest.TestCase):
    def setUp(self):
        self.first = dict(issued_utc="2026-12-07T02:00:00Z",ticker="NATIVE-39",pick="Over 38.5",
                          issue_category="early_quote_preview",challenger_pick="Under 38.5")
    def test_challenger_from_earlier_line_cannot_transfer(self):
        moved = dict(issued_utc="2026-12-07T04:00:00Z",ticker="NATIVE-38",pick="Over 37.5",
                     issue_category="early_quote_preview")
        self.assertNotIn("challenger_pick",latest_issue(self.first,moved))
    def test_two_source_views_of_same_issue_merge_by_timestamp(self):
        extra = dict(issued_utc="2026-12-06T18:00:00-08:00",ticker="NATIVE-39",pick="Over 38.5",
                     issue_category="early_quote_preview",model_probability="0.804")
        merged = latest_issue(self.first, extra)
        self.assertEqual(merged["challenger_pick"],"Under 38.5")
        self.assertEqual(merged["model_probability"],"0.804")
    def test_later_issue_using_an_older_quote_preserves_the_freshest_market(self):
        live = dict(self.first, quote_utc="2026-12-07T01:59:00Z")
        replay = dict(self.first, quote_utc="2026-12-07T01:00:00Z", issued_utc="2026-12-07T03:00:00Z")
        self.assertEqual(latest_issue(live, replay), live)

    def test_earlier_preview_cannot_displace_authenticated_cutoff(self):
        at_cutoff = dict(self.first,issue_category="at_cutoff")
        self.assertEqual(latest_issue(at_cutoff,dict(self.first,issued_utc="2026-12-07T04:00:00Z")),at_cutoff)

class PublishedScorecardTests(unittest.TestCase):
    def test_combined_markets_replace_native_only_targets_and_keep_missing_control_blank(self):
        row = dict(status="completed", spread_observed_status="unresolved", spread_observed_ticker="",
                   spread_observed_fixed_pick="", spread_observed_fixed_correct="", spread_observed_control_correct="",
                   spread_combined_ticker="EXAMPLE-6", spread_combined_fixed_side="NO", spread_combined_result="NO",
                   spread_combined_control_side="")
        self.assertEqual(fixture_target(row, "spread", "spread_observed", True), ["selected", "NO · EXAMPLE-6", "True", ""])
        row.update(spread_combined_ticker="", spread_observed_status="selected", spread_observed_fixed_pick="Old +4.5")
        self.assertEqual(fixture_target(row, "spread", "spread_observed", True), ["unresolved", "", "", ""])

    def test_exact_winner_uses_opposing_team_price_and_excludes_unpriced_fixture(self):
        row = dict(status="completed", winner_ticker="ARMY", winner_fixed_pick="Navy", winner_fixed_correct="True",
                   cutoff_utc="2026-12-01T19:45:00Z")
        quote = dict(source="opposing", original_ticker="ARMY", ticker="NAVY", cutoff_utc=row["cutoff_utc"],
                     quote_utc=row["cutoff_utc"], control_correct="0")
        self.assertEqual(exact_fixture_target(row, quote), ["selected", "Navy", "True", "False"])
        self.assertEqual(exact_fixture_target(row, {"source":"unpriced"}), ["unresolved", "", "", ""])
        with self.assertRaisesRegex(ValueError, "quote clock"):
            exact_fixture_target(row, dict(quote, quote_utc="2026-12-01T19:40:00Z"))

    def test_extension_requires_current_scope_and_matching_denominator(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            receipt = {"files": {}}
            def put(name, value):
                body = json.dumps(value).encode()
                (folder / name).write_bytes(body)
                receipt["files"][name] = {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
            put("v173-exact-winner-scorecard.json", {"completed": 7, "graded": 5, "kalshi_correct": 3,
                "fixed_correct": 2, "best_observed_correct": 3, "saved_card_population_current": True, "missing": 2})
            put("v173-winner-extension-readback.json", {"status": "current", "panels": [
                {"graded": 5, "matched": 5, "best_correct": 4, "kalshi_correct": 3},
                {"graded": 6, "matched": 6, "best_correct": 6, "kalshi_correct": 3}]})
            def winner_row():
                return scorecard_table({**owner_scorecards(folder, receipt), "complete": 7})[-1]
            put("v173-scope.json", {"applies_to_current_inputs": True})
            self.assertIn("2/5 | 4/5 | 3/5", winner_row())
            put("v173-scope.json", {"applies_to_current_inputs": False})
            self.assertIn("2/5 | 3/5 | 3/5", winner_row())
            (folder / "v173-scope.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "Incorrect published FBS member"):
                winner_row()

    def test_active_fixture_rows_match_owner_and_signed_scorecard(self):
        fixtures = [dict(game_id="1", home="Home", away="Away", status="completed", cutoff_utc="T",
                         home_score="10", away_score="3")]
        data = {"manifest": "current", "games": [[] for _ in fixtures]}
        row = dict(fixtures[0])
        markets = ("winner", "spread", "total")
        for market in markets:
            for name, value in {"status": "selected", "fixed_pick": "Home", "fixed_correct": "1",
                                "kalshi_correct": "0"}.items():
                row[market + "_active_" + name] = value
        with tempfile.TemporaryDirectory() as tmp, patch("dashboard.CURRENT", Path(tmp)):
            ledger = Path(tmp) / "season-active.csv"
            summary = Path(tmp) / "active-comparison.json"
            with ledger.open("w", newline="") as stream:
                writer = csv.DictWriter(stream, list(row))
                writer.writeheader()
                writer.writerow(row)
            score = {"verified_owner_manifest": "older", "fixture_count": 1,
                     "fixture_ledger_sha256": hashlib.sha256(ledger.read_bytes()).hexdigest(),
                     "scorecards": [{"market": m, "graded": 1, "fixed": 1, "kalshi": 0} for m in markets]}
            summary.write_text(json.dumps(score))
            attach_active(data, fixtures)
            self.assertNotIn("active", data)
            data["games"] = [[None] * 8]
            score["verified_owner_manifest"] = "current"
            summary.write_text(json.dumps(score))
            attach_active(data, fixtures)
            self.assertEqual(data["games"][0][8][0], ["selected", "Home", "True", "False"])
            score["scorecards"][0]["fixed"] = 0
            summary.write_text(json.dumps(score))
            with self.assertRaisesRegex(ValueError, "grades differ"):
                attach_active(data, fixtures)

    def test_quote_issue_and_source_gap_survive_render(self):
        pick = {"pick": "Away +3.5", "model_probability": "0.6",
                "quote_utc": "2026-12-08T14:00:01Z", "issued_utc": "2026-12-08T15:00:02Z"}
        self.assertEqual(display_pick(pick), "Away +3.5 60.0% · quoted Dec 08 06:00:01 PST · issued Dec 08 07:00:02 PST")
        self.assertEqual(display_pick({"pick": "", "reason": "No two-sided quote"}), "No two-sided quote")


if __name__=="__main__":
    unittest.main()
