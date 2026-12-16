"""Synthetic validation rows only. No fitted models, network calls or persisted state."""
import unittest
from dataclasses import replace
from fractions import Fraction as F

from election import Candidate, elect, tally, _allocate

PANEL = ("nfl", "kalshi", "spread", "T1H", "native", "decision")


def held(n=100, m=100):
    return {"2025": dict.fromkeys(range(n+m), 0)}


def model(name, mask=1, errors=(), family="A", n=200, p=None):
    wrong = set(errors)
    calls = {k: int(k in wrong) for k in range(n)}
    return Candidate(name, PANEL, family, mask, (0, 0, 0, 0), calls,
                     dict.fromkeys(calls, p) if p is not None else None)


def slate(family, size):
    # Distinct parity patterns differ on exactly half the questions.
    return [model(f"{family}{i}", i+1, (k for k in range(128) if (k & i).bit_count() % 2),
                  family=family, n=128) for i in range(size)]


class Selection(unittest.TestCase):
    def test_us_delegate_election(self):
        panel = ("nfl","polymarket_us",*PANEL[2:])
        candidates = [replace(model("a"),panel=panel)]
        for source in (None,"fanduel","polymarket_us"):
            with self.assertRaises(ValueError):
                elect(panel,held(),candidates,"A",validation_source=source)
        result = elect(panel,held(),candidates,"A",validation_source="kalshi")
        self.assertEqual(result.validation_source,"kalshi")
        self.assertEqual(result.roster["A"],("a",))

    def test_validation_only(self):
        a = model("A", 1, [0, 1], n=12)
        b = model("B", 2, range(2, 6), n=12)
        self.assertEqual(elect(PANEL, held(2, 10), [a, b], ["A"]).roster["A"], ("A", "B"))

    def test_tie_group_uses_only_comparable_brier_then_registered_order(self):
        x = model("x", 1, range(10), p=0.4)
        y = model("y", 2, range(10, 20), p=0.1)
        z = model("z", 3, range(20, 30))
        self.assertEqual(elect(PANEL, held(), [x, y], "A").roster["A"], ("y", "x"))
        self.assertEqual(elect(PANEL, held(), [z, y, x], "A").roster["A"], ("x", "y", "z"))
        variant = replace(y, id="a", mask=1, task=(1, 0, 0, 0), probabilities=x.probabilities)
        self.assertEqual(elect(PANEL, held(), [variant, x], "A").roster["A"], ("x",))

    def test_diversity_checks_against_every_seat(self):
        cs = [model("first", n=501), model("same", 2, n=501), model("25", 3, range(25), n=501),
              model("26", 4, range(26), n=501), model("27", 5, range(27), n=501),
              model("repeat", 1, range(100, 150), n=501)]
        e = elect(PANEL, held(250, 251), reversed(cs), "A")
        self.assertEqual(e.roster["A"], ("first", "26"))
        self.assertEqual(e.excluded, {"same": "duplicate", "25": "near_duplicate",
                                      "27": "near_duplicate", "repeat": "repeated_mask"})

    def test_cap_is_per_family_and_shared_ballots_are_disclosed(self):
        e = elect(PANEL, held(64, 64), slate("A", 101) + slate("B", 1), "ABC")
        self.assertEqual(list(map(len, e.roster.values())), [100, 1, 0])
        self.assertEqual(e.excluded, {"A100": "after_cap"})
        self.assertEqual(e.shared, (("A0", "B0"),))
        self.assertEqual(e.points["C"], 0)
        with self.assertRaises(TypeError):
            e.points["A"] = 0

    def test_identity_controls_season_and_panel_isolation(self):
        c = model("ok")
        altered = replace(c, id="bad", calls={**dict.fromkeys(range(1, 200), 0), 201: 0})
        rows = [c, altered, replace(c, id="shuffle", control=True), model("other", family="X")]
        e = elect(PANEL, held(), rows, "A")
        self.assertEqual(e.excluded, {"bad": "incomplete", "shuffle": "control", "other": "unregistered"})
        for bad in [[c, c], [replace(c, panel=("fbs", *PANEL[1:]))]]:
            with self.assertRaises(ValueError):
                elect(PANEL, held(), bad, "A")
        with self.assertRaises(ValueError):
            elect(PANEL, {**held(), "2026": {201: 1}}, [c], "A")
        with self.assertRaises(ValueError):
            elect(PANEL, {**held(), "2024": {201: 1}}, [c], "A")
        for sport in ("nba", "ncaam", "ncaaw"):
            panel = (sport, "fanduel", "total", "T5M", "main", "decision")
            with self.assertRaises(ValueError):
                elect(panel, held(), [], "A")
            years = {"2025-26": held()["2025"]}
            self.assertEqual(elect(panel, years, [replace(c, panel=panel)], "A").roster["A"], ("ok",))


