"""Validate and render a separately admitted FBS selected-replay public report.

This renderer is display-only: no source acquisition, estimator calls, selection,
recalibration, new settlement, or threshold changes. Forecasts retain their clocks.
"""
from __future__ import annotations
import argparse
import base64
from collections import Counter, defaultdict
from datetime import datetime
import gzip
import hashlib
import html
import json
import math
from pathlib import Path
import re

SCHEMA = 'fbs.spread-totals.selected-replay-public.v134'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FORBIDDEN_KEYS = {'model_id', 'market_id', 'event_id', 'fit_identity', 'model_state_sha256',
    'owner_relative_path', 'fit_receipt', 'ordered_raw_feature_names', 'feature_names',
    'raw_payload', 'api_key', 'access_token', 'password', 'credentials', 'recipe', 'support', 'probabilities'}
FORBIDDEN_TEXT = re.compile(r's3://|arn:aws:|/home/|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY', re.I)
ROOT_KEYS = set('schema owner product snapshot population games contracts models objective_roles selection contract_coverage source_coverage weather_coverage availability_coverage saved_sportsbook_comparison primary_strike_policy execution provenance publication graphics'.split())


def require(value, reason):
    if not value:
        raise ValueError('V134 public report: ' + reason)


def finite(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def stamp(value):
    d = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    require(d.tzinfo is not None, 'timezone-aware clock required')
    return d


def privacy(value):
    if isinstance(value, dict):
        require(not (set(value) & FORBIDDEN_KEYS), 'private field names')
        for item in value.values():
            privacy(item)
    elif isinstance(value, list):
        for item in value:
            privacy(item)
    elif isinstance(value, str):
        require(not FORBIDDEN_TEXT.search(value), 'private text or location')


def validate(data):
    require(set(data) == ROOT_KEYS, 'root allowlist')
    require(data['schema'] == SCHEMA and data['owner'] == 'FBS' and data['product'] == 'Spread & Totals', 'owner schema')
    privacy(data)
    stamp(data['snapshot']['as_of'])
    require(data['snapshot']['new_model_fits'] == data['snapshot']['new_calibrator_fits'] == 0, 'saved replay fit counts')
    require(data['execution']['prepared_release'] == 'V134' and data['execution']['new_v134_owner_fits'] == 0,
        'preparation cannot claim a new V134 fitted result')
    require(data['selection']['2026_is_pristine_test'] is False, 'exposed selection qualification')
    require(data['selection']['native_accuracy_is_sportsbook_proxy'] is False, 'sportsbook is not native accuracy')
    require(data['publication']['snapshot_is_live'] is False and data['publication']['orders'] == 0, 'saved analytical report')
    games = data['games']
    ids = {g['game_id'] for g in games}
    require(len(ids) == len(games) == data['population']['all_games'], 'full manifest denominator')
    for field, actual in [('completed', sum(g['completed'] for g in games)),
                          ('upcoming', sum(not g['completed'] for g in games)),
                          ('current_week', sum(g['current_week'] for g in games))]:
        require(data['population'][field] == actual, field + ' denominator')
    models = {m['alias']: m for m in data['models']}
    require(len(models) == len(data['models']) and all(re.fullmatch(r'M\d{2,3}', a) for a in models), 'public model aliases')
    forecast_keys = {'margin_forecasts': 'expected_home_minus_away_margin',
                     'total_forecasts': 'expected_combined_total', 'winner_forecasts': 'predicted_winner'}
    for count, key in forecast_keys.items():
        actual = sum(g['values'].get(key) is not None for g in games)
        require(data['population'][count] == actual, count + ' full accounting')
    for game in games:
        values = game['values']
        if not game['orientation_matches_manifest']:
            require(not values and game['missing_inputs'], 'identity change must withhold inherited forecast')
        winner = values.get('predicted_winner')
        baseline = values.get('point_winner_baseline')
        if baseline is not None:
            margin = values.get('expected_home_minus_away_margin')
            require(finite(margin) and margin != 0 and baseline == (game['home'] if margin > 0 else game['away']),
                'point winner baseline follows the signed margin')
            require(values.get('point_winner_baseline_probability') is None, 'point winner baseline has no invented probability')
            require(values.get('point_winner_baseline_model') in models, 'point winner baseline model')
        if not game['completed'] and 'CURRENT_WINNER_FROM_HELD_MARGIN_MODEL_WITHHELD' in game['missing_inputs']:
            require(winner is None and values.get('win_probability') is None
                    and values.get('home_win_probability') is None,
                    'held current winner probability must remain withheld')
        if winner is not None:
            require(winner in (game['home'], game['away']), 'winner orientation')
            p, ph = values.get('win_probability'), values.get('home_win_probability')
            require(finite(p) and .5 - 1e-5 <= p <= 1, 'winner probability')
            if ph is not None:
                require(finite(ph) and 0 <= ph <= 1 and abs(p - (ph if winner == game['home'] else 1 - ph)) <= 2e-5, 'winner complement')
        for family in game.get('roles', {}).values():
            for identity in family.values():
                require(identity.get('model') is None or identity['model'] in models, 'game model alias')
        for field in ('expected_home_minus_away_margin', 'expected_combined_total'):
            if values.get(field) is None:
                require(game['missing_inputs'], 'missing forecast must have a reason')
        if game['completed']:
            require(game['home_score'] is not None and game['away_score'] is not None, 'completed game scores')
    rows = data['contracts']
    require(len({c['alias'] for c in rows}) == len(rows) == data['contract_coverage']['observed'], 'all native alternatives')
    require(sum(c['probability_qualified'] for c in rows) == data['contract_coverage']['qualified'], 'qualified native count')
    require(sum(c['game_id'] is None for c in rows) == data['contract_coverage']['unbound'], 'unbound ledger count')
    groups = defaultdict(list)
    primaries = Counter()
    for c in rows:
        require(c['game_id'] is None or c['game_id'] in ids, 'contract game identity')
        require(c['model'] is None or c['model'] in models, 'contract model alias')
        require(c['source'] == 'Kalshi' and c['side'] in ('YES', 'NO', None), 'binary native side')
        require(c['executable'] is False and c['net_return'] is None and c['best_return_side'] is None, 'unsupported current execution or return')
        require(c['settlement'].get('half_credit') in (False, None), 'native half-credit forbidden')
        if c['operator'] is not None:
            require(c['operator'] in ('GT', 'GE', 'LT', 'LE', '>', '>=', '<', '<='), 'native predicate')
            equality = 'NO' if c['operator'] in ('GT', 'LT', '>', '<') else 'YES'
            require(c['equality_settles'] == equality, 'exact native equality')
        if c['probability_qualified']:
            require(c['terms_verified'] and c['game_id'] in ids and c['side'] in ('YES', 'NO'), 'qualified terms/orientation')
            require(all(finite(p) and 0 <= p <= 1 for p in (c['p_yes'], c['p_no'])), 'finite native probabilities')
            require(abs(c['p_yes'] + c['p_no'] - 1) <= 2e-5, 'YES/NO complement')
            expected = c['p_yes'] if c['side'] == 'YES' else c['p_no']
            require(abs(c['side_probability'] - expected) <= 2e-5 and expected >= .5 - 1e-5, 'chosen-side probability')
            groups[(c['game_id'], c['market'], c['yes_team_side'], c['operator'], c['period'], c['overtime_included'], c['model'])].append(c)
        else:
            require(c['side'] is None and c['p_yes'] is None and c['p_no'] is None
                    and c.get('side_probability') is None,
                    'unqualified forecast cannot invent a side or probability')
        if c.get('point_baseline_side') is not None:
            require(c['terms_verified'] and c.get('point_baseline_comparison_checked') is True
                and c['point_baseline_side'] in ('YES', 'NO')
                and c.get('point_baseline_model') in models and finite(c.get('point_baseline_value')),
                'point baseline requires authenticated terms and a separate model')
            x, strike = c['point_baseline_value'], float(c['strike'])
            predicate = {'GT': x > strike, 'GE': x >= strike, 'LT': x < strike, 'LE': x <= strike,
                         '>': x > strike, '>=': x >= strike, '<': x < strike, '<=': x <= strike}[c['operator']]
            require(c['point_baseline_side'] == ('YES' if predicate else 'NO'), 'point baseline exact predicate')
        if c['primary'] and c['game_id'] is not None:
            primaries[(c['game_id'], c['market'])] += 1
    require(all(n <= 1 for n in primaries.values()), 'one preserved primary per game and market')
    for key, values in groups.items():
        values = sorted(values, key=lambda c: float(c['strike']))
        for a, b in zip(values, values[1:]):
            require((a['p_yes'] >= b['p_yes'] - 2e-5) if key[3] in ('GT', 'GE', '>', '>=') else (a['p_yes'] <= b['p_yes'] + 2e-5), 'comparable strike monotonicity')
    require(data['contract_coverage']['historical_contract_accuracy_claimed'] is False, 'no invented historical native score')
    require(data['weather_coverage']['any_forecast_or_advisory_games'] == sum(
        bool(g.get('weather', {}).get('qualified_forecast_available') or g.get('weather', {}).get('extended_advisory_available'))
        for g in games if not g['completed']), 'weather forecast/advisory full denominator')
    for image in data['graphics']:
        require(re.fullmatch(r'cards/fbs_saved_\d+\.png', image['file']) and image['game_id'] in ids, 'graphic path')
        require(image['new_forecast'] is False and image['width'] == 1290 and image['height'] == 2796, 'saved phone card')
    return data


def canonical(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


def build(data, asset_base=''):
    validate(data)
    require(not asset_base or re.fullmatch(
        r'https://raw\.githubusercontent\.com/alvaromendizabal/sports-edge-lab/[0-9a-f]{40}/docs/fbs/spread-totals/v134/',
        asset_base), 'phone-card asset base must pin the canonical public commit')
    raw = canonical(data)
    packed = base64.b64encode(gzip.compress(raw, compresslevel=9, mtime=0)).decode()
    template = (HERE / 'v134_board.html.in').read_text()
    return (template.replace('%%PUBLIC_GZIP%%', packed)
            .replace('%%PUBLIC_SHA256%%', hashlib.sha256(raw).hexdigest())
            .replace('%%PUBLIC_ASSET_BASE%%', json.dumps(asset_base)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--asset-base', default='', help='Immutable canonical GitHub path for hosted phone cards')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = json.loads(args.data.read_text())
    value = build(data, args.asset_base)
    out = args.output or args.data.with_name('index.html')
    if args.check:
        require(out.read_text() == value, 'deterministic page differs')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(value)
    print(json.dumps({'status': 'PASS', 'games': len(data['games']), 'contracts': len(data['contracts']),
        'new_fits': 0, 'new_forecasts': 0, 'public_json_sha256': hashlib.sha256(canonical(data)).hexdigest()}))


if __name__ == '__main__':
    main()
