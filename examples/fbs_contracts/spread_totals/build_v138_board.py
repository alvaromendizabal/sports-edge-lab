"""Render a compressed, offline-capable FBS V138 public evidence dashboard.

Only the separately admitted public projection is accepted. This display step
performs no provider retrieval, fitting, champion selection, or native grading.
"""
from __future__ import annotations
import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path
import re

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
DEST=ROOT/'docs/fbs/spread-totals/v138'

def canonical(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()

def require(condition,message):
    if not condition: raise ValueError('FBS V138 public board: '+message)

def read_json(path):
    raw=Path(path).read_bytes()
    if str(path).endswith('.gz'): raw=gzip.decompress(raw)
    return json.loads(raw)

def public_boundary(value):
    forbidden={'model_id','market_id','event_id','fit_identity','model_state_sha256','owner_relative_path','feature_names','ordered_raw_feature_names','raw_payload','api_key','access_token','password','credentials','recipe','implementation_sources'}
    def walk(v):
        if isinstance(v,dict):
            require(not(set(v)&forbidden),'private source fields in projection')
            for child in v.values(): walk(child)
        elif isinstance(v,list):
            for child in v: walk(child)
    walk(value)
    text=canonical(value).decode()
    for pattern in [r'/home/',r'/tmp/',r's3://',r'AKIA[A-Z0-9]{16}',r'(?i)circa',r'(?i)' + 'j' + 'mac',r'(?i)candidate_grid"',r'(?i)access_token']:
        require(not re.search(pattern,text),'private or out-of-scope content: '+pattern)

def validate(status,data,science=None,graphics=None):
    require(status['schema']=='fbs.spread-totals.public-readiness.v138','release schema')
    require(data['schema']=='fbs.spread-totals.recovered-output-public.v138','board schema')
    require(status['owner']==data['owner']=='FBS','FBS ownership')
    require(status['release']['owner_research_launched'] is False,'unobserved owner execution')
    require(status['release']['new_owner_base_fits']==status['release']['new_owner_calibrator_fits']==status['release']['new_owner_champions']==0,'unexecuted owner research')
    q=status['qualification']
    require(q['exact_sealed_passes']==13 and q['reused_source_equivalent_preparation_passes']==1,'qualification counts')
    require(len(q['stages'])==q['total_evidence_items']==14,'qualification evidence population')
    require(sum(s['mode']=='EXACT_SEALED_CANDIDATE_EXECUTION' for s in q['stages'])==13,'fresh qualification authority')
    require(sum(s['mode']=='SOURCE_EQUIVALENT_PRIOR_ACTUAL_PREPARATION_REUSED' for s in q['stages'])==1,'explicit preparation reuse')
    require(all(s['exit_code']==0 and not s['timed_out'] for s in q['stages']),'failed qualified stage')
    require(not q['fourteen_fresh_passes_claimed'] and not q['full_campaign_acceptance_claimed'],'full acceptance or invented fresh stage')
    require(not q['production_180_second_75_percent_occupancy_pass_claimed'],'unproved production occupancy')
    require(not q['free_resources_currently_certified'],'historical qualification is not current resource availability')
    require(q['preparation_retry_status']=='BLOCKED_AT_INITIAL_RESOURCE_ADMISSION','resource refusal omitted')
    require(q['fixture']['synthetic_fixture_only'] and q['fixture']['warm_new_base_model_fits']==q['fixture']['warm_new_calibrator_fits']==0,'fixture/reuse interpretation')
    require(status['campaign']['combined_optimizer_ceiling']==2112,'registered optimizer ceiling')
    require(len(data['games'])==data['population']['all_games']==902,'full manifest')
    require(len({g['game_id'] for g in data['games']})==902,'unique manifest identities')
    require(sum(g['completed'] for g in data['games'])==891,'completed population')
    require(data['selection']['2026_is_pristine_test'] is False,'prior selection exposure')
    require(data['selection']['metric_cohort_completed_games']==824,'inherited metric denominator')
    require(data['snapshot']['new_model_fits']==data['snapshot']['new_calibrator_fits']==0,'inference is not fitting')
    require(data['snapshot']['source_owner_release']=='V137','actual owner source release')
    require(data['snapshot']['is_original_nominal_horizon_issuance'] is False,'historical original issue promotion')
    require(len(data['contracts'])==711 and len({c['alias'] for c in data['contracts']})==711,'native alternative population')
    require(sum(c['primary'] for c in data['contracts'])==18,'primary native records')
    require(all(g['home_conference'] and g['away_conference'] and g['venue'] for g in data['games']),'schedule display gaps')
    held=[g for g in data['games'] if g['upcoming_winner_probability_held']]
    require(len(held)==11 and all(not g['completed'] for g in held),'held upcoming winner population')
    require(all(g['values']['win_probability'] is None and g['values']['home_win_probability'] is None for g in held),'held winner probability exposed')
    for target in ['margin','total']:
        fallbacks=[g for g in data['games'] if g['probability_fallback'][target]]
        require(len(fallbacks)==281 and all(g['completed'] for g in fallbacks),'probability fallback population')
        require(all(g['values']['expected_home_minus_away_margin'] is not None and g['values']['expected_combined_total'] is not None for g in fallbacks),'probability fallback removed point forecast')
    for c in data['contracts']:
        if c['probability_qualified']:
            require(c['p_yes'] is not None and c['p_no'] is not None and abs(c['p_yes']+c['p_no']-1)<=.000002,'binary complement')
            require(c['side'] in ['YES','NO'],'binary side')
        else:
            require(c['p_yes'] is None and c['p_no'] is None and c['side'] is None and c['side_probability'] is None,'unqualified probability exposed')
        require(c['executable'] is False and c['net_return'] is None,'unverified execution or financial return')
    require(all(c['p_yes'] is None and c['side'] is None for c in data['contracts'] if c['market']=='spread'),'held spread probability exposed')
    require(sum(c['probability_qualified'] for c in data['contracts'])==171,'qualified totals count')
    if science is not None:
        replay=science['current_point_replay_diagnostic']
        require(replay['scope']=='RETROSPECTIVE_2026_SELECTION_EXPOSED_POINT_REPLAY','point replay exposure')
        require(replay['source_board_as_of']==data['snapshot']['as_of'],'point replay source clock')
        require(replay['new_fits_or_calibration']==0 and not replay['new_champion_selected'] and not replay['prospective_testing_claimed'],'point replay cannot become new testing')
        require(not replay['old_824_sportsbook_metrics_extended'] and replay['historical_native_kalshi_cases_scored']==0,'native versus proxy evaluation')
        require([replay['cohorts'][k]['games'] for k in ['original_824','additional_67','full_891']]==[824,67,891],'point replay cohorts')
        require(replay['cohorts']['full_891']['point_winner_correct']==662 and replay['cohorts']['full_891']['probability_prior_fallback_games']=={'margin':281,'total':281},'point replay count authority')
        require(replay['old_824_point_mae_exactly_reproduced'] and replay['completed_forecast_numerics_changed_since_prior_snapshot']==0,'historical point receipt consistency')
    require(hashlib.sha256(canonical(data)).hexdigest()==status['retained_snapshot']['public_data_sha256'],'public snapshot integrity')
    public_boundary({'status':status,'data':data,'science':science,'graphics':graphics})

def payload_bytes(status,data,science,graphics):
    validate(status,data,science,graphics)
    return canonical({'release':status,'saved':data,'science':science,'graphics':graphics})

def build(status,data,science,graphics):
    plain=payload_bytes(status,data,science,graphics)
    zipped=gzip.compress(plain,compresslevel=9,mtime=0)
    require(gzip.decompress(zipped)==plain,'lossless payload roundtrip')
    template=(HERE/'v138_dashboard.html.in').read_text()
    require(template.count('/*__PUBLIC_GZIP_BASE64__*/""')==1,'single compressed-data seam')
    require(template.count('/*__PUBLIC_PLAIN_SHA256__*/""')==1,'single data-integrity seam')
    return template.replace('/*__PUBLIC_GZIP_BASE64__*/""',json.dumps(base64.b64encode(zipped).decode())).replace('/*__PUBLIC_PLAIN_SHA256__*/""',json.dumps(hashlib.sha256(plain).hexdigest()))

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
    status=read_json(DEST/'release-status.json');data=read_json(DEST/'board.json.gz');science=read_json(DEST/'science-summary.json');graphics=read_json(DEST/'weekly-graphics.json')
    rendered=build(status,data,science,graphics);out=DEST/'index.html'
    if a.check: require(out.read_text()==rendered,'rendered page differs')
    else: out.write_text(rendered)
    print(json.dumps({'status':'CHECKED' if a.check else 'PREPARED_LOCAL_ONLY','output_bytes':len(rendered.encode()),'all_games':len(data['games']),'no_owner_research_performed':True}))
if __name__=='__main__': main()
