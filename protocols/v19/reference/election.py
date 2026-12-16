"""Offline V19 caucus for one authenticated panel. Never reads production records."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from statistics import median
from types import MappingProxyType as frozen

from season_split import label
from janus import CUTOFFS, MARKETS, POLICY, VENUES, check_source


@dataclass(frozen=True)
class Candidate:
    id: str
    panel: tuple  # sport, venue, market, cutoff, design, basis
    family: str
    mask: int
    task: tuple  # configuration, target style, recency, policy index, in registered order
    calls: dict  # sealed validation question ID -> 0 or 1
    probabilities: dict | None = None  # comparable P(side 1) only
    control: bool = False


@dataclass(frozen=True)
class Election:
    panel: tuple
    roster: frozen  # family -> tuple of delegate IDs in validation order
    points: frozen
    excluded: frozen
    shared: tuple  # delegates sharing validation ballots across families
    validation_source: str


def _allocate(weights):
    """Exact capped proportional allocation with deterministic largest remainders."""
    points = dict.fromkeys(weights, 0)
    active = {f for f in weights if weights[f] > 0}
    left = min(10000, 2000 * len(active))
    while active and left:
        total = sum(weights[f] for f in active)
        shares = {f: left * weights[f] / total for f in active}
        capped = {f for f in active if shares[f] >= 2000}
        if capped:
            points.update(dict.fromkeys(capped, 2000))
            left -= 2000 * len(capped)
            active -= capped
            continue
        for f in active:
            points[f] = int(shares[f])
            left -= points[f]
        order = sorted(active, key=lambda f: (points[f] - shares[f], f))
        for f in order[:left]:
            points[f] += 1
        break
    return points


def _binary(x):
    return type(x) is int and x in (0, 1)


def elect(panel, validation, candidates, families, *, validation_source=None):
    """Input adapters seal comparable questions and register families before outcomes."""
    sport, venue, market, cutoff, design, basis = panel
    if (not isinstance(panel, tuple) or sport not in POLICY["projects"] or venue not in VENUES
            or market not in MARKETS or cutoff not in CUTOFFS or not design or not basis):
        raise ValueError("Invalid election panel")
    source = check_source(venue,2025,venue if validation_source is None else validation_source)
    year = label(sport, POLICY["season_split"]["validation"])
    if len(validation) != 1 or str(next(iter(validation))).replace("–", "-") != year:
        raise ValueError("Election requires the 2025 season only")
    truth = next(iter(validation.values()))
    if not truth or not all(map(_binary, truth.values())):
        raise ValueError("Empty or invalid validation panel")
    families = tuple(families)
    if not families or not all(families) or len(families) != len(set(families)):
        raise ValueError("Invalid family registry")
    groups = {f: defaultdict(list) for f in families}
    seen, excluded = set(), {}
    for c in candidates:
        if c.panel != panel or not c.id or c.id in seen:
            raise ValueError("Mixed panel or duplicate identity")
        seen.add(c.id)
        if c.control or c.family not in groups:
            excluded[c.id] = "control" if c.control else "unregistered"
            continue
        if c.calls.keys() != truth.keys() or not all(map(_binary, c.calls.values())):
            excluded[c.id] = "incomplete"
            continue
        hits = sum(c.calls[k] == y for k, y in truth.items())
        score = F(hits, len(truth))
        adjusted = F(hits + 50, len(truth) + 100)
        loss = None
        if c.probabilities is not None:
            p = {k: F(v) for k, v in c.probabilities.items()}
            if p.keys() != truth.keys() or any(not 0 <= v <= 1 for v in p.values()):
                raise ValueError("Invalid probability panel")
            loss = sum((p[k] - y)**2 for k, y in truth.items()) / len(truth)
        bits = int("".join(str(c.calls[k]) for k in truth), 2)
        groups[c.family][score].append((loss, c.mask, c.task, c.id, bits, adjusted))

    roster, weights, patterns = {}, {}, defaultdict(list)
    for family, scores in groups.items():
        seats, masks, ballots, rates = [], set(), [], []
        for score in sorted(scores, reverse=True):
            group = scores[score]
            compare = all(row[0] is not None for row in group)
            for _, mask, task, name, bits, adjusted in sorted(group, key=lambda r: r[0:4] if compare else r[1:4]):
                if len(seats) == 100:
                    excluded[name] = "after_cap"
                elif mask in masks:
                    excluded[name] = "repeated_mask"
                elif bits in ballots:
                    excluded[name] = "duplicate"
                elif any((bits ^ prior).bit_count() * 20 < len(truth) for prior in ballots):
                    excluded[name] = "near_duplicate"
                else:
                    seats.append(name)
                    masks.add(mask)
                    ballots.append(bits)
                    rates.append(adjusted)
                    patterns[bits].append(name)
        roster[family] = tuple(seats)
        rate = median(rates) if rates else F(0)
        weights[family] = max(F(0), rate - F(1, 2))
    shared = tuple(sorted(tuple(sorted(v)) for v in patterns.values() if len(v) > 1))
    return Election(panel, frozen(roster), frozen(_allocate(weights)), frozen(excluded), shared, source)


def tally(election, panel, ballots, *, replay_control=None):
    """Count one target after input and clock checks. None means an unsupported target.

    Supply replay_control only for an eligible binary replay with a predeclared,
    available control. The direct call stays empty on a tie or no votes.
    """
    if panel != election.panel or (replay_control is not None and not _binary(replay_control)):
        raise ValueError("Wrong panel or invalid replay control")
    if ballots is None:
        if replay_control is not None:
            raise ValueError("No fallback for an unsupported question")
        return {"status": "unsupported"}
    seats = {name for names in election.roster.values() for name in names}
    if ballots.keys() != seats or any(not _binary(v) and v not in ("missing", "late")
                                      for v in ballots.values()):
        raise ValueError("Require one side or explicit exclusion per delegate")
    votes = {rule: [0, 0] for rule in ("popular", "equal", "weighted")}
    families, strong = {}, 0
    for family, members in election.roster.items():
        counts = Counter(ballots[name] for name in members)
        cast = counts[0] + counts[1]
        state = "tied" if cast else "absent"
        for side in (0, 1):
            votes["popular"][side] += counts[side]
            if counts[side] * 2 > cast:
                state = "majority"
                votes["equal"][side] += 1
                votes["weighted"][side] += election.points[family]
                strong += cast * 10 >= len(members)
        families[family] = dict(status=state, negative=counts[0], positive=counts[1],
                                missing=counts["missing"], late=counts["late"], seats=len(members),
                                points=election.points[family])
    allocated, cast = sum(election.points.values()), sum(votes["weighted"])
    eligible = sum(votes["popular"])
    counts = Counter(ballots.values())
    result = dict(status="counted", families=families, seats=len(seats), eligible=eligible,
                  missing=counts["missing"], late=counts["late"], vacancies=100*len(families)-len(seats),
                  strong_families=strong, low_turnout=eligible*10 < len(seats) or strong < 5,
                  allocated=allocated, cast=cast, unallocated=10000-allocated, withheld=allocated-cast)
    for rule, (negative, positive) in votes.items():
        call = int(positive > negative) if positive != negative else None
        result[rule] = dict(positive=positive, negative=negative, call=call,
                            status="majority" if call is not None else "tie" if positive else "empty",
                            replay=call if call is not None else replay_control,
                            fallback=call is None and replay_control is not None)
    return result
