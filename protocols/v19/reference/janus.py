"""V19 reference contracts. Only feed authenticated, normalized observations."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from typing import Iterable

POLICY = json.loads((Path(__file__).resolve().parents[1] / "contracts/policy.json").read_text())
CUTOFFS = {t["key"]: t["minutes"] for t in POLICY["cutoffs"]}
VENUES = tuple(POLICY["venues"])
MARKETS = tuple(POLICY["markets"])


def price_sources(venue: str, season: int):
    """Return the permitted source IDs for the primary recipe in this season.

    Additional training comparisons, including pooled books, have their own
    registered source sets. They share the primary validation and test routes.
    """
    if venue not in VENUES or type(season) is not int:
        raise ValueError("Unknown target venue or season")
    split, rules = POLICY["season_split"], POLICY["selection"]
    if season in split["train"]:
        return tuple(rules["training_sources_by_venue"][venue])
    for stage in ("validation", "test"):
        if season == split[stage]:
            return (rules[stage + "_source_by_venue"][venue],)
    raise ValueError("Season outside frozen split")


def check_source(venue: str, season: int, source: str):
    if source not in price_sources(venue, season):
        raise ValueError("Quote source does not match the venue and season")
    return source


def pooled_weights(rows):
    """One unit per game in a single training market and cutoff.

    Supply (game, book) pairs for eligible offers only. No new offer is created.
    """
    rows = list(rows)
    if len(rows) != len(set(rows)):
        raise ValueError("Duplicate game and book")
    counts = {}
    for game, book in rows:
        if not game or book not in POLICY["books"]:
            raise ValueError("Expected a stable game ID and regular sportsbook")
        counts[game] = counts.get(game, 0) + 1
    return {(game, book): Fraction(1, counts[game]) for game, book in rows}


def utc(t: datetime) -> datetime:
    if t.utcoffset() is None:
        raise ValueError("Timezone required")
    return t.astimezone(timezone.utc)


def census(project: str, fixture_ids: Iterable[str]):
    """Input must already bind season and active schedule revision."""
    ids = tuple(fixture_ids)
    if project not in POLICY["projects"] or len(ids) != len(set(ids)) or not all(ids):
        raise ValueError("Unknown competition or duplicate/empty fixture")
    return product([project], ids, CUTOFFS, MARKETS, VENUES)


def fingerprint(rows) -> str:
    return sha256(json.dumps(rows, sort_keys=True, allow_nan=False,
                             separators=(",", ":")).encode()).hexdigest()


def target_sha256(row) -> str:
    """Seal a normalized target or gap independently of outcomes and calls.

    The source adapter authenticates terms and evidence, normalizes UTC and
    exact decimal strings, and supplies None for every unknown field. A digest
    binds the evidence. It does not certify eligibility.
    """
    rules = POLICY["target_construction"]
    fields = rules["key"] + rules["seal"]
    if any(name not in row for name in fields):
        raise ValueError("Missing target fields. Use explicit nulls for unknown evidence")
    if (any(row[name] in (None, "") for name in rules["key"])
            or row["competition"] not in POLICY["projects"] or row["venue"] not in VENUES
            or row["market"] not in MARKETS or row["cutoff"] not in CUTOFFS):
        raise ValueError("Incomplete or foreign target key")
    if not row["evidence_scope"]:
        raise ValueError("Specify the evidence basis, including for gaps")
    if not row["gap_reason"]:
        if any(row[name] in (None, "") for name in (
                "positive_side", "negative_side", "positive_gross", "negative_gross",
                "observation_utc", "settlement_predicate", "receipt_sha256")):
            raise ValueError("Incomplete pair requires a gap reason")
        if row["market"] != "winner" and row["signed_line"] in (None, ""):
            raise ValueError("Missing line on a spread or total")
    return fingerprint([(name,row[name]) for name in fields])


@dataclass(frozen=True)
class Offer:
    # A sport adapter has already checked the native two-sided predicate.
    snapshot: str
    contract: str
    gross_a: str
    gross_b: str
    main: bool = True

    def payouts(self):
        amounts = Decimal(self.gross_a), Decimal(self.gross_b)
        if not self.contract or not self.snapshot or any(
                not x.is_finite() or x <= 1 for x in amounts):
            raise ValueError("Invalid two-sided offer")
        return amounts


def target(venue: str, market: str, menu: Iterable[Offer], *, alternate=False):
    """One prevalidated snapshot for one game, market, product and design."""
    if venue not in VENUES or market not in MARKETS:
        raise ValueError("Unsupported product or question")
    offers = list(menu)
    if len({x.snapshot for x in offers}) > 1:
        raise ValueError("Mixed observations")
    if len({x.contract for x in offers}) != len(offers):
        raise ValueError("Duplicate or conflicting contract")
    if market == "winner" and len(offers) > 1:
        raise ValueError("Bind the registered winner predicate first")
    if venue in POLICY["books"] and not alternate:
        offers = [x for x in offers if x.main]
        if len(offers) > 1:
            raise ValueError("Ambiguous designated main line")
    def line_key(x):
        p = x.payouts()
        return -min(p), -max(p), x.contract
    return min(offers, key=line_key, default=None)


def control(offer: Offer, first: str, second: str, tie: str) -> str:
    """Pass the registered tie side for this normalized predicate."""
    if not first or not second or first == second or tie not in (first, second):
        raise ValueError("Unregistered orientation")
    a, b = offer.payouts()
    return tie if a == b else (first if a < b else second)


def no_vig(payouts):
    ds = tuple(map(Decimal, payouts))
    if len(ds) < 2 or any(not d.is_finite() or d <= 1 for d in ds):
        raise ValueError("Need a complete outcome set")
    q = [1 / Fraction(d) for d in ds]
    total = sum(q)
    return tuple(Decimal(x.numerator) / Decimal(x.denominator) for x in (y / total for y in q))


@dataclass(frozen=True)
class Snapshot:
    when: datetime
    identity: str
    preference: int = 0  # smaller is better under the source policy
    withdrawn: datetime | None = None


def clocks(start, known, samples, *, stop=None):
    """Seal one fixture-revision, venue, design and question. No outcomes."""
    start, known = utc(start), utc(known)
    end = min(start, utc(stop)) if stop is not None else start
    seen = {}
    for s in samples:
        t = utc(s.when)
        off = utc(s.withdrawn) if s.withdrawn is not None else None
        if not s.identity or (off is not None and off <= t):
            raise ValueError("Invalid state or withdrawal")
        if t >= end or t < known:
            continue
        k = t, s.preference
        if k in seen and seen[k] != s:
            raise ValueError("Conflicting simultaneous evidence")
        seen[k] = s
    out = {}
    for code, duration in CUTOFFS.items():
        d = start - timedelta(minutes=duration)
        possible = [(t, pref, s) for (t, pref), s in seen.items()
                    if known <= d < end and (s.withdrawn is None or utc(s.withdrawn) > d)]
        def choose(pairs):
            v = min(pairs, key=lambda x: (abs(x[0] - d), x[0], x[1]), default=None)
            if v is None:
                return None
            return {"snapshot": v[2].identity, "time": v[0],
                    "offset_seconds": (v[0] - d).total_seconds()}
        closest = choose(possible)
        decision = choose(p for p in possible if p[0] <= d)
        next_pair = choose(p for p in possible if p[0] > d)
        window = POLICY["snapshots"]["preferred_distance_seconds"][code]
        for candidate in (closest, decision, next_pair):
            if candidate is not None:
                candidate["within_window"] = abs(candidate["offset_seconds"]) <= window
                candidate["seconds_to_start"] = (start - candidate["time"]).total_seconds()
        out[code] = {"deadline": d, "closest": closest, "decision": decision,
                     "later_pregame": next_pair}
    return out


def issue_state(*, now, deadline, start, freeze, known, quote, feature,
                calculated, issued, original, verified, replay=False):
    """Flags must come from an independent receipt check, never a countdown."""
    if replay:
        return "replay"
    now, deadline, start = map(utc, (now, deadline, start))
    if now < deadline and now < start:
        return "preview"
    required = (freeze, known, quote, feature, calculated, issued)
    if not original or not verified or any(x is None for x in required):
        return "unverified"
    a, b, c, f, g, i = map(utc, required)
    if b <= c and max(a, b, c, f) <= g <= i <= deadline < start:
        return "verified"
    return "unverified"


def check_aligned(reference, rows):
    if not reference or set(reference) != set(rows):
        raise ValueError("Missing, extra or changed target keys")
    if any(type(v) is not int or v not in (0, 1) for v in rows.values()):
        raise ValueError("Expected forced binary decisions")


def paired(truth, decisions, benchmark):
    """Keys include the target and question seal. Exclusions live in the census."""
    for r in (truth, decisions, benchmark):
        check_aligned(truth, r)
    ids = sorted(truth)
    a = [decisions[k] == truth[k] for k in ids]
    b = [benchmark[k] == truth[k] for k in ids]
    cells = [sum((x, y) == p for x, y in zip(a, b)) for p in
             [(True, True), (True, False), (False, True), (False, False)]]
    return dict(graded=len(ids), correct=sum(a), control=sum(b),
                both_right=cells[0], model_only=cells[1], control_only=cells[2],
                both_wrong=cells[3], cohort=fingerprint(ids),
                needed=max(0, (3 * len(ids) + 3) // 4 - sum(a)))


def top_five(truth, policies, probabilities=None, *, season_start, venue, validation_source):
    """Select display roles on one audited season of matched questions."""
    if type(season_start) is not int or season_start != POLICY["selection"]["rank_season"]:
        raise ValueError("Select on 2025 only")
    check_source(venue, season_start, validation_source)
    check_aligned(truth, truth)
    ids = sorted(truth)
    groups, incomplete = {}, []
    for name, answers in policies.items():
        if set(answers) != set(ids):
            incomplete.append(name)
            continue
        check_aligned(truth, answers)
        bits = tuple(answers[k] for k in ids)
        n = sum(answers[k] == truth[k] for k in ids)
        prob = (probabilities or {}).get(name)
        brier = None
        if prob is not None:
            if set(prob) != set(ids) or not all(0 <= prob[k] <= 1 for k in ids):
                raise ValueError("Invalid probability rows")
            brier = sum((prob[k]-truth[k])**2 for k in ids) / len(ids)
        groups.setdefault(n, []).append((name, bits, brier))
    roles, patterns, equivalent = [], {}, {}
    for n, group in sorted(groups.items(), reverse=True):
        fair = all(row[2] is not None for row in group)
        for name, bits, _ in sorted(group, key=lambda t: (t[2] if fair else 0, t[0])):
            if bits in patterns:
                equivalent[name] = patterns[bits]
                continue
            patterns[bits] = name
            if len(roles) < 5:
                roles.append(dict(rank=len(roles)+1, policy=name, correct=n,
                                  graded=len(ids), ballot=fingerprint(bits)))
    return dict(venue=venue, validation_source=validation_source,
                roles=roles, shortfall=5-len(roles), incomplete=sorted(incomplete),
                equivalent=equivalent, cohort=fingerprint(ids))
