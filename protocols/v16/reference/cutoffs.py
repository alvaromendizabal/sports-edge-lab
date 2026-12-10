"""Historical quote clocks for one already reconciled fixture and market.

The sport adapter authenticates each book, its sides, terms and scope. Supply
the instants covered by those books, including a proven reconstruction at its
as-of instant. Request timestamps and retrieval timestamps are not inputs.
"""

from bisect import bisect_left, bisect_right
from collections.abc import Iterable
from datetime import datetime, timedelta, timezone


def _utc(instant: datetime) -> datetime:
    if instant.utcoffset() is None:
        raise ValueError("cutoff selection requires timezone-aware instants")
    return instant.astimezone(timezone.utc)


def select_cutoffs(
    scheduled_start: datetime,
    schedule_known_at: datetime,
    usable_book_times: Iterable[datetime],
    *,
    verified_native_times: Iterable[datetime] = (),
) -> dict[str, datetime | None]:
    """Return UTC evidence instants or None for eight views and the T15 summary.

    A verified native time attests the actual book state at that instant. Menu
    completeness is a separate property. T15_PREFERRED returns exactly one
    instant for the fixture-market, using T15_EXACT first, then T15_BEFORE.
    """
    start = _utc(scheduled_start)
    known_at = _utc(schedule_known_at)
    times = sorted({_utc(instant) for instant in usable_book_times})
    native = {_utc(instant) for instant in verified_native_times}
    if not native.issubset(times):
        raise ValueError("every verified native time must have a usable book")

    def latest(deadline: datetime, *, strict: bool = False) -> datetime | None:
        if known_at > deadline:
            return None
        index = bisect_left(times, deadline) if strict else bisect_right(times, deadline)
        return times[index - 1] if index else None

    fifteen = start - timedelta(minutes=15)
    before = latest(fifteen, strict=True)
    exact = fifteen if known_at <= fifteen and fifteen in native else None
    return {
        "T5D": latest(start - timedelta(days=5)),
        "T1D": latest(start - timedelta(days=1)),
        "T1H": latest(start - timedelta(hours=1)),
        "T45M": latest(start - timedelta(minutes=45)),
        "T30M": latest(start - timedelta(minutes=30)),
        "T15_BEFORE": before,
        "T15_EXACT": exact,
        "T5M": latest(start - timedelta(minutes=5)),
        "T15_PREFERRED": exact if exact is not None else before,
    }
