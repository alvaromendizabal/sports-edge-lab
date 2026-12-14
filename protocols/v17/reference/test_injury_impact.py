"""Fictional inputs only. No play log or realized lineup is needed for estimation."""
from dataclasses import replace
from datetime import datetime, timedelta, timezone
import unittest

from game_ledger import Decision
from injury_impact import CUTOFFS, POLICY, Role, Scenario, estimate, example, paired_impact


class Impact(unittest.TestCase):
    now = datetime(2024, 10, 1, 12, tzinfo=timezone.utc)
    old = now - timedelta(days=10)
    second = timedelta(seconds=1)
    starter = Role("s", now, old, 10, 2, 2, 30, 1, 0, False)
    backup = Role("b", now, old, 0, 1, 2, 10, 1, 0, True)
    out = Scenario(now, 1, {"s": 0, "b": 10}, 0)

    def forecast(self, roles=None, cases=None, limit=None):
        return estimate("nba", self.now + timedelta(hours=1), "T1H", limit or self.now,
                        roles or [self.starter, self.backup], cases or [self.out], 10)

    def test_illustration(self):
        result = example()
        self.assertEqual(result["scenario_range"], [-5, 0])
        self.assertEqual((result["healthy"], result["lost"], result["recovered"],
                          result["returner_recovery"], result["projected"]), (20, 8, 6, 6, 18))

    def test_each_deadline_is_inclusive_only_for_available_current_news(self):
        for project in POLICY["projects"]:
            for code, minutes in CUTOFFS.items():
                args = (project, self.now + timedelta(minutes=minutes), code,
                        self.now + self.second, [self.starter, self.backup])
                self.assertEqual(estimate(*args, [self.out], 10)["projected"], 15)
                with self.assertRaises(ValueError):
                    estimate(*args, [replace(self.out, known=self.now+self.second)], 10)

    def test_early_lock_prior_history_and_player_clocks(self):
        with self.assertRaises(ValueError):
            self.forecast(limit=self.now-self.second)
        for role in (replace(self.backup, prior_end=self.now),
                     replace(self.backup, known=self.now+self.second),
                     replace(self.backup, known=self.old-self.second)):
            with self.assertRaises(ValueError):
                self.forecast([self.starter, role])

    def test_capacity_and_rate_adjustments(self):
        rookie = replace(self.backup, player="r", returning=False, experience=0,
                         efficiency=None, matchup=0.5)
        roles = [self.starter, self.backup, rookie]
        case = replace(self.out, caps={"s": 0, "b": 2, "r": 10}, continuity=-0.2)
        a = self.forecast(roles, [case])
        self.assertEqual(a["prior_only_players"], 1)
        self.assertEqual(a["reassigned_units"], 10)
        self.assertEqual(a["returner_recovery"], 3)
        self.assertEqual(a["recovered"], 15)
        self.assertEqual(a["continuity_change"], -2)
        self.assertEqual(a["projected"], 13)
        self.assertEqual(a, self.forecast(roles[::-1], [case]))

    def test_status_dependent_continuity(self):
        full = Scenario(self.now, 0.5, {"s": 10, "b": 10}, 0)
        short = replace(self.out, probability=0.5, continuity=-0.2)
        result = self.forecast(cases=[full, short])
        self.assertEqual(result["scenario_range"], [-7, 0])
        self.assertEqual(result["continuity_change"], -1)
        self.assertEqual(result["net_change"], -3.5)

    def test_partial_coverage(self):
        a = self.forecast(cases=[replace(self.out, caps={"s": 1, "b": 6})])
        self.assertEqual(a["uncovered_units"], 3)
        self.assertIsNone(a["net_change"])
        self.assertIsNone(a["projected"])

    def test_reject_missing_duplicate_and_invalid(self):
        for case in (replace(self.out, caps={"s": 0}), replace(self.out, probability=0.7),
                     replace(self.out, caps={"s": 0, "b": -1})):
            with self.assertRaises(ValueError):
                self.forecast(cases=[case])
        for reserve in (self.starter, replace(self.backup, efficiency=None),
                        replace(self.backup, talent=float("nan"))):
            with self.assertRaises(ValueError):
                self.forecast([self.starter, reserve])

    def test_paired_markets_and_missing_scores(self):
        hit = Decision("a", "spread-key", "direct", True)
        miss = replace(hit, correct=False)
        skip = Decision("b", None, "gap", reason="No eligible release")
        full = {"spread": [hit, skip], "total": [replace(miss, target="total-key")]}
        base = {"spread": [miss, skip], "total": [replace(hit, target="total-key")]}
        out = paired_impact(full, base)
        self.assertEqual(out["spread"]["delta_pp"], 100)
        self.assertEqual(out["spread"]["unpaired"], 1)
        self.assertEqual(out["total"]["delta_pp"], -100)
        self.assertIsNone(paired_impact(dict(full, spread=[skip]), dict(base, spread=[skip]))["spread"]["delta_pp"])
        with self.assertRaises(ValueError):
            paired_impact(full, dict(base, total=[hit]))
        with self.assertRaises(ValueError):
            paired_impact(full, dict(base, spread=[miss]))


if __name__ == "__main__":
    unittest.main()
