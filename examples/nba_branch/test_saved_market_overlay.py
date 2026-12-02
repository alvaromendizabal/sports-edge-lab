"""Guard the later-source / original-forecast boundary on actual saved rows."""
import copy
import json
from pathlib import Path
import unittest

from .saved_market_overlay import overlay_row, validate_market_overlay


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
        record=self.data["current_market_overlay"]["spread_total_rows"][0]
        game=next(g for g in self.data["frozen_forecast_board"]["games"] if g["game_id"]==record["game_id"])
        before=json.dumps(game,sort_keys=True)
        original=game["horizons"][str(record["horizon_minutes"])]
        row=overlay_row(self.data,game,record["horizon_minutes"],include_last=False)
        self.assertEqual(before,json.dumps(game,sort_keys=True))
        for key in ("p_home_win","p_away_win","win_probability","expected_away_minus_home_margin","expected_total","forecast_issued_at_utc","models","evidence_lane"):
            self.assertEqual(original[key],row[key],key)
        self.assertEqual(row["contracts"],record["contracts"])

    def test_failed_schedule_attempt_cannot_replace_census(self):
        data=self.fixture();data["current_market_overlay"]["schedule_observation"]["changes_frozen_forecast_or_performance_denominator"]=True
        with self.assertRaisesRegex(ValueError,"saved census"):
            validate_market_overlay(data)


if __name__=="__main__":
    unittest.main()
