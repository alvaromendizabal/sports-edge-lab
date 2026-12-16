import unittest
from game_ledger import Decision, Panel, audit, base_panels, paired_counts
from janus import POLICY


class CoverageTests(unittest.TestCase):
    panels = base_panels()
    a = Decision("a", "a-v1", "direct", True)
    b = Decision("b", None, "gap", None, "no verified offer")
    c = Decision("a", "a-v1", "fallback", False, "no majority")

    def check(self, rows, **kwargs):
        return audit("nba", ["a","b"], [], ((p,rows) for p in self.panels), **kwargs)

    def test_whole_universe(self):
        extra = Panel("kalshi","winner","T1H","opposing_yes")
        for project in POLICY["projects"]:
            report = audit(project, ["a","b"], [extra],
                           ((p,[self.a,self.b]) for p in (*self.panels, extra)))
            self.assertEqual(len(report),109)
            self.assertEqual(report[extra]["graded"],1)
            self.assertEqual(report[extra]["gaps"], {"no verified offer":1})
            self.assertEqual(report[extra]["accuracy"],1)
            self.assertEqual(report[extra]["all_finals_accuracy"],0.5)
        self.assertEqual(len(self.panels) * 208,22464)

    def test_unsupported_and_empty(self):
        gap = Decision("a",None,"gap",reason="contract not verified")
        self.assertIsNone(self.check([gap,self.b])[self.panels[0]]["accuracy"])
        z = audit("fbs", [], [], ((p,[]) for p in self.panels))
        self.assertIsNone(z[self.panels[-1]]["accuracy"])

    def test_same_count_and_wrong_games(self):
        for rows in ([self.a], [self.a,self.a], [self.a,Decision("c","c","direct",True)],
                     [self.a,Decision("b",None,"gap")], [self.a,Decision("b",None,"direct",True)],
                     [self.a,Decision("b","b-v1","gap",False,"late")], [self.c,self.b]):
            with self.assertRaises(ValueError):
                self.check(rows)
        for panels in (self.panels[:-1],self.panels[:-1]+self.panels[:1]):
            with self.assertRaises(ValueError):
                audit("nfl",["a"],[],((p,[self.a]) for p in panels))

    def test_fallback_and_target(self):
        r = self.check([self.c,self.b],allow_fallback=True)[self.panels[0]]
        self.assertEqual((r["fallback"],r["direct"],r["accuracy"]),(1,0,0))
        paired = paired_counts([self.a,self.b],[self.b,self.c])
        self.assertEqual((paired["left_only"],paired["unpaired"]),(1,1))
        with self.assertRaises(ValueError):
            paired_counts([self.a],[Decision("a","different-line","direct",True)])
