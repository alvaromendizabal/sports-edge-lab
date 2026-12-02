"""Deterministic phone graphics from admitted, rounded FBS public display data."""
from __future__ import annotations
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont

try:
    from .build_v134_board import validate, canonical
except ImportError:
    from build_v134_board import validate, canonical

FONT = Path('/usr/share/fonts/truetype/dejavu')
BG, PANEL, INK, MUTED, MINT, AMBER, LINE = '#08111f', '#111e30', '#f3f7fb', '#b8c6d7', '#a1ebcb', '#ffd18b', '#293b51'


def font(size, bold=False):
    return ImageFont.truetype(str(FONT / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')), size)


def pacific(value):
    if not value:
        return 'Clock unavailable'
    return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %-d, %-I:%M %p %Z')


def wrap(draw, text, f, width):
    lines = []
    for paragraph in str(text).split('\n'):
        line = ''
        for word in paragraph.split():
            trial = (line + ' ' + word).strip()
            if draw.textlength(trial, font=f) > width and line:
                lines.append(line)
                line = word
            else:
                line = trial
        if line:
            lines.append(line)
    return lines


def text(draw, value, x, y, width=1080, size=36, color=INK, bold=False, gap=9, maximum_y=None):
    f = font(size, bold)
    for line in wrap(draw, value, f, width):
        assert draw.textlength(line, font=f) <= width + 1, ('text width', line)
        if maximum_y is not None:
            assert y + size <= maximum_y, ('text vertical bound', str(value), y, maximum_y)
        draw.text((x, y), line, font=f, fill=color)
        y += size + gap
    return y


def number(value, n=1):
    return 'Unavailable' if value is None else f'{float(value):.{n}f}'


def render(data, output):
    validate(data)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    games = sorted((g for g in data['games'] if not g['completed']), key=lambda g: (g['kickoff_utc'], g['game_id']))
    models = {m['alias']: m for m in data['models']}
    cards = []
    base_data = {**data, 'graphics': []}
    binding = hashlib.sha256(canonical(base_data)).hexdigest()
    for i, game in enumerate(games, 1):
        g, v = game, game['values']
        image = Image.new('RGB', (1290, 2796), BG)
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, 1290, 18), fill=MINT)
        y = text(draw, 'SPORTS EDGE LAB / FBS', 70, 53, 1150, 34, MINT, True)
        y = text(draw, 'SPREAD & TOTALS', 70, y + 3, 1150, 56, INK, True)
        y = text(draw, 'SAVED RESEARCH · ' + pacific(data['snapshot']['as_of']), 70, y + 8, 1150, 30, AMBER, True)
        y = text(draw, 'Kickoff ' + pacific(g['kickoff_utc']), 70, y + 12, 1150, 33, MUTED)
        y = text(draw, g['away'] + ' at ' + g['home'], 70, y + 18, 1150, 62, INK, True)
        y += 22
        draw.rounded_rectangle((70, y, 1220, y + 210), radius=22, fill=PANEL, outline=LINE, width=2)
        yy = text(draw, 'PREDICTED WINNER' if v.get('predicted_winner') else 'POINT WINNER BASELINE' if v.get('point_winner_baseline') else 'PREDICTED WINNER', 100, y + 19, 1080, 31, MUTED, True)
        winner = v.get('predicted_winner')
        winner_held = 'CURRENT_WINNER_FROM_HELD_MARGIN_MODEL_WITHHELD' in g.get('missing_inputs', [])
        win_text = (str(winner) + '  ·  ' + number(100 * v['win_probability']) + '%' if winner else
                    v['point_winner_baseline'] if v.get('point_winner_baseline') else 'Probability withheld' if winner_held else 'Forecast unavailable')
        yy = text(draw, win_text, 100, yy + 6, 1080, 49, MINT if winner else AMBER, True)
        if not winner and v.get('expected_home_minus_away_margin') is None:
            winner_note = 'Current fixture has no authenticated saved forecast.'
        else:
            winner_note = 'Point-margin sign; winner probability withheld.' if winner_held else 'Separate winner calibration unverified.'
        text(draw, winner_note, 100, yy + 12, 1080, 29, MUTED, maximum_y=y + 202)
        y += 231
        draw.rounded_rectangle((70, y, 1220, y + 235), radius=22, fill=PANEL, outline=LINE, width=2)
        yy = text(draw, 'EXPECTED MARGIN / TOTAL', 100, y + 20, 1080, 31, MUTED, True)
        margin, total = v.get('expected_home_minus_away_margin'), v.get('expected_combined_total')
        label = f"{v.get('named_favorite')} by {abs(margin):.1f}" if margin is not None else 'Margin unavailable'
        yy = text(draw, label + '  ·  Total ' + number(total), 100, yy + 8, 1080, 44, INK, True)
        yy = text(draw, 'Home − away: ' + (f'{margin:+.2f}' if margin is not None else 'unavailable'), 100, yy + 9, 1080, 29, MUTED)
        if winner and margin is not None and winner != v.get('named_favorite'):
            text(draw, 'Independent winner and point models disagree.', 100, yy + 5, 1080, 28, AMBER, maximum_y=y + 230)
        y += 256
        for market in ('spread', 'total'):
            c = next((r for r in data['contracts'] if r['game_id'] == g['game_id'] and r['market'] == market and r['primary']), None)
            height = 450
            draw.rounded_rectangle((70, y, 1220, y + height), radius=22, fill=PANEL, outline=LINE, width=2)
            yy = text(draw, 'KALSHI ' + market.upper() + ' · EXACT OBSERVED CONTRACT', 100, y + 20, 1080, 29, MUTED, True)
            if c:
                if c['probability_qualified']:
                    side = c['side'] + '  ·  ' + number(100 * c['side_probability'], 2) + '%'
                    subtitle = c['model'] + ' · saved qualified probability'
                elif c.get('point_baseline_side') in ('YES', 'NO') and c.get('point_baseline_comparison_checked'):
                    side = 'POINT BASELINE: ' + c['point_baseline_side']
                    subtitle = str(c.get('point_baseline_model') or 'Point model') + ' · no qualified side probability'
                else:
                    side, subtitle = 'SIDE UNAVAILABLE', 'Current model probability is not qualified'
                yy = text(draw, side, 100, yy + 10, 1080, 48, MINT if c['probability_qualified'] else AMBER, True)
                yy = text(draw, c.get('proposition') or 'Exact proposition unavailable', 100, yy + 13, 1080, 35)
                yy = text(draw, f"Strike {c.get('strike')} · exact equality: {c.get('equality_settles')}", 100, yy + 12, 1080, 28, MUTED)
                yy = text(draw, subtitle, 100, yy + 8, 1080, 28, MUTED)
                assert yy < y + height - 12, (g['game_id'], market, yy, y + height)
            else:
                yy = text(draw, 'No observed primary contract', 100, yy + 18, 1080, 44, AMBER, True)
                text(draw, 'The game remains visible. A native proposition and strike are required to choose YES or NO.', 100, yy + 18, 1080, 35, INK, maximum_y=y + height - 16)
            y += height + 20
        y = text(draw, 'CURRENT EXECUTABLE PRICE / NET RETURN: UNVERIFIED', 70, y + 2, 1150, 28, AMBER, True)
        clocks = sorted({r.get('information_as_of') for role in g.get('roles', {}).values() for r in role.values() if r.get('information_as_of')})
        y = text(draw, 'Model inputs: ' + ('; '.join(pacific(c) for c in clocks) if clocks else 'unavailable'), 70, y + 10, 1150, 29, MUTED)
        y = text(draw, 'Model selection: ' + pacific(data['snapshot'].get('selection_cutoff_utc')), 70, y + 8, 1150, 29, MUTED)
        y = text(draw, 'Market capture: ' + pacific(data['contract_coverage'].get('source_capture_as_of')), 70, y + 8, 1150, 29, MUTED)
        w = g.get('weather', {})
        weather_label = w.get('display_label') or w.get('coverage_status') or w.get('weather_status') or 'Source unverified'
        y = text(draw, 'Weather: ' + weather_label.replace('_', ' ').lower(), 70, y + 10, 1150, 29, MINT)
        y = text(draw, 'Weather source as of: ' + pacific(w.get('source_reporting_as_of')), 70, y + 8, 1150, 29, MUTED)
        y = text(draw, 'Weather source refresh does not refit the saved forecast.', 70, y + 7, 1150, 28, MUTED)
        if margin is None or total is None:
            y = text(draw, 'Current game identity lacks an authenticated saved forecast. No reversed or substituted prediction.', 70, y + 8, 1150, 28, AMBER)
        elif winner_held:
            y = text(draw, 'Winner probability withheld from the held model. Separate point forecasts and authenticated contract baselines remain visible.', 70, y + 8, 1150, 28, AMBER)
        else:
            y = text(draw, 'Independent model roles. Exposed 2026 research; no new fit or current quote implied.', 70, y + 8, 1150, 28, MUTED)
        assert y < 2710, (g['game_id'], 'card content overlaps footer', y)
        draw.line((70, 2718, 1220, 2718), fill=LINE, width=2)
        draw.text((70, 2735), f'FBS · V134 REPORTING / {i:02d} OF {len(games):02d}', font=font(28, True), fill=MUTED)
        filename = 'fbs_saved_' + g['game_id'] + '.png'
        image.save(output / filename, optimize=True)
        body = (output / filename).read_bytes()
        cards.append({'game_id': g['game_id'], 'file': 'cards/' + filename, 'width': 1290, 'height': 2796,
            'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest(), 'new_forecast': False,
            'last_content_y': y, 'public_science_sha256': binding})
    manifest = {'schema': 'fbs.v134.saved-public-phone-cards.v1', 'source_without_graphics_sha256': binding,
        'cards': cards, 'upcoming_games': len(cards), 'new_fits': 0, 'new_forecasts': 0}
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    return cards


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--data', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--attach-index', action='store_true')
    args = p.parse_args()
    data = json.loads(args.data.read_text())
    cards = render(data, args.output)
    if args.attach_index:
        data['graphics'] = cards
        validate(data)
        args.data.write_bytes(canonical(data))
    print(json.dumps({'status': 'RENDERED', 'cards': len(cards), 'max_content_y': max(r['last_content_y'] for r in cards),
        'bytes': sum(r['bytes'] for r in cards), 'new_fits': 0, 'new_forecasts': 0}))


if __name__ == '__main__':
    main()
