"""Project verified NCAA source observations without qualifier forecasts.

The dated public game payload is read-only. Native inputs are passed explicitly;
private paths, model outputs and provider payloads never enter public files.
"""
from __future__ import annotations
import argparse
from collections import Counter
from copy import deepcopy
from datetime import datetime,timedelta,timezone
import hashlib
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo

try:
    from .refresh_observed_source import refresh_observed_source,clock
    from .build_owner_review_pages import validate_status
except ImportError:
    from refresh_observed_source import refresh_observed_source,clock
    from build_owner_review_pages import validate_status

ROOT=Path(__file__).resolve().parents[2]
DOCS=ROOT/'docs/ncaa'
OWNERS={'ncaam':'41','ncaaw':'54'}
OLD_SHA='cc9105516cb809d786ece90bd690c76be5c175ca11b6bef99bbde9029a3bef3f'
PACIFIC=ZoneInfo('America/Los_Angeles')
ROW_FIELDS=('league','native_event_uid','season_end_year','home_team','away_team','event_time_utc',
            'observed_at_utc','source_sha256','monitoring_only','may_enter_fitting_feature_selection_or_promotion',
            'is_model_forecast_or_executable_quote','status','completed_reported','home_score','away_score','phase_slug_reported')

def digest(data):return hashlib.sha256(data).hexdigest()

def read_verified(path,expected):
    data=path.read_bytes()
    if len(data)!=expected['bytes'] or digest(data)!=expected['sha256']:raise ValueError('Native evidence identity differs: '+path.name)
    return json.loads(data)

def source_reference(row):
    ref=row.get('source_raw_reference',{})
    if (ref.get('full_readback_verified') is not True or not re.fullmatch('[0-9a-f]{64}',str(ref.get('sha256',''))) or
        type(ref.get('bytes')) is not int or ref['bytes']<=0):raise ValueError('Verified source-body receipt required')
    return {'sha256':ref['sha256'],'bytes':ref['bytes']}

def normalized_observations(manifest,coverage,owner):
    if manifest.get('league')!=owner or coverage.get('league')!=owner or owner not in OWNERS:raise ValueError('Cross-owner source rejected')
    if manifest.get('full_universe_verified') is not False:raise ValueError('This projection does not certify an official census')
    rows=[];seen=set();source_clock=clock(coverage['frozen_feature_issue'])
    for raw in manifest['games']:
        native=str(raw.get('native_event_id',''));eid=owner+':espn:event:'+native
        if not re.fullmatch('[1-9][0-9]*',native) or raw.get('event_id')!=eid or raw.get('native_event_uid')!=f's:40~l:{OWNERS[owner]}~e:{native}' or eid in seen:
            raise ValueError('Exact unique source owner/event identity required')
        seen.add(eid);ref=source_reference(raw)
        if raw.get('league')!=owner or raw.get('season_end_year')!=2027 or raw.get('source_sha256')!=ref['sha256'] or raw.get('source_bytes')!=ref['bytes']:
            raise ValueError('Native source identity or season differs')
        if raw.get('monitoring_only') is not True or raw.get('may_enter_fitting_feature_selection_or_promotion') is not False or raw.get('is_model_forecast_or_executable_quote') is not False:
            raise ValueError('Only source observations may enter this projection')
        if raw.get('time_precision')!='exact' or raw.get('time_valid_reported') is not True or clock(raw['event_time'])!=clock(raw['event_time_utc']) or clock(raw['observed_at_utc'])>source_clock:
            raise ValueError('Authentic source time required')
        if raw.get('completed') is not raw.get('completed_reported') or raw.get('completed') is not (raw.get('status')=='completed'):
            raise ValueError('Final status and source completion disagree')
        row={k:deepcopy(raw.get(k)) for k in ROW_FIELDS};row['event_id']=native
        if raw['completed']:
            if raw.get('home_score')!=raw.get('home_points') or raw.get('away_score')!=raw.get('away_points'):raise ValueError('Actual source score orientations disagree')
        rows.append(row)
    if coverage['acquisition']['games']!=len(rows):raise ValueError('Native source count differs from manifest')
    return rows

