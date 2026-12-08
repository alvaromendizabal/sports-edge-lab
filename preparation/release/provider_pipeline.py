"""Finite per-league stage queue. Matched event-level requests include every full-game alternate."""
import concurrent.futures as cf
import datetime as dt
import json
from collections import defaultdict,deque,Counter
from zoneinfo import ZoneInfo
from provider_transport import Provider,SPORT,CORE,FULL,options,Gap,UTC
from shared_provider import matches,select
from provider_science import M,point,freeze,pick
from storage import save,sha,enc,now
from native_adapter import stamp,iso
from validation import timestamp,PT,score_history

def boardday(f,wall):
    if f['status'] not in ('upcoming','scheduled'):return False
    t=timestamp(f.get('scheduled_start'));day=t.astimezone(PT).date() if t else dt.date.fromisoformat(f['source_date'])
    today=wall.astimezone(PT).date();mon=today+dt.timedelta(days=7-today.weekday())
    return (not t or t>wall) and (today<=day<=today+dt.timedelta(days=7) or mon<=day<mon+dt.timedelta(days=7))

def join(fixtures,events):
    idx=defaultdict(list);east=ZoneInfo('America/New_York')
    for f in fixtures:
        for k in {f.get('source_date'),stamp(f['scheduled_start']).astimezone(east).date().isoformat() if f.get('scheduled_start') else None}:
            if k:idx[k].append(f)
    selected=defaultdict(list)
    for e in events:
        try:key=stamp(e['commence_time']).astimezone(east).date().isoformat()
        except (ValueError,KeyError,TypeError):continue
        eligible=[f for f in idx[key] if matches(dict(f,verified_unique_pair_date=True),e)]
        if len(eligible)==1:selected[eligible[0]['game_id']].append(e)
    return {k:v[0] for k,v in selected.items() if len(v)==1}

def aliases(o):
    mapping=json.loads(o.z.read('provider/'+o.league+'_team_aliases.json'))
    teams=mapping.get('teams',mapping.get('by_native_team',{}))
    for f in o.fixtures.values():
        for side in ('home','away'):
            t=teams.get(f.get(side+'_native_id'),{})
            if t:f[side+'_aliases']=sorted(set((f.get(side+'_aliases') or [])+list(t.get('aliases',[]))))
        if f.get('provider_event_id'):f['provider_event_ids']=[f['provider_event_id']]

