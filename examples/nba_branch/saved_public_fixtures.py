"""Pinned earlier source lanes remain regression fixtures after a newer issue."""
import gzip
import hashlib
import json
from pathlib import Path


def public_board(*, earlier=False):
    root = Path(__file__).resolve().parents[2] / "tracks/nba/current"
    data = json.loads((root / "board.json").read_text())
    if earlier and data.get("earlier_public_forecast_history"):
        identity = data["earlier_public_forecast_history"]
        raw = (root / identity["path"]).read_bytes()
        if len(raw) != identity["bytes"] or hashlib.sha256(raw).hexdigest() != identity["sha256"]:
            raise ValueError("earlier public fixture identity differs")
        data.update(json.loads(gzip.decompress(raw)))
    return data
