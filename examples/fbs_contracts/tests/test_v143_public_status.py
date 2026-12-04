"""Validate the recorded populations in the dated public FBS release."""
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
RELEASE = ROOT / "docs/fbs/spread-totals/v143"


class V143PublicEvidence(unittest.TestCase):
    def test_subsequent_readiness_retains_owner_boundary(self):
        body = json.loads((RELEASE / "release-status.json").read_text())
        prepared = body["subsequent_preparation"]
        self.assertEqual(body["last_owner_attempt"]["pooled_targets"]["verified"], 0)
        self.assertEqual(prepared["engineering_checks_passed"], prepared["engineering_checks_registered"])
        self.assertEqual(prepared["pooled_targets_passed"], prepared["pooled_targets_registered"])
        self.assertEqual(prepared["exact_warm_targets_verified"], 2)
        self.assertEqual(prepared["ready_receipts_verified"], prepared["ready_receipts_required"])
        self.assertEqual(prepared["owner_starts"] + prepared["scientific_fits"], 0)
        refresh = body["december_4_refresh"]
        self.assertEqual(refresh["source_assets_checked"], refresh["source_assets_registered"])
        self.assertEqual(refresh["with_winner_spread_total_and_kickoff_weather"], refresh["weekend_games"])
        self.assertEqual(refresh["new_forecast_inferences"], 0)

    def test_replay_denominators(self):
        body = json.loads((RELEASE / "release-status.json").read_text())
        replay = body["retained_replay"]
        proxy = body["historical_proxy"]
        self.assertEqual(replay["games"], replay["completed"] + replay["upcoming_at_snapshot"])
        self.assertEqual(replay["team_scores"], 2 * replay["completed"])
        self.assertEqual(replay["completed"], replay["fallback"]["games"] + replay["model_probability"]["games"])
        self.assertEqual(replay["stored_winner_correct"], replay["fallback"]["correct"] + replay["model_probability"]["correct"])
        self.assertEqual(replay["completed"], proxy["spread_graded"] + proxy["spread_refunds"] + proxy["missing_threshold_games"])
        self.assertEqual(replay["completed"], proxy["totals_graded"] + proxy["missing_threshold_games"])

    def test_numerical_audit_keeps_native_and_proxy_evidence_distinct(self):
        body = json.loads((RELEASE / "release-status.json").read_text())
        native = body["native_contract_observations"]
        self.assertEqual(native["graded_settlements"], 0)
        self.assertLessEqual(native["probability_sides"], native["terms_verified"])
        self.assertLessEqual(native["point_sides"], native["terms_verified"])
        self.assertLessEqual(native["terms_verified"], native["observed"])
        self.assertEqual(body["new_v143_scientific_champions"], 0)
        self.assertFalse(body["native_70_percent_target_attainment_verified"])
        self.assertIn("Machine-readable evidence", (RELEASE / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
