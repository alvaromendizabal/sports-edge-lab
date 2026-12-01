"""Exact V130 operational graphic; does not change saved forecast cards."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

from owner_status_v130 import validate
from render_v126_phone_cards import plt, text, box, save, WIDTH, HEIGHT, DPI, BG, INK, MUTED, MINT, AMBER


def render(status, output):
    validate(status)
    output.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(WIDTH/DPI, HEIGHT/DPI), dpi=DPI, facecolor=BG)
    text(fig, .960, 'SPORTS EDGE LAB / FBS', 16, MINT, True, 31)
    text(fig, .916, 'V130 ready', 32, INK, True, 27)
    text(fig, .859, 'Awaiting a verified return', 21, MINT, True, 35)
    text(fig, .812, 'December 1, 2026 Pacific. Saved forecasts retain November 30 input clocks.', 17, MUTED, width=36)
    box(fig, .727, .171)
    text(fig, .708, '146 software checks passed', 20, INK, True, 37)
    text(fig, .663, 'Private delivery hash verified', 18, MINT, True, 39)
    text(fig, .621, 'Native runtime check at launch. No new V130 results on this board.', 16.5, MUTED, width=38)
    box(fig, .517, .172)
    text(fig, .499, '2020–2025 training prepared', 19, MINT, True, 39)
    text(fig, .453, '4,774 training / 342 calibration', 17.5, INK, True, 40)
    text(fig, .410, 'Up to 168 base fits + 336 calibration components. Not completed-fit counts.', 16.5, MUTED, width=38)
    box(fig, .305, .123)
    text(fig, .287, '902 games stay visible', 20, INK, True, 39)
    text(fig, .243, '891 completed / 11 upcoming. Kalshi sides are YES or NO; gaps stay explicit.', 16.5, MUTED, width=39)
    text(fig, .151, '4–42 cores / USD 200 guard', 16, MINT, True, 39)
    text(fig, .115, 'No wall limit; CPU, memory and stall guards remain.', 14.5, MUTED, width=44)
    text(fig, .073, '2026 selection is exposed development.', 13.5, AMBER, width=46)
    text(fig, .041, 'Saved replay forecasts / no executable prices.', 12.5, MUTED, width=48)
    return save(fig, output, 'fbs_v130_execution_status.png', 'V130 ready; verified results still awaited',
        'December 1 Pacific operational status. V130 private delivery is hash verified and 146 software checks passed. '
        'Native runtime qualification runs at owner launch. Prepared training contains 4,774 games from 2020–2025 '
        'plus 342 late 2025 calibration games. The planned ceiling is 168 new base fits and 336 calibration components, '
        'not completed work. All 902 saved games remain visible: 891 completed and 11 upcoming. '
        'New V130 results are not incorporated. Saved forecasts retain November 30 input clocks and no executable price.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--status',type=Path,required=True);parser.add_argument('--output',type=Path)
    args=parser.parse_args();status=json.loads(args.status.read_text())
    status['graphics']=[render(status,args.output or args.status.parent/'graphics')]
    validate(status);args.status.write_text(json.dumps(status,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'PASS','operational_cards':1,'forecast_cards_changed':0}))
