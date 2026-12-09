"""Merge signed event-level paid receipts and on-disk cutoff books for the December return."""
from pathlib import Path
import csv, gzip, hashlib, json, os, shutil, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from zipfile import ZIP_STORED, ZipFile, ZipInfo

base=Path('/mnt/data/nfl-round7'); capture=base/'quotes'; old=base/'base/frozen/quotes'; out=capture/'seed'
sys.path.insert(0,str(base/'base/owner'))
from cutoff_report import OnDiskFrames, render
from cutoff_book import load_catalog
from cutoff_sources import identity
from nfl_odds_source import dt, enc, stamp
from team_yes_quotes import write_team_offers
from stored_native_books import archived_frames
from n198_books import n198_frames

fixtures=json.loads((old/'fixtures.json').read_bytes());by_event={f['provider_event_id']:f for f in fixtures if f.get('provider_event_id')}
def returned_frames():
    with ZipFile(capture/'production.zip') as z:
        for name in z.namelist():
            if not name.startswith('checkpoints/odds-api-v1/'):continue
            saved=json.loads(gzip.decompress(z.read(name)));raw=saved['body'].encode(); receipt=saved['receipt']
            if hashlib.sha256(raw).hexdigest()!=receipt.get('raw_sha256'):raise ValueError('Paid source hash mismatch')
            if receipt.get('status')!=200 or receipt.get('params',{}).get('bookmakers')!='kalshi':continue
            obj=json.loads(raw);data=obj.get('data') if isinstance(obj,dict) else None
            if not isinstance(data,dict) or data.get('id') not in by_event:continue
            f=by_event[data['id']];ts=obj.get('timestamp');when=receipt['params'].get('date')
            if not ts or not when or dt(ts)>dt(when) or not identity(f,data) or dt(ts)>=dt(f['scheduled_start_utc']):continue
            yield dict(game_id=f['game_id'],horizon='Returned authenticated event odds',target_utc=when,snapshot_utc=ts,receipt=receipt,event=data,error='',previous_timestamp=obj.get('previous_timestamp'),next_timestamp=obj.get('next_timestamp'))
def window_frames():
    with ZipFile(capture/'paid-windows.zip') as z:
        for n in z.namelist():
            if n.startswith('window/'):yield json.loads(gzip.decompress(z.read(n)))
def digest(b):return hashlib.sha256(b).hexdigest()
def readers(p):return list(csv.DictReader(p.open()))
out.mkdir(exist_ok=True)
for p in old.iterdir():
    if p.name in ('frames.zip','T-5d.csv','T-1d.csv','T-1h.csv','all-pairs.csv.gz','capture-counts.json','team-yes.csv','acquisition-window.json'):continue
    shutil.copy2(p,out/p.name)
counts=Counter()
provenance={}
extra,superseded=n198_frames(capture/'n198-candles.zip',old/'frames.zip',fixtures,load_catalog(old/'native-contracts.csv.gz'),provenance)
counts['prior_same_clock_frames_pooled']=len(superseded)
with ZipFile(old/'frames.zip') as z, ZipFile(out/'frames.zip','w',ZIP_STORED) as sink:
    seen=set()
    for n in z.namelist():
        if n in superseded:continue
        raw=z.read(n);v=json.loads(gzip.decompress(raw));seen.add((v['game_id'],v.get('snapshot_utc'),(v.get('receipt') or {}).get('raw_sha256')))
        sink.writestr(z.getinfo(n),raw)
    archived=archived_frames(capture/'stored-native.zip',fixtures,load_catalog(old/'native-contracts.csv.gz'),provenance)
    for kind,frames in [('returned',returned_frames()),('window',window_frames()),('archived',archived),('hourly',extra)]:
        for f in frames:
            counts[kind+'_entries']+=1;key=(f['game_id'],f['snapshot_utc'],f['receipt']['raw_sha256'],f['native_market']) if kind in ('archived','hourly') else (f['game_id'],f['snapshot_utc'],f['receipt']['raw_sha256'])
            if key in seen:continue
            seen.add(key);raw=enc(f);name='earlier/'+f['game_id']+'__'+kind+'-'+digest(raw)+'.json.gz'
            sink.writestr(ZipInfo(name,date_time=(2026,12,9,0,0,0)),gzip.compress(raw,mtime=0));counts[kind+'_added']+=1
    counts['merged_frame_count']=len(sink.namelist())
