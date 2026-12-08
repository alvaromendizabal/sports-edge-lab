"""Resume fixture-specific authenticated NFL historical milestone quotes on an owner run."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from pathlib import Path
from zipfile import ZipFile
import gzip,hashlib,json,re
from nfl_odds_source import dt,stamp,enc
from t15_support import atomic
from cutoff_report import read_frames,render,OnDiskFrames
from cutoff_book import book,load_catalog
from cutoff_sources import HORIZONS,initial,query

def _frozen(seed,cache,work):
    with ZipFile(seed/'frames.zip') as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('Duplicate cutoff source archive entries')
        for n in names:
            if not re.fullmatch(r'(?:snapshots|earlier|stored|native|native-endpoints|production|broad|bracket|source-proof)/[\w.+-]+\.json\.gz',n):raise ValueError('Unexpected cutoff archive path')
            dest=work/n
            if not dest.exists():atomic(dest,z.read(n))
    for dir_name in ('snapshots','earlier','stored','native','native-endpoints','production','broad','bracket','source-proof'):
        for p in (cache/dir_name).glob('*.json.gz'):
            dest=work/dir_name/p.name
            if not dest.is_file() or p.read_bytes()!=dest.read_bytes():atomic(dest,p.read_bytes())

def _official(fixtures,seed):
    registered={f['game_id']:dict(f) for f in json.loads((seed/'fixtures.json').read_bytes())}
    scores=json.loads(gzip.decompress((seed/'scores.json.gz').read_bytes()))
    for fresh in fixtures:
        gid=fresh['game_id']
        if not gid.startswith('2026_'):continue
        past=registered.get(gid,{})
        if past and (fresh.get('away',past['away']),fresh.get('home',past['home']))!=(past['away'],past['home']):raise ValueError('Fixture team identity changed')
        f=dict(past,game_id=gid)
        confirmation=fresh.get('official_confirmation') or {}
        for k in ('away','home','week','season_type','status','scheduled_start_utc','provider_event_id'):
            val=fresh.get(k)
            if val is not None and val!='':f[k]=val
        f.setdefault('season_type','PRE' if '_PRE_' in gid else 'REG')
        f['schedule_sha256']=fresh.get('source_sha256') or confirmation.get('page_sha256') or f.get('schedule_sha256','')
        if f.get('away') and f.get('home'):registered[gid]=f
        points=fresh.get('score') or confirmation.get('final_score') or {}
        official_hash=fresh.get('source_sha256') or confirmation.get('page_sha256')
        if (str(f.get('status','')).upper() in ('COMPLETED','FINAL') and set(points)>={'away','home'} and
            all(type(points[k]) is int and points[k]>=0 for k in ('away','home')) and re.fullmatch('[a-f0-9]{64}',official_hash or '')):
            scores[gid]=dict(score=points,source_sha256=official_hash)
    for gid,f in registered.items():
        if gid not in scores and f.get('schedule_sha256'):
            # Preserve the original official source-document reference on scheduled rows.
            # Their two score fields, native settlement and every graded outcome stay empty.
            scores[gid]=dict(source_sha256=f['schedule_sha256'])
    return sorted(registered.values(),key=lambda x:x['game_id']),scores

def refresh(client,fixtures,seed_dir,work_dir,progress,guard):
    seed=Path(seed_dir);out=Path(work_dir);out.mkdir(parents=True,exist_ok=True)
    persistent=Path(client.cache).parent/'forecast-cutoff-snapshots/v1'
    frame_dir=out/'frames'
    _frozen(seed,persistent,frame_dir)
    official,scores=_official(fixtures,seed)
    now=datetime.now(timezone.utc);needed=set()
    catalog=load_catalog(seed/'native-contracts.csv.gz')
    settlement=json.loads(gzip.decompress((seed/'settlements.json.gz').read_bytes()))
    from settled_contracts import validate
    for p in sorted((Path(client.cache).parent/'settled-contracts').glob('*.json')):
        data=p.read_bytes()
        if hashlib.sha256(data).hexdigest()!=p.stem:raise ValueError('Settlement checkpoint digest mismatch')
        batch=json.loads(data);validate(batch)
        for v in batch['markets']:
            t=v['ticker'];entry=dict(result=v['result'],settlement_ts=v['settlement_ts'],sha256=batch['receipt']['response_sha256'])
            old=settlement.get(t)
            if old and (str(old['result']).upper(),old['settlement_ts'])!=(entry['result'].upper(),entry['settlement_ts']):raise ValueError('Conflicting settled contract')
            if not old:settlement[t]=entry
    existing=(json.loads(gzip.decompress(p.read_bytes())) for p in (frame_dir/'snapshots').glob('*.json.gz'))
    known={(r['game_id'],r['horizon'],r['target_utc']):r for r in existing if r['horizon'] in HORIZONS}
    retryable=('HTTP 429','HTTP 500','HTTP 502','HTTP 503','HTTP 504','timed out','transport','credit','quota','budget','offline')
    for f in official:
        start=f.get('scheduled_start_utc')
        if not start:continue
        for h,minutes in HORIZONS.items():
            cut=dt(start)-timedelta(minutes=minutes);key=(f['game_id'],h,stamp(cut))
            prior=known.get(key)
            if cut<=now and (not prior or (f.get('provider_event_id') and prior.get('error')=='No signed matching provider event ID at cutoff') or any(x.lower() in (prior.get('error') or '').lower() for x in retryable)):needed.add(key)
    def persist(group,name,v):
        payload=gzip.compress(enc(v),mtime=0)
        for parent in (persistent,frame_dir):atomic(parent/group/name,payload)
    fresh=[]
    def checkpoint(f,h,target,o,why):
        v=dict(game_id=f['game_id'],horizon=h,target_utc=target,error=why)
        if o:v.update(o)
        persist('snapshots',f['game_id']+'__'+h+'.json.gz',v);fresh.append((f,v))
    guard();initial(client,official,progress,guard,now=now,on_row=checkpoint,need=needed)
    probes={}
    for f,v in fresh:
        if not any(book(f,m,v,catalog)[0]=={} for m in ('winner','spread','total')):continue
        target=dt(v['target_utc']);dates=[v.get('previous_timestamp') or stamp(target-timedelta(minutes=5))]
        if not v.get('event',{}).get('bookmakers'):dates.append(stamp(target-timedelta(hours=6)))
        eid=f.get('provider_event_id') or v.get('event',{}).get('id')
        if eid:
            for at in dates:probes[f['game_id'],at]=(f,eid)
    def recover(item):
        (gid,at),(f,eid)=item;guard()
        filename=gid+'__'+at.replace(':','')+'.json.gz'
        if (frame_dir/'earlier'/filename).is_file():return
        obs,why=query(client,f,eid,at);v=dict(game_id=gid,horizon='earlier',target_utc=at,error=why)
        if obs:v.update(obs)
        persist('earlier',filename,v)
    if progress:progress('Earlier purchased event snapshots',0,len(probes))
    with ThreadPoolExecutor(max_workers=client.workers) as pool:
        for i,_ in enumerate(pool.map(recover,probes.items()),1):
            if progress and (i%20==0 or i==len(probes)):progress('Earlier purchased event snapshots',i,len(probes))
    # Collect caps are tied to new fixture deadlines; all sealed historical work remains reusable.
    from recover_markets import collector
    scope={(f['game_id'],v['horizon']) for f,v in fresh}
    gaps={(f['game_id'],v['horizon']) for f,v in fresh if not all(book(f,m,v,catalog)[0] for m in ('spread','total'))}
    if scope:
        collector(client,official,out/'expanded-source',gaps,guard,progress,horizon_scope=scope,now=now)
        for p in (out/'expanded-source'/'broad').glob('*.json.gz'):
            persist('broad',p.name,json.loads(gzip.decompress(p.read_bytes())))
    sealed=json.loads((seed/'acquisition-window.json').read_bytes())
    seal_time=dt(sealed['data_freeze_utc'])
    for f in official:
        if not f.get('scheduled_start_utc') or not f.get('provider_event_id'):continue
        for h,mins in HORIZONS.items():
            target=dt(f['scheduled_start_utc'])-timedelta(minutes=mins)
            if target<=seal_time and (f['game_id'],h) not in scope:continue
            after=target+timedelta(minutes=5)
            if after>now or after>=dt(f['scheduled_start_utc']):continue
            name=f['game_id']+'__'+h+'__'+stamp(after).replace(':','')+'.json.gz'
            if (frame_dir/'bracket'/name).is_file():continue
            guard()
            v,why=query(client,f,f['provider_event_id'],stamp(after));obs=dict(game_id=f['game_id'],horizon='new-pregame-bracket',target_utc=stamp(after),error=why)
            if v:obs.update(v)
            persist('bracket',name,obs)
    guard();all_frames=OnDiskFrames(frame_dir)
    report=render(official,all_frames,catalog,scores,settlement,out,now=now)
    render(official,all_frames,catalog,scores,settlement,out/'closest',now=now,closest=True)
    if progress:progress('Checked fixture, horizon and market cells',report['reported_rows'],report['reported_rows'])
    atomic(out/'source-refresh.json',enc(dict(official_fixtures=len(official),newly_due_or_source_retried=len(needed),earlier_frames_queried=len(probes),original_snapshot_rows=len(known),checked_utc=stamp(now),source_statistics=client.telemetry())))
    return report
