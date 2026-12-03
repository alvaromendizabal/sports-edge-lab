"""Explicit field projection from authenticated owner evidence to public display.

Private source files are an input only. This projection publishes rounded outputs,
public game identities, source clocks and aggregate evidence, never model recipes,
feature names, state contents, source paths or raw provider payloads.
"""
from __future__ import annotations
import argparse
from copy import deepcopy
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from build_v137_board import ROOT, DEST, canonical, require

SOURCE_SHA = '0a8659513dde06cf908529733842e71b1dd7f168f6cc901dd70fba9d949fce6f'
OLD_PUBLIC_SHA = '490d69643eaa4a7d969c44ea10d75bc6c20f1315a8fc88190c1a7549a57298ac'
LABELS_SHA = '687d7e7435eba426cf28780a05f94a43bb3e99d9bee5b0d4b32b23fc37f03ff7'


def rounded(value, decimals=6):
    if value is None or isinstance(value, (str, bool)):
        return value
    if isinstance(value, (int, float)):
        return round(value, decimals)
    if isinstance(value, list):
        return [rounded(v, decimals) for v in value]
    raise TypeError('Only declared scalar or list display values may be rounded')


def selected(d, keys):
    return {k: rounded(d.get(k)) for k in keys.split()}


def project(source, old, labels):
    require(hashlib.sha256(canonical(old)).hexdigest() == OLD_PUBLIC_SHA, 'inherited metric authority')
    require(len(source['games']) == 902 and len(source['native_contracts']) == 711, 'source population')
    require(labels['resolved_games'] == labels['full_game_manifest_n'] == 902, 'schedule display coverage')
    label_by_game = {str(g['game_id']): g for g in labels['games']}
    require(len(label_by_game) == 902, 'unique schedule identities')
    alias = {c['market_id']: f'C{i:04d}' for i, c in enumerate(source['native_contracts'], 1)}
    held = {str(g['game_id']) for g in source['board_metadata']['current_probability_support']['held_game_targets']
            if g['target'] == 'margin' and not g['current_probability_supported']}
    require(len(held) == 11, 'held winner population')
    as_of = source['source_board_as_of']
    capture = datetime.fromisoformat(as_of.replace('Z', '+00:00')).astimezone(ZoneInfo('America/Los_Angeles'))
    start = (capture - timedelta(days=capture.weekday())).date()
    games = []
    for g in source['games']:
        schedule = g['schedule_and_results']
        label = label_by_game[str(g['game_id'])]
        require(label['home_team'] == g['home_team'] and label['away_team'] == g['away_team'], 'schedule display ordered-team join')
        require(label['exact_original_row_and_ordered_teams_verified'] and not label['manifest_kickoff_changed'], 'schedule display integrity')
        require(schedule['game_id'] == g['game_id'], 'schedule identity')
        require(schedule['home_team'] == g['home_team'] and schedule['away_team'] == g['away_team'], 'ordered team identity')
        kickoff = datetime.fromisoformat(g['kickoff_utc'].replace('Z', '+00:00')).astimezone(ZoneInfo('America/Los_Angeles'))
        hide_winner = str(g['game_id']) in held
        value_keys = ('expected_home_minus_away_margin expected_combined_total forecast_evidence_class '
                      'home_win_probability margin_prediction_interval_80 named_favorite predicted_winner '
                      'point_center_selection_objective prediction_interval_model_role '
                      'probability_distribution_expected_combined_total probability_distribution_expected_home_minus_away_margin '
                      'probability_selection_objective total_prediction_interval_80 win_probability '
                      'win_probability_calibration_status winner_probability_role')
        values = selected(g, value_keys)
        values['originally_issued_historical_forecast_claimed'] = False
        values['point_winner_baseline'] = g['home_team'] if g['expected_home_minus_away_margin'] >= 0 else g['away_team']
        values['point_winner_baseline_model'] = 'M02'
        if hide_winner:
            for k in ['home_win_probability', 'win_probability', 'predicted_winner', 'margin_prediction_interval_80',
                      'probability_distribution_expected_home_minus_away_margin']:
                values[k] = None
            values['win_probability_calibration_status'] = 'HELD_MARGIN_MODEL; CURRENT_WINNER_PROBABILITY_WITHHELD'
        roles = {}
        for role in ['point_model_identities', 'probability_model_identities']:
            roles[role] = {}
            for target in ['margin', 'total']:
                raw = g[role][target]
                model = ('M02' if target == 'margin' else 'M04') if role.startswith('point') else ('M01' if target == 'margin' else 'M03')
                row = selected(raw, 'effective_input_cutoff_utc horizon_minutes information_as_of objective')
                row['model'] = model
                roles[role][target] = row
        games.append({
            'game_id': str(g['game_id']), 'home': g['home_team'], 'away': g['away_team'],
            'kickoff_utc': g['kickoff_utc'], 'completed': g['completed'], 'season': g['season'],
            'season_type': schedule['season_type'], 'week': schedule['week'],
            'home_classification': schedule['home_classification'], 'away_classification': schedule['away_classification'],
            'current_week': start <= kickoff.date() < start + timedelta(days=7),
            'home_score': schedule['home_points'], 'away_score': schedule['away_points'],
            'home_conference': label['home_conference'], 'away_conference': label['away_conference'],
            'venue': label['venue_name'], 'neutral_site': label['neutral_site'],
            'conference_game': label['conference_game'], 'schedule_note': label['notes'],
            'schedule_labels_captured_at': label['source_captured_at'],
            'schedule_labels_are_reconstruction': True, 'postseason': g['postseason'],
            'values': values, 'roles': roles,
            'preferred_spread': alias.get((g.get('preferred_spread') or {}).get('market_id')),
            'preferred_total': alias.get((g.get('preferred_total') or {}).get('market_id')),
            'missing_inputs': list(g['missing_inputs']),
            'probability_fallback': {
                'margin': any(s.startswith('MARGIN_MARKET_INPUTS; UNCONDITIONAL') for s in g['missing_inputs']),
                'total': any(s.startswith('TOTAL_MARKET_INPUTS; UNCONDITIONAL') for s in g['missing_inputs'])},
            'weather': {'weather_status': g['weather']['weather_status'], 'weather_available': g['weather']['weather_available'],
                        'source_status_label': 'Weather unavailable in saved model board; later source coverage is separate'},
            'availability': {'status': g['availability']['status'], 'missing_sides': list(g['availability']['missing_sides']),
                             'model_effects_fitted': False},
            'winner_model': 'M01', 'upcoming_winner_probability_held': hide_winner,
        })
    contracts = []
    for c in source['native_contracts']:
        qualified = c['qualified_probability']
        target = c['target']
        asks = {}
        for side, raw in (c.get('observed_asks') or {}).items():
            asks[side] = {'price': raw.get('observed_best_ask'), 'observed_at': raw.get('observed_at'),
                          'status': 'SAVED_OBSERVATION; CURRENT_EXECUTABILITY_UNVERIFIED'}
        contracts.append({
            'alias': alias[c['market_id']], 'game_id': c.get('game_id'),
            'market': 'spread' if target == 'margin' else 'total', 'source': 'Kalshi',
            'proposition': c['exact_proposition'], 'operator': c.get('operator'), 'strike': c['observed_strike'],
            'yes_team_side': c.get('yes_team_side'), 'period': c.get('period'), 'overtime_included': c.get('overtime_included'),
            'equality_settles': c.get('equality_settles'), 'native_status': c['native_status'],
            'terms_verified': c['contract_terms_verified'], 'primary': c['is_primary'],
            'model': ('M01' if target == 'margin' else 'M03') if c.get('model_id') else None,
            'p_yes': rounded(c['probability_yes']) if qualified else None,
            'p_no': rounded(c['probability_no']) if qualified else None,
            'side': c['most_probable_side'] if qualified else None,
            'side_probability': rounded(c['most_probable_side_probability']) if qualified else None,
            'probability_qualified': qualified,
            'qualification_authority': 'qualified_probability',
            'legacy_secondary_probability_flag': c['model_probability_qualified'],
            'early_horizon_performance_validated': False,
            'probability_gaps': list(c['probability_qualification_gaps']),
            'point_baseline_comparison_checked': c.get('point_baseline_comparison_checked'),
            'point_baseline_side': c.get('point_baseline_side'),
            'point_baseline_value': rounded(c.get('point_baseline_value')),
            'point_baseline_model': ('M02' if target == 'margin' else 'M04') if c.get('point_baseline_comparison_checked') else None,
            'prediction_information_as_of': c.get('prediction_information_as_of'),
            'source_observed_at': c['source_observed_at'], 'orderbook_observed_at': c.get('orderbook_observed_at'),
            'forecast_horizon_minutes': rounded(c.get('forecast_horizon_minutes')),
            'nominal_training_horizon_minutes': c.get('nominal_training_horizon_minutes'),
            'observed_ask': asks, 'executable': False, 'net_return': None, 'best_return_side': None,
            'settlement': {'status': 'PENDING' if c['game_id'] is not None and c['contract_terms_verified'] else 'UNAVAILABLE',
                           'settled_binary': False, 'binary_outcome': None},
        })
    coverage = source['source_coverage']
    providers = []
    for target, rows in coverage['sportsbook_source_coverage']['targets'].items():
        for name, row in rows['bookmakers'].items():
            providers.append({'provider': name, 'target': target,
                              **selected(row, 'unique_game_n quote_rows earliest_quote_timestamp latest_quote_timestamp')})
    result = {
        'schema': 'fbs.spread-totals.recovered-output-public.v137', 'owner': 'FBS', 'product': 'Spread & Totals',
        'snapshot': {'as_of': as_of, 'selection_cutoff_utc': source['board_metadata']['selection_cutoff_utc'],
                     'selection_regime': source['board_metadata']['selection_regime'], 'new_model_fits': 0,
                     'new_calibrator_fits': 0, 'new_v137_predictions': 0, 'source_owner_release': 'V136',
                     'is_original_nominal_horizon_issuance': False, 'is_live_feed': False},
        'population': {'all_games': 902, 'completed': sum(g['completed'] for g in games), 'upcoming': sum(not g['completed'] for g in games),
                       'current_week': sum(g['current_week'] for g in games), 'margin_forecasts': 902, 'total_forecasts': 902,
                       'winner_forecasts': sum(g['values']['predicted_winner'] is not None for g in games),
                       'held_upcoming_winner_outputs': len(held), 'probability_fallback_completed_per_target': 281},
        'games': games, 'contracts': contracts,
        'models': deepcopy(old['models']), 'objective_roles': deepcopy(old['objective_roles']),
        'selection': {'2026_is_pristine_test': False, 'metric_cohort_completed_games': 824,
                      'scorecards_as_of': source['board_metadata']['selection_cutoff_utc'],
                      'cohort_note': 'Inherited 824-game model scorecards are not a new measurement on the 891 completed games.'},
        'source_coverage': {'observed_markets': 711, 'terms_verified_markets': coverage['terms_verified_markets'],
                            'terms_verified_game_count': coverage['terms_verified_game_count'],
                            'source_capture_as_of': coverage['source_capture_as_of'],
                            'qualified_probability_contracts': sum(c['probability_qualified'] for c in contracts),
                            'held_contracts': source['board_metadata']['current_probability_support']['held_contract_n'],
                            'native_gap_counts': deepcopy(coverage['native_gap_counts']),
                            'historical_contract_accuracy_claimed': False,
                            'sportsbook_provider_coverage': providers},
        'provenance': [{'label': 'Authenticated recovered native board projection', 'sha256': SOURCE_SHA},
                       {'label': 'Inherited public model-scorecard authority', 'sha256': OLD_PUBLIC_SHA},
                       {'label': 'Exact verified cached schedule labels', 'sha256': LABELS_SHA}],
        'schedule_label_coverage': {'home_conference': 902, 'away_conference': 902, 'venue': 902,
                                    'neutral_site': 902, 'conference_game': 902,
                                    'new_provider_downloads': 0, 'forecasts_changed': False,
                                    'historical_pregame_possession_claimed': False,
                                    'structural_venue_information_is_reconstruction': True},
    }
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--native', type=Path, required=True)
    p.add_argument('--schedule-labels', type=Path, required=True)
    p.add_argument('--old-public', type=Path, default=ROOT / 'docs/fbs/spread-totals/v134/board.json')
    p.add_argument('--output', type=Path, default=DEST / 'board.json')
    args = p.parse_args()
    require(hashlib.sha256(args.native.read_bytes()).hexdigest() == SOURCE_SHA, 'native evidence SHA256')
    require(hashlib.sha256(args.schedule_labels.read_bytes()).hexdigest() == LABELS_SHA, 'schedule labels SHA256')
    d = project(json.loads(args.native.read_text()), json.loads(args.old_public.read_text()), json.loads(args.schedule_labels.read_text()))
    args.output.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'output': str(args.output), 'bytes': args.output.stat().st_size, 'public_data_sha256': hashlib.sha256(canonical(d)).hexdigest(),
                      'population': d['population'], 'native_source_sha256': SOURCE_SHA}))


if __name__ == '__main__':
    main()
