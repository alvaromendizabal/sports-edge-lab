"""Public V141 status boundaries; no provider retrieval or scientific execution."""
from datetime import datetime
import json
from pathlib import Path
import re
import unittest
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[3]
REVIEW = ROOT / "docs/fbs/spread-totals/v141"


class PublicV141StatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.status = json.loads((REVIEW / "release-status.json").read_text())
        cls.readme = (REVIEW / "README.md").read_text()

    def test_independent_acceptance_scopes_never_promote_blocked_qualification(self):
        preparation = self.status["preparation"]
        self.assertEqual(preparation["local_engineering_checks"],
                         {"status": "PASS_LOCAL_ONLY", "passed": 335, "total": 335, "failed": 0})
        self.assertEqual(preparation["exact_archive_native_self_test"]["status"], "PASS")
        self.assertEqual(preparation["exact_native_runtime_launch"]["passed"], 2)
        self.assertEqual(preparation["outer_checks"]["passed"], 2)
        self.assertEqual(preparation["outer_checks"]["total"], 3)
        gate = self.status["full_native_qualification"]
        self.assertEqual((gate["stage_index"], gate["stages_completed"], gate["stages_total"]), (2, 1, 4))
        self.assertEqual(gate["status"], "BLOCKED_MEMORY_RESERVATION")
        self.assertEqual((gate["engineering_checks_started"], gate["engineering_checks_completed"],
                          gate["engineering_checks_blocked"], gate["engineering_checks_remaining"]), (0, 0, 338, 338))
        self.assertEqual((gate["cold_preparation_measurements"], gate["ready_receipts_completed"]), (0, 0))
        self.assertEqual(gate["gate_exit_code"], 75)
        self.assertFalse(gate["complete_native_qualification_passed"])
        self.assertFalse(gate["scientific_worker_occupancy_acceptance_passed"])
        self.assertFalse(gate["shared_resource_guard_relaxed"])
        self.assertIn("0/338 completed; 338 blocked; 338 remaining", self.readme)

    def test_registered_work_and_payloads_have_distinct_denominators(self):
        identity = self.status["release_identity"]
        self.assertEqual(identity["bytes"], 430818881)
        self.assertEqual(identity["sha256"], "3208e159c3fee85aba1b90a739bc5e093e7756c65c6b3dcb95bd88618275ca6a")
        self.assertEqual(identity["zip_members_including_manifest"], identity["authenticated_payloads"] + 1)
        campaign = self.status["registered_campaign"]
        self.assertEqual(campaign["logical_fitted_component_ceiling"], 2256)
        self.assertEqual(campaign["base_or_ensemble_component_ceiling"] + campaign["calibration_component_ceiling"], 2256)
        self.assertFalse(campaign["ceiling_is_new_fit_count"])
        science = self.status["scientific_execution"]
        for key in ("new_scientific_fits_verified", "new_calibrator_fits_verified", "new_forecasts_created", "owner_scientific_stages_started"):
            self.assertEqual(science[key], 0)
        for key in ("owner_main_launched_by_preparation_assistant", "new_champions_claimed", "new_accuracy_improvement_claimed", "latest_scientific_return_pointer_advanced"):
            self.assertFalse(science[key])
        self.assertEqual(science["owner_scientific_stages_registered"], 59)
        self.assertFalse(self.status["numerical_preparation"]["optimizer_attempts_counted_as_distinct_candidates"])

    def test_dated_board_refresh_and_probability_holds_are_not_new_forecasts(self):
        board = self.status["retained_board"]
        self.assertEqual((board["manifest_games"], board["completed_at_snapshot"], board["not_completed_at_snapshot"]), (902, 891, 11))
        self.assertEqual((board["upcoming_winner_probability_holds"], board["upcoming_spread_probability_holds"]), (11, 11))
        self.assertFalse(board["complete_postseason_coverage_established"])
        self.assertFalse(board["refreshed_by_v141_preparation"])
        self.assertEqual(board["historical_role"], "SELECTION_EXPOSED_RETROSPECTIVE_REPLAY")
        self.assertIn("ORIGINAL_ISSUANCE_NOT_ESTABLISHED", board["upcoming_role"])
        refresh = self.status["current_source_refresh"]
        self.assertEqual((refresh["operations_completed"], refresh["operations_total"]), (0, 36))
        self.assertFalse(refresh["source_or_market_freshness_claimed"])
        self.assertEqual(refresh["status"], "RESOURCE_BLOCKED_BOUNDED_DIAGNOSTIC")
        self.assertEqual(refresh["source_streams"] + refresh["census_tasks"], 36)
        self.assertEqual(refresh["owner_feature_refresh_streams"], 34)
        self.assertEqual(refresh["provider_requests"], 0)
        self.assertEqual(refresh["provider_failures"], 0)
        market = self.status["retained_market_comparison"]
        self.assertEqual(sum(market["provider_rows"].values()), market["rounded_rows"])
        self.assertEqual(market["rounded_rows"], 101)
        self.assertFalse(market["final_pregame_market_claimed"])
        observed = datetime.fromisoformat(self.status["evidence_observed_at_utc"].replace("Z", "+00:00"))
        self.assertEqual(observed.astimezone(ZoneInfo("America/Los_Angeles")).isoformat(), self.status["evidence_observed_at_pacific"])
        self.assertEqual(datetime.fromisoformat(board["board_as_of_utc"].replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles")).hour, 11)

    def test_canonical_exploratory_and_native_proxy_boundaries(self):
        tracks = self.status["scientific_tracks"]
        canonical = tracks["canonical"]
        self.assertEqual(canonical["selection_seasons"], [2024, 2025])
        self.assertEqual(canonical["test_season"], 2026)
        self.assertFalse(canonical["evaluation_weights_change_fits_or_base_predictions"])
        self.assertFalse(canonical["outcomes_2026_select_canonical_policy"])
        self.assertEqual(tracks["exploratory"]["label"], "SELECTION_EXPOSED_EXPLORATORY")
        coverage = self.status["coverage_boundaries"]
        self.assertFalse(coverage["historical_sportsbook_proxy_can_replace_native_history"])
        self.assertFalse(coverage["native_kalshi_spread_accuracy_established"])
        self.assertFalse(coverage["native_kalshi_totals_accuracy_established"])
        self.assertFalse(coverage["binary_contract_pushes_allowed"])
        self.assertFalse(coverage["unreported_injury_means_healthy"])
        self.assertFalse(coverage["observed_weather_counts_as_historical_forecast"])
        self.assertFalse(self.status["ambition"]["target_attainment_claimed"])

    def test_public_scope_excludes_private_locations_and_false_deployment(self):
        text = self.readme + json.dumps(self.status)
        for forbidden in (r"s3://", r"arn:aws", r"/home/", r"/tmp/", r"AKIA[A-Z0-9]{16}",
                          r"https?://[^\s]+amazonaws\.com", r"\b\d{12}\b"):
            self.assertIsNone(re.search(forbidden, text), forbidden)
        publication = self.status["publication"]
        for key in ("public_site_deployment_established_by_this_record", "prior_v140_merge_assumed",
                    "active_private_recipes_or_weights_published", "raw_provider_data_published", "private_cloud_identifiers_published"):
            self.assertFalse(publication[key])
        config = self.status["owner_configuration"]
        self.assertFalse(config["exact_private_command_published"])
        self.assertEqual(config["max_workers_hard_ceiling"], 42)
        self.assertEqual(config["compute_guard_usd"], 200)
        self.assertFalse(config["wait_extends_or_relaxes_resource_guards"])
        self.assertIn("exact SHA-guarded command in the private owner handoff", self.readme)


if __name__ == "__main__":
    unittest.main()
