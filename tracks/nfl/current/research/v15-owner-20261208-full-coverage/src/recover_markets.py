"""Recover separate paid league snapshots, alternative event keys and bracketing event menus."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime,timezone,timedelta
from collections import Counter,defaultdict
from pathlib import Path
import json,gzip,hashlib,threading
from nfl_odds_source import COMMON,MARKETS,dt,stamp,enc,Unavailable
from season_paid_pairs import NAMES
from cutoff_sources import HORIZONS,identity,query
from t15_support import atomic
def collector(client,fixtures,out,missing,guard=lambda:None,progress=lambda *args:None,horizon_scope=None,now=None):
    now=now or datetime.now(timezone.utc)
    out=Path(out);out.mkdir(exist_ok=True,parents=True);frames=out/'broad';frames.mkdir(exist_ok=True)
    by_pair=defaultdict(list)
    for f in fixtures:
        if f.get('scheduled_start_utc'):by_pair[f['away'],f['home']].append(f)
    def resolve(ev,sport):
        teams=tuple(NAMES.get(ev.get(k)) for k in ('away_team','home_team'))
        picks=[f for f in by_pair[teams] if ('PRE'==f['season_type'])==(sport.endswith('preseason')) and identity(f,ev)]
        return picks[0] if len(picks)==1 else None
    def note(f,ev,rec,doc,label,at):
        t=doc['timestamp']
        assert dt(t)<=dt(at)
        if dt(t)>=dt(f['scheduled_start_utc']):return
        blob=dict(game_id=f['game_id'],target_utc=at,horizon='r6-'+label,error='',snapshot_utc=t,previous_timestamp=doc.get('previous_timestamp'),next_timestamp=doc.get('next_timestamp'),event=ev,receipt=rec,acquisition=label)
        token=hashlib.sha256(enc([f['game_id'],rec['raw_sha256'],ev['id']])).hexdigest();p=frames/(f['game_id']+'__'+token+'.json.gz')
        if not p.exists():atomic(p,gzip.compress(enc(blob),mtime=0))
    jobs=set();candidates=defaultdict(set);pre=set();lock=threading.Lock()
    for f in fixtures:
        if not f.get('scheduled_start_utc'):continue
        sport='americanfootball_nfl'+('_preseason' if f['season_type']=='PRE' else '')
        done=str(f.get('status','')).upper() in ('FINAL','COMPLETED')
        for h,mins in HORIZONS.items():
            target=dt(f['scheduled_start_utc'])-timedelta(minutes=mins)
            if horizon_scope is not None and (f["game_id"],h) not in horizon_scope:continue
            if (not done and horizon_scope is None) or target>now:continue
            # Separate snapshots before and immediately after, always obtain the clock the provider actually served.
            probes=[('league',0),('league',5)]
            if (f['game_id'],h) in missing:
                probes+= [('inventory',0),('league',-24*60),('league',-3*24*60),('league',-7*24*60),('league',-14*24*60),('league',-180),('league',60)]
            for mode,delta in probes:
                at=target+timedelta(minutes=delta)
                if at<=now and at<dt(f['scheduled_start_utc']):jobs.add((mode,sport,stamp(at)))
    error_counts=Counter();audits=[];facts=Counter()
    def get(j):
        mode,sport,at=j;guard();prefix='historical/sports/'+sport
        params=dict(COMMON,markets='h2h,spreads,totals',date=at) if mode=='league' else dict(date=at,dateFormat='iso')
        try:doc,r=client.get(prefix+('/odds' if mode=='league' else '/events'),params,historical=True)
        except Unavailable as e:
            with lock:error_counts[mode,str(e)]+=1;audits.append(dict(mode=mode,sport=sport,requested_utc=at,error=str(e)))
            return
        assert isinstance(doc['data'],list) and dt(doc['timestamp'])<=dt(at)
        matches=[]
        for ev in doc['data']:
            f=resolve(ev,sport)
            if not f or dt(doc['timestamp'])>=dt(f['scheduled_start_utc']):continue
            matches.append(f['game_id'])
            with lock:candidates[f['game_id']].add(ev['id']);facts[('matched events',mode)]+=1
            if mode=='league':note(f,ev,r,doc,'league',at)
        with lock:audits.append(dict(mode=mode,sport=sport,requested_utc=at,provider_snapshot_utc=doc['timestamp'],previous_timestamp=doc.get('previous_timestamp'),next_timestamp=doc.get('next_timestamp'),source_sha256=r['raw_sha256'],event_count=len(doc['data']),matched_fixtures=sorted(matches)))
    def run(pool,func,items,label):
        items=list(items);jobs={pool.submit(func,j):j for j in items}
        progress(label,0,len(items))
        for i,job in enumerate(as_completed(jobs),1):
            job.result()
            if i%100==0 or i==len(items):progress(label,i,len(items))
    with ThreadPoolExecutor(max_workers=client.workers) as pool:run(pool,get,sorted(jobs),'League and identity snapshots')
    atomic(out/'league-audit.json.gz',gzip.compress(enc(audits),mtime=0));atomic(out/'candidate-ids.json',enc({k:sorted(v) for k,v in candidates.items()}))
    # Target the previously missing single contracts. A staggered opening-to-kickoff sweep also
    # measures the nearest possible post-target observation, always before actual kickoff.
    fids={f['game_id']:f for f in fixtures};targets={}
    for gid,h in sorted(missing):
        f=fids[gid];sport='americanfootball_nfl'+('_preseason' if f['season_type']=='PRE' else '')
        start=dt(f['scheduled_start_utc']);target=start-timedelta(minutes=HORIZONS[h])
        for eid in set(candidates[gid])|({f['provider_event_id']} if f.get('provider_event_id') else set()):
            for delta in (5,15,60,180,360,720,1440,2880,4320,-30,-180,-720,-1440,-2880,-4320,-10080,-20160):
                t=target+timedelta(minutes=delta)
                if t>=start or t>now:continue
                targets[(sport,eid,stamp(t))]=f
    def event_task(item):
        (sport,eid,at),f=item;guard()
        try:doc,r=client.get('historical/sports/'+sport+'/events/'+eid+'/odds',dict(COMMON,markets=MARKETS,date=at),historical=True)
        except Unavailable as e:
            with lock:audits.append(dict(mode='event',sport=sport,game_id=f['game_id'],provider_event_id=eid,requested_utc=at,error=str(e)))
            return
        ev=doc['data'];valid=ev.get('id')==eid and identity(f,ev)
        if valid:note(f,ev,r,doc,'event',at)
        with lock:audits.append(dict(mode='event',sport=sport,game_id=f['game_id'],provider_event_id=eid,requested_utc=at,provider_snapshot_utc=doc['timestamp'],previous_timestamp=doc.get('previous_timestamp'),next_timestamp=doc.get('next_timestamp'),source_sha256=r['raw_sha256'],book_present=bool(ev.get('bookmakers')),identity_verified=valid))
    with ThreadPoolExecutor(max_workers=client.workers) as pool:run(pool,event_task,sorted(targets.items()),'Missing-contract event date bands')
    atomic(out/'recovery-audit.json.gz',gzip.compress(enc(audits),mtime=0))
    report={**client.telemetry(),'queries':len(audits),'league_and_inventory':len(jobs),'event_date_queries':len(targets),'captured_frames':len(list(frames.glob('*.gz'))),'scope_fixtures':len(fixtures)}
    atomic(out/'acquisition.json',enc(report));return report