def collect(o,slots,guard,progress,budget,key):
    aliases(o);provider=Provider(o,budget,key);base='sports/'+SPORT[o.league];wall=dt.datetime.now(UTC)
    live={g:f for g,f in o.fixtures.items() if boardday(f,wall)}
    groups=defaultdict(list)
    for f in o.fixtures.values():
        if f['status']=='completed' and f.get('scheduled_start'):
            groups[iso(stamp(f['scheduled_start'])-dt.timedelta(minutes=15))].append(f)
    if o.args.qualify:
        samples=[f for f in o.fixtures.values() if f['status']=='completed' and f.get('scheduled_start')]
        selected=sorted(groups,reverse=True)
        groups={c:groups[c] for c in selected[:1]}
    source=o.state/'provider_history.json';known=json.loads(source.read_bytes()) if source.exists() else {}
    livebook={};alljobs=set();queue=deque();pending={};errors=Counter()
    done=hits=failed=0;current_bulk_succeeded=False
    def add(route,par,scope,gid=None,front=False):
        identity=sha(enc([route,par,scope,gid]))
        if identity not in alljobs:
            alljobs.add(identity);j=(route,par,scope,gid);queue.appendleft(j) if front else queue.append(j)
    def consume(j,rec):
        nonlocal current_bulk_succeeded
        route,par,scope,gid=j;history=scope!='current';data=rec['data']
        if scope=='current' and gid is None and route.endswith('/odds'):current_bulk_succeeded=True
        raw=data['data'] if history else data;events=raw if isinstance(raw,list) else [raw]
        bucket=groups[scope] if history else list(live.values())
        subset=[o.fixtures[gid]] if gid else bucket
        mapped=join(subset,events)
        for g,event in mapped.items():
            f=o.fixtures[g];candidate=dict(f,verified_unique_pair_date=True)
            if not gid and not o.args.probe_interrupt:
                p=options(FULL)
                if history:p['date']=scope
                add(('historical/' if history else '')+base+'/events/'+event['id']+'/odds',p,scope,g,True)
            if route.endswith('/events'):continue
            if history:
                snap=stamp(data['timestamp']);cut=stamp(scope)
                if snap<=cut and stamp(event['commence_time'])==stamp(f['scheduled_start']) and not candidate.get('schedule_published_at') and not any(snap<=stamp(v['replaced_at'])<=cut for v in f.get('schedule_revisions',[])):
                    candidate['schedule_published_at']=iso(snap);candidate['schedule_sha256']=rec['sha256']
            sub=dict(rec,data={'timestamp':data['timestamp'],'data':event} if history else event)
            target=(known if history else livebook).setdefault(g,{})
            for m in M:
                old=target.get(m,{})
                if old.get('full_request') and not gid and old.get('schedule')==f.get('scheduled_start'):continue
                value=select(candidate,sub,m,cutoff=scope if history else None)
                target[m]=dict(value,cutoff=scope if history else None,schedule=f.get('scheduled_start'),full_request=bool(gid),schedule_witness=candidate.get('schedule_published_at'))
        if history and gid is None:
            for f in subset:
                if f['game_id'] not in mapped:
                    target=known.setdefault(f['game_id'],{})
                    for m in M:target.setdefault(m,dict(status='unavailable',reason='provider event or exact two-team identity unverified',source_sha256=rec['sha256'],cutoff=scope,schedule=f.get('scheduled_start')))
    def run():
        nonlocal done,hits,failed
        with cf.ThreadPoolExecutor(max_workers=slots) as ex:
            while queue or pending:
                guard.check()
                while queue and len(pending)<slots:
                    j=queue.popleft();pending[ex.submit(provider.get,j[0],j[1],3600 if o.args.qualify else 45)]=j
                progress.total=len(alljobs);progress.active=len(pending);progress.admitted=slots
                progress.stats['work_units']={'requested_or_reused':done,'ready':len(queue),'distinct_cutoffs':len(groups),'fixture_board':len(live),'budget':budget.summary()}
                if not pending:break
                ready,_=cf.wait(pending,timeout=2,return_when=cf.FIRST_COMPLETED)
                for fut in ready:
                    j=pending.pop(fut);done+=1
                    try:
                        rec,reused=fut.result();hits+=int(reused);o.lookup_count+=int(not reused);consume(j,rec)
                    except (Gap,ValueError,KeyError,TypeError) as exn:
                        failed+=1;errors[type(exn).__name__+': '+str(exn)[:160]]+=1
                    progress.item(done,len(alljobs),reused=hits,failed=failed)
                    if j[2]!='current' and done%16==0:save(source,known)
    add(base+'/odds',options(CORE),'current')
    if not o.args.probe_interrupt:add(base+'/events',{},'current')
    try:
        progress.stage(5,1,'current Kalshi book, individual winners and event alternatives',len(queue),2);run()
        h=score_history(list(o.fixtures.values()),o.assets,wall,latest_pregame=True);board={}
        for g,f in live.items():
            t=timestamp(f.get('scheduled_start')) or dt.datetime.combine(dt.date.fromisoformat(f['source_date']),dt.time.min,ZoneInfo('America/New_York')).astimezone(UTC)
            issued=dt.datetime.now(UTC)
            if issued>=t:continue
            p=point(o,f,wall,h,False)
            row=dict(game_id=g,home=f['home'],away=f['away'],scheduled_start=f.get('scheduled_start'),earliest_possible_start=iso(t),forecast_issued_at=p['forecast_issued_at'],latest_feature_at=p['latest_feature_at'],winner_pick=pick(f,'winner',p,None),predicted_total=p['predicted_total'],home_margin=p['home_margin'],markets={})
            for m in M:
                obs=livebook.get(g,{}).get(m)
                if not obs:
                    reason='official tip unverified' if not f.get('scheduled_start') else ('provider has no uniquely matched Kalshi market' if current_bulk_succeeded else next(iter(errors),'no verified provider response'))
                    old=(o.pregame_board or {}).get(g,{})
                    q=old.get('markets',{}).get(m,{})
                    if not current_bulk_succeeded and q.get('source_kind')=='The Odds API Kalshi' and q.get('model_pick') and (old.get('scheduled_start'),old.get('home'),old.get('away'))==(f.get('scheduled_start'),f['home'],f['away']):
                        row['markets'][m]=dict(q,last_known=True,refresh_issue=reason,state='last_known');continue
                    obs={'reason':reason}
                row['markets'][m]=freeze(o,f,m,p,obs,iso(issued),t)
            board[g]=row
        o.pregame_board=board;save(o.state/'latest_pregame_board.json',board)
        if o.args.probe_interrupt:return
        for scope in sorted(groups,reverse=True):add('historical/'+base+'/odds',dict(options(CORE),date=scope),scope)
        progress.stage(5,2,'historical cutoff batches and event alternatives',len(alljobs),2);run()
    finally:
        save(source,known);o.provider_history=known
        save(o.state/'provider_acquisition.json',dict(source='The Odds API / bookmaker kalshi',as_of=now(),requests_seen=len(alljobs),completed=done,reused=hits,failed=failed,work_pending=len(queue)+len(pending),source_gaps=dict(errors),quota=budget.summary(),fixtures_with_current_evidence=len(livebook),historical_cutoffs=len(groups)))
