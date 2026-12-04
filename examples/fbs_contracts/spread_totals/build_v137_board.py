"""Render the FBS V137 evidence dashboard from public, admitted display data.

This module neither fits models nor grades contracts. Saved forecast values and
their clocks stay attached to their original snapshot. Runtime readiness is a
separate public aggregate. No private owner report is accepted as input.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DEST = ROOT / 'docs/fbs/spread-totals/v137'
SAVED = DEST / 'board.json'


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False) + '\n').encode()


def require(condition, message):
    if not condition:
        raise ValueError('FBS V137 public board: ' + message)


def validate(status, data):
    require(status['schema'] == 'fbs.spread-totals.public-readiness.v137', 'release schema')
    require(status['owner'] == 'FBS', 'owner')
    require(data['schema'] == 'fbs.spread-totals.recovered-output-public.v137', 'admitted saved schema')
    require(hashlib.sha256(canonical(data)).hexdigest() == status['retained_snapshot']['public_data_sha256'], 'saved forecast snapshot changed')
    require(status['release']['owner_research_launched'] is False, 'owner launch is not a publication action')
    require(status['release']['new_v137_forecasts_published'] == 0, 'unexecuted predictions')
    require(status['campaign']['new_learned_meta_component_ceiling'] ==
            status['campaign']['new_learned_ensemble_ceiling'] +
            status['campaign']['new_probability_calibrator_ceiling'], 'typed fit ceilings')
    q = status['qualification']
    require(q['total_stages'] == len(q['stages']) == q['passed_stages'], 'qualification stage count')
    require(all(s['exit_code'] == 0 and not s['timed_out'] for s in q['stages']), 'failed qualification')
    require(not q['full_campaign_acceptance_claimed'], 'bounded qualification is not full campaign acceptance')
    require(len(data['games']) == data['population']['all_games'] == 902, 'complete manifest')
    require(len({g['game_id'] for g in data['games']}) == 902, 'unique game identities')
    require(all(g['home_conference'] and g['away_conference'] and g['venue'] for g in data['games']), 'complete admitted schedule labels')
    require(sum(g['completed'] for g in data['games']) == 891, 'completed population')
    require(data['selection']['2026_is_pristine_test'] is False, 'prior selection exposure')
    require(sum(g['upcoming_winner_probability_held'] for g in data['games']) == 11, 'all held winners retained')
    require(all(g['values']['win_probability'] is None for g in data['games'] if g['upcoming_winner_probability_held']), 'held winner probability exposed')
    require(sum(g['probability_fallback']['margin'] for g in data['games']) == 281, 'fallback population retained')
    for c in data['contracts']:
        if c['probability_qualified']:
            require(abs(c['p_yes'] + c['p_no'] - 1) <= 0.000002, 'probability complement')
            require(c['side'] in {'YES', 'NO'}, 'binary contract side')
        else:
            require(c['p_yes'] is None and c['p_no'] is None, 'unsupported contract probability')
    forbidden_keys = {'model_id', 'market_id', 'event_id', 'fit_identity', 'model_state_sha256',
                      'owner_relative_path', 'feature_names', 'ordered_raw_feature_names',
                      'raw_payload', 'api_key', 'access_token', 'password', 'credentials', 'recipe'}
    def walk(value):
        if isinstance(value, dict):
            require(not (set(value) & forbidden_keys), 'private source fields in projection')
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)
    walk(status)
    walk(data)
    text = canonical({'status': status, 'data': data}).decode()
    for pattern in [r'/home/', r's3://', r'AKIA[A-Z0-9]{16}', r'(?i)circa', r'(?i)' + 'j' + 'mac',
                    r'(?i)feature_names\"', r'(?i)candidate_grid\"', r'(?i)access_token']:
        require(not re.search(pattern, text), 'private or out-of-scope content: ' + pattern)


def build(status, data, graphics=None, science=None):
    validate(status, data)
    template = (HERE / 'v137_dashboard.html.in').read_text()
    payload = json.dumps({'release': status, 'saved': data, 'graphics': graphics, 'science': science}, separators=(',', ':'), ensure_ascii=False)
    payload = payload.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    require(template.count('/*__PUBLIC_DATA__*/null') == 1, 'single data seam')
    return template.replace('/*__PUBLIC_DATA__*/null', payload)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--status', type=Path, default=DEST / 'release-status.json')
    p.add_argument('--saved', type=Path, default=SAVED)
    p.add_argument('--output', type=Path, default=DEST / 'index.html')
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    graphics = json.loads((DEST / 'weekly-graphics.json').read_text())
    science_path = DEST / 'science-summary.json'
    science = json.loads(science_path.read_text()) if science_path.exists() else None
    result = build(json.loads(args.status.read_text()), json.loads(args.saved.read_text()), graphics, science)
    if args.check:
        require(args.output.read_text() == result, 'generated page is stale')
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result)
    print(json.dumps({'status': 'PASS', 'games': 902, 'new_forecasts': 0,
                      'saved_public_data_sha256': hashlib.sha256(canonical(json.loads(args.saved.read_text()))).hexdigest(), 'html_bytes': len(result.encode())}))


if __name__ == '__main__':
    main()
