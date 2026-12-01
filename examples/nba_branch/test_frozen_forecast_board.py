"""Public forecast guards for damaging probability, clock and coverage changes."""
import copy
import json
import unittest

from .build_spread_totals import DATA
from .frozen_forecast_board import primary_forecast, validate_frozen_forecast_board


class FrozenForecastBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.board = json.loads(DATA.read_text())["frozen_forecast_board"]

    def fresh(self):
        return {"frozen_forecast_board":copy.deepcopy(self.board)}

    def selected_contract(self,data):
        return next(c for g in data["frozen_forecast_board"]["games"] for r in g["horizons"].values() for c in r["contracts"] if c.get("most_probable_side"))

    def test_actual_manifest_and_every_horizon_survive_publication(self):
        validate_frozen_forecast_board({"frozen_forecast_board":self.board})
        self.assertEqual(len(self.board["games"]),self.board["declared_games"])
        self.assertEqual(sum(g["completed"] for g in self.board["games"]),self.board["completed_games"])
        self.assertEqual(sum(g["in_current_week"] for g in self.board["games"]),self.board["current_week_games"])

    def test_dropping_an_unpriced_game_is_rejected(self):
        data=self.fresh()
        game=next(g for g in data["frozen_forecast_board"]["games"] if not g["horizons"]["60"]["contracts"])
        data["frozen_forecast_board"]["games"].remove(game)
        with self.assertRaisesRegex(ValueError,"full game denominator"):
            validate_frozen_forecast_board(data)

    def test_no_push_selection_or_broken_complement(self):
        data=self.fresh();contract=self.selected_contract(data);contract["most_probable_side"]="PUSH"
        with self.assertRaisesRegex(ValueError,"only YES and NO"):
            validate_frozen_forecast_board(data)
        data=self.fresh();contract=self.selected_contract(data);contract["p_no"]+=.01
        with self.assertRaisesRegex(ValueError,"complements"):
            validate_frozen_forecast_board(data)

    def test_named_margin_favorite_cannot_reverse(self):
        data=self.fresh();game=data["frozen_forecast_board"]["games"][0];row=game["horizons"]["60"]
        row["favorite"]=game["home"] if row["expected_away_minus_home_margin"]>0 else game["away"]
        with self.assertRaisesRegex(ValueError,"named margin favorite"):
            validate_frozen_forecast_board(data)

    def test_captured_quote_cannot_become_live_execution(self):
        data=self.fresh();self.selected_contract(data)["quoted_prices_are_current_live_execution_claim"]=True
        with self.assertRaisesRegex(ValueError,"current executable"):
            validate_frozen_forecast_board(data)

    def test_replay_cannot_acquire_postgame_issue(self):
        data=self.fresh();game=next(g for g in data["frozen_forecast_board"]["games"] if g["completed"])
        game["horizons"]["60"]["forecast_issued_at_utc"]=game["tip_at_utc"]
        with self.assertRaisesRegex(ValueError,"postgame issue"):
            validate_frozen_forecast_board(data)

    def test_horizon_selection_is_fixed_even_when_alternative_is_more_confident(self):
        game={"horizons":{"60":{"win_probability":.51,"expected_away_minus_home_margin":1,"expected_total":220},"120":{"win_probability":.99,"expected_away_minus_home_margin":20,"expected_total":250}}}
        self.assertEqual(primary_forecast(game)[0],"60")
        game["horizons"]["60"]["expected_total"]=None
        self.assertEqual(primary_forecast(game)[0],"120")

    def test_test_outcomes_cannot_become_selection(self):
        data=self.fresh();data["frozen_forecast_board"]["test_selection_performed"]=True
        with self.assertRaisesRegex(ValueError,"cannot select"):
            validate_frozen_forecast_board(data)


if __name__ == "__main__":
    unittest.main()
