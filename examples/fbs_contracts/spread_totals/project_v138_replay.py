"""Admit only aggregate point-replay diagnostics from an authenticated audit.

No raw held probabilities, private paths, model recipes, or selection changes
are emitted. Old 824-game sportsbook scorecards remain separate and unchanged.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

from build_v138_board import DEST, public_boundary, require

AUDIT_SHA = '475958641f3f8cf7cf8ab3cc6bf24b73fe3f5c1bea2cc340df311535095b39f8'


def project(audit):
    require(audit['status']=='PASS_AUTHENTICATED_SELECTED_REPLAY_DIAGNOSTIC','replay audit status')
    require(audit['scope']=='RETROSPECTIVE_2026_SELECTION_EXPOSED_SAVED_STATE_INFERENCE_ONLY','replay scope')
    require(audit['completed']==891 and audit['games']==902,'replay population')
    require(audit['new_fits_or_calibration']==0 and not audit['new_champion_selected'],'no unobserved fitting')
    require(not audit['prospective_testing_claimed'] and not audit['as_issued_historical_forecasts_claimed'],'replay evidence only')
    require(audit['historical_native_kalshi_cases_scored']==0 and not audit['old_824_sportsbook_metrics_extended_to_891'],'separate market denominators')
    fields=('games','point_winner_correct','point_winner_accuracy','margin_mae','total_mae','arithmetic_team_score_mae','point_role_prior_fallback_games','probability_prior_fallback_games','game_id_set_sha256')
    result={
        'schema':'fbs.v138.public-point-replay-diagnostic.v1','owner':'FBS',
        'scope':'RETROSPECTIVE_2026_SELECTION_EXPOSED_POINT_REPLAY',
        'source_board_as_of':audit['source_board_as_of'],'source_audit_sha256':AUDIT_SHA,
        'new_fits_or_calibration':0,'new_champion_selected':False,'prospective_testing_claimed':False,
        'original_historical_issuance_claimed':False,'historical_native_kalshi_cases_scored':0,
        'old_824_sportsbook_metrics_extended':False,
        'point_winner_role':'M02 margin point baseline; no separately trained winner champion',
        'point_total_role':'M04 total point center',
        'point_winner_tie_rule':audit['point_winner_tie_rule'],'point_scores_formula':audit['point_scores_formula'],
        'cohorts':{name:{key:audit['replay_diagnostics'][name][key] for key in fields} for name in ['original_824','additional_67','full_891']},
        'old_824_point_mae_exactly_reproduced':all(x['absolute_difference']==0 for x in audit['frozen_824_point_mae_reproduced'].values()),
        'completed_forecast_numerics_changed_since_prior_snapshot':audit['completed_forecast_numerics_changed_since_prior_snapshot'],
        'all_additional_67_probability_roles_use_prior_fallback':audit['all_added_67_probability_roles_use_prior_fallback'],
        'limitations':[
            'Saved point outputs are graded retrospectively against verified results; historical pregame possession is not established.',
            'The states were selected using exposed 2026 outcomes. Winner accuracy is a deterministic margin-sign baseline, not independent testing or a dedicated winner champion.',
            'All 67 added completed games use generic training-prior probabilities for both distribution roles; the point models have no such fallback.',
            'Team-score MAE averages the absolute errors of two arithmetic score estimates per game; no joint score model was fitted.',
            'The original 601 spread and 610 totals sportsbook denominators are unchanged. These diagnostics do not measure native contract accuracy or returns.'
        ]}
    public_boundary(result)
    return result


def main():
    p=argparse.ArgumentParser();p.add_argument('--audit',type=Path,required=True);p.add_argument('--check',action='store_true');args=p.parse_args()
    raw=args.audit.read_bytes();require(hashlib.sha256(raw).hexdigest()==AUDIT_SHA,'independent replay audit integrity')
    diagnostic=project(json.loads(raw));path=DEST/'selected-replay-diagnostic.json'
    text=json.dumps(diagnostic,indent=2,ensure_ascii=False,allow_nan=False)+'\n'
    science_path=DEST/'science-summary.json';science=json.loads(science_path.read_text())
    if args.check:
        require(path.read_text()==text,'public replay projection differs')
        require(science.get('current_point_replay_diagnostic')==diagnostic,'embedded replay projection differs')
    else:
        path.write_text(text);science['current_point_replay_diagnostic']=diagnostic
        public_boundary(science);science_path.write_text(json.dumps(science,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
    print(json.dumps({'status':'CHECKED' if args.check else 'PREPARED_LOCAL_ONLY','games':891,'point_winner_correct':662,'no_new_fits':True,'old_market_denominators_unchanged':True}))

if __name__=='__main__':main()