class Voting(unittest.TestCase):
    def test_validation_median_and_zero_edge(self):
        cs = [model("a", 1, range(100)), model("b", 2, range(100, 180)), model("c", 3),
              model("weak", errors=range(100), family="B")]
        self.assertEqual(elect(PANEL, held(), cs, "AB").points, {"A": 2000, "B": 0})

    def test_cap_redistribution_and_alphabetical_remainders(self):
        weights = {**dict.fromkeys("FEDCBA", F(1, 100)), "top": F(1, 4), "zero": F(0)}
        self.assertEqual(_allocate(weights), dict(top=2000, A=1334, B=1334, C=1333, D=1333,
                                                  E=1333, F=1333, zero=0))
        self.assertEqual(_allocate({"A": F(0)}), {"A": 0})

    def test_distinct_vote_rules_and_withheld_points(self):
        cs, calls = [], {}
        for family, ballot in dict(A=[1]*4, B=[0], C=[0], D=[0], E=[0], F=[1],
                                   X=[1, 0], Y=["missing", "late"]).items():
            for i, value in enumerate(ballot):
                name = family + str(i)
                errors = range(200) if family in "CDE" else range(i*10, i*10+10)
                cs.append(model(name, i+1, errors, family))
                calls[name] = value
        e = elect(PANEL, held(), cs, "ABCDEFXY")
        r = tally(e, PANEL, calls)
        self.assertEqual([r[k]["call"] for k in ("popular", "equal", "weighted")], [1, 0, 1])
        self.assertEqual([r[k] for k in ("allocated", "cast", "withheld")], [10000, 6000, 4000])
        self.assertEqual([r[k] for k in ("eligible", "missing", "late")], [11, 1, 1])
        self.assertEqual(r["families"]["X"]["status"], "tied")
        self.assertEqual(r["families"]["Y"]["status"], "absent")

    def test_turnout_thresholds_are_display_only(self):
        cs = [c for f in "ABCDEF" for c in slate(f, 10)]
        calls = {c.id: 0 if c.id.endswith("0") and c.family != "F" else "missing" for c in cs}
        for families, warn in [("ABCDE", False), ("ABCDEF", True)]:
            pool = [c for c in cs if c.family in families]
            e = elect(PANEL, held(64, 64), pool, families)
            b = {c.id: calls[c.id] for c in pool}
            result = tally(e, PANEL, b)
            self.assertEqual(result["low_turnout"], warn)
            self.assertEqual(result["popular"]["call"], 0)
            b.update(A0="late", B1=0, B2=0)
            self.assertTrue(tally(e, PANEL, b)["low_turnout"])

    def test_abstentions_and_replay_only_control(self):
        e = elect(PANEL, held(), [model("a"), model("b", family="B")], "AB")
        b = {"a": 1, "b": 0}
        self.assertIsNone(tally(e, PANEL, b)["popular"]["replay"])
        for k in ("popular", "equal", "weighted"):
            row = tally(e, PANEL, b, replay_control=0)[k]
            self.assertEqual((row["call"], row["replay"], row["fallback"]), (None, 0, True))
            self.assertEqual(tally(e, PANEL, dict(a="late", b="missing"))[k]["status"], "empty")
        self.assertEqual(tally(e, PANEL, None)["status"], "unsupported")
        with self.assertRaises(ValueError):
            tally(e, PANEL, None, replay_control=1)
        for ballots in ({"a": 1}, {**b, "extra": 0}, {"a": 2, "b": 0}):
            with self.assertRaises(ValueError):
                tally(e, PANEL, ballots)


if __name__ == "__main__":
    unittest.main()
