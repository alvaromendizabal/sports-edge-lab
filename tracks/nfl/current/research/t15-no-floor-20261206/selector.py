"""Select a single native binary contract from a verified, exhaustive T-900s menu."""
from fractions import Fraction

TARGETS = {"spread": "NFL_T15_SPREAD_MAXIMIN_NO_FLOOR_R1",
           "total": "NFL_T15_TOTAL_MAXIMIN_NO_FLOOR_R1"}


def select(pairs, bounds, menu_complete):
    """Inputs are native ask dollars (Fractions), keyed by unique canonical ticker.

    Bounds map all other possibly available contracts to inclusive
    (lower YES ask, upper YES ask, lower NO ask, upper NO ask).
    Unknown prices require (0,1,0,1). A proven absent side can be omitted.
    """
    if not menu_complete:
        return "unresolved menu", None, []
    if pairs.keys() & bounds.keys():
        raise ValueError("duplicate ticker in pairs and bounds")
    exact = []
    for ticker, (yes, no) in pairs.items():
        if not (0 < yes <= 1 and 0 < no <= 1 and yes + no >= 1):
            raise ValueError("invalid or crossed binary book")
        exact.append((max(yes, no), min(yes, no), ticker))
    best = min(exact, default=None)
    rivals = []
    for ticker, (ylo, yhi, nlo, nhi) in bounds.items():
        if not (0 <= ylo <= yhi <= 1 and 0 <= nlo <= nhi <= 1 and yhi+nhi >= 1):
            raise ValueError("inconsistent binary book bounds")
        worst = max(Fraction(1,2), ylo, nlo, 1-yhi, 1-nhi)
        optimistic = (worst, max(min(ylo,nlo), 1-worst), ticker)
        if best is None or optimistic < best:
            rivals.append(ticker)
    if rivals:
        return "unresolved quotes", None, sorted(rivals)
    return ("selected", best[2], []) if best else ("no two-sided contract", None, [])
