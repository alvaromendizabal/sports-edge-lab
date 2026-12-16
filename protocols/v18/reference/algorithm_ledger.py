"""Offline matched validation from verified, private validation records.

One invocation covers one project, venue, design, market and on-time evidence
basis. The upstream game audit owns official coverage, target identity and
settlements. This module does not authenticate a producer or authorize release.
"""
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction
from itertools import groupby, product
import json
from math import isfinite, sqrt
from pathlib import Path

from season_split import Evidence
from janus import CUTOFFS, POLICY, VENUES, fingerprint, utc, check_source, price_sources

SPEC = json.loads((Path(__file__).resolve().parents[1] / "contracts/algorithms.json").read_text())
ALIASES = {name: key for group in SPEC["sklearn"].values()
           for key, names in group.items() for name in names}
REQUIRED = set(ALIASES.values())
OTHER = set(SPEC["additional"] + SPEC["comparators"])


@dataclass(frozen=True)
class Question:
    target: str          # sealed ID including line, outcome predicate and clock
    season: int          # starting year
    cutoff: str
    deadline: datetime
    outcome: bool        # result of the positive predicate
    price_source: str


@dataclass(frozen=True)
class Call:
    target: str
    fit_end: datetime    # latest evidence used for training and inner selection
    as_of: datetime      # latest included pregame observation
    side: bool
    probability: float | None = None  # positive predicate, not selected side
    fallback: bool = False


@dataclass(frozen=True)
class Trial:
    uid: str
    estimator: str
    status: str          # verified, reused, failed, deferred, excluded or partial
    features: tuple[str, ...] = ()
    settings: int = 0    # genuinely different inner configurations evaluated
    evidence: str = ""   # verified receipt ID for a completed procedure
    calls: tuple[Call, ...] = ()
    reason: str = ""     # safe public reason code for an incomplete procedure
    split: Evidence | None = None


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _mean(values):
    return sum(values, Fraction()) / len(values)


def _summary(rows, calls):
    paired = [(q.outcome, calls[q.target]) for q in rows if q.target in calls]
    n = len(paired)
    correct = sum(y == c.side for y, c in paired)
    fallback = sum(c.fallback for _, c in paired)
    rate = correct / n if n else None
    interval = None
    if n:
        z = 1.959963984540054
        center = (correct + z*z/2) / (n + z*z)
        half = z * sqrt(n*rate*(1-rate) + z*z/4) / (n + z*z)
        interval = [max(0., center-half), min(1., center+half)]
    loss = (sum((c.probability-y)**2 for y, c in paired) / n
            if n and all(c.probability is not None for _, c in paired) else None)
    return dict(eligible=len(rows), graded=n, direct=n-fallback, fallback=fallback,
                missing=len(rows)-n, correct=correct, accuracy=rate,
                wilson95=interval, brier=loss)


def _rank(entries):
    ranked = []
    for rate, tie in groupby(sorted(entries, key=lambda r: -r[0]), key=lambda r: r[0]):
        group = list(tie)
        comparable = all(b is not None for _, b, _ in group)
        group.sort(key=lambda t: (t[1] if comparable else 0, t[2]))
        for _, brier, uid in group:
            ranked.append(dict(uid=uid, accuracy=float(rate), brier=brier,
                               accuracy_tie=len(group) > 1))
    return ranked


