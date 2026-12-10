import unittest
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from cutoffs import select_cutoffs


class HistoricalClocks(unittest.TestCase):
    start = datetime(2026, 11, 2, 0, 0, tzinfo=timezone.utc)
    known = start - timedelta(days=20)
    fifteen = start - timedelta(minutes=15)

    def test_five_deadlines_and_one_default(self):
        five = self.start - timedelta(days=5)
        one = self.start - timedelta(days=1)
        hour = self.start - timedelta(hours=1)
        earlier = self.fifteen - timedelta(seconds=1)
        later = self.fifteen + timedelta(seconds=1)
        rows = [later, one, self.fifteen, five, hour, earlier, one, self.start]
        self.assertEqual(
            select_cutoffs(self.start, self.known, rows, verified_native_times=[self.fifteen]),
            {"T5D": five, "T1D": one, "T1H": hour, "T15_BEFORE": earlier,
             "T15_EXACT": self.fifteen, "T15_PREFERRED": self.fifteen},
        )

    def test_exact_clock_requires_evidence(self):
        earlier = self.fifteen - timedelta(minutes=2)
        rows = [self.fifteen, earlier, self.fifteen + timedelta(seconds=1)]
        picked = select_cutoffs(self.start, self.known, rows)
        self.assertIsNone(picked["T15_EXACT"])
        self.assertEqual(picked["T15_PREFERRED"], earlier)
        self.assertEqual(picked["T15_BEFORE"], earlier)
        self.assertIsNone(picked["T1H"])

    def test_no_lookahead_or_fill_from_live_board(self):
        for rows in ([], [self.start], [self.fifteen + timedelta(microseconds=1)]):
            with self.subTest(times=rows):
                self.assertTrue(all(value is None for value in
                                    select_cutoffs(self.start, self.known, rows).values()))

    def test_old_but_eligible_observation_retains_its_time(self):
        observed = self.start - timedelta(days=6)
        picked = select_cutoffs(self.start, self.known, [observed])
        self.assertEqual(picked["T5D"], observed)
        self.assertEqual(picked["T15_PREFERRED"], observed)
        self.assertIsNone(picked["T15_EXACT"])

    def test_schedule_revision_unknown_at_earlier_deadlines(self):
        known = self.start - timedelta(minutes=30)
        observed = self.start - timedelta(minutes=20)
        picked = select_cutoffs(self.start, known, [observed, self.fifteen],
                                verified_native_times=[self.fifteen])
        for view in ("T5D", "T1D", "T1H"):
            self.assertIsNone(picked[view])
        self.assertEqual(picked["T15_BEFORE"], observed)
        self.assertEqual(picked["T15_PREFERRED"], self.fifteen)
        late = select_cutoffs(self.start, self.start, [self.fifteen],
                              verified_native_times=[self.fifteen])
        self.assertIsNone(late["T15_PREFERRED"])

    def test_elapsed_days_across_pacific_fall_clock_change(self):
        pacific = ZoneInfo("America/Los_Angeles")
        local_start = self.start.astimezone(pacific)
        elapsed_day = self.start - timedelta(days=1)
        late = elapsed_day + timedelta(minutes=30)
        picked = select_cutoffs(local_start, self.known,
                                [elapsed_day.astimezone(pacific), late])
        self.assertEqual(picked["T1D"], elapsed_day)

    def test_clock_and_proof_input_checks(self):
        naive = self.fifteen.replace(tzinfo=None)
        for start, known, rows in ((naive, self.known, []), (self.start, naive, []),
                                   (self.start, self.known, [naive])):
            with self.subTest(start=start, known=known, rows=rows):
                with self.assertRaises(ValueError):
                    select_cutoffs(start, known, rows)
        with self.assertRaises(ValueError):
            select_cutoffs(self.start, self.known, [], verified_native_times=[self.fifteen])


if __name__ == "__main__":
    unittest.main()
