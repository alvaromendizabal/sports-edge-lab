"""Public V140 claims must preserve acceptance, selection and privacy boundaries."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]
PUBLIC = ROOT / "docs/fbs/spread-totals/v140"


class V140PublicStatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((PUBLIC / "release-status.json").read_text())
        cls.review = (PUBLIC / "README.md").read_text()

    def test_launch_success_does_not_become_full_native_or_science_success(self):
        data = self.data
        self.assertEqual(data["preparation"]["exact_native_interpreter_launch"], "PASS")
        native = data["full_native_qualification"]
        self.assertEqual(native["status"], "BLOCKED_MEMORY_RESERVATION")
        self.assertEqual(native["expected_engineering_tests"], 40)
        self.assertEqual(native["engineering_tests_started"], 0)
        self.assertEqual(native["engineering_tests_completed"], 0)
        self.assertEqual(native["cold_preparation_measurements"], 0)
        self.assertFalse(native["complete_native_qualification_passed"])
        self.assertFalse(native["scientific_worker_occupancy_acceptance_passed"])
        self.assertFalse(native["shared_resource_guard_relaxed"])
        self.assertEqual(native["foreign_owner_processes_signalled"], 0)
        science = data["scientific_execution"]
        self.assertFalse(science["owner_main_launched"])
        self.assertEqual(science["new_scientific_fits"], 0)
        self.assertEqual(science["new_decision_policy_results"], 0)
        self.assertFalse(science["new_champions_claimed"])
        self.assertFalse(science["new_accuracy_improvement_claimed"])
        self.assertFalse(science["latest_scientific_return_pointer_advanced"])

    def test_registered_policy_counts_cannot_be_reported_as_completed_fits(self):
        campaign = self.data["registered_campaign"]
        self.assertEqual(campaign["decision_policy_definitions_per_saved_candidate"], 32)
        self.assertEqual(campaign["retained_optimizer_components_ceiling"], 2256)
        self.assertTrue(campaign["ceiling_includes_compatible_completed_components"])
        self.assertIsNone(campaign["exact_remaining_components"])
        self.assertEqual(campaign["added_decision_branch_optimizer_fit_budget"], 0)
        self.assertFalse(campaign["policy_evaluations_are_optimizer_fits"])
        self.assertFalse(self.data["ambition"]["target_attainment_claimed"])
        self.assertFalse(campaign["expected_financial_return_claimed"])

    def test_canonical_and_exposed_selection_authorities_remain_separate(self):
        tracks = self.data["scientific_tracks"]
        canonical = tracks["canonical"]
        self.assertEqual(canonical["selection_seasons"], [2024, 2025])
        self.assertEqual(canonical["test_season"], 2026)
        self.assertFalse(canonical["evaluation_weights_change_fits_or_predictions"])
        self.assertFalse(canonical["outcomes_2026_select_canonical_policy"])
        self.assertEqual(tracks["exploratory"]["label"], "SELECTION_EXPOSED_EXPLORATORY")
        self.assertFalse(tracks["exploratory"]["added_policy_stage_refits_estimators_on_2026"])
        self.assertTrue(tracks["exploratory"]["prospective_claim_requires_future_issue_after_actual_policy_freeze"])
        self.assertFalse(self.data["registered_campaign"]["missing_native_history_can_be_replaced_by_proxy"])
        self.assertFalse(self.data["registered_coverage_rules"]["native_binary_pushes_allowed"])
        self.assertFalse(self.data["registered_coverage_rules"]["retrospective_replays_receive_original_issue_credit"])

    def test_release_publication_has_no_live_refresh_or_private_material(self):
        publication = self.data["publication"]
        self.assertFalse(publication["forecasts_refreshed_by_this_update"])
        self.assertFalse(publication["market_observations_refreshed_by_this_update"])
        self.assertFalse(publication["public_site_deployment_established_by_this_record"])
        self.assertFalse(publication["active_private_recipes_or_weights_published"])
        self.assertFalse(publication["raw_provider_data_published"])
        text = self.review + json.dumps(self.data)
        forbidden = (r"s3://", r"arn:aws:", r"/home/sagemaker-user", r"/tmp/",
                     r"https?://\S*amazonaws\.com", r"AKIA[0-9A-Z]{16}")
        for pattern in forbidden:
            self.assertIsNone(re.search(pattern, text), pattern)
        for value in (self.data["release_identity"]["sha256"],
                      self.data["evidence_identity"]["runtime_recovery_summary_sha256"]):
            self.assertRegex(value, r"^[0-9a-f]{64}$")

    def test_readme_preserves_visible_status_and_existing_report_links(self):
        self.assertIn("zero tests started", self.review)
        self.assertIn("not launched", self.review)
        self.assertIn("32 decision-policy", self.review)
        self.assertIn("including compatible completed work", self.review)
        self.assertIn("SELECTION_EXPOSED_EXPLORATORY", (PUBLIC / "release-status.json").read_text())
        index = (ROOT / "docs/fbs/README.md").read_text()
        self.assertEqual(index.count("FBS_V140_CURRENT_STATUS_BEGIN"), 1)
        self.assertIn("spread-totals/v140/README.md", index)
        self.assertIn("FBS_V129_CURRENT_STATUS_BEGIN", index)


if __name__ == "__main__":
    unittest.main()
