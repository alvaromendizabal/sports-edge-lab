"""Validate the delivered V16 public snapshot without private owner inputs.

The published page is self-contained. Original clocks, complete fixture
coverage and matched denominators are checked against its public downloads.
"""
from __future__ import annotations
import argparse,csv,hashlib,json,math,re,sys
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote,urlsplit
from v16_archive_privacy import check_dated_archives
from v16_public_contract import order_digest, regression_checks, validate_coverage, validate_selected_fields, verify_oracle

CUTOFFS=('T5D','T1D','T1H','T45M','T30M','T15_BEFORE','T15_EXACT','T5M')
MARKETS=('winner','spread','total')
FILES=('index.html','data.json','coverage.csv','selected-issues.csv','README.md')
FORBIDDEN={'private_id','private_card','feature_columns','selected_features','exact_features','weights','coefficients','scaler','imputer','calibration_parameters','blend_weight','threshold','confidence_gate','recipe','model_validation_recipe','model_validation_identity','fitted_state','private_path','provider_response','raw_quotes','source_body','launch_command','access_token','yes_ask_usd','no_ask_usd','raw_provider','ballot_grid','detail_file','ballots','ballots_gzip_base64','population_all_records_gzip_base64'}
FORBIDDEN.update({'probability','probability_label','gross_payout','yes_ask','no_ask','buy_price','sell_price','executable_price','ticker','market_ticker'})
PRIVATE=re.compile(r's3:'+r'//|/'+r'home/sagemaker-user/|/'+r'workspace/scratch/|lib'+r'file_|oai-library:'+r'//|AKIA[A-Z0-9]{16}|Bearer\s+[a-zA-Z0-9_-]{16}')
MODEL=re.compile(r'\b(?:winner|spread|total)/(?:team-residual|confidence-|football_|market|.*?/(?:ridge|extra_trees|huber_ridge))[^\s\"<>]*',re.I)

def require(ok,message):
    if not ok:raise ValueError(message)

def validate_navigation(html):
    class Links(HTMLParser):
        def __init__(self):super().__init__();self.ids=set();self.targets=[]
        def handle_starttag(self,tag,attrs):
            values=dict(attrs)
            if values.get('id'):self.ids.add(values['id'])
            if tag=='a' and values.get('href'):self.targets.append(values['href'])
    links=Links();links.feed(html)
    for target in links.targets:
        parsed=urlsplit(target)
        if not parsed.scheme and not parsed.netloc and not parsed.path and parsed.fragment:
            require(unquote(parsed.fragment) in links.ids,'A rendered in-page link has no static destination: '+target)

def clock(value):
    require(isinstance(value,str) and value,'Required original clock is missing')
    result=datetime.fromisoformat(value.replace('Z','+00:00'))
    require(result.tzinfo is not None,'Original clock lacks a timezone')
    return result

def public_values(value):
    if isinstance(value,dict):
        require(not(FORBIDDEN & value.keys()),'Private grid, recipe or source field reached public JSON')
        for item in value.values():public_values(item)
    elif isinstance(value,list):
        for item in value:public_values(item)
    elif isinstance(value,str):require(not PRIVATE.search(value) and not MODEL.search(value),'Private path or model identity reached public JSON')
    elif isinstance(value,float):require(math.isfinite(value),'Nonfinite public value')

def check_record(record,graded):
    require(record.get('graded')==graded,'Model and same-contract population denominators differ')
    require(record.get('selection_exposed') is True,'Retrospective model record omits its selection exposure')
    require(type(record.get('independent_forward')) is int and record['independent_forward']==0,'Retrospective model record claims independent forward grades')
    require(record.get('all_family_proven_best') is False and not record.get('proven_best') and not record.get('finite_registry_proven_best'),'Retrospective model record claims proven future superiority')
    for key in ('correct','control_correct'):
        require(type(record.get(key))is int and 0<=record[key]<=graded,'Invalid matched correct count')
    if 'wrong' in record:require(record['correct']+record['wrong']==graded,'Correct plus wrong does not equal the graded population')
    if 'direct' in record or 'fallback' in record:require(record.get('direct',0)+record.get('fallback',0)==graded,'Direct and fallback counts do not cover the matched population')
    paired=('both_correct','model_only_correct','control_only_correct','both_wrong')
    if all(key in record for key in paired):
        require(sum(record[key] for key in paired)==graded,'Paired outcome cells do not cover the matched population')
        require(record['model_only_correct']-record['control_only_correct']==record['correct']-record['control_correct'],'Paired gains and losses disagree with the reported difference')

