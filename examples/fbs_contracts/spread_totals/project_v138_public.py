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

from build_v138_board import ROOT, DEST, canonical, require, public_boundary
import gzip

SOURCE_SHA = '6615590d7478b97dcb8653b4a21461561e3a9582ff188db60425d6b22d405c25'
CENSUS_SHA = '49f3db26e258fb04f0aeeef2924cebd5ff8066d1fa4fb56e88e065b1e5bceb2e'
FORECAST_SHA = 'eec90b670b7969e25fd603c2dcab574a872067ca0e476ee0203fd252716e978d'
PREVIOUS_PRIVATE_SHA = '0a8659513dde06cf908529733842e71b1dd7f168f6cc901dd70fba9d949fce6f'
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
                        'source_status_label': 'Weather unavailable in the selected model snapshot; separate recovered source coverage is not fitted use'},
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
        'schema': 'fbs.spread-totals.recovered-output-public.v138', 'owner': 'FBS', 'product': 'Spread & Totals',
        'snapshot': {'as_of': as_of, 'selection_cutoff_utc': source['board_metadata']['selection_cutoff_utc'],
                     'selection_regime': source['board_metadata']['selection_regime'], 'new_model_fits': 0,
                     'new_calibrator_fits': 0, 'new_v138_predictions': 0, 'source_owner_release': 'V137',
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
                            'linked_actual_source_refresh': selected(coverage.get('linked_capture_source_counters', {}), 'new_public_http_requests new_paid_odds_api_calls new_subscription_retrieval_calls'),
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


def authenticated(path, expected):
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==expected,'authenticated input SHA256')
    return json.loads(raw)


def normalized_source(native, forecasts, census, previous):
    require(native['new_model_fits']==native['new_calibrator_fits']==0,'saved inference versus fits')
    require(native['all_game_forecasts']==forecasts['games'],'complete exact selected forecast equality')
    require(native['prior_2026_exposure_disclosed'] and native['selection_regime']=='2026_EXPOSED_VALIDATION','preserved selection exposure')
    schedule={str(g['game_id']):g for g in census['normalized_games'] if g['season']==2026}
    old={str(g['game_id']):g for g in previous['games']}
    require(len(schedule)==902 and len(old)==902,'source census population')
    games=[]
    for source in native['all_game_forecasts']:
        g=deepcopy(source);gid=str(g['game_id']);row=schedule[gid];prior=old[gid]
        require((row['home_team'],row['away_team'],row['kickoff_utc'],row['completed'])==(g['home_team'],g['away_team'],g['kickoff_utc'],g['completed']),'current ordered-team schedule/result join')
        require((prior['home_team'],prior['away_team'],prior['kickoff_utc'])==(g['home_team'],g['away_team'],g['kickoff_utc']),'existing schedule-label epoch')
        for role in ['point_model_identities','probability_model_identities']:
            for target in ['margin','total']:
                for key in ['model_id','model_state_sha256','fit_identity','selection_cutoff_utc']:
                    require(g[role][target].get(key)==prior[role][target].get(key),'inherited selected role identity changed')
        g['schedule_and_results']=row;games.append(g)
    return {'games':games,'native_contracts':native['all_contract_alternatives'],'source_board_as_of':native['as_of'],
            'board_metadata':{'current_probability_support':native['current_probability_support'],'selection_cutoff_utc':native['selection_cutoff_utc'],'selection_regime':native['selection_regime']},'source_coverage':native['source_coverage']}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--native',type=Path,required=True)
    p.add_argument('--forecasts',type=Path,required=True)
    p.add_argument('--census',type=Path,required=True)
    p.add_argument('--schedule-labels',type=Path,required=True)
    p.add_argument('--previous-private-board',type=Path,required=True)
    p.add_argument('--old-public',type=Path,default=ROOT/'docs/fbs/spread-totals/v134/board.json')
    p.add_argument('--output',type=Path,default=DEST/'board.json.gz')
    args=p.parse_args()
    source=normalized_source(authenticated(args.native,SOURCE_SHA),authenticated(args.forecasts,FORECAST_SHA),authenticated(args.census,CENSUS_SHA),authenticated(args.previous_private_board,PREVIOUS_PRIVATE_SHA))
    d=project(source,json.loads(args.old_public.read_text()),authenticated(args.schedule_labels,LABELS_SHA))
    d['provenance'] += [{'label':'Current schedule and result census','sha256':CENSUS_SHA},{'label':'Exact selected forecast payload','sha256':FORECAST_SHA}]
    d['schedule_label_coverage']['current_schedule_and_kickoff_epoch_revalidated']=True
    d['selection']['all_four_selected_model_state_identities_revalidated']=True
    d['selection']['current_point_selection_registry_reference_differs_from_previous_snapshot']=True
    d['selection']['registry_change_is_new_fit_claim']=False
    for c in d['contracts']:
        if c['observed_ask']:
            for row in c['observed_ask'].values():
                if row['price'] is not None: row['price']=round(float(row['price']),4)
        if c['strike'] is not None: c['strike']=float(c['strike'])
    public_boundary(d)
    raw=canonical(d);packed=gzip.compress(raw,compresslevel=9,mtime=0)
    require(gzip.decompress(packed)==raw,'compressed projection exact reconstruction')
    args.output.write_bytes(packed)
    status_path=DEST/'release-status.json';status=json.loads(status_path.read_text())
    status['retained_snapshot']={'source_release':'V137','source_as_of_utc':d['snapshot']['as_of'],'public_data_sha256':hashlib.sha256(raw).hexdigest(),'public_compressed_file_sha256':hashlib.sha256(packed).hexdigest(),'native_board_sha256':SOURCE_SHA,'model_scorecard_cohort_games':824,'model_scorecard_as_of_utc':d['selection']['scorecards_as_of'],'schedule_label_projection_sha256':LABELS_SHA,'source_capture_utc':d['source_coverage']['source_capture_as_of']}
    board_evidence={'label':'Recovered exact all-game board','sha256':SOURCE_SHA}
    status['evidence']=[e for e in status['evidence'] if e.get('label')!=board_evidence['label']]+[board_evidence]
    public_boundary(status);status_path.write_text(json.dumps(status,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':'PUBLIC_PROJECTION_PREPARED','plain_bytes':len(raw),'compressed_bytes':len(packed),'sha256':hashlib.sha256(packed).hexdigest(),'population':d['population']}))

if __name__=='__main__': main()
