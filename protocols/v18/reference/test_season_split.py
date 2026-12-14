"""Invented clocks. A calendar rollover is not an official season boundary."""
from dataclasses import replace
from datetime import datetime, timezone
import unittest
from pathlib import Path
import json

from janus import POLICY, fingerprint
from season_split import TRAIN, ORIGINS, Evidence, Fold, LOCK_PARTS, label


def at(year, month):
    return datetime(year, month, 1, tzinfo=timezone.utc)


def evidence():
    folds = tuple(Fold(y, tuple(range(2020, y)), at(y, 2), at(y, 9)) for y in ORIGINS)
    return Evidence(TRAIN, TRAIN, folds, at(2025, 3), at(2025, 9), at(2026, 3), at(2026, 9))


class SeasonChecks(unittest.TestCase):
    def test_all_sports(self):
        self.assertEqual(TRAIN, tuple(range(2020, 2025)))
        self.assertEqual(ORIGINS, (2022, 2023, 2024))
        for sport, data in POLICY["projects"].items():
            self.assertEqual(label(sport, 2026), data["season"].replace("–", "-"))
        self.assertNotIn("annual_weights", POLICY["selection"])
        evidence().check(at(2025, 2))

    def test_contract_and_search_arithmetic(self):
        root = Path(__file__).resolve().parents[1]
        for path in ("contracts/algorithms.json", "nfl/challenger-roster.json"):
            spec = json.loads((root/path).read_text())
            self.assertEqual(spec["version"], 18)
            self.assertEqual(spec["season_split"], POLICY["season_split"])
        grid = spec["full_search"]
        fits = (grid["unrestricted_masks"] * grid["settings_per_family"]
                * len(grid["weights"]) * len(grid["target_styles"]))
        self.assertEqual(grid["oof_fits_per_family_excluding_controls"], fits*len(ORIGINS))
        self.assertEqual(grid["final_fits_per_family_excluding_controls"], fits)
        self.assertEqual(grid["all_eight_fits_excluding_controls"],
                         fits*(len(ORIGINS)+1)*len(grid["paired_families"]))

    def test_missing_clocked_2020_is_partial_even_with_all_scores(self):
        with self.assertRaises(ValueError):
            replace(evidence(), clocked_inputs=TRAIN[1:]).check(at(2025, 2))

    def test_earlier_oof_only(self):
        e = evidence()
        f, *rest = e.folds
        for bad in (replace(f, training=f.training+(f.origin,)),
                    replace(f, fit_end=f.first_cutoff), replace(f, training=(2019,)+f.training)):
            with self.assertRaises(ValueError):
                replace(e, folds=(bad,*rest)).check(at(2025, 2))

    def test_no_validation_or_test_refit_or_late_lock(self):
        e = evidence()
        parts = {k: fingerprint(k) for k in LOCK_PARTS}
        for end in (at(2025, 4), at(2025, 9), at(2026, 9)):
            with self.assertRaises(ValueError):
                e.check(end)
        for lock in (at(2026, 1), at(2026, 9)):
            with self.assertRaises(ValueError):
                e.check_lock(at(2025, 2), lock, parts, fingerprint(parts))
