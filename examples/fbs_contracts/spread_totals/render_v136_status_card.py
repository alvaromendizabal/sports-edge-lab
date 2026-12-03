"""Deterministic FBS release-status graphic; no game predictions are generated."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw
from build_v136_status_board import ROOT, validate
from render_v134_cards import BG, PANEL, INK, MUTED, MINT, AMBER, LINE, text


def render(status, saved, output):
    validate(status, saved)
    image = Image.new('RGB', (1290, 2796), BG)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1290, 18), fill=MINT)
    x, width = 75, 1140
    y = text(draw, 'SPORTS EDGE LAB / FBS', x, 60, width, 34, MINT, True)
    y = text(draw, 'SPREAD & TOTALS', x, y + 12, width, 66, INK, True)
    y = text(draw, 'DECEMBER 2, 2026 · V136', x, y + 8, width, 32, MUTED, True)
    y = text(draw, 'Launch package delivered', x, y + 48, width, 63, INK, True)
    y = text(draw, 'MAIN OWNER RUN PENDING', x, y + 18, width, 36, AMBER, True)
    y = text(draw, 'Native qualification, installation and remote backup await the owner command.',
        x, y + 22, width, 34, MUTED)
    y += 45
    for number, label in [('522', 'registered policy-job budget'), ('558', 'base-estimator fit budget'),
            ('1,044', 'calibration-component budget')]:
        draw.rounded_rectangle((x, y, 1215, y + 142), radius=18, fill=PANEL, outline=LINE, width=2)
        text(draw, number, x + 30, y + 28, 290, 62, MINT, True)
        text(draw, label, x + 360, y + 39, 745, 33, INK, False, maximum_y=y + 130)
        y += 161
    y = text(draw, 'Budgets are ceilings, not completed research.', x, y + 1, width, 30, AMBER)
    y = text(draw, 'Two separate research tracks', x, y + 42, width, 43, INK, True)
    y = text(draw, 'A · 2024/2025 validation; frozen 2026 comparison.', x, y + 16, width, 34, MUTED)
    y = text(draw, 'B · Explicitly exposed 2026 exploration.', x, y + 13, width, 34, MUTED)
    y = text(draw, '5,792 new opponent columns + up to 5,248 interaction candidates. Actual selected inputs await the run.',
        x, y + 29, width, 34, MUTED)
    y += 38
    draw.line((x, y, 1215, y), fill=LINE, width=3)
    y = text(draw, 'Saved game board preserved', x, y + 25, width, 44, INK, True)
    y = text(draw, 'FORECAST EXPORT · DEC 2, 8:58 AM PST', x, y + 13, width, 29, AMBER, True)
    y = text(draw, '902 observed games · 891 completed\n11 upcoming · 10 in the captured week', x, y + 17, width, 40, MINT, True)
    y = text(draw, 'Forecast values, held probabilities and the UCLA–Indiana identity gap remain unchanged.',
        x, y + 20, width, 33, MUTED)
    y = text(draw, 'Weather reports or advisories: 11/11 upcoming. Current displayed models: zero weather and availability inputs. New fitted use is pending.',
        x, y + 24, width, 33, MUTED)
    y += 34
    draw.line((x, y, 1215, y), fill=LINE, width=3)
    y = text(draw, 'Local engineering verified', x, y + 24, width, 42, INK, True)
    y = text(draw, '46 independent checks passed · self-test PASS', x, y + 15, width, 33, MINT, True)
    y = text(draw, 'Invented-data fixtures: 25 base fits + 16 calibrations. Zero new V136 owner fits or forecasts. No native qualification or sustained production throughput is claimed.',
        x, y + 18, width, 32, MUTED)
    y = text(draw, '4–42 safely available cores · USD 200 guard\nSpread & total accuracy target: 70%; unproven.',
        x, y + 26, width, 31, AMBER, False, maximum_y=2685)
    text(draw, 'Read the board for exact source clocks, sides and missing inputs.', x, 2705, width, 28, MUTED, False, maximum_y=2770)
    output = Path(output); output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, optimize=True)
    return {'file': output.name, 'width': 1290, 'height': 2796, 'bytes': output.stat().st_size,
        'sha256': hashlib.sha256(output.read_bytes()).hexdigest(), 'new_predictions': 0,
        'status_as_of_utc': status['status_as_of_utc'], 'forecast_as_of_utc': saved['snapshot']['as_of']}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--status', type=Path, default=ROOT / 'docs/fbs/spread-totals/v136/release-status.json')
    parser.add_argument('--saved', type=Path, default=ROOT / 'docs/fbs/spread-totals/v134/board.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'docs/fbs/spread-totals/v136/release-status.png')
    args = parser.parse_args()
    result = render(json.loads(args.status.read_text()), json.loads(args.saved.read_text()), args.output)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__': main()