def check_issue(row,asof):
    issue=clock(row.get('issue_utc'))
    require(issue<=asof,'Issue follows the forecast edition clock')
    for key in ('quote_utc','source_observation_utc'):require(clock(row.get(key))<=issue,'Source quote or observation follows its issue')
    for key in ('policy_selection_utc','feature_cutoff_utc','feature_available_utc','training_settlement_utc','weekly_freeze_utc'):
        if key in row and row[key] is not None:require(clock(row[key])<=issue,'Original '+key+' follows its issue')
    require(isinstance(row.get('state'),str) and row['state'],'Original issue state is missing')

def validate_data(data):
    require(data.get('schema')=='NFL_V16_PUBLIC_DASHBOARD_R1' and data.get('meta',{}).get('audience')=='public','Not a V16 public snapshot')
    public_values(data)
    asof=clock(data['meta']['as_of_utc']);fixtures=data['fixtures'];ids=[f['game_id'] for f in fixtures]
    require(len(ids)==len(set(ids)) and ids,'Fixture identity is duplicated or missing')
    bygame={f['game_id']:f for f in fixtures};models={m['id']:m for m in data['models']}
    require(len(models)==len(data['models']),'Public model alias is duplicated')
    require(all(re.fullmatch(r'NFL-V16-[A-Z0-9-]+',m,re.I) for m in models),'Private model ID reached the public registry')
    expected={(m,h,'native') for m in MARKETS for h in (*CUTOFFS,'T15_PREFERRED')}|{('winner',h,'two_yes') for h in (*CUTOFFS,'T15_PREFERRED')}
    panels=data['panels'];actual={(p['market'],p['cutoff'],p.get('design','native')) for p in panels.values()}
    require(actual==expected and len(panels)==len(expected),'An official cutoff, market or separate winner design is absent or duplicated')
    total_targets=0
    for panel in panels.values():
        targets=panel['targets'];require(set(targets)==set(ids),'A fixture disappeared from a cutoff coverage panel');total_targets+=len(targets)
        for gid,target in targets.items():
            if target.get('graded'):
                require(bygame[gid]['status']=='final' and target.get('eligible'),'A nonfinal or ineligible fixture received a binary grade')
                quote,observed,deadline=clock(target.get('quote_utc')),clock(target.get('source_observation_utc')),clock(target.get('deadline_utc'))
                require(quote<=deadline,'Graded target uses a quote after its cutoff')
                require(observed<=deadline,'Graded target uses a source observation after its cutoff')
                if panel['cutoff']=='T15_BEFORE':
                    require(quote<deadline and observed<deadline,'Strictly-earlier cutoff admitted an exact-boundary quote or source observation')
                if panel['cutoff']=='T15_EXACT':
                    require(observed==deadline and target.get('exact_native_state') is True and target.get('exact_time') is True,'Exact cutoff lacks a verified native state at its precise deadline')
            else:require(target.get('missing_reason') or target.get('grade_reason'),'An unavailable grade lacks its disposition')
        for population,view in panel['populations'].items():
            require(population in ('observed','exact','certified','all_three'),'Unknown evidence population')
            flag={'exact':'exact_time','certified':'certified_target','all_three':'all_three_graded'}.get(population)
            n=sum(bool(t.get('graded') and (flag is None or t.get(flag))) for t in targets.values())
            require(view['coverage']['graded']==n,'Coverage denominator does not match the fixture-level mask')
            rows=view.get('records',[]);require(len(rows)<=5 and len({r['model'] for r in rows})==len(rows),'Reviewed top-five model aliases are duplicated or overfilled')
            require([r['rank'] for r in rows]==list(range(1,len(rows)+1)),'Reviewed model ranks are not contiguous')
            for r in rows:
                require(r['model'] in models and models[r['model']]['market']==panel['market'],'Reviewed model belongs to another market')
                check_record(r['record'],n)
    selected=0
    for gid,markets in data.get('current_issues',{}).items():
        require(gid in bygame,'Current issue is outside the official fixture ledger')
        for market,row in markets.items():
            require(market in MARKETS and row['model'] in models and models[row['model']]['market']==market,'Current selected issue model/market differs')
            if row.get('pick'):check_issue(row,asof);selected+=1
    groups=data.get('weekly_rankings',[]);keys=set();weekly=0
    require(groups,'No selected early-cutoff weekly lists were published')
    for group in groups:
        key=(group['week_key'],group['market'],group['cutoff'],group['design'])
        require(key not in keys,'Weekly slate is duplicated');keys.add(key)
        require(group['market'] in MARKETS and group['cutoff'] in ('T5D','T1D'),'Weekly list has an unregistered market or early cutoff')
        require(group['model'] in models and models[group['model']]['market']==group['market'],'Weekly selected leader belongs to another market')
        picks=group['picks'];require(0<len(picks)<=5 and len({p['game_id'] for p in picks})==len(picks),'Weekly picks repeat a game or exceed five')
        require(group['shortfall']==5-len(picks) and group['eligible_slate']>=len(picks),'Weekly shortfall or slate denominator is hidden')
        for row in picks:
            require(row['game_id'] in bygame and bygame[row['game_id']]['week_key']==group['week_key'],'Weekly game belongs to another week')
            check_issue(row,asof);weekly+=1
    require({g['market'] for g in groups}==set(MARKETS) and {g['cutoff'] for g in groups}=={'T5D','T1D'},'A market or early ranking horizon is missing')
    require(data.get('circa',{}).get('summary'),'Separate Circa disposition is missing')
    return {'fixtures':len(fixtures),'panels':len(panels),'coverage_rows':total_targets,'selected_issues':selected,'weekly_groups':len(groups),'weekly_picks':weekly}

