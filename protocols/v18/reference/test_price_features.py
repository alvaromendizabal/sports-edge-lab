"""Synthetic, outcome-free checks for the V18 price feature contract."""
from datetime import datetime
import unittest
from price_features import features


PAIR = dict(event_id="example-game", venue="kalshi", market="spread", source="native",
            ticker="contract", opposite_ticker="contract", observed=990, side="home",
            line="-3.5", gross="1.80", opposite_gross="2.10")


def row(**changes):
    return features(**{**PAIR, "deadline":1000, "kickoff":1060, **changes})


class TestPrices(unittest.TestCase):
    def test_orientation_invariance(self):
        for market, first, second, line, reverse in [
            ("winner","home","away",None,0), ("spread","home","away",-3.5,3.5),
            ("spread","home","away",2,-2), ("total","over","under",45.5,45.5)]:
            a = row(market=market, side=first, line=line)
            b = row(market=market, side=second, line=reverse, gross=2.1, opposite_gross=1.8)
            self.assertEqual(a,b)
            self.assertEqual((a["positive_gross"], a["negative_gross"]), (1.8,2.1))
            self.assertEqual(a["line"], line)
            self.assertIsNone(a["same_strike"])
            self.assertAlmostEqual(a["positive_no_vig"], 2.1/3.9)
            self.assertAlmostEqual(a["positive_no_vig"]+a["negative_no_vig"], 1.)
            self.assertAlmostEqual(a["overround"], 1/1.8 + 1/2.1 - 1)
            self.assertEqual(a["age_seconds"], 10)
            self.assertIsNone(a["positive_no_vig_move"])

    def test_missing_or_noncomparable(self):
        for change in [dict(opposite_ticker="different"), dict(event_id=""),
                dict(source="derived"), dict(venue="fanduel"), dict(period="half"),
                dict(venue=""), dict(side="over"), dict(line=None), dict(gross="NaN"),
                dict(opposite_gross=None), dict(gross=1), dict(opposite_gross=float("inf")),
                dict(market="winner"), dict(market="total",side="over")]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                row(**change)
        with self.assertRaises(TypeError):
            row(outcome=True)

    def test_deadline_and_publication(self):
        self.assertEqual(row(observed="1970-01-01T01:16:40+01:00")["age_seconds"],0)
        for change in [dict(observed=1000.001),dict(available_at=1001),dict(available_at=989),
                       dict(observed=datetime(2025,1,1)),dict(deadline=1060)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                row(**change)

    def test_fixed_payout_changed_line(self):
        prior = dict(PAIR, source="provider", observed=910, line=-2.5)
        x = row(source="provider",previous=prior)
        self.assertIs(x["same_strike"],False)
        self.assertEqual(x["line_move"],-1)
        for k in ("positive_no_vig_move","negative_gross_move","positive_gross_move"):
            self.assertIsNone(x[k])
            self.assertAlmostEqual(x["repriced_"+k],0)

    def test_fixed_line_changed_payout(self):
        prior = dict(PAIR, observed=910, gross=2, opposite_gross=2)
        x = row(previous=prior)
        self.assertIs(x["same_strike"],True)
        self.assertEqual(x["line_move"],0)
        self.assertAlmostEqual(x["positive_gross_move"],-.2)
        self.assertAlmostEqual(x["negative_gross_move"],.1)
        self.assertAlmostEqual(x["positive_no_vig_move"],2.1/3.9-.5)
        for k in ("positive_no_vig_move","negative_gross_move","positive_gross_move"):
            self.assertIsNone(x["repriced_"+k])

    def test_winner_has_no_strike_or_line_movement(self):
        prior = dict(PAIR, observed=910, market="winner", line=None, gross=2)
        x = row(market="winner",line=0,previous=prior)
        for k in ("line","home_line","away_line","total_line","line_move"):
            self.assertIsNone(x[k])
        self.assertIs(x["same_strike"],True)
        self.assertAlmostEqual(x["positive_gross_move"],-.2)

    def test_provider_movement_and_source_isolation(self):
        prev = dict(PAIR,source="provider",venue="draftkings",observed=940,
                    line=3,side="away",gross=2,opposite_gross=2)
        x = row(source="provider",venue="draftkings",previous=prev)
        self.assertEqual(x["movement_seconds"],50)
        self.assertEqual(x["line_move"],-.5)
        self.assertIs(x["same_strike"],False)
        self.assertAlmostEqual(x["repriced_positive_no_vig_move"],2.1/3.9-.5)
        self.assertAlmostEqual(x["repriced_negative_gross_move"],.1)
        self.assertAlmostEqual(x["repriced_positive_gross_move"],-.2)
        for k in ("positive_no_vig_move","negative_gross_move","positive_gross_move"):
            self.assertIsNone(x[k])
        self.assertEqual(row(previous=dict(PAIR,observed=930))["line_move"],0)
        for change in [dict(event_id="other"),dict(venue="polymarket_us"),dict(line=2),
                       dict(source="provider"),dict(ticker="new",opposite_ticker="new"),
                       dict(observed=990),dict(observed=991),dict(available_at=991),
                       dict(period="quarter"),dict(outcome=False)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                row(previous={**PAIR,"observed":970,**change})


if __name__ == "__main__":
    unittest.main()
