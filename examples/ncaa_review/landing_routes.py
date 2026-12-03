"""Explicit routes for the owner landing and byte-preserved historical review."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CURRENT_LANDING = ROOT / 'docs/ncaa/index.html'
LEGACY_LANDING = ROOT / 'docs/ncaa/previous-live-before-frontier-r01.html'


def historical_outputs(outputs):
    """Move only the old landing destination after historical decorators run."""
    result = dict(outputs)
    if CURRENT_LANDING in result:
        if LEGACY_LANDING in result:
            raise ValueError('Ambiguous historical landing destinations')
        result[LEGACY_LANDING] = result.pop(CURRENT_LANDING)
    return result


def original_browser_routes(source):
    """Restore only the two reviewed route literals for dated byte-pin checks.

    Every historical browser assertion remains covered by its original blob
    pin. The new route contract separately pins the exact two replacements.
    """
    archived = b'docs/ncaa/previous-live-before-frontier-r01.html'
    original = b'docs/ncaa/index.html'
    if source.count(archived) != 2 or original in source:
        raise ValueError('Unexpected historical browser route migration')
    return source.replace(archived, original)
