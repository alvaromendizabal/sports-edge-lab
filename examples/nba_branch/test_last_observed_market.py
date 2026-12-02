"""Verify material last-observed quote and frozen-forecast boundaries."""
import copy
import json
from pathlib import Path
import unittest

from .last_observed_market import validate_last_observed_market, validate_latest_execution_observation
from .saved_market_overlay import overlay_row


class LastObservedMarketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).resolve().parents[2] / "tracks/nba/current/board.json").read_text())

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
        cls.data = json.loads((Path(__file__).resolve().parents[2] / "tracks/nba/current/board.json").read_text())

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


if __name__ == "__main__":
    unittest.main()
