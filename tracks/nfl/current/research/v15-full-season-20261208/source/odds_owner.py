"""Integrate provider observations with immutable native targets and original NFL forecasts."""
import gzip,io,json,re
from pathlib import Path
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from zipfile import ZipFile
from collections import Counter
from nfl_odds_source import Client,enc,sha,dt,now,capture
from odds_native_terms import Metadata
from odds_history import historic_fixtures,assess
import native_v15
from t15_support import atomic

def provider(bundle,cache,out,guard,offline,workers,qualified_capture=False):
    seeds={}
    for member in sorted(k[5:] for k in bundle.manifest if re.fullmatch(r'data/odds-historical-(?:seeds|192|adjacent-[0-9]{3})\.zip',k)):
        if 'data/'+member not in bundle.manifest:continue
        with ZipFile(io.BytesIO(bundle.read(member))) as z:
            for n in z.namelist():
                if not re.fullmatch('[a-f0-9]{64}\\.json\\.gz',n):raise ValueError('Unrecognized provider seed member')
                key=n.split('.')[0]
                b=z.read(n)
                if key in seeds:
                    a=json.loads(gzip.decompress(seeds[key]));d=json.loads(gzip.decompress(b))
                    if a['receipt']['raw_sha256']!=d['receipt']['raw_sha256']:raise ValueError('Conflicting provider seed responses')
                else:seeds[key]=b
    original_id = None
    if qualified_capture:
        with ZipFile(io.BytesIO(bundle.read('qualified-paid-capture.zip'))) as captured:
            original_id=json.loads(captured.read('capture.json'))['original_request_utc']
            for name in captured.namelist():
                if name=='capture.json':continue
                data=captured.read(name)
                r=json.loads(gzip.decompress(data))['receipt']
                if r['request_id']+'.json.gz'!=name or r['route'].startswith('historical/'):
                    raise ValueError('Qualification capture has mismatched request identity')
                seeds[r['request_id']]=data
    client=Client(cache,out,guard,offline=offline or qualified_capture,workers=workers,seeds=seeds)
    from owner_catalog import from_csv
    client.owner_provider_ids=from_csv(bundle.read("owner-census/archived-future-provider-ids.csv"))
    client.prior_direct_checks=[r for n in ("week15-direct-event-check.json","week16-18-direct-event-check.json") for r in bundle.data("owner-census/"+n)["checks"]]
    client.qualification_capture_id=original_id
    return client

def enrich(meta,fixtures,obs,client,historical):
    needed=set()
    for f in fixtures:
        gd=f['game_id'];event=obs[gd].get('event') or {}
        for b in event.get('bookmakers',[]):
            if b['key']!='kalshi':continue
            for m in b.get('markets',[]):
                for r in m.get('outcomes',[]):
                    tick=r.get('sid') or '';ev=tick.rsplit('-',1)[0]
                    if re.fullmatch(r'KXNFL(?:GAME|SPREAD|TOTAL)-[A-Z0-9]+-[A-Z0-9.]+',tick) and tick not in meta.terms[ev] and tick not in meta.market[ev]:needed.add(tick)
    meta.prefetch(needed,client,historical=historical)
    if historical:meta.finalized.observe(fixtures,obs,client)
    for f in fixtures:meta.attach(obs[f['game_id']],f,None,historical=historical)

