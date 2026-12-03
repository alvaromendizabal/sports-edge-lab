"""Build the standalone NBA R13 selected-role report from its public projection.

This is presentation only: no fitting, provider retrieval, selection, or issue
timestamp creation. The rounded public projection is not a training dataset.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "docs/nba/current-r13/index.html"
TEMPLATE = Path(__file__).with_name("r13_current_board.template.html")


def rendered() -> str:
    projection = json.loads((TARGET.parent / "projection.json").read_text())
    packed = json.dumps(projection, ensure_ascii=False, separators=(",", ":"))
    packed = packed.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return TEMPLATE.read_text().replace("__R13_PUBLIC_DATA__", packed)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = rendered()
    if args.check:
        if not TARGET.is_file() or TARGET.read_text() != expected:
            raise SystemExit("NBA R13 standalone report is stale; run the builder")
        print("PASS: R13 public projection and standalone report agree")
    else:
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        TARGET.write_text(expected)


if __name__ == "__main__":
    main()
