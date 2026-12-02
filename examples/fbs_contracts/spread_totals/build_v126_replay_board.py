"""Validate and render the sanitized, dated V126 FBS replay projection."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
if __package__:
    from . import owner_status_v127
    from . import owner_status_v128
    from . import owner_status_v129
    from . import owner_status_v130
    from . import owner_status_v131
    from . import owner_status_v133
else:
    import owner_status_v127
    import owner_status_v128
    import owner_status_v129
    import owner_status_v130
    import owner_status_v131
    import owner_status_v133

HERE=Path(__file__).resolve().parent
ROOT_KEYS=set('schema product owner release snapshot_utc forecast_input_cutoff_utc market_capture_utc population science preparation coverage notes weather_comparisons publication current_roles models objectives uncertainty games contracts graphics'.split())
GAME_KEYS=set('id home away kickoff_utc completed current_week postseason home_score away_score winner winner_probability home_win_probability home_minus_away favorite total margin_interval_80 total_interval_80 input_as_of horizon_minutes winner_model margin_model total_model weather_available winner_separately_calibrated originally_issued missing_inputs'.split())
CONTRACT_KEYS=set('alias game_id market proposition strike operator yes_team_side equality_settles period overtime_included primary rank p_yes p_no side side_probability model source observed_at chosen_observed_ask ask_observed_at executable net_return status qualified_probability horizon_minutes'.split())
MODEL_KEYS=set('alias family target description raw_features effective_features groups availability_features metrics current_state_held'.split())
FORBIDDEN=re.compile(r'/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|(?:owner_relative_path|ordered_raw_feature_names|fit_identity|model_state_sha256|raw_payload|api_key|access_token|password)',re.I)

def require(v,message):
    if not v:raise ValueError(message)

def validate(d):
    require(set(d)==ROOT_KEYS,'public root allowlist')
    require(d['schema']=='fbs.spread-totals.verified-replay-public.v126' and d['owner']=='FBS' and d['product']=='Spread & Totals','owner schema')
    require(not FORBIDDEN.search(json.dumps(d)),'private owner material')
    s=d['science'];require(s['status']=='2026_EXPOSED_SELECTION_REPLAY' and s['2026_is_pristine_test'] is False and s['selection_labels_used_in_fitting'] is False,'exposure label')
    require(s['new_v126_owner_fits']==s['replay_new_fits']==0 and s['v125_new_weather_fits']==72 and s['v125_new_weather_calibrations']==144,'actual fit counts')
    require(not s['native_kalshi_historical_accuracy_available'] and not s['winner_separate_calibration_verified'],'unsupported winner or Kalshi claim')
    require(d['publication']['snapshot_is_live'] is False and d['publication']['no_orders'] is True,'dated snapshot')
    require(d['preparation']['default_wall_minutes']==360 and d['preparation']['maximum_workers']==42 and d['preparation']['compute_budget_usd']==200,'bounded preparation')
    require(d['coverage']['restored_availability_used_by_displayed_models'] is False,'source preparation is not fitted use')
    require(d['coverage']['restored_availability_2026_games']==29 and d['coverage']['weather_games']==2698,'source counts')
    require(len(d['games'])==902 and len({g['id'] for g in d['games']})==902,'full game manifest')
    require(sum(g['completed'] for g in d['games'])==891 and sum(g['current_week'] for g in d['games'])==10,'full game status')
    aliases={m['alias'] for m in d['models']};require(len(aliases)==7,'selected model inventory')
    held={m['alias'] for m in d['models'] if m['current_state_held']}
    require(all(v in aliases and ('historical' in k or v not in held) for k,v in d['current_roles'].items()),'held current role')
    for m in d['models']:
        require(set(m)==MODEL_KEYS,'model allowlist')
        require(m['availability_features']==0,'source preparation is not fitted use')
        require(m['raw_features']>0 and m['effective_features']>0,'feature counts')
        require(sum(x['raw'] for x in m['groups'])==m['raw_features'],'aggregate feature groups')
    for g in d['games']:
        require(set(g)==GAME_KEYS,'game allowlist')
        require(g['winner_model'] in aliases and g['margin_model'] in aliases and g['total_model'] in aliases,'game model alias')
        require(g['originally_issued'] is False and g['winner_separately_calibrated'] is False,'replay or winner calibration')
        require(g['winner'] in (g['home'],g['away']),'winner orientation')
        require(0<=g['home_win_probability']<=1 and .5-1e-5<=g['winner_probability']<=1,'winner probability')
        p=g['home_win_probability'] if g['winner']==g['home'] else 1-g['home_win_probability']
        require(abs(p-g['winner_probability'])<=2e-5,'winner complement')
    require(sum((g['winner']==g['home'] and g['home_score']>g['away_score']) or (g['winner']==g['away'] and g['away_score']>g['home_score']) for g in d['games'] if g['completed'])==690,'winner full-population score')
    pop=d['population'];require(pop['completed']==891 and pop['historical_observed_thresholds']==867 and pop['historical_missing_thresholds']==24 and pop['sportsbook_spread_refunds']==13 and pop['settled_spreads']==854 and pop['settled_totals']==867,'sportsbook denominators')
    require(len(d['contracts'])==495 and d['coverage']['kalshi_game_binding_gaps']==216,'contract population')
    ids={g['id'] for g in d['games']};groups={}
    for c in d['contracts']:
        require(set(c)==CONTRACT_KEYS,'contract allowlist')
        require(c['game_id'] in ids and c['model'] in aliases,'contract game/model identity')
        require(c['side'] in ('YES','NO'),'only YES or NO')
        require(c['operator'] in ('GT','GE','LT','LE'),'actual threshold operator')
        require(c['equality_settles']==('NO' if c['operator'] in ('GT','LT') else 'YES'),'exact equality')
        require(0<=c['p_yes']<=1 and 0<=c['p_no']<=1 and abs(c['p_yes']+c['p_no']-1)<2e-5,'probability complements')
        require(abs(c['side_probability']-c['p_yes' if c['side']=='YES' else 'p_no'])<2e-5,'chosen side probability')
        require(c['side_probability']>=.5-1e-5,'most probable side')
        require(not c['executable'] and c['net_return'] is None,'execution or fee evidence')
        require(c['model'] not in {m['alias'] for m in d['models'] if m['current_state_held']},'held current state')
        groups.setdefault((c['game_id'],c['market'],c['yes_team_side'],c['operator']),[]).append(c)
    for rows in groups.values():
        rows=sorted(rows,key=lambda c:c['strike'])
        for a,b in zip(rows,rows[1:]):
            require((a['p_yes']>=b['p_yes']-2e-5) if a['operator'] in ('GT','GE') else (a['p_yes']<=b['p_yes']+2e-5),'adjacent-strike monotonicity')
    for market in ('spread','total'):
        primary=[c for c in d['contracts'] if c['market']==market and c['primary']]
        require(len(primary)==10 and sorted(c['rank'] for c in primary)==list(range(1,11)),'primary rank population')
    require(len(d['objectives'])==15 and len(d['uncertainty'])==12,'objective coverage')
    for image in d['graphics']:
        require(re.fullmatch(r'graphics/fbs_v126_[a-z0-9_]+\.png',image['file']) is not None,'graphic path')
        require((image['width'],image['height'])==(1290,2796),'phone dimensions')
    return d

def build(data, status=None):
    validate(data)
    if status is None:
        status = json.loads((HERE.parents[2]/'docs/fbs/spread-totals/owner-status-v131.json').read_text())
    status_renderers = {
        owner_status_v131.SCHEMA: owner_status_v131,
        owner_status_v130.SCHEMA: owner_status_v130,
        'fbs.v129.failure-and-preparation-public-status.v1': owner_status_v129,
        'fbs.v128.failure-and-preparation-public-status.v1': owner_status_v128,
    }
    status_renderer = status_renderers.get(status.get('schema'), owner_status_v127)
    status_renderer.validate(status)
    require(status['displayed_snapshot']['forecast_input_cutoff_utc'] == data['forecast_input_cutoff_utc']
        and status['displayed_snapshot']['market_capture_utc'] == data['market_capture_utc']
        and status['displayed_snapshot']['replay_generated_at_utc'] == data['snapshot_utc'], 'owner status cannot refresh snapshot clocks')
    raw=json.dumps(data,ensure_ascii=False,separators=(',',':'),sort_keys=True).replace('<','\\u003c')
    require(hashlib.sha256((json.dumps(data,ensure_ascii=False,separators=(',',':'),sort_keys=True)+'\n').encode()).hexdigest()
        == status['displayed_snapshot']['data_sha256'], 'owner status cannot change saved forecast bytes')
    operational_graphics = status_renderer.graphics(status) if hasattr(status_renderer, 'graphics') else ''
    owner_html = status_renderer.render(status)
    if status_renderer is owner_status_v131:
        prior_path = HERE.parents[2]/'docs/fbs/spread-totals/owner-status-v130.json'
        prior_raw = prior_path.read_bytes()
        require(hashlib.sha256(prior_raw).hexdigest() == status['evidence']['prior_public_status_sha256'], 'V131 prior status bytes changed')
        prior_status = owner_status_v130.validate(json.loads(prior_raw))
        older_raw = (HERE.parents[2]/'docs/fbs/spread-totals/owner-status-v129.json').read_bytes()
        require(hashlib.sha256(older_raw).hexdigest() == prior_status['evidence']['prior_public_status_sha256'], 'V130 prior status bytes changed')
        owner_html += '<details id="prior-execution-record"><summary>Archived V130 launch-repair preparation record</summary>'+owner_status_v130.render(prior_status)
        owner_html += '<details id="older-execution-record"><summary>Preserved V128 / V129 execution record</summary>'+owner_status_v129.render(json.loads(older_raw))+'</details></details>'
        owner_html += owner_status_v130.accounting_html(data)
    elif status_renderer is owner_status_v130:
        prior_path = HERE.parents[2]/'docs/fbs/spread-totals/owner-status-v129.json'
        prior_raw = prior_path.read_bytes()
        require(hashlib.sha256(prior_raw).hexdigest() == status['evidence']['prior_public_status_sha256'], 'V130 prior status bytes changed')
        owner_html += '<details id="prior-execution-record"><summary>Preserved V128 / V129 execution record</summary>'+owner_status_v129.render(json.loads(prior_raw))+'</details>'
        owner_html += owner_status_v130.accounting_html(data)
    page = (HERE/'v126_replay_board.html.in').read_text().replace('%%PUBLIC_JSON%%',raw).replace('%%OWNER_STATUS%%',owner_html).replace('%%OPERATIONAL_GRAPHICS%%',operational_graphics)
    return owner_status_v133.apply_page(page, data) if status_renderer is owner_status_v131 else page

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--output',type=Path);p.add_argument('--check',action='store_true');a=p.parse_args()
    result=build(json.loads(a.data.read_text()));dest=a.output or a.data.with_name('latest.html')
    if a.check:require(dest.read_text()==result,'rendered board differs from reviewed public data')
    else:dest.write_text(result)
    print(json.dumps({'status':'PASS','games':902,'contracts':495,'new_owner_fits':0}))
