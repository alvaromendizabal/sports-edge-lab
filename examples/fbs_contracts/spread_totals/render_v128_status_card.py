"""Render one dated operational phone card; preserve all forecast cards."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from owner_status_v128 import clock, validate
from render_v126_phone_cards import plt, text, box, save, WIDTH, HEIGHT, DPI, BG, INK, MUTED, MINT, AMBER


def render(status, output):
    validate(status)
    output.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(WIDTH / DPI, HEIGHT / DPI), dpi=DPI, facecolor=BG)
    text(fig, .958, 'SPORTS EDGE LAB / FBS', 16, MINT, True, 31)
    text(fig, .916, 'Execution update', 30, INK, True, 26)
    text(fig, .858, 'V128 qualified + installed', 21, MINT, True, 35)
    text(fig, .817, 'Operational evidence. Saved game forecasts keep their earlier cutoff.', 17, MUTED, width=34)

    box(fig, .737, .169)
    text(fig, .720, 'V127: memory refusal', 20, AMBER, True, 35)
    text(fig, .674, '0 new fits / 0 calibrations', 19, INK, True, 36)
    text(fig, .630, '7 selected states reused. No new verified science return.', 17, MUTED, width=36)

    box(fig, .527, .183)
    text(fig, .510, 'V128 engineering passed', 20, MINT, True, 35)
    text(fig, .464, '6 native groups / 112 tests', 19, INK, True, 37)
    text(fig, .421, '14 tiny invented-data fits. Preparation: 0 owner runs.', 17, MUTED, width=35)

    box(fig, .303, .139)
    text(fig, .288, 'Prior science stays partial', 18, INK, True, 39)
    text(fig, .245, 'V126: at least 103 base fits + 206 calibration components.', 17, MUTED, width=37)

    text(fig, .131, '6h default / 23h max / USD 200', 15.5, MINT, True, 39)
    text(fig, .100, 'Four c7i sizes / up to 42 safe workers', 14.5, MUTED, width=42)
    text(fig, .065, clock(status['preparation']['installation_verified_at_utc']), 13, MUTED, width=45)
    text(fig, .039, 'No new forecast or live-price claim.', 13, AMBER, width=46)
    return save(fig, output, 'fbs_v128_execution_status.png',
        'V128 installed; V127 memory failure preserved',
        'Operational update dated November 30 Pacific. V127 stopped on memory admission with zero new fits, zero calibrations and seven selected states reused. V128 passed six native groups and 112 regression tests; 14 invented-data fits are engineering work, not owner research. Prior V126 work remains partial. Saved forecasts and stale price clocks are unchanged.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--status', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    status = json.loads(args.status.read_text())
    status['graphics'] = [render(status, args.output or args.status.parent / 'graphics')]
    validate(status)
    args.status.write_text(json.dumps(status, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'status': 'PASS', 'operational_cards': 1, 'forecast_cards_changed': 0}))
