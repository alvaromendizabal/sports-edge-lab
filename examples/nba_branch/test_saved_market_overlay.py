"""Guard the later-source / original-forecast boundary on actual saved rows."""
import copy
import json
from pathlib import Path
import unittest

from .saved_market_overlay import overlay_row, validate_market_overlay
from .last_observed_market import validate_public_evidence_status, validate_latest_execution_observation
from .frozen_forecast_board import validate_frozen_forecast_board


class SavedMarketOverlayTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((Path(__file__).resolve().parents[2]/"tracks/nba/current/board.json").read_text())

    def fixture(self):
        data=dict(self.data)
        data["current_market_overlay"]=copy.deepcopy(self.data["current_market_overlay"])
        return data

    def test_actual_capture_preserves_source_and_binary_checks(self):
        validate_market_overlay(self.data)

    def test_wrong_saved_projection_is_rejected(self):
        data=self.fixture();data["current_market_overlay"]["base_public_projection_sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"exact unchanged"):
            validate_market_overlay(data)

    def test_complementary_but_reversed_winner_is_rejected(self):
        data=self.fixture();contract=data["current_market_overlay"]["winner_rows"][0]["contracts"][0]
        contract["p_yes"],contract["p_no"]=contract["p_no"],contract["p_yes"]
        with self.assertRaisesRegex(ValueError,"saved calibrated"):
            validate_market_overlay(data)

    def test_capture_after_target_tip_is_rejected(self):
        data=self.fixture();data["current_market_overlay"]["captured_at_utc"]="2027-01-01T00:00:00+00:00"
        with self.assertRaisesRegex(ValueError,"pregame"):
            validate_market_overlay(data)

    def test_overlay_never_mutates_original_rows_or_reissues(self):
        record=(self.data["current_market_overlay"]["spread_total_rows"] or self.data["current_market_overlay"]["winner_rows"])[0]
        game=next(g for g in self.data["frozen_forecast_board"]["games"] if g["game_id"]==record["game_id"])
        before=json.dumps(game,sort_keys=True)
        original=game["horizons"][str(record["horizon_minutes"])]
        row=overlay_row(self.data,game,record["horizon_minutes"],include_last=False)
        self.assertEqual(before,json.dumps(game,sort_keys=True))
        for key in ("p_home_win","p_away_win","win_probability","expected_away_minus_home_margin","expected_total","forecast_issued_at_utc","models","evidence_lane"):
            self.assertEqual(original[key],row[key],key)
        self.assertEqual(row["winner_contracts"],record["contracts"])
        self.assertEqual(row["contracts"], original["contracts"])

    def test_failed_schedule_attempt_cannot_replace_census(self):
        data=self.fixture();data["current_market_overlay"]["schedule_observation"]["changes_frozen_forecast_or_performance_denominator"]=True
        with self.assertRaisesRegex(ValueError,"saved census"):
            validate_market_overlay(data)

    def test_earlier_quote_keeps_actual_clock_not_nominal_t60(self):
        data=self.fixture(); c=data["current_market_overlay"]["winner_rows"][0]["contracts"][0]
        self.assertEqual(data["current_market_overlay"]["schema"],"public.nba.saved_forecast_market_overlay.v2")
        self.assertIsNone(c["horizon_minutes"])
        self.assertLess(c["observed_at_utc"], c["original_model_input_as_of_at_utc"])
        c["horizon_minutes"]=60
        with self.assertRaisesRegex(ValueError,"actual clock"):
            validate_market_overlay(data)

    def test_earlier_quote_requires_authenticated_terms(self):
        data=self.fixture();data["current_market_overlay"]["winner_rows"][0]["contracts"][0]["terms_document_sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"authenticated terms"):
            validate_market_overlay(data)

    def test_earlier_quote_cannot_overwrite_saved_application_clock(self):
        data=self.fixture();data["current_market_overlay"]["winner_rows"][0]["contracts"][0]["forecast_issued_at_utc"]="2026-12-02T18:50:10Z"
        with self.assertRaisesRegex(ValueError,"actual clock"):
            validate_market_overlay(data)

    def test_recovered_311_census_and_primary_side_scope(self):
        validate_public_evidence_status(self.data)
        validate_frozen_forecast_board(self.data)
        s=self.data["public_evidence_status"]
        self.assertEqual((s["winner"]["correct"],s["winner"]["settled"]),(202,311))
        self.assertEqual((s["spread"]["correct"],s["spread"]["settled"],s["spread"]["missing_completed_games"]),(3,7,304))
        self.assertEqual(s["total"]["settled"],0)
        self.assertEqual((s["week_completed_games"],s["week_future_games"]),(15,25))
        self.assertNotIn("last_observed_pregame_market",self.data)
        self.assertNotIn("latest_observed_performance",self.data)

    def test_side_all_alternatives_cannot_replace_one_primary_per_game(self):
        data={**self.data,"public_evidence_status":copy.deepcopy(self.data["public_evidence_status"])}
        data["public_evidence_status"]["spread"]["settled"]=231
        with self.assertRaisesRegex(ValueError,"distinct exact contracts"):
            validate_public_evidence_status(data)

    def test_recovered_application_does_not_claim_complete_fit_return(self):
        data={**self.data,"current_forecast_checkpoint":copy.deepcopy(self.data["current_forecast_checkpoint"])}
        data["current_forecast_checkpoint"]["cumulative_run_fit_counts_complete"]=True
        with self.assertRaisesRegex(ValueError,"complete new-fit return"):
            validate_public_evidence_status(data)


class VerifiedPreparedReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((Path(__file__).resolve().parents[2]/"tracks/nba/current/board.json").read_text())

    def changed(self):
        return {**self.data,"latest_execution_observation":copy.deepcopy(self.data["latest_execution_observation"])}

    def test_ready_preparation_retains_r11_forecasts_and_r8_return(self):
        validate_latest_execution_observation(self.data)
        o=self.data["latest_execution_observation"]
        self.assertEqual(o["next_release_status"],"PREPARED_AND_VERIFIED_USER_LAUNCH_READY")
        self.assertEqual(o["next_release_verification"]["native_engineering_tests_passed"],804)
        self.assertEqual(self.data["current_forecast_checkpoint"]["release"],"B120 R11")
        self.assertEqual(self.data["current_owner_execution"]["release"],"B120 R8")

    def test_ready_release_requires_preparation_package_and_control_proof(self):
        for key in ("native_delivery_verified","reconstructable_preparation_package_verified",
                    "prepared_pointer_readback_verified","scientific_controls_unchanged"):
            data=self.changed();data["latest_execution_observation"]["next_release_verification"][key]=False
            with self.subTest(key=key),self.assertRaisesRegex(ValueError,"every delivery verification gate"):
                validate_latest_execution_observation(data)

    def test_incomplete_native_phase_cannot_claim_ready(self):
        data=self.changed();data["latest_execution_observation"]["next_release_verification"]["preparation_phases_passed"]=10
        with self.assertRaisesRegex(ValueError,"complete native phases"):
            validate_latest_execution_observation(data)

    def test_preparation_cannot_claim_owner_launch_checkpoint_resolution_or_occupancy(self):
        for key in ("newest_durable_checkpoint_resolution_performed_by_preparer","native_cpu_occupancy_acceptance_claimed"):
            data=self.changed();data["latest_execution_observation"]["next_release_verification"][key]=True
            with self.subTest(key=key),self.assertRaisesRegex(ValueError,"owner launch or occupancy"):
                validate_latest_execution_observation(data)


if __name__=="__main__":
    unittest.main()