def csv_value(value):
    if value is None:return ''
    return str(value)

def validate_csvs(root,data):
    with (root/'selected-issues.csv').open(newline='') as f:actual=list(csv.DictReader(f))
    expected=[]
    for gid,markets in data['current_issues'].items():
        for market,row in markets.items():
            value={'game_id':gid,'market':market,'model_alias':row.get('model')}
            value.update({k:row.get(k) for k in ('contract_design','pick','purchased_side','control_pick','state','quote_utc','source_observation_utc','issue_utc','missing_reason')})
            expected.append({k:csv_value(v) for k,v in value.items()})
    require(actual==expected,'Selected issue CSV differs from its own public issue values or original clocks')
    with (root/'coverage.csv').open(newline='') as f:actual=list(csv.DictReader(f))
    expected=[]
    for panel in data['panels'].values():
        for gid,target in panel['targets'].items():
            value={'game_id':gid,'market':panel['market'],'contract_design':panel.get('design','native'),'cutoff':panel['cutoff']}
            value.update({k:target.get(k) for k in ('status','deadline_utc','quote_utc','source_observation_utc','graded','exact_native_state','exact_time','certified_target','all_three_graded','missing_reason','grade_reason')})
            expected.append({k:csv_value(v) for k,v in value.items()})
    require(actual==expected,'Coverage CSV omits or changes a fixture-market-cutoff disposition')

def validate_public_archive(root, data, proof):
    """Reconstruct the compact public registry and compare it to the qualified release."""
    if 'public_supplements_gzip' not in data:
        return data
    import base64
    import gzip
    from zipfile import ZipFile
    archive_spec=proof['canonical_public_archive']
    relative=Path(archive_spec['path'])
    require(not relative.is_absolute() and '..' not in relative.parts,'Public archive path must stay within the release')
    archive=root/relative
    require(hashlib.sha256(archive.read_bytes()).hexdigest()==archive_spec['sha256'],'Qualified public archive identity differs')
    with ZipFile(archive) as members:
        allowed={'input-clocks.html','outright-winners.html','archive/2026-12-11-v199/coverage.csv'}
        extra=proof.get('public_companions',[])
        require({item['path'] for item in extra}==allowed,'Unexpected companion selection')
        expected=set(FILES)|allowed|{'PUBLICATION.json','ROLE_VERIFICATION.json'}
        require(len(members.namelist())==len(expected) and set(members.namelist())==expected,'Unexpected public archive member')
        for item in extra:
            name=item['path'];content=members.read(name)
            require(content==(root/name).read_bytes() and hashlib.sha256(content).hexdigest()==item['sha256'],'Archived companion differs from delivery')
        original_receipt=json.loads(members.read('PUBLICATION.json'))
        for item in original_receipt['public_files']:
            content=members.read(item['path'])
            require(hashlib.sha256(content).hexdigest()==item['sha256'] and len(content)==item['bytes'],'Archived public file differs from original receipt')
        original=members.read('data.json')
    require(hashlib.sha256(original).hexdigest()==archive_spec['public_data_sha256'],'Qualified public JSON differs')
    document=dict(data)
    additions=json.loads(gzip.decompress(base64.b64decode(document.pop('public_supplements_gzip'),validate=True)))
    require(set(additions)<={'repricing','selected_waited','time_window_replay','selected_later_records','current_dispositions','cleared_issue_index','public_model_catalog'} and not (set(additions)&document.keys()),'Invalid packed public supplement')
    public_values(additions)
    document.update(additions)
    catalog=document.pop('public_model_catalog')
    restored=[]
    for entry in catalog['aliases']:
        alias,style_index=entry.split('|')
        style=catalog['styles'][int(style_index)]
        restored.append({'id':alias,**style,'name':style['name'].replace('{alias}',alias)})
    document['models']=restored
    require(document==json.loads(original),'Compact public edition differs from qualified values')
    return document


