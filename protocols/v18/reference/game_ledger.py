"""Offline coverage audit. Start with official IDs, never with available picks.

One call covers one competition, season, schedule edition and evidence basis.
Upstream adapters must authenticate all of these and the question identifiers.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product
from janus import CUTOFFS, MARKETS, POLICY, VENUES, fingerprint


@dataclass(frozen=True)
class Panel:
    venue: str
    market: str
    cutoff: str
    design: str = "main"


@dataclass(frozen=True)
class Decision:
    game: str
    target: str | None   # sealed revision, line, clock, predicate and settlement
    status: str           # direct, fallback or gap
    correct: bool | None = None
    reason: str = ""      # primary exclusion or registered fallback reason


def base_panels():
    return tuple(Panel(*p) for p in product(VENUES, MARKETS, CUTOFFS))


def audit(project, finals, extra_panels, tables, *, allow_fallback=False):
    """Check a complete set of panels for one method, in any row order.

    tables yields (Panel, iterable[Decision]) once for each declared panel.
    Missing, duplicated and unrecognized items are errors. A known gap is valid.
    """
    ids = tuple(finals)
    if (project not in POLICY["projects"] or len(set(ids)) != len(ids)
            or any(not isinstance(i, str) or not i.strip() for i in ids)):
        raise ValueError("Invalid project or official fixture list")
    ids = set(ids)
    required = set(base_panels())
    for p in extra_panels:
        if (p in required or p.venue not in VENUES or p.market not in MARKETS
                or p.cutoff not in CUTOFFS or not p.design.strip()):
            raise ValueError("Invalid or repeated additional panel")
        required.add(p)
    report = {}
    for panel, rows in tables:
        if panel not in required:
            raise ValueError("Unregistered or repeated panel")
        required.remove(panel)
        seen, gaps, calls, targets = set(), Counter(), Counter(), []
        for r in rows:
            if r.game in seen or r.game not in ids:
                raise ValueError("Duplicate or foreign fixture")
            seen.add(r.game)
            if r.target is not None and (not isinstance(r.target, str) or not r.target.strip()):
                raise ValueError("Invalid target")
            targets.append((r.game, r.target))
            if r.status == "gap":
                if not r.reason.strip() or r.correct is not None:
                    raise ValueError("An exclusion needs a reason and no grade")
                gaps[r.reason] += 1
                continue
            if r.status not in ("direct", "fallback") or not r.target or type(r.correct) is not bool:
                raise ValueError("Invalid grade or absent verified target")
            if r.status == "fallback" and (not allow_fallback or not r.reason.strip()):
                raise ValueError("Fallback not admitted or unlabelled")
            calls[r.status] += 1
            calls["correct"] += int(r.correct)
        if seen != ids:
            raise ValueError("Missing official fixture")
        n = calls["direct"] + calls["fallback"]
        report[panel] = dict(finals=len(ids), graded=n, correct=calls["correct"],
                             direct=calls["direct"], fallback=calls["fallback"],
                             gaps=dict(gaps), target_digest=fingerprint(sorted(targets)),
                             all_finals_accuracy=calls["correct"]/len(ids) if ids else None,
                             accuracy=calls["correct"]/n if n else None)
    if required:
        raise ValueError("Missing entire panel")
    return report


def paired_counts(left, right):
    """Compare two audited ledgers within a single panel and timing basis."""
    def index(rows):
        out = {}
        for r in rows:
            if r.game in out:
                raise ValueError("Duplicate observation")
            out[r.game] = r
        return out
    a, b = index(left), index(right)
    if a.keys() != b.keys():
        raise ValueError("Fixture sets differ")
    counts = Counter()
    for game, x in a.items():
        y = b[game]
        if x.target != y.target:
            raise ValueError("Question changed")
        if x.status == "gap" or y.status == "gap":
            counts["unpaired"] += 1
        else:
            counts[("both_wrong", "right_only", "left_only", "both_correct")[2*int(x.correct)+int(y.correct)]] += 1
    return {k: counts[k] for k in ("both_correct","left_only","right_only","both_wrong","unpaired")}