def unresolved_inventory(manifest,owner):
    matched={};seen=set();rows=[];games={r['event_id']:r for r in manifest['games']};official={r['official_event_id']:r for r in manifest['official_games']}
    for r in manifest['reconciliation']:
        if r.get('kind')!='matched':continue
        oid,eid=r['official_event_id'],r['event_id']
        if oid in matched or eid in matched.values():raise ValueError('Aliases must be one-to-one')
        if r.get('league')!=owner or eid not in games or oid not in official or not oid.startswith(owner+':ncaa:contest:') or not eid.startswith(owner+':espn:event:'):
            raise ValueError('Aliases need exact owner/source membership')
        if clock(r['event_time'])!=clock(games[eid]['event_time']) or clock(r['event_time'])!=clock(official[oid]['event_time']):raise ValueError('Matched alias clocks differ')
        matched[oid]=eid
    for raw in manifest['official_games']:
        eid=raw['official_event_id'];ref=source_reference(raw)
        if raw.get('league')!=owner or not eid.startswith(owner+':ncaa:contest:') or eid in seen:raise ValueError('Exact unique official source identity required')
        seen.add(eid)
        if eid in matched:continue
        event=raw.get('event_time')
        if event is not None:
            if (raw.get('time_precision')!='exact' or raw.get('has_start_time_reported') is not True or raw.get('tba_reported') is not False or
                type(raw.get('source_start_epoch')) is not int or clock(event)!=datetime.fromtimestamp(raw['source_start_epoch'],timezone.utc)):
                raise ValueError('Official tipoff lacks native epoch evidence')
        observed=clock(raw['observed_at'])
        rows.append({'league':owner,'event_id':eid,'home_team':raw.get('home_full_name') or raw.get('home_source_label'),
                     'away_team':raw.get('away_full_name') or raw.get('away_source_label'),
                     'event_time':event,'event_time_pacific':clock(event).astimezone(PACIFIC).isoformat() if event else None,
                     'source_observed_at':observed.isoformat(),'source_sha256':ref['sha256'],'source_status':raw.get('status'),
                     'query_date':raw.get('query_date'),'time_precision':raw.get('time_precision'),
                     'possible_cross_source_duplicate':True,'not_additional_distinct_game':True,
                     'source_reconciliation_status':'UNRESOLVED_NCAA_OBSERVATION','forecasts_available':False})
    if not set(matched)<=seen:raise ValueError('Matched official IDs are absent from the source inventory')
    return rows,matched