def validate_completed_operations(data):
    operations=data.get('operations',{});production=operations.get('production',{});current=operations.get('current_operation',{});counts=operations.get('counts',{})
    # The positive public schema omits the private completion boolean. Bind
    # completion through its exported verified status, identity and clock.
    status=production.get('status');require(isinstance(status,str) and status.startswith('VERIFIED_') and current.get('status')==status,'Completed production and displayed operation status differ or are missing')
    source=data.get('meta',{}).get('source_production')
    require(isinstance(source,str) and source and production.get('summary')==source,'Completed operation refers to another production identity')
    completed=clock(data.get('meta',{}).get('production_completed_utc'))
    require(clock(production.get('at_utc'))==completed and clock(current.get('as_of_utc'))==completed,'Completed operation lacks the authenticated completion clock')
    for key in ('running','active_workers'):require(type(counts.get(key)) is int and counts[key]==0,'Completed publication claims active or unmeasured '+key)

def self_tests(data):
    def rejected(label,change,restore):
        change()
        try:
            try:validate_data(data)
            except ValueError:return label
            raise AssertionError('Did not reject '+label)
        finally:restore()
    results=[]
    results.append(rejected('private recipe key',lambda:data.update(recipe={'kind':'invented'}),lambda:data.pop('recipe')))
    results.append(rejected('duplicate official fixture',lambda:data['fixtures'].append(data['fixtures'][0]),lambda:data['fixtures'].pop()))
    group=data['weekly_rankings'][0];pick=group['picks'][0];old=pick['issue_utc']
    results.append(rejected('issue before source observation',lambda:pick.update(issue_utc='2000-01-01T00:00:00Z'),lambda:pick.update(issue_utc=old)))
    results.append(rejected('repeated weekly game',lambda:group['picks'].append(pick),lambda:group['picks'].pop()))
    panel=next(iter(data['panels'].values()));original_targets=dict(panel['targets']);key=next(iter(original_targets))
    results.append(rejected('missing cutoff fixture',lambda:panel['targets'].pop(key),lambda:panel.__setitem__('targets',original_targets)))
    def field_rejected(label,row,key,value):
        missing=object();old=row.get(key,missing)
        return rejected(label,lambda:row.__setitem__(key,value),lambda:row.pop(key,None) if old is missing else row.__setitem__(key,old))
    before=next(r for r in data['panels']['spread|T15_BEFORE']['targets'].values() if r.get('graded'))
    exact=next(r for r in data['panels']['spread|T15_EXACT']['targets'].values() if r.get('graded'))
    results.append(field_rejected('historical source observation after cutoff',before,'source_observation_utc','2030-01-01T00:00:00Z'))
    results.append(field_rejected('strict-before boundary source observation',before,'source_observation_utc',before['deadline_utc']))
    results.append(field_rejected('exact cutoff without native evidence',exact,'exact_native_state',False))
    results.append(field_rejected('exact cutoff with an earlier observation',exact,'source_observation_utc','2000-01-01T00:00:00Z'))
    current=next(r for markets in data['current_issues'].values() for r in markets.values() if r.get('pick'))
    for field in ('policy_selection_utc','feature_cutoff_utc','feature_available_utc','training_settlement_utc','weekly_freeze_utc'):
        results.append(field_rejected(field+' after original issue',current,field,'2030-01-01T00:00:00Z'))
    record=data['panels']['spread|T15_EXACT']['populations']['observed']['records'][0]['record']
    results.append(field_rejected('retrospective record claiming independent grades',record,'independent_forward',record['graded']))
    results.append(field_rejected('retrospective record claiming proven superiority',record,'all_family_proven_best',True))
    results.append(field_rejected('retrospective record hiding selection exposure',record,'selection_exposed',False))
    return results

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--publication-receipt',type=Path);p.add_argument('--javascript-out',type=Path);p.add_argument('--self-test',action='store_true');args=p.parse_args();root=args.root
    data=json.loads((root/'data.json').read_bytes())
    if 'observed_weekly_source' in data:
        require(data.pop('observed_weekly_source')=='panel.weekly','Unknown weekly reference')
        for panel in data['panels'].values():
            observed=panel['populations']['observed'];require('weekly' not in observed,'Weekly references overlap')
            observed['weekly']=panel['weekly']
    counts=validate_data(data);html=(root/'index.html').read_text()
    embedded=re.search(r'<script\s+id="nfl-data"\s+type="application/json">(.*?)</script>',html,re.S)
    require(embedded is not None,'Delivered HTML lacks its self-contained public data')
    inline=json.loads(embedded.group(1))
    if 'public_data_gzip' in inline:
        import base64
        import gzip
        packed=inline.pop('public_data_gzip')
        extra=json.loads(gzip.decompress(base64.b64decode(packed,validate=True)))
        require(isinstance(extra,dict),'Embedded supplement is invalid')
        if 'public_panel_details' in extra:
            details=extra.pop('public_panel_details')
            require(isinstance(details,dict) and set(details)==set(inline['panels']),'Embedded panel roster differs')
            for key,fields in details.items():
                base=inline['panels'][key]
                require(set(fields)=={'targets','weekly','populations'} and base.keys().isdisjoint(fields),'Embedded panel fields overlap or are invalid')
                base.update(fields)
        require(inline.keys().isdisjoint(extra),'Embedded fields overlap')
        inline.update(extra)
    require(inline==data,'Delivered HTML data differs from the canonical JSON')
    validate_navigation(html)
    for name in FILES:
        value=(root/name).read_text();require(not PRIVATE.search(value) and not MODEL.search(value),'Restricted delivered bytes in '+name)
    validate_csvs(root,data)
    proof=json.loads((args.publication_receipt or root/'verification/v16-publication.json').read_bytes());public_values(proof)
    require(proof.get('status')=='PASS' and proof.get('source_production')==data['meta'].get('source_production'),'Completed publication provenance differs')
    require(proof.get('forecast_as_of_utc')==data['meta']['as_of_utc'],'Publication changed the forecast edition clock')
    full=validate_public_archive(root,data,proof)
    validate_selected_fields(full)
    oracle,clock_bases=verify_oracle(root,proof)
    counts['matched_grades_across_panels']=validate_coverage(full,oracle,clock_bases)
    require(order_digest(full)==proof['weekly_issue_order_sha256'],'Weekly issue ordering differs from its authenticated source')
    validate_completed_operations(data)
    files=proof.get('public_files',[])
    require(len(files)==len(FILES) and {item.get('path') for item in files}==set(FILES),'Boundary receipt does not cover exactly the five delivered public files')
    for item in files:
        raw=(root/item['path']).read_bytes();require(len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256'],'Public file changed after its boundary receipt')
    require(proof.get('private_candidate_grids_published') is False and proof.get('publication_reissues_forecasts') is False,'Public scope has changed')
    if args.javascript_out:
        scripts=[body for attrs,body in re.findall(r'<script([^>]*)>(.*?)</script>',html,re.S) if 'nfl-data' not in attrs and 'application/json' not in attrs]
        require(scripts,'No executable public UI script found');args.javascript_out.write_text('\n'.join(scripts))
    if args.self_test: counts['dated_public_assets_audited']=check_dated_archives(root)
    negative=(self_tests(data)+regression_checks(full,oracle,clock_bases)) if args.self_test else []
    print(json.dumps({'schema':'NFL_V16_PUBLIC_SNAPSHOT_CHECK_V1','status':'PASS',**counts,'negative_cases':negative,'provider_requests':0,'model_fits':0},indent=2))

if __name__=='__main__':main()