shutil.copy2(capture/'stored-native.zip',out/'stored-native.zip')
shutil.copy2(capture/'n198-candles.zip',out/'n198-candles.zip')
archive_receipts=json.loads(gzip.decompress((old/'native-input-receipts.json.gz').read_bytes()));archive_receipts.update(provenance)
(out/'native-input-receipts.json.gz').write_bytes(gzip.compress(enc(archive_receipts),mtime=0))
class ArchiveFrames(OnDiskFrames):
    def __init__(self,z):
        self.z=z;self.names=defaultdict(list)
        for n in sorted(z.namelist()):self.names[n.split('/')[-1].split('__',1)[0]].append(n)
    def for_game(self,gid):
        for n in self.names[gid]:
            v=json.loads(gzip.decompress(self.z.read(n)));assert v['game_id']==gid;yield v
freeze=datetime.fromisoformat('2026-12-09T00:00:00+00:00')
with ZipFile(out/'frames.zip') as z:
    grouped=ArchiveFrames(z)
    catalog=load_catalog(old/'native-contracts.csv.gz');scores=json.loads(gzip.decompress((old/'scores.json.gz').read_bytes()));settle=json.loads(gzip.decompress((old/'settlements.json.gz').read_bytes()))
    report=render(fixtures,grouped,catalog,scores,settle,out,now=freeze)
    write_team_offers(out,(f for g in grouped.names for f in grouped.for_game(g)),old/'native-contracts.csv.gz',out/'team-yes.csv',{r['game_id']:r.get('schedule_sha256','') for r in fixtures})
deltas=[]
for h in ('T-5d','T-1d','T-1h'):
    a=readers(old/(h+'.csv'));b=readers(out/(h+'.csv'));assert len(a)==len(b)
    for p,q in zip(a,b):
        assert (p['game_id'],p['market'])==(q['game_id'],q['market'])
        if p['season_type']!='REG' or p['fixture_status']!='COMPLETED':continue
        changed=[k for k in ('ticker','yes_gross','no_gross','bookmaker_update_utc') if p[k]!=q[k]]
        if changed:deltas.append(dict(horizon=h,game_id=p['game_id'],market=p['market'],before_ticker=p['ticker'],after_ticker=q['ticker'],before_utc=p['bookmaker_update_utc'],after_utc=q['bookmaker_update_utc'],fields=changed))
for p,q in zip(readers(old/'team-yes.csv'),readers(out/'team-yes.csv')):
    if p['season_type']!='REG' or p['fixture_status']!='COMPLETED':continue
    if any(p[k]!=q[k] for k in ('team_a_yes_gross','team_b_yes_gross','quote_utc','team_a_ticker','team_b_ticker')):
        deltas.append(dict(horizon=p['horizon'],game_id=p['game_id'],market='paired team winner',before_utc=p['quote_utc'],after_utc=q['quote_utc']))
receipt=dict(source_counts=dict(counts),source_run='20261208T233637Z-f6cd8de98b',manifest_sha256=digest((capture/'manifest.json').read_bytes()),by_horizon=report['by_horizon'],changes=deltas,verified_paired_team={h:sum(bool(r['team_a_ticker']) for r in readers(out/'team-yes.csv') if r['horizon']==h and r['season_type']=='REG' and r['fixture_status']=='COMPLETED') for h in ('T-5d','T-1d','T-1h')})
(out/'paid-window-delta.json').write_text(json.dumps(receipt,indent=2)+'\n')
(out/'acquisition-window.json').write_text(json.dumps(dict(data_freeze_utc=freeze.isoformat(),original_return=receipt['source_run'],joined_fixtures=len(fixtures),source_frames=counts['merged_frame_count'],oldest_eligible='Use authentic contract quote window; nearest after deadline is retrospective'),sort_keys=True))
print('Merged',dict(counts),'selection changes',len(deltas),flush=True)