def live(fixtures,laws,client,meta,native,progress=None):
    from odds_current import render
    t=datetime.now(timezone.utc);day=t.astimezone(ZoneInfo('America/Los_Angeles')).date()
    eligible=[f for f in fixtures if f.get('scheduled_start_utc') and f.get('status') in ('SCHEDULED','PRE','UPCOMING','NOT_STARTED')
        and dt(f['scheduled_start_utc'])>t and dt(f['scheduled_start_utc']).astimezone(ZoneInfo('America/Los_Angeles')).date()<=day+timedelta(days=7)]
    from owner_catalog import inventory
    future=[f for f in fixtures if f.get('scheduled_start_utc') and dt(f['scheduled_start_utc'])>t and f.get('status') in ('SCHEDULED','PRE','UPCOMING','NOT_STARTED')]
    ready=client.wire
    all_observed=inventory(client,future,progress)
    enrich(meta,future,all_observed,native,False)
    client.enriched_season_observations=all_observed
    obs={f['game_id']:all_observed[f['game_id']] for f in eligible}
    entry=render(eligible,laws,obs,now())
    if getattr(client,'qualification_capture_id',None):
        entry['qualification_original_request_utc']=client.qualification_capture_id
        entry['source_use']='Authenticated saved provider response in bounded verification'
    entry.update(http_requests=client.wire-ready,provider='The Odds API',bookmaker='kalshi',attempted_utc=t.isoformat())
    # A positively observed provider menu without a same-ticker pair is a new observed gap.
    # Earlier issues remain separately preserved; an old quote must never overwrite this newer observation.
    for row in entry['rows']:
        record=obs[row['game_id']]
        if record.get('receipt') and not record.get('error') and not row.get('pick'):
            row.pop('source_failure',None)
            row['current_provider_response_without_usable_pair']=True
    entry['_private_odds_observations']=obs
    return entry

def restore(*,targets,seed,fixtures,client,status,guard,cache,out,recipe,winner,qualification=False,parent_recipes=(),**_):
    """Replay archived native input and recompute the actual selector; never fetch a price on a native route."""
    from native_queue import enc as qenc
    inputs={(r['fixture']['game_id'],r['market']):r for r in seed}
    rows=[];now_ts=datetime.now(timezone.utc).timestamp()
    for f in fixtures:
        if not f.get('scheduled_start_utc') or dt(f['scheduled_start_utc']).timestamp()-900>now_ts:continue
        for market in ('winner','spread','total'):
            key=f['game_id'],market;target=targets.get(key,{})
            if (target.get('selected') if market=='winner' else target.get('certified',{}).get('status') in ('selected','proven no two-sided contract')):continue
            guard();x=inputs.get(key);anchor=sha(qenc(x)) if x else None
            def identity(rec):return sha(qenc([key,f['scheduled_start_utc'],f.get('schedule_source_sha256'),anchor,rec]))
            bound=identity(recipe);p=None
            for prior in (recipe,*parent_recipes):
                pp=Path(cache)/'recovered'/(identity(prior)+'.json')
                if pp.is_file():p=pp;break
            reused=False
            if p:
                saved=json.loads(p.read_bytes());sig=saved.pop('sha256')
                if sig!=sha(qenc(saved)) or saved['key']!=p.stem:raise ValueError('Recovered native checkpoint mismatch')
                original=saved.get('input')
                if original:
                    if (original['fixture']['game_id'],original['market'])!=key or dt(original['fixture']['scheduled_start_utc'])!=dt(f['scheduled_start_utc']):raise ValueError('Recovered native fixture scope mismatch')
                    inputs[key]=original
                target=native_v15.decide(original) if original and market!='winner' else saved['target']
                if (target['game_id'],target['market'])!=key:raise ValueError('Recovered native target identity mismatch')
                targets[key]=target;reused=True
                obj=dict(key=bound,target=target,input=original);obj['sha256']=sha(qenc(obj))
                atomic(Path(out)/'checkpoints/recovered'/(bound+'.json'),qenc(obj))
            selected=bool(target.get('selected')) if market=='winner' else bool(target.get('certified',{}).get('selected'))
            absence=market!='winner' and target.get('certified',{}).get('status')=='proven no two-sided contract'
            rows.append(dict(game_id=key[0],market=market,dependency_sha256=bound,attempts=0,wire_calls=0,
                disposition='reused_selected' if selected else 'reused_absence' if absence else 'source_blocked',
                reused_input=reused,reason='Earlier authenticated native menu; provider snapshot coverage is independently reported',
                unresolved_competitors=target.get('certified',{}).get('blockers',[])))
    counts=dict(Counter(v['disposition'] for v in rows));q=dict(registered_T15_fixture_market_jobs=len(rows),
        dispositions=counts,rows=rows,rate_events=0,real_http=0,invocation_asof=now_ts,quote_source='The Odds API/Kalshi')
    atomic(Path(out)/'native-source-queue.json',enc(q))
    status.update(done=len(rows),total=len(rows),active=0,admitted=0,source_ready=0,source_cooling=0,source_jobs_attempted=0,source_wait=None)
    return inputs,[r for r in rows if r['disposition']=='source_blocked'],q

