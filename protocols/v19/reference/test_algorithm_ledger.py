"""Synthetic examples only. These are checks of accounting, never actual results."""
from dataclasses import replace
from datetime import timedelta
import unittest

from algorithm_ledger import ALIASES, SPEC, Call, Question, Trial, audit, contribution
from test_season_split import evidence, at
from janus import CUTOFFS, POLICY


class AlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.rows, calls = [], []
        for cutoff in CUTOFFS:
            for n in range(3):
                target = f"2025-{cutoff}-{n}"
                t = at(2025,11)
                self.rows.append(Question(target, 2025, cutoff, t, True, "kalshi"))
                calls.append(Call(target, at(2025,1), t, n != 0, .6))
        self.good = Trial("a", "Ridge", "verified", ("pressure",), 2, "e-a", tuple(calls),
                          split=evidence())
        self.methods = [items[0] for group in SPEC["sklearn"].values() for items in group.values()]

    def run_panel(self, *trials):
        return audit("nfl", "kalshi", "main", "spread", self.rows, trials)

    def test_us_panel_rejects_mixed_validation_sources(self):
        args = ("nfl","polymarket_us","main","spread",self.rows,[self.good])
        self.assertEqual(audit(*args)["validation_source"],"kalshi")
        for source in ("fanduel","polymarket_us"):
            self.rows[0] = replace(self.rows[0],price_source=source)
            with self.assertRaises(ValueError):
                audit(*args)

    def test_identity(self):
        self.assertEqual(len(self.methods), 28)
        self.assertEqual(len(set(ALIASES.values())), 28)
        self.assertEqual(len(ALIASES), sum(len(x) for g in SPEC["sklearn"].values()
                                          for x in g.values()))
        self.assertEqual(set(SPEC["held_season_start"]), set(POLICY["projects"]))
        self.assertEqual(SPEC["minimum_distinct"], 25)
        self.assertEqual(ALIASES["SVR"], ALIASES["SVC"])
        self.assertEqual(ALIASES["RidgeClassifierCV"], ALIASES["Ridge"])

    def test_floor_is_per_project_and_market(self):
        for project in POLICY["projects"]:
            for market in ("spread", "total"):
                for count in (24, 25, 28):
                    trials = [replace(self.good, uid=n, estimator=n, evidence="e-"+n)
                              if i < count else Trial(n, n, "failed", reason="solver")
                              for i, n in enumerate(self.methods)]
                    report = audit(project, "kalshi", "main", market, self.rows, trials)
                    self.assertEqual(report["distinct"], count)
                    self.assertEqual(report["breadth_met"], count >= 25)
                    self.assertEqual(len(report["unqualified"]), 28-count)
                    self.assertFalse(audit(project, "kalshi", "main", market,
                                           self.rows, trials[:-1])["breadth_met"])

    def test_clones_external_families_and_replays(self):
        names = ["Ridge", "RidgeClassifier", "RidgeCV", *SPEC["additional"], *SPEC["comparators"]]
        report = self.run_panel(*(replace(self.good, uid=n, estimator=n, evidence="e-"+n)
                                  for n in names))
        self.assertEqual(report["counted"], ["ridge"])
        self.assertFalse(report["breadth_met"])
        for t in (replace(self.good, uid="new"), self.good, replace(self.good, estimator="Fake")):
            with self.assertRaises(ValueError):
                self.run_panel(self.good, t)

    def test_panel_identity_and_folds(self):
        c, *rest = self.good.calls
        for bad in (replace(c, target="wrong-line"), rest[0], replace(c, probability=float("nan")),
                    replace(c, as_of=c.as_of+timedelta(seconds=1)), replace(c, fit_end=c.as_of),
                    replace(c, as_of=c.as_of.replace(tzinfo=None))):
            with self.assertRaises(ValueError):
                self.run_panel(replace(self.good, calls=(bad,*rest)))
        for t in (replace(self.good, split=None), replace(self.good, settings=1), replace(self.good, status="deferred"),
                  replace(self.good, features=()), replace(self.good, evidence="")):
            with self.assertRaises(ValueError):
                self.run_panel(t)
        self.rows[0] = replace(self.rows[0], season=2024)
        with self.assertRaises(ValueError):
            self.run_panel(self.good)
        self.rows[0] = replace(self.rows[0], season=2026)
        with self.assertRaises(ValueError):
            self.run_panel(self.good)
        with self.assertRaises(ValueError):
            audit("nfl", "kalshi", "main", "winner", [], [])

    def test_validation_labels_select_but_do_not_mutate_fitted_calls(self):
        other = replace(self.good, uid="other", evidence="e-other",
                        calls=tuple(replace(c, side=not c.side) for c in self.good.calls))
        saved = (self.good.calls, other.calls)
        self.assertEqual(self.run_panel(self.good, other)["rankings"]["across"][0]["uid"], "a")
        self.rows = [replace(q, outcome=not q.outcome) for q in self.rows]
        self.assertEqual(self.run_panel(self.good, other)["rankings"]["across"][0]["uid"], "other")
        self.assertEqual((self.good.calls, other.calls), saved)

    def test_failures_gaps_and_fallback(self):
        for t in (replace(self.good, calls=self.good.calls[1:]),
                  replace(self.good, status="partial", reason="deadline"),
                  replace(self.good, calls=tuple(replace(c, fallback=True) for c in self.good.calls))):
            report = self.run_panel(t)
            self.assertEqual(report["distinct"], 0)
            self.assertFalse(report["rankings"]["across"])
        calls = list(self.good.calls)
        calls[1] = replace(calls[1], fallback=True)
        report = self.run_panel(replace(self.good, calls=tuple(calls)))
        self.assertEqual(report["trials"]["a"]["panels"]["T2D"][2025]["fallback"], 1)
        self.assertEqual(report["distinct"], 1)

    def test_paired_ensemble_contribution(self):
        full = replace(self.good, estimator="stack")
        drop = replace(full, uid="without", estimator="ablation", evidence="e-drop",
                       calls=tuple(replace(c, side=True) for c in full.calls))
        args = ("nba", "fanduel", "main", "total", [replace(q,price_source="fanduel") for q in self.rows])
        result = contribution(*args, full, drop)
        self.assertAlmostEqual(result["across_delta_pp"], -100/3)
        self.assertEqual(result["panels"]["T5M"]["years"][2025]["loss"], 1)
        partial = replace(full, calls=full.calls[:-1])
        self.assertIsNone(contribution(*args, partial, drop)["across_delta_pp"])

    def test_validation_ranking_and_comparable_tie_group(self):
        b = replace(self.good, uid="b", evidence="e-b",
                    calls=tuple(replace(c, probability=.9) for c in self.good.calls))
        ranks = self.run_panel(self.good, b)["rankings"]["across"]
        self.assertEqual([x["uid"] for x in ranks], ["b","a"])
        self.assertEqual(ranks[0]["accuracy"], 2/3)
        c = replace(b, uid="c", evidence="e-c",
                    calls=tuple(replace(x, probability=None) for x in b.calls))
        ranks = self.run_panel(b,c,self.good)["rankings"]["across"]
        self.assertEqual([x["uid"] for x in ranks], ["a","b","c"])


if __name__ == "__main__":
    unittest.main()
