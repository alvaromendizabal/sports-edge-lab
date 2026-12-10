import unittest

from cutoffs import select_cutoffs
from datetime import datetime, timezone
from pick_panel import HORIZONS, MARKETS, render


def example():
    return {
        "competition": "Fictional league", "edition": "Interface example",
        "away": {"name": "Harbor", "abbreviation": "HB"},
        "home": {"name": "Summit", "abbreviation": "SM"},
        "scheduled_start": "2026-12-10T00:00:00Z",
        "models": [
            {"id": "form", "name": "Form", "family": "Linear", "feature_groups": ["Team form"]},
            {"id": "pace", "name": "Pace", "family": "Trees", "feature_groups": ["Pace"]},
        ],
        "markets": {"spread": {"T45M": {
            "contract": "Harbor +2.5 / Summit −2.5", "quote_age": "2 minutes before cutoff",
            "ballots": [
                {"model": "form", "rank": 1, "leader": True, "pick": "Harbor +2.5", "state": "Issued",
                 "issue_time": "23:14 UTC", "record": {"correct": 6, "graded": 10, "kalshi_correct": 4}},
                {"model": "pace", "rank": 2, "pick": "Summit −2.5", "state": "Issued",
                 "issue_time": "23:13 UTC", "record": {"correct": 5, "graded": 10, "kalshi_correct": 4}},
            ],
        }}},
    }


class GamePanel(unittest.TestCase):
    def test_full_market_cutoff_matrix_with_evidence_and_real_disagreement(self):
        game = example()
        page = render(game)
        instant = datetime(2026, 1, 1, tzinfo=timezone.utc)
        expected = set(select_cutoffs(instant, instant, [])) - {"T15_PREFERRED"}
        self.assertEqual({key for key, _, _ in HORIZONS}, expected)
        for market, _ in MARKETS:
            for key in expected:
                self.assertEqual(page.count(f'data-h="{key}" data-market="{market}"'), 1)
        self.assertIn('<strong>Harbor +2.5</strong>', page)
        self.assertIn('<strong>Summit −2.5</strong>', page)
        self.assertIn("6/10 · 60.0%", page)
        self.assertIn("Kalshi 4/10", page)
        self.assertIn("23:13 UTC", page)
        self.assertIn("Dec 09, 23:15 UTC", page)

    def test_display_fields_and_text_escaping(self):
        game = example()
        game["private_recipe"] = "PRIVATE-RECIPE-CANARY"
        game["models"][0]["weights"] = ["PRIVATE-WEIGHT-CANARY"]
        game["models"][0]["name"] = "<unsafe & name>"
        game["away"]["color"] = "red; background:url(https://example.invalid)"
        page = render(game)
        for forbidden in ("PRIVATE-RECIPE-CANARY", "PRIVATE-WEIGHT-CANARY", "<unsafe", "example.invalid"):
            self.assertNotIn(forbidden, page)
        self.assertIn("&lt;unsafe &amp; name&gt;", page)
        self.assertIn("All reviewed models", page)
        self.assertIn("No verified cutoff record", page)

    def test_partial_ballots_and_bad_inputs(self):
        game = example()
        ballot = game["markets"]["spread"]["T45M"]["ballots"][0]
        ballot.pop("pick")
        ballot["missing"] = "Missing dated availability input"
        self.assertIn(ballot["missing"], render(game))
        ballot.pop("missing")
        with self.assertRaises(ValueError):
            render(game)
        game = example()
        game["markets"]["spread"]["T45M"]["ballots"][0]["record"]["correct"] = 11
        with self.assertRaises(ValueError):
            render(game)
        game = example()
        game["home"]["logo_png"] = "https://example.invalid/remote-logo.png"
        with self.assertRaises(ValueError):
            render(game)