def panel(bundle,fixtures,laws,client,metadata,native,settler,cache,out,guard,qualification,progress):
    old,seeds=historic_fixtures(bundle)
    current=[f for f in fixtures if f.get('status')=='COMPLETED' and f.get('scheduled_start_utc')]
    if qualification:
        fids={'2025_19_HOU_PIT','2026_13_CAR_MIN'}
        games=[f for f in old+current if f['game_id'] in fids]
    else:
        from odds_2024 import fixtures as previous_season
        earlier=previous_season(bundle,cache,out,guard,client.offline)
        games=current+old+earlier
    import owner
    originals=owner.load_laws(bundle,None)
    for key,law in laws.items():
        if law:originals.setdefault(key,[]).append(law)
    if qualification:
        # Exercise bounded source access first, then replay all already held prices and
        # signed outcomes. The full-census pass cannot request new quotes.
        sample=assess(games,client,metadata,native,settler,originals,seeds,cache,out,guard,progress=progress)
        from odds_2024 import fixtures as previous_season
        prior=previous_season(bundle,cache,out,guard,True)
        cached=Client(cache,out,guard,offline=True,workers=client.workers,seeds=client.seeds)
        evidence=assess(current+old+prior,cached,metadata,None,None,originals,seeds,cache,out,guard,progress=progress)
        evidence['bounded_source_check_games']=len(games)
        evidence['bounded_source_check_matched']=sample.get('matched')
        evidence['full_census_cache_only']=True
        if cached.wire:raise ValueError('Qualification full-census replay opened a quote request')
        return evidence
    return assess(games,client,metadata,native,settler,originals,seeds,cache,out,guard,progress=progress)


def forward(bundle,entry,public):
    from leader_forward_v15 import decide,POLICY,data,module_sha,dependencies
    from odds_history import write_csv
    import leader_forward_v15
    cap=bundle.data('frozen-leader-panel.json')
    if (sha(data({k:v for k,v in cap.items() if k!='seal'}))!=cap['seal'] or cap['policy']!=POLICY
        or cap['inference_module_sha256']!=module_sha(leader_forward_v15) or cap['inference_dependencies']!=dependencies()):
        raise ValueError('Frozen-leader inputs or executable differ from original commitment')
    rows=[]
    for r in entry['rows']:
        gd=r['game_id'];m=r['market']
        out={k:r.get(k) for k in ('game_id','market','ticker','yes_label','no_label','yes_gross_payout','no_gross_payout','quote_observed_utc','provider_response_utc','provider_response_sha256')}
        out.update(issued_utc=entry['issued_utc'],original_policy_issue_utc=cap['issued_utc'],policy_sha256=cap['seal'],pick=None,status='provider pair unavailable')
        rows.append(out)
        if gd not in cap['fixtures']:out['status']='outside original frozen forward cohort';continue
        if not r.get('provider_response_sha256') or not r.get('yes_gross_payout') or not r.get('no_gross_payout'):continue
        try:
            from fractions import Fraction
            if not (dt(cap['issued_utc'])<=dt(out['issued_utc']) and dt(out['quote_observed_utc'])<=dt(out['provider_response_utc'])<=dt(out['issued_utc'])):raise ValueError('Quote or freeze after reissue')
            p,origin=decide(cap,gd,m,r['ticker'],r['yes_label'],r['no_label'],1/Fraction(r['yes_gross_payout']),1/Fraction(r['no_gross_payout']))
            side='YES' if p>.5 else 'NO'
            out.update(status='priced pregame',p_yes=p,side=side,pick=r['yes_label' if side=='YES' else 'no_label'],decision_source=origin)
        except (ValueError,KeyError,TypeError) as exc:out['status']=str(exc)
    write_csv(public/'odds-api-frozen-leader-previews.csv',rows)
    return rows
