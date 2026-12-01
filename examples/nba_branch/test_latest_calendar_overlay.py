import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from .latest_calendar_overlay import latest_performance, validate_latest_calendar, performance_matches_saved


class LatestCalendarTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((Path(__file__).resolve().parents[2]/"tracks/nba/current/board.json").read_text())

    def fixture(self):
        data=dict(self.data);data["latest_calendar_observation"]=copy.deepcopy(self.data["latest_calendar_observation"]);return data

    def test_additional_official_loss_preserves_original_metrics_and_predictions(self):
        before=json.dumps(self.data["frozen_forecast_board"],sort_keys=True)
        reports=latest_performance(self.data)
        self.assertEqual((reports[0]["correct"],reports[0]["settled"]),(198,303))
        original=self.data["frozen_forecast_board"]["performance"][0]
        self.assertEqual((original["correct"],original["settled"]),(198,302))
        self.assertEqual(before,json.dumps(self.data["frozen_forecast_board"],sort_keys=True))

    def test_reversed_ordered_teams_are_rejected(self):
        data=self.fixture();row=data["latest_calendar_observation"]["rows"][0]
        row["home"],row["away"]=row["away"],row["home"]
        with self.assertRaisesRegex(ValueError,"ordered teams"):
            validate_latest_calendar(data)

    def test_noninteger_final_is_rejected(self):
        data=self.fixture();data["latest_calendar_observation"]["rows"][0]["home_points"]+=.5
        with self.assertRaisesRegex(ValueError,"integer"):
            validate_latest_calendar(data)

    def test_python_311_float_reduction_is_equivalent_but_changed_metrics_are_not(self):
        def sequential_sum(values, start=0):
            result=start
            for value in values:result+=value
            return result
        with patch("examples.nba_branch.latest_calendar_overlay.sum", sequential_sum, create=True):
            sequential=latest_performance(self.data)
        saved=self.data["latest_observed_performance"]
        self.assertTrue(performance_matches_saved(sequential, saved))
        changed=copy.deepcopy(sequential);changed[0]["accuracy"]+=.001
        self.assertFalse(performance_matches_saved(changed, saved))
        changed=copy.deepcopy(sequential);changed[0]["correct"]+=1
        self.assertFalse(performance_matches_saved(changed, saved))


if __name__=="__main__":unittest.main()
