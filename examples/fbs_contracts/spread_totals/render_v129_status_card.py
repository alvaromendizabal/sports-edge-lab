"""Render a dated operational update without modifying saved forecast cards."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from owner_status_v129 import clock, validate
from render_v126_phone_cards import plt, text, box, save, WIDTH, HEIGHT, DPI, BG, INK, MUTED, MINT, AMBER


def render(status, output):
    validate(status)
    output.mkdir(parents=True, exist_ok=True)
    qualified = status['preparation']['status'] == 'QUALIFIED_AND_INSTALLED'
    title = 'V129 qualified + installed' if qualified else 'V129 in preparation'
    fig = plt.figure(figsize=(WIDTH / DPI, HEIGHT / DPI), dpi=DPI, facecolor=BG)
    text(fig, .960, 'SPORTS EDGE LAB / FBS', 16, MINT, True, 31)
    text(fig, .918, 'Execution update', 30, INK, True, 26)
    text(fig, .861, title, 22, MINT if qualified else AMBER, True, 35)
    text(fig, .816, 'December 1, 2026 Pacific. Saved game forecasts keep their earlier cutoff.', 17, MUTED, width=35)

    box(fig, .724, .173)
    text(fig, .706, 'V128: stopped before fitting', 20, AMBER, True, 37)
    text(fig, .660, '0 new fits / 0 calibrations', 19, INK, True, 36)
    text(fig, .615, '8m 04s. Metadata limit also blocked the final return.', 17, MUTED, width=36)

    box(fig, .512, .178)
    text(fig, .493, 'Next research: up to 28 fits', 20, MINT, True, 37)
    text(fig, .448, 'Weather × opponents: 14', 19, INK, True, 37)
    text(fig, .406, 'Availability: up to 14, only with adequate authentic coverage.', 17, MUTED, width=36)

    box(fig, .294, .130)
    text(fig, .277, 'Latest verified science: V125', 18, INK, True, 39)
    text(fig, .233, 'Prior V126 work preserved: at least 103 fits + 206 calibrations.', 16.5, MUTED, width=38)

    text(fig, .136, 'No wall limit / USD 200 guard', 15.5, MINT, True, 39)
    text(fig, .106, 'Four c7i sizes / up to 42 safe workers', 14.5, MUTED, width=42)
    text(fig, .072, 'Qualification + installation verified.' if qualified else 'Qualification + installation pending.', 14, INK if qualified else AMBER, width=43)
    text(fig, .041, 'Operational update. No new forecast or live price.', 12.5, MUTED, width=48)
    return save(fig, output, 'fbs_v129_execution_status.png', title + '; saved forecasts retained',
        'December 1 Pacific operational update. V128 exited 2 after eight minutes and four seconds, with zero new fits '
        'or calibrations. A metadata container limit blocked research and final return creation. '
        + ('V129 is qualified and installed.' if qualified else 'V129 qualification and installation remain pending.')
        + ' The next branch plans up to 14 weather-by-opponent and 14 source-qualified availability fits. '
        'No wall-time limit; the USD 200 compute guard remains. V125 remains the latest verified scientific return. '
        'Saved game predictions and source clocks are unchanged.')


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
