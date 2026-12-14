"""V18 boundaries. Adapters must authenticate the official season ID and clocks."""
from dataclasses import dataclass
from datetime import datetime
import re

from janus import POLICY, fingerprint, utc

SPLIT = POLICY["season_split"]
TRAIN = tuple(SPLIT["train"])
ORIGINS = tuple(SPLIT["oof_origins"])
LOCK_PARTS = ("data", "features", "preprocessing", "models", "calibration", "blends",
              "policy", "fallbacks", "thresholds", "roster", "weights", "validation")


def label(project, start):
    if project not in POLICY["projects"] or type(start) is not int:
        raise ValueError("Unknown official season")
    return str(start) if project in ("nfl", "fbs") else f"{start}-{(start+1)%100:02d}"


@dataclass(frozen=True)
class Fold:
    origin: int
    training: tuple
    fit_end: datetime  # last information used, including label settlement
    first_cutoff: datetime


@dataclass(frozen=True)
class Evidence:
    training: tuple
    clocked_inputs: tuple
    folds: tuple[Fold, ...]
    training_close: datetime  # authenticated final 2024-season settlement
    validation_open: datetime
    validation_close: datetime
    first_test_cutoff: datetime

    def check(self, fit_end):
        if self.training != TRAIN or self.clocked_inputs != TRAIN:
            raise ValueError("Partial history only. Require all five seasons with clocked inputs")
        if tuple(f.origin for f in self.folds) != ORIGINS:
            raise ValueError("Missing or unexpected out-of-fold origin")
        for f in self.folds:
            if (f.training != tuple(y for y in TRAIN if y < f.origin)
                    or utc(f.first_cutoff).year != f.origin
                    or not f.origin - 1 <= utc(f.fit_end).year <= f.origin
                    or not utc(f.fit_end) < utc(f.first_cutoff) <= utc(fit_end)):
                raise ValueError("Training must precede each out-of-fold season")
        a,b,c,d = map(utc, (self.training_close, self.validation_open,
                            self.validation_close, self.first_test_cutoff))
        if not (a.year in (2024, 2025) and b.year == 2025 and c.year in (2025, 2026)
                and d.year == 2026 and utc(fit_end) <= a < b <= c < d):
            raise ValueError("Invalid training, validation or test boundary")

    def check_lock(self, fit_end, freeze, parts, digest):
        self.check(fit_end)
        if not utc(self.validation_close) <= utc(freeze) < utc(self.first_test_cutoff):
            raise ValueError("Require full pipeline freeze before test")
        if (set(parts) != set(LOCK_PARTS) or fingerprint(parts) != digest
                or not all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                           for v in parts.values())):
            raise ValueError("Incomplete or changed pipeline lock")
