"""Pregame features from one authenticated two-sided, full-game quotation.

The adapter binds the event revision, full-game terms, venue, clock and both
sides to one snapshot. For native exchange data supply YES and NO from the
same ticker. For provider data use a single two-way market ID and snapshot.
Normalize each outcome to its team or total direction before calling. Never
synthesize the second quote. Keep these input identifiers in the audit ledger.
"""
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from math import isfinite


def _number(value):
    try:
        x = Decimal(str(value))
        if x.is_finite() and isfinite(float(x)):
            return x
    except (InvalidOperation, ValueError, OverflowError):
        pass
    raise ValueError("Expected a finite decimal")


def _seconds(value):
    if isinstance(value, str):
        value = datetime.fromisoformat(value)
    if isinstance(value, datetime):
        if value.utcoffset() is None:
            raise ValueError("Timezone required")
        delta = value.astimezone(timezone.utc) - datetime(1970, 1, 1, tzinfo=timezone.utc)
        return Decimal(delta.days * 86400 + delta.seconds) + Decimal(delta.microseconds)/1000000
    return _number(value)


def _pair(*, event_id, venue, market, source, ticker, opposite_ticker,
          observed, side, line, gross, opposite_gross, period="full_game",
          available_at=None):
    if any(not isinstance(i, str) or not i or i.strip() != i
           for i in (event_id, ticker, opposite_ticker)):
        raise ValueError("Missing or ambiguous event or contract ID")
    if source not in ("native", "provider") or period != "full_game":
        raise ValueError("Expected a full-game native or provider observation")
    venues = ("kalshi", "polymarket_us")
    if venue not in (venues if source == "native" else venues + ("draftkings", "fanduel")):
        raise ValueError("Unsupported venue or source")
    if ticker != opposite_ticker:
        raise ValueError("Both payouts must come from one contract or provider market")
    sides = {"winner": ("home", "away"), "spread": ("home", "away"),
             "total": ("over", "under")}
    if market not in sides or side not in sides[market]:
        raise ValueError("Invalid quotation orientation")
    x = Decimal(0) if line is None and market == "winner" else _number(line)
    if (market == "total" and x <= 0) or (market == "winner" and x != 0):
        raise ValueError("Invalid line")
    a, b = map(_number, (gross, opposite_gross))
    if min(float(a), float(b)) <= 1:
        raise ValueError("Require two actual decimal payouts greater than one")
    if side == sides[market][1]:
        a, b = b, a
        if market == "spread":
            x = -x
    t = _seconds(observed)
    known = t if available_at is None else _seconds(available_at)
    if known < t:
        raise ValueError("Availability precedes quotation")
    identity = event_id, venue, market, source, ticker, period
    return identity, t, known, x, a, b


def features(*, event_id, venue, market, source, ticker, opposite_ticker,
             observed, deadline, kickoff, side, line, gross, opposite_gross,
             period="full_game", previous=None, available_at=None):
    """Return numeric features only, with home or over as the positive side.

    Supply the first side's signed handicap, a positive game total, or None
    for winner. Payouts are gross decimal returns, including stake. Times are
    epoch seconds, aware datetimes, or offset-bearing ISO strings. The adapter
    must supply the first defensible availability when later than observed.
    Pass previous as an earlier pair with the same fields except deadline,
    kickoff and previous. Provider line moves require a stable market ID.
    A native strike change is a different question. Winner has no line.
    Gross and no-vig movement are comparable only at the same strike. The
    repriced fields track changes across a provider menu line change only.
    Missing history leaves both channels and same_strike unset.
    """
    key, t, known, x, a, b = _pair(event_id=event_id, venue=venue, market=market,
        source=source, ticker=ticker, opposite_ticker=opposite_ticker, observed=observed,
        side=side, line=line, gross=gross, opposite_gross=opposite_gross,
        period=period, available_at=available_at)
    d = _seconds(deadline)
    if not known <= d < _seconds(kickoff):
        raise ValueError("Require an available quote by a pregame deadline")
    p, q = 1/a, 1/b
    prob = p/(p+q)
    moves = dict(line_move=None, same_strike=None, positive_no_vig_move=None,
                 positive_gross_move=None, negative_gross_move=None,
                 repriced_positive_gross_move=None, repriced_negative_gross_move=None,
                 repriced_positive_no_vig_move=None, movement_seconds=None)
    if previous is not None:
        try:
            prior, t0, known0, x0, a0, b0 = _pair(**previous)
        except TypeError as exc:
            raise ValueError("Require one explicit earlier feature pair") from exc
        if prior != key or not (t0 < t and known0 <= known):
            raise ValueError("Earlier quote must precede and match the target")
        if source == "native" and x0 != x:
            raise ValueError("Native contract strike changed")
        moves.update(line_move=float(x-x0) if market != "winner" else None,
                     same_strike=x == x0, movement_seconds=float(t-t0))
        prefix = "" if x == x0 else "repriced_"
        moves[prefix + "positive_no_vig_move"] = float(prob - b0/(a0+b0))
        moves[prefix + "positive_gross_move"] = float(a-a0)
        moves[prefix + "negative_gross_move"] = float(b-b0)
    result = dict(line=None if market == "winner" else float(x),
                  home_line=float(x) if market=="spread" else None,
                  away_line=float(-x) if market=="spread" else None,
                  total_line=float(x) if market=="total" else None,
                  positive_gross=float(a), negative_gross=float(b),
                  positive_implied=float(p), negative_implied=float(q),
                  positive_no_vig=float(prob), negative_no_vig=float(q/(p+q)),
                  overround=float(p+q-1), age_seconds=float(d-t), **moves)
    if any(v is not None and not isfinite(v) for v in result.values()):
        raise ValueError("Numeric feature overflow")
    return result
