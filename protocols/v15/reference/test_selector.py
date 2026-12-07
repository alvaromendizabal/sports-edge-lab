import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from fractions import Fraction

from selector import Menu, Observation, Scope, optimistic_rank, select


class SelectionTests(unittest.TestCase):
    def setUp(self):
        start = datetime(2026, 12, 6, 18, tzinfo=timezone.utc)
        self.scope = Scope("NFL", "DET-ATL", "total", start, start-timedelta(days=2), "1"*64)
        self.t = self.scope.cutoff()

    def menu(self, *tickers, complete=True):
        return Menu(self.scope, self.t, tickers, complete, ("2"*64,))

    def quote(self, ticker, yes, no):
        return Observation(self.scope, self.t, ticker, ("Over 53.5", "Under 53.5"),
                           "3"*64, asks=(yes, no), book_sha256="4"*64)

    def test_detroit_and_no_floor(self):
        a = self.quote("TOTAL-54", ".54", ".47")
        b = replace(self.quote("TOTAL-57", ".45", ".56"), labels=("Over 56.5","Under 56.5"))
        out = select(self.menu(a.ticker, b.ticker), [b, a])
        self.assertEqual(out.certified.choice.ticker, a.ticker)
        self.assertEqual(out.observed.choice.payouts, (Fraction(50,27), Fraction(100,47)))
        self.assertEqual(out.certified.choice.shorter_payout_side, "YES")
        self.assertEqual(select(self.menu(b.ticker), [b]).certified.choice.payouts[1], Fraction(25,14))
        self.assertNotEqual(out.certified.target_id, out.observed.target_id)

    def test_weak_side_strong_side_and_ticker_order(self):
        a = self.quote("A", ".53", ".49")
        b = self.quote("B", ".48", ".53")
        c = self.quote("C", ".53", ".48")
        d = self.quote("D", ".43", ".58")
        got = select(self.menu("D","C","B","A"), [d,c,b,a])
        self.assertEqual([o.ticker for o in got.ranked], ["B","C","A","D"])
        even = select(self.menu("A"), [self.quote("A",".50",".50")]).certified.choice
        self.assertEqual(even.shorter_payout_side, "NO")

    def test_partial_and_exhausted_catalogs(self):
        a = self.quote("A", ".54", ".47")
        missing = select(self.menu("A",complete=False), [a])
        self.assertIsNone(missing.certified.choice)
        self.assertEqual(missing.observed.choice.ticker, "A")
        self.assertEqual(select(self.menu("A","B"), [a]).certified.blockers, ("B",))
        self.assertEqual(select(self.menu(), [a]).certified.status, "unresolved menu")
        self.assertEqual(select(self.menu(), []).certified.status, "proven no two-sided contract")
        self.assertEqual(select(self.menu(complete=False), []).observed.status, "no verified pair observed")

    def test_bounded_rivals_and_exact_winner(self):
        a = self.quote("A", ".54", ".47")
        b = Observation(self.scope,self.t,"B",bounds=(".56",".80",".30",".48"),book_sha256="6"*64)
        self.assertEqual(select(self.menu("A","B"),[a,b]).certified.choice.ticker, "A")
        self.assertIsNone(select(self.menu("A","B"),[a,replace(b,bounds=(".50",".80",".30",".51"))]).certified.choice)
        # The best-possible tied rank has a lexically earlier ticker.
        z = self.quote("Z", ".50", ".50")
        self.assertIsNone(select(self.menu("Z","A"),[z]).certified.choice)
        self.assertEqual(select(self.menu("Z","ZZ"),[z]).certified.choice.ticker, "Z")

    def test_dedup_conflict_receipts_and_missing_terms(self):
        a = self.quote("A", ".51", ".50")
        b = self.quote("B", ".51", ".51")
        got=select(self.menu("A","A","B"),[a,replace(a,book_sha256="7"*64),b])
        self.assertEqual(len(got.ranked), 2)
        self.assertEqual(len(got.certified.choice.quote_evidence), 2)
        for invalid in [replace(a,asks=(".50",".50")), replace(a,labels=("Over 50.5","Under 50.5"))]:
            got=select(self.menu("A","B"),[a,invalid,b])
            self.assertIsNone(got.certified.choice)
            self.assertEqual(got.observed.choice.ticker, "B")
        bare = replace(a,labels=None,terms_sha256=None)
        self.assertIsNone(select(self.menu("A","B"),[bare,b]).certified.choice)
        self.assertIsNone(select(self.menu("A"),[bare]).observed.choice)
        absent = replace(bare,asks=None,absent_side=True)
        self.assertEqual(select(self.menu("A"),[absent]).certified.status, "proven no two-sided contract")

    def test_invalid_evidence_raises(self):
        a = self.quote("A", ".51", ".50")
        for invalid in [replace(a, as_of=self.t+timedelta(seconds=1)),
                        replace(a, scope=replace(self.scope, market="spread")),
                        replace(a, scope=replace(self.scope, fixture="ATL-MIN")),
                        replace(a, asks=(.51,".50")), replace(a, asks=(".49",".49")),
                        replace(a, asks=("0","1")), replace(a, book_sha256=None)]:
            with self.assertRaises((TypeError,ValueError)):
                select(self.menu("A"),[invalid])
        with self.assertRaises(ValueError):
            select(replace(self.menu("A"),scope=replace(self.scope,schedule_known_at=self.t+timedelta(seconds=1))),[])
        with self.assertRaises(ValueError):
            select(replace(self.menu("A"),as_of=self.t+timedelta(minutes=14)),[])

    def test_interval_rule_cannot_eliminate_a_feasible_better_rank(self):
        grid = [Fraction(k, 5) for k in range(6)]
        for yl in grid:
            for yh in grid:
                for nl in grid:
                    for nh in grid:
                        if yl>yh or nl>nh or yh+nh<1:
                            continue
                        lower=optimistic_rank("T",(yl,yh,nl,nh))
                        for y in grid:
                            for n in grid:
                                if yl<=y<=yh and nl<=n<=nh and y+n>=1:
                                    self.assertLessEqual(lower,(max(y,n),min(y,n),"T"))


if __name__ == "__main__":
    unittest.main()
