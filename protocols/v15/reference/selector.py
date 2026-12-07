"""Exact T−15 no-floor ranking over normalized, source-verified contract evidence.

The source adapter authenticates and decodes the native quotes, terms and menu.
This module enforces scope, exact ranking, evidence coverage and tie rules.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from fractions import Fraction
import re

COMPETITIONS = ("NFL", "FBS", "NBA", "NCAAM", "NCAAW")
MARKETS = ("spread", "total")
HALF = Fraction(1, 2)
UNKNOWN = (Fraction(0), Fraction(1), Fraction(0), Fraction(1))


def target_id(market, view):
    if market not in MARKETS or view not in ("certified", "observed"):
        raise ValueError("unsupported target")
    return f"V15_T15_{market.upper()}_MAXIMIN_{view.upper()}_R1"


def number(value):
    if type(value) not in (str, int, Decimal, Fraction):
        raise TypeError("use exact dollar fractions, exact decimals or strings")
    return Fraction(value)


def receipt(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ValueError("a verified source SHA-256 digest is required")
    return value


def utc(value):
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError("a timezone-aware timestamp is required")
    return value.astimezone(timezone.utc)


def canonical_ticker(value):
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError("missing or noncanonical native ticker")
    return value


@dataclass(frozen=True)
class Scope:
    competition: str
    fixture: str
    market: str
    scheduled_start: datetime
    schedule_known_at: datetime
    schedule_sha256: str

    def cutoff(self):
        if (self.competition not in COMPETITIONS or self.market not in MARKETS
                or not isinstance(self.fixture, str) or not self.fixture.strip()):
            raise ValueError("invalid fixture scope")
        receipt(self.schedule_sha256)
        result = utc(self.scheduled_start) - timedelta(seconds=900)
        if utc(self.schedule_known_at) > result:
            raise ValueError("schedule version learned after cutoff")
        return result


@dataclass(frozen=True)
class Menu:
    scope: Scope
    as_of: datetime
    tickers: tuple[str, ...]
    exhaustive: bool
    evidence: tuple[str, ...]


@dataclass(frozen=True)
class Observation:
    scope: Scope
    as_of: datetime
    ticker: str
    # Labels include the signed line for spread, or Over/Under and threshold.
    labels: tuple[str, str] | None = None
    terms_sha256: str | None = None
    # One price fact per record. Further corroborating records may be supplied.
    # bounds: YES low, YES high, NO low, NO high; all bounds include the cutoff.
    asks: tuple | None = None
    bounds: tuple | None = None
    absent_side: bool = False
    book_sha256: str | None = None


@dataclass(frozen=True)
class Offer:
    ticker: str
    labels: tuple[str, str]
    yes: Fraction
    no: Fraction
    terms_evidence: tuple[str, ...]
    quote_evidence: tuple[str, ...]

    @property
    def rank(self):
        return max(self.yes, self.no), min(self.yes, self.no), self.ticker

    @property
    def payouts(self):
        return 1 / self.yes, 1 / self.no

    @property
    def shorter_payout_side(self):
        return "YES" if self.yes > self.no else "NO"


@dataclass(frozen=True)
class Decision:
    target_id: str
    status: str
    choice: Offer | None
    blockers: tuple[str, ...]


@dataclass(frozen=True)
class Selections:
    certified: Decision
    observed: Decision
    ranked: tuple[Offer, ...]
    issues: tuple[str, ...]


def normalize(row):
    canonical_ticker(row.ticker)
    if row.labels is None:
        if row.terms_sha256 is not None:
            raise ValueError("term mapping missing")
    else:
        if (not isinstance(row.labels, (tuple, list)) or len(row.labels) != 2
                or any(not isinstance(v, str) or not v.strip() for v in row.labels)
                or row.labels[0] == row.labels[1]):
            raise ValueError("two distinct normalized settlement labels required")
        receipt(row.terms_sha256)
    if type(row.absent_side) is not bool:
        raise TypeError("invalid absent-side evidence flag")
    facts = (row.asks is not None) + (row.bounds is not None) + row.absent_side
    if facts > 1 or (facts == 0 and row.book_sha256 is not None):
        raise ValueError("use one native price fact per observation")
    if facts:
        receipt(row.book_sha256)
    asks = None
    if row.asks is not None:
        yes, no = map(number, row.asks)
        if not (0 < yes <= 1 and 0 < no <= 1 and yes + no >= 1):
            raise ValueError("invalid native paired asks")
        asks = yes, no
    bounds = None
    if row.bounds is not None:
        yl, yh, nl, nh = map(number, row.bounds)
        if not (0 <= yl <= yh <= 1 and 0 <= nl <= nh <= 1 and yh + nh >= 1):
            raise ValueError("invalid native quote bounds")
        bounds = yl, yh, nl, nh
    return asks, bounds


def combine(ticker, rows):
    labels, quotes, bounds = set(), set(), []
    term_sources, quote_sources = set(), set()
    absent = False
    for row in rows:
        asks, interval = normalize(row)
        if row.labels is not None:
            labels.add(tuple(row.labels))
            term_sources.add(row.terms_sha256)
        if asks is not None:
            quotes.add(asks)
            quote_sources.add(row.book_sha256)
        if interval is not None:
            bounds.append(interval)
        absent |= row.absent_side
    yl = max((b[0] for b in bounds), default=UNKNOWN[0])
    yh = min((b[1] for b in bounds), default=UNKNOWN[1])
    nl = max((b[2] for b in bounds), default=UNKNOWN[2])
    nh = min((b[3] for b in bounds), default=UNKNOWN[3])
    if (len(labels) > 1 or len(quotes) > 1 or (quotes and absent)
            or yl > yh or nl > nh or yh + nh < 1):
        return None, UNKNOWN, "conflicting native evidence"
    if absent:
        return None, None, None
    if quotes:
        yes, no = next(iter(quotes))
        if not (yl <= yes <= yh and nl <= no <= nh):
            return None, UNKNOWN, "exact quote conflicts with bounds"
        if labels:
            offer = Offer(ticker, next(iter(labels)), yes, no,
                          tuple(sorted(term_sources)), tuple(sorted(quote_sources)))
            return offer, None, None
        return None, (yes, yes, no, no), "unverified terms"
    return None, (yl, yh, nl, nh), "unverified pair"


def optimistic_rank(ticker, limits):
    yl, yh, nl, nh = limits
    # A noncrossed native binary satisfies y+n >= 1. At a tied first component
    # the other ask must therefore be at least 1 minus that component.
    worst = max(HALF, yl, nl, 1-yh, 1-nh)
    return worst, max(min(yl, nl), 1-worst), ticker


def select(menu, observations):
    cutoff = menu.scope.cutoff()
    if utc(menu.as_of) != cutoff:
        raise ValueError("menu as-of must equal the cutoff")
    if type(menu.exhaustive) is not bool or (menu.exhaustive and not menu.evidence):
        raise ValueError("certifying a roster requires source evidence")
    for item in menu.evidence:
        receipt(item)
    groups = {canonical_ticker(t): [] for t in menu.tickers}
    declared = set(groups)
    for row in observations:
        if row.scope != menu.scope or utc(row.as_of) != cutoff:
            raise ValueError("mixed game, competition, market, schedule or quote clock")
        groups.setdefault(canonical_ticker(row.ticker), []).append(row)

    offers, rivals, issues = [], [], []
    for ticker, records in groups.items():
        offer, limits, reason = combine(ticker, records)
        if offer:
            offers.append(offer)
        if limits is not None:
            rivals.append(optimistic_rank(ticker, limits))
        if reason:
            issues.append(f"{ticker} {reason}")

    ranked = tuple(sorted(offers, key=lambda o: o.rank))
    best = ranked[0] if ranked else None
    blockers = sorted(t for high, low, t in rivals if best is None or (high, low, t) < best.rank)
    observed = Decision(target_id(menu.scope.market, "observed"),
                        "selected" if best else "no verified pair observed", best, ())
    certified_id = target_id(menu.scope.market, "certified")
    extra = sorted(groups.keys() - declared)
    if not menu.exhaustive or extra:
        for ticker in extra:
            issues.append(f"{ticker} missing from supplied roster")
        certified = Decision(certified_id, "unresolved menu", None, tuple(sorted(set(extra + blockers))))
    elif blockers:
        certified = Decision(certified_id, "unresolved competitors", None, tuple(blockers))
    elif best:
        certified = Decision(certified_id, "selected", best, ())
    else:
        certified = Decision(certified_id, "proven no two-sided contract", None, ())
    return Selections(certified, observed, ranked, tuple(sorted(issues)))
