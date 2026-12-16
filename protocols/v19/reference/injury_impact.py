"""Illustrative pregame assignment arithmetic for one team, role and decision.

Upstream adapters authenticate the roster, every input clock, training window,
units and source permissions. Run this module directly for a fictional example.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import json
from math import fsum, isclose, isfinite

from game_ledger import paired_counts
from janus import CUTOFFS, POLICY, utc


@dataclass(frozen=True)
class Role:
    player: str
    known: datetime          # latest availability of all ancestors of this row
    prior_end: datetime      # latest settled training / player history used
    normal: float            # healthy assignment volume
    talent: float            # pregame role prior per unit, any signed scale
    efficiency: float | None
    experience: float        # prior units in this assignment
    priority: float          # share weight for taking additional work
    matchup: float           # opponent-specific rate adjustment
    returning: bool


@dataclass(frozen=True)
class Scenario:
    known: datetime          # includes status estimates and all capacity limits
    probability: float
    caps: dict[str, float]   # explicit 0 when out
    continuity: float        # projected rate change relative to intact unit


def number(x, *, minimum=None):
    if type(x) not in (int, float) or not isfinite(x) or (minimum is not None and x < minimum):
        raise ValueError("Missing or invalid measurement")
    return x


def redistribute(players, free, available):
    """Allocate vacated volume by priority, respecting individual headroom."""
    added = {p.player: 0.0 for p in players}
    while free > 1e-9:
        active = [p for p in players if available[p.player] > 0 and p.priority > 0]
        if not active:
            break
        weight = fsum(p.priority for p in active)
        moved = 0.0
        for p in active:
            i = p.player
            v = min(available[i], free * (p.priority / weight))
            added[i] += v
            available[i] -= v
            moved += v
        if moved <= 0:
            break
        free -= moved
    return added, max(0.0, free)


def estimate(project, kickoff, cutoff, freeze, players, scenarios, prior_units):
    """Freeze is the earliest applicable quote, decision or lock time."""
    if project not in POLICY["projects"] or cutoff not in CUTOFFS:
        raise ValueError("Unknown competition or cutoff")
    deadline = min(utc(kickoff) - timedelta(minutes=CUTOFFS[cutoff]), utc(freeze))
    players, scenarios = tuple(players), tuple(scenarios)
    ids = {p.player for p in players}
    if not players or not all(isinstance(i, str) and i.strip() for i in ids) or len(ids) != len(players):
        raise ValueError("Incomplete or repeated player")
    if number(prior_units) <= 0:
        raise ValueError("Positive prior exposure required")
    rates = {}
    for p in players:
        if utc(p.known) > deadline or utc(p.prior_end) >= deadline or utc(p.prior_end) > utc(p.known):
            raise ValueError("Late history or release")
        for x in (p.normal, p.experience, p.priority):
            number(x, minimum=0)
        if type(p.returning) is not bool or (p.experience == 0) != (p.efficiency is None):
            raise ValueError("Missing status or inconsistent exposure")
        observed = number(p.efficiency) if p.experience else 0
        rates[p.player] = number(p.matchup) + (
            prior_units * number(p.talent) + p.experience * observed
        ) / (prior_units + p.experience)
    volume = fsum(p.normal for p in players)
    expected = fsum(p.normal * rates[p.player] for p in players)
    mass = fsum(number(s.probability, minimum=0) for s in scenarios)
    if not volume or not isclose(mass, 1, abs_tol=1e-10, rel_tol=0):
        raise ValueError("Need a full role and unit scenario mass")
    rows = []
    for s in scenarios:
        if utc(s.known) > deadline or set(s.caps) != ids or s.probability <= 0:
            raise ValueError("Missing, late or unsupported lineup scenario")
        kept = {p.player: min(p.normal, number(s.caps[p.player], minimum=0)) for p in players}
        vacant = volume - fsum(kept.values())
        extra, uncovered = redistribute(players, vacant, {i: s.caps[i] - kept[i] for i in ids})
        lost = expected - fsum(kept[i] * rates[i] for i in ids)
        recovered = fsum(extra[i] * rates[i] for i in ids)
        returns = fsum(extra[p.player] * rates[p.player] for p in players if p.returning)
        effect = number(s.continuity) * fsum(kept[i] + extra[i] for i in ids)
        rows.append(dict(lost=lost, recovered=recovered, returner_recovery=returns,
                         continuity_change=effect, vacated_units=vacant,
                         reassigned_units=fsum(extra.values()), uncovered_units=uncovered))
    mean = {key: fsum(s.probability * r[key] for s, r in zip(scenarios, rows)) for key in rows[0]}
    # Never silently score an uncovered assignment at replacement level or zero.
    net = None if any(r["uncovered_units"] > 1e-9 for r in rows) else (
        mean["recovered"] - mean["lost"] + mean["continuity_change"])
    effects = [r["recovered"] - r["lost"] + r["continuity_change"] for r in rows]
    return dict(deadline=deadline.isoformat(), healthy=expected, **mean, net_change=net,
                scenario_range=None if net is None else [min(effects), max(effects)],
                projected=None if net is None else expected + net,
                prior_only_players=sum(p.experience == 0 for p in players))


def paired_impact(full, without):
    """One audited held panel per market. Keys and clock checks come from game_ledger.audit."""
    if set(full) != {"spread", "total"} or full.keys() != without.keys():
        raise ValueError("Need separate spread and total decisions")
    result = {}
    for market, rows in full.items():
        counts = paired_counts(rows, without[market])
        n = counts["both_correct"] + counts["both_wrong"] + counts["left_only"] + counts["right_only"]
        a = counts["both_correct"] + counts["left_only"]
        b = counts["both_correct"] + counts["right_only"]
        result[market] = dict(matched=n, unpaired=counts["unpaired"], full_correct=a,
                              without_correct=b, gained=counts["left_only"], lost=counts["right_only"],
                              full_accuracy=a/n if n else None, without_accuracy=b/n if n else None,
                              delta_pp=100*(a-b)/n if n else None)
    return result


def example():
    t = datetime(2024, 9, 1, 12, tzinfo=timezone.utc)
    old = t - timedelta(days=7)
    players = [Role("starter", t, old, 10, 2, 2, 30, 1, 0, False),
               Role("reserve", t, old, 0, 1, 2, 10, 1, 0, True)]
    scenarios = [Scenario(t, 0.6, {"starter": 10, "reserve": 10}, 0),
                 Scenario(t, 0.4, {"starter": 0, "reserve": 10}, 0)]
    return estimate("nfl", t + timedelta(hours=1), "T1H", t, players, scenarios, 10)


if __name__ == "__main__":
    print(json.dumps(example(), indent=2, allow_nan=False))