def audit(project, venue, design, market, questions, trials):
    """Return held rankings and breadth, never pooling different questions."""
    _require(project in POLICY["projects"] and venue in VENUES and design.strip()
             and market in SPEC["scope"], "foreign panel")
    held = SPEC["held_season_start"][project]
    _require(held == [2025] and SPEC["season_split"] == POLICY["season_split"], "policy drift")
    panels = {k: [] for k in product(CUTOFFS, held)}
    targets = {}
    for q in questions:
        _require((q.cutoff, q.season) in panels and type(q.outcome) is bool
                 and q.target and q.target not in targets, "foreign or duplicate question")
        check_source(venue,q.season,q.price_source)
        utc(q.deadline)
        panels[q.cutoff, q.season].append(q)
        targets[q.target] = q
    scores = defaultdict(list)
    methods, counted, seen, evidence = {}, set(), set(), set()
    for trial in trials:
        _require(trial.uid and trial.uid not in methods, "duplicate trial")
        name = trial.estimator
        _require(name in ALIASES or name in OTHER, "unregistered method")
        key = ALIASES.get(name, name)
        seen.add(key)
        done = trial.status in ("verified", "reused")
        _require(done or (trial.status in ("failed", "deferred", "excluded", "partial")
                          and trial.reason.strip()), "missing failure or exclusion reason")
        _require(type(trial.settings) is int and trial.settings >= 0, "settings")
        if done:
            _require(trial.evidence and trial.evidence not in evidence, "receipt reused")
            evidence.add(trial.evidence)
            if name in ALIASES:
                _require(trial.features and all(x.strip() for x in trial.features)
                         and trial.settings >= 2, "untuned or unnamed inputs")
        if done or trial.calls:
            _require(isinstance(trial.split, Evidence), "missing training evidence")
            if trial.calls:
                trial.split.check(trial.calls[0].fit_end)
        calls = {}
        for c in trial.calls:
            _require(c.target in targets and c.target not in calls, "unmatched or duplicate call")
            d = utc(targets[c.target].deadline)
            _require(utc(c.fit_end) == utc(trial.calls[0].fit_end)
                     and utc(trial.split.validation_open) <= d <= utc(trial.split.validation_close)
                     and utc(c.as_of) <= d, "refit or late or overlapping evidence")
            _require(type(c.side) is bool and type(c.fallback) is bool, "invalid side or fallback")
            p = c.probability
            _require(p is None or (type(p) in (int, float) and isfinite(p) and 0 <= p <= 1),
                     "invalid probability")
            calls[c.target] = c
        report = methods[trial.uid] = dict(algorithm=key, status=trial.status,
                                           settings=trial.settings, features=trial.features,
                                           reason=trial.reason, panels={})
        rates, losses = [], []
        for cutoff in CUTOFFS:
            years = {y: _summary(panels[cutoff, y], calls) for y in held}
            report["panels"][cutoff] = years
            if not done or any(d["missing"] or not d["direct"] for d in years.values()):
                continue
            rate = _mean([Fraction(d["correct"], d["graded"]) for d in years.values()])
            b = [d["brier"] for d in years.values()]
            loss = _mean(b) if None not in b else None
            scores[cutoff].append((rate, loss, trial.uid))
            rates.append(rate)
            losses.append(loss)
        if len(rates) == len(CUTOFFS):
            scores["across"].append((_mean(rates), _mean(losses) if None not in losses else None,
                                     trial.uid))
            if name in ALIASES:
                counted.add(key)
    missing = REQUIRED - seen
    return dict(project=project, venue=venue, design=design, market=market,
                validation_source=price_sources(venue,2025)[0],
                target_sha256=fingerprint(sorted(targets)), trials=methods,
                rankings={k: _rank(scores[k]) for k in [*CUTOFFS, "across"]},
                counted=sorted(counted), distinct=len(counted), unreported=sorted(missing),
                unqualified=sorted(REQUIRED-counted),
                breadth_met=not missing and len(counted) >= SPEC["minimum_distinct"])


def contribution(project, venue, design, market, questions, full, without):
    """Paired lift when adding one constituent. Supply independently refit procedures."""
    questions = tuple(questions)
    result = audit(project, venue, design, market, questions, (full, without))
    left, right = ({c.target: c.side for c in t.calls} for t in (full, without))
    by_cutoff = {}
    for cutoff in CUTOFFS:
        if len(result["rankings"][cutoff]) < 2:
            by_cutoff[cutoff] = None
            continue
        years = {}
        for year in SPEC["held_season_start"][project]:
            pairs = [(left[q.target] == q.outcome, right[q.target] == q.outcome)
                     for q in questions if (q.season, q.cutoff) == (year, cutoff)]
            gain = pairs.count((True, False))
            loss = pairs.count((False, True))
            years[year] = dict(graded=len(pairs), both_right=pairs.count((True, True)),
                               both_wrong=pairs.count((False, False)), gain=gain, loss=loss,
                               delta_pp=100*(gain-loss)/len(pairs))
        by_cutoff[cutoff] = dict(years=years, delta_pp=_mean([v["delta_pp"] for v in years.values()]))
    return dict(panels=by_cutoff,
                across_delta_pp=_mean([v["delta_pp"] for v in by_cutoff.values()])
                if all(by_cutoff.values()) else None)
