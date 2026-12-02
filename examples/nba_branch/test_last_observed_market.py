"""Verify material last-observed quote and frozen-forecast boundaries."""
import copy
import json
from pathlib import Path
import unittest
from .saved_public_fixtures import public_board

from .last_observed_market import validate_last_observed_market, validate_latest_execution_observation, validate_public_evidence_status
from .saved_market_overlay import overlay_row


class LastObservedMarketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = public_board(earlier=True)

    def changed(self):
        return {**self.data, "last_observed_pregame_market": copy.deepcopy(self.data["last_observed_pregame_market"])}

    def test_verified_lane_preserves_full_manifest(self):
        validate_last_observed_market(self.data)
        self.assertEqual(self.data["frozen_forecast_board"]["declared_games"], 1226)
        self.assertEqual(self.data["frozen_forecast_board"]["current_week_games"], 40)
        current = self.data["last_observed_pregame_market"]
        self.assertEqual(current["week_spread_total_games_observed"], 10)
        self.assertEqual(current["week_winner_games_observed"], 33)

    def test_current_quote_adapter_never_reissues_or_changes_saved_forecast(self):
        record = self.data["last_observed_pregame_market"]["rows"][0]
        game = next(g for g in self.data["frozen_forecast_board"]["games"] if g["game_id"] == record["game_id"])
        before = json.dumps(game, sort_keys=True)
        original = game["horizons"][str(record["forecast_horizon_minutes"])]
        row = overlay_row(self.data, game, record["forecast_horizon_minutes"])
        self.assertEqual(before, json.dumps(game, sort_keys=True))
        for key in ("p_home_win", "p_away_win", "win_probability", "expected_away_minus_home_margin",
                    "expected_total", "forecast_issued_at_utc", "models", "evidence_lane"):
            self.assertEqual(original[key], row[key], key)
        self.assertEqual(row["contracts"], record["contracts"])

    def test_late_quote_cannot_be_relabelled_as_t60(self):
        data = self.changed()
        data["last_observed_pregame_market"]["rows"][0]["contracts"][0]["horizon_minutes"] = 60
        with self.assertRaisesRegex(ValueError, "nominal forecast horizon"):
            validate_last_observed_market(data)

    def test_forecast_issue_cannot_be_rewritten(self):
        data = self.changed()
        data["last_observed_pregame_market"]["rows"][0]["original_forecast_issued_at_utc"] = "2026-12-01T23:54:00Z"
        with self.assertRaisesRegex(ValueError, "rewrite the forecast issue"):
            validate_last_observed_market(data)

    def test_quote_time_cannot_cross_tip(self):
        data = self.changed()
        data["last_observed_pregame_market"]["rows"][0]["contracts"][0]["observed_at_utc"] = "2026-12-02T02:00:00Z"
        with self.assertRaisesRegex(ValueError, "real pregame observation"):
            validate_last_observed_market(data)

    def test_binary_complement_cannot_be_half_credit(self):
        data = self.changed()
        data["last_observed_pregame_market"]["rows"][0]["contracts"][0]["p_no"] = .5
        with self.assertRaisesRegex(ValueError, "complements differ"):
            validate_last_observed_market(data)

    def test_push_selection_is_rejected(self):
        data = self.changed()
        data["last_observed_pregame_market"]["rows"][0]["contracts"][0]["most_probable_side"] = "PUSH"
        with self.assertRaisesRegex(ValueError, "only YES or NO"):
            validate_last_observed_market(data)

    def test_winner_orientation_cannot_reverse(self):
        data = self.changed()
        contract = data["last_observed_pregame_market"]["rows"][0]["winner_contracts"][0]
        contract["p_yes"], contract["p_no"] = contract["p_no"], contract["p_yes"]
        with self.assertRaisesRegex(ValueError, "saved named-team probability"):
            validate_last_observed_market(data)

    def test_observed_price_cannot_be_current_execution(self):
        data = self.changed()
        data["last_observed_pregame_market"]["rows"][0]["contracts"][0]["quoted_prices_are_current_live_execution_claim"] = True
        with self.assertRaisesRegex(ValueError, "current execution"):
            validate_last_observed_market(data)


class PreparedDeliveryStatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = public_board(earlier=True)
        # Retain the actual earlier ready-release receipt and its negative gates.
        cls.data["latest_execution_observation"] = next(row for row in cls.data["earlier_execution_observations"]
            if row.get("latest_execution_release") == "B120 R10" and row.get("next_release") == "B120 R11"
            and row.get("next_release_status") == "PREPARED_AND_VERIFIED_USER_LAUNCH_READY")

    def changed(self):
        return {**self.data, "latest_execution_observation": copy.deepcopy(self.data["latest_execution_observation"])}

    def test_verified_preparation_preserves_scientific_return(self):
        validate_latest_execution_observation(self.data)
        self.assertEqual(self.data["current_owner_execution"]["release"], "B120 R8")
        self.assertEqual(self.data["latest_execution_observation"]["latest_execution_release"], "B120 R10")
        self.assertEqual(self.data["latest_execution_observation"]["next_release"], "B120 R11")

    def test_readiness_requires_all_actual_delivery_gates(self):
        for key in ("native_delivery_verified", "reconstructable_return_verified",
                    "prepared_pointer_readback_verified", "scientific_controls_unchanged"):
            with self.subTest(gate=key):
                data = self.changed()
                data["latest_execution_observation"]["next_release_verification"][key] = False
                with self.assertRaisesRegex(ValueError, "every delivery verification gate"):
                    validate_latest_execution_observation(data)

    def test_preparation_cannot_claim_research_success(self):
        data = self.changed()
        data["latest_execution_observation"]["next_release_verification"]["research_result_verified"] = True
        with self.assertRaisesRegex(ValueError, "not a research result"):
            validate_latest_execution_observation(data)

    def test_readiness_cannot_predate_delivery(self):
        data = self.changed()
        data["latest_execution_observation"]["observed_at_utc"] = "2026-12-01T23:11:40Z"
        with self.assertRaisesRegex(ValueError, "cannot precede verified delivery"):
            validate_latest_execution_observation(data)


class CurrentProgressRecoveryStatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).resolve().parents[2] / "tracks/nba/current/board.json").read_text())
        # Preserve the authentic earlier pending observation and its strict negative gates.
        cls.data["latest_execution_observation"] = next(row for row in cls.data["earlier_execution_observations"]
            if row.get("latest_execution_release") == "B120 R11" and row.get("next_release") == "B120 R12"
            and row.get("next_release_status") == "LOCAL_ENGINEERING_PASSED_NATIVE_QUALIFICATION_IN_PROGRESS")

    def changed(self, key):
        return {**self.data, key: copy.deepcopy(self.data[key])}

    def test_local_repair_and_three_targets_match_saved_evidence(self):
        validate_latest_execution_observation(self.data)
        validate_public_evidence_status(self.data)
        self.assertEqual(self.data["latest_execution_observation"]["latest_execution_release"], "B120 R11")
        self.assertEqual(self.data["current_owner_execution"]["release"], "B120 R8")

    def test_local_tests_cannot_claim_native_acceptance_or_new_results(self):
        for key in ("native_cpu_occupancy_acceptance_claimed", "research_result_verified", "forecasts_reissued"):
            with self.subTest(key=key):
                data = self.changed("latest_execution_observation")
                data["latest_execution_observation"]["next_release_verification"][key] = True
                with self.assertRaisesRegex(ValueError, "local repair is not native acceptance"):
                    validate_latest_execution_observation(data)

    def test_component_task_cpu_is_not_new_fit_proof(self):
        data = self.changed("latest_execution_observation")
        data["latest_execution_observation"]["component_task_cpu_is_new_optimizer_fit_proof"] = True
        with self.assertRaisesRegex(ValueError, "component task activity cannot establish"):
            validate_latest_execution_observation(data)

    def test_replay_cannot_be_relabelled_as_issued(self):
        data = self.changed("public_evidence_status")
        data["public_evidence_status"]["winner"]["lane"] = "SAVED_AS_ISSUED_ONLY"
        with self.assertRaisesRegex(ValueError, "saved replay metrics"):
            validate_public_evidence_status(data)

    def test_pending_contracts_cannot_supply_accuracy_or_be_counted_twice(self):
        for target, key, value in (("spread", "accuracy", .7), ("total", "pending_distinct_contracts", 580)):
            with self.subTest(target=target, key=key):
                data = self.changed("public_evidence_status")
                data["public_evidence_status"][target][key] = value
                with self.assertRaisesRegex(ValueError, "distinct exact contracts"):
                    validate_public_evidence_status(data)

    def test_headline_cannot_shrink_manifest_or_retime_quote(self):
        for key, value, reason in (("manifest_games", 303, "source denominators"),
                                   ("last_quote_observed_at_utc", "2026-12-02T20:51:50Z", "quote clocks")):
            with self.subTest(key=key):
                data = self.changed("public_evidence_status")
                data["public_evidence_status"][key] = value
                with self.assertRaisesRegex(ValueError, reason):
                    validate_public_evidence_status(data)


if __name__ == "__main__":
    unittest.main()