def build(previous,inputs,source_sha,release):
    if any(g.get('winner') is not None or g.get('predictions') or g.get('kalshi_positions') or g.get('expected_total') is not None or g.get('expected_home_minus_away_margin') is not None for g in previous['games']):
        raise ValueError('This observed-only release requires the pinned no-forecast predecessor')
    start=max(clock(item['coverage']['frozen_feature_issue']) for item in inputs.values());end=start+timedelta(days=7)
    working=deepcopy(previous);working['week']={'start_utc':start.isoformat(),'end_utc':end.isoformat(),'start_inclusive':start.astimezone(PACIFIC).isoformat(),
        'end_exclusive':end.astimezone(PACIFIC).isoformat(),'timezone':'America/Los_Angeles','semantics':'ROLLING_SEVEN_DAYS_AT_SOURCE_REVIEW'}
    normalized=[];unresolved=[];aliases={};owner_evidence={};capture_clocks=[]
    for owner,item in inputs.items():
        manifest,coverage=item['manifest'],item['coverage'];rows=normalized_observations(manifest,coverage,owner)
        inventory,matches=unresolved_inventory(manifest,owner);normalized.extend(rows);unresolved.extend(inventory)
        for official,event in matches.items():aliases.setdefault(event,[]).append(official)
        capture_clocks.extend(clock(r['observed_at_utc']) for r in rows)
        capture_clocks.extend(clock(r['observed_at']) for r in manifest['official_games'])
        acq=coverage['acquisition'];official=acq['official_inventory']
        owner_evidence[owner]={'native_manifest_sha256':item['manifest_pin']['sha256'],'native_manifest_bytes':item['manifest_pin']['bytes'],
            'qualification_receipt_sha256':item['qualification_sha256'],'native_source_games':len(rows),'native_completed':acq['completed'],
            'native_official_records':len(manifest['official_games']),'verified_official_aliases':len(matches),'unresolved_source_records':len(inventory),
            'source_status_unqualified':sum(r['status']=='source_status_unqualified' for r in rows),
            'source_query_start':acq['source_query_start'],'source_query_end':acq['source_query_end'],
            'official_coverage_status':official['status'],'official_gap_counts':dict(Counter(r['reason'] for r in official['qualification_gaps'])),
            'official_dates_with_rejected_rows':[{'date':r['date'],'rejected_contests':r['rejected_contests'],'status':r['status']} for r in acq['official_daily_coverage'] if r.get('rejected_contests',0)>0],
            'source_cutoff':coverage['frozen_feature_issue'],'official_full_census_verified':False}
    latest=max(capture_clocks).isoformat()
    summary={'new_target_fits':0,'new_calibrations':0,'paid_requests':0,'model_cache_modified':False,'complete_official_denominator':False,
             'unique_games':len(normalized),'latest_source_capture':latest}
    payload,proof=refresh_observed_source(working,{'rows':normalized},summary)
    for g in payload['games']:
        stamp=clock(g['event_time']) if g.get('event_time') else None
        g['this_week_pacific']=stamp is not None and start<=stamp<end
        g['verified_source_aliases']=sorted(aliases.get(g['event_id'],[]))
        if g.get('source_status')=='source_status_unqualified':
            g['source_row_qualification']='AUTHENTICATED_OBSERVATION_STATUS_UNQUALIFIED'
    payload.update(asof_utc=None,presentation_review_prepared_at=start.isoformat(),release_source_sha256=source_sha,
                   publication_status='LOCAL_SOURCE_ONLY_PROJECTION_NOT_A_DEPLOYMENT',new_forecasts_created=0,new_model_fits=0,
                   unresolved_source_records=sorted(unresolved,key=lambda r:(r['league'],r['event_time'] or '9999',r['event_id'])))
    payload['current_week_games']=sum(g['this_week_pacific'] for g in payload['games'])
    payload['source_projection']={'schema':'sel.ncaa.public_observed_union.v1','release_label':release+' observed schedule and results',
        'release_note':'Source observations only; no qualification predictions or promoted models.',
        'capture_completed_at':latest,'source_review_cutoff':start.isoformat(),'old_saved_board_sha256':OLD_SHA,
        'old_saved_board_path':'share_cards_latest.json','all_previous_public_games_retained':True,'owner_evidence':owner_evidence,
        'possible_duplicate_source_records_are_additional_distinct_games':False,'official_census_constructed_from_source_union':False}
    receipt={'schema':'sel.ncaa.public_source_union_receipt.v2','prior_public_board_sha256':OLD_SHA,
        'owners':owner_evidence,'known_source_union_games':len(payload['games']),'unresolved_source_records':len(unresolved),
        'decisions':proof['decisions'],'retained_absent_games':proof['retained_absent_games'],
        'all_prior_games_retained':True,'qualification_predictions_published':False,'new_forecasts':0,
        'new_fits_in_this_projection_operation':0,'parent_qualification_fit_counts_unchanged':True,'official_census_claimed':False}
    return payload,receipt

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--men-evidence',type=Path,required=True);p.add_argument('--women-evidence',type=Path,required=True);args=p.parse_args()
    status=json.loads((DOCS/'owner_execution_status.json').read_text());old=(DOCS/'share_cards_latest.json').read_bytes()
    if digest(old)!=OLD_SHA:raise ValueError('Dated public board changed')
    validate_status(status,require_qualified=True)
    inputs={}
    for owner,directory in (('ncaam',args.men_evidence),('ncaaw',args.women_evidence)):
        qpin=status['owners'][owner]['qualification'];q=read_verified(directory/'NATIVE_QUALIFICATION_VERIFIED.json',{'bytes':qpin['receipt_bytes'],'sha256':qpin['receipt_sha256']})
        if q['status']!='PASS' or q['league']!=owner or q['source']['sha256']!=status['canonical_source_sha256']:raise ValueError('Source-bound owner qualification required')
        coverage=read_verified(directory/'coverage.json',q['full_main_preparation']['coverage_reference'])
        manifest=read_verified(directory/'game_manifest.json',coverage['manifest_reference'])
        inputs[owner]={'manifest':manifest,'coverage':coverage,'manifest_pin':coverage['manifest_reference'],'qualification_sha256':qpin['receipt_sha256']}
    release=status['release'].rsplit('_',1)[-1]
    payload,receipt=build(json.loads(old),inputs,status['canonical_source_sha256'],release)
    names=(f'observed_games_{release.lower()}.json',f'observed_games_{release.lower()}_receipt.json')
    encoded=[json.dumps(item,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()+b'\n' for item in (payload,receipt)]
    for name,data in zip(names,encoded):
        if re.search(rb's3://|arn:aws:|/home/|/workspace/|AKIA[A-Z0-9]{16}',data,re.I):raise ValueError('Private source material in public projection')
        (DOCS/name).write_bytes(data)
    per_owner={}
    for owner in OWNERS:
        games=[g for g in payload['games'] if g['league']==owner]
        per_owner[owner]={'games':len(games),'completed':sum(g['completed'] for g in games),'captured_week':sum(g['this_week_pacific'] for g in games),
                          'winner_forecasts':0,'contract_positions':0,'unresolved_source_records':sum(r['league']==owner for r in payload['unresolved_source_records'])}
    status['observed_board']={'path':names[0],'bytes':len(encoded[0]),'sha256':digest(encoded[0]),'capture_completed_at':payload['source_projection']['capture_completed_at'],
        'review_cutoff':payload['presentation_review_prepared_at'],'window':payload['week'],'per_owner':per_owner,'source_data_refreshed':True,'full_official_census_verified':False,
        'qualification_predictions_published':False,'receipt':{'path':names[1],'bytes':len(encoded[1]),'sha256':digest(encoded[1])}}
    (DOCS/'owner_execution_status.json').write_text(json.dumps(status,indent=2,sort_keys=True)+'\n')
    assert (DOCS/'share_cards_latest.json').read_bytes()==old
    print(json.dumps({'status':'LOCAL_OBSERVED_SOURCE_PROJECTION','owners':per_owner,'old_board_unchanged':True,'new_forecasts':0,'published':False},indent=2))

if __name__=='__main__':main()
