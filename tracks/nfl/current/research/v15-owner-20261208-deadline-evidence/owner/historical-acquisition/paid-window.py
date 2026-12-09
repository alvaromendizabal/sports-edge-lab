"""Recover paid NFL fixtures at native listing openings, throughout earlier windows, and on documented exchange market variants."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime,timedelta,timezone
from collections import Counter,defaultdict
from zipfile import ZipFile,ZIP_DEFLATED
import gzip,io,json,sys,hashlib,csv,os,boto3
home=Path.home();pyz=home/'NFL_V15_FULL_OWNER_d0d91610cb9b.pyz'
assert hashlib.sha256(pyz.read_bytes()).hexdigest()=='d0d91610cb9b17ed23a2e266445bd10fe526cb0b54f10888a1df85e90499443b'
sys.path.insert(0,str(pyz))
from nfl_odds_source import Client,dt,stamp,enc,COMMON,MARKETS,Unavailable
from cutoff_sources import identity
with ZipFile(pyz) as z,ZipFile(io.BytesIO(z.read('data/multi-cutoff/inputs.zip'))) as f:
 fixtures=json.loads(f.read('quotes/fixtures.json'));catalog=list(csv.DictReader(io.StringIO(gzip.decompress(f.read('quotes/native-contracts.csv.gz')).decode())))
 previous={n:list(csv.DictReader(io.StringIO(f.read('quotes/'+n+'.csv').decode()))) for n in ('T-1d','T-1h','T-5d')}
done=[x for x in fixtures if x.get('season_type')=='REG' and x.get('status')=='COMPLETED']
failed={r['game_id'] for h,ls in previous.items() for r in ls if r['market']=='spread' and r['season_type']=='REG' and r['fixture_status']=='COMPLETED' and not r['ticker']}
fs={f['game_id']:f for f in done}
opens=defaultdict(list)
for r in catalog:
 if r.get('official_2026_game_id') and r['opened_utc']:opens[r['official_2026_game_id'],r['market']].append(dt(r['opened_utc']))
work=home/'sports-edge-lab-work/nfl/research/NFL_V15_T15_MAXIMIN/provenance/odds-windows-20261208-late';work.mkdir(parents=True,exist_ok=True)
client=Client(work,work,lambda:None,workers=10)
jobs={}
def add(f,at,markets,method):
 if at>=dt(f['scheduled_start_utc']):return
 k=(f['game_id'],stamp(at),markets)
 jobs.setdefault(k,set()).add(method)
for game in sorted(failed):
 f=fs[game];kick=dt(f['scheduled_start_utc'])
 for m in ('winner','spread','total'):
  if not opens[game,m]:continue
  start=min(opens[game,m])
  for offset in (2,7,22,67,127,247): add(f,start+timedelta(minutes=offset),MARKETS,'native opening + minutes')
  at=start+timedelta(hours=7)
  while at<kick:
   add(f,at,MARKETS,'six-hour traversal during active contract listing');at+=timedelta(hours=6)
 for minutes in (7200,1440,60,15):
  t=kick-timedelta(minutes=minutes)
  for distance in (-136,-61,-31,-11,-6,-1,4,9,19,34,64,124):add(f,t+timedelta(minutes=distance),MARKETS,'bracket original cutoff through outages')
  add(f,t,'h2h,h2h_lay,h2h_3_way','full-game exchange shapes')
for f in sorted(done,key=lambda r:(r['week'],r['game_id']))[::12]:
 for m in (7200,1440,60):add(f,dt(f['scheduled_start_utc'])-timedelta(minutes=m),'h2h,h2h_lay,h2h_3_way','cross-season full-game winner audit')
stage=work/'signed-frames';stage.mkdir(exist_ok=True)
def one(job):
 game,when,markets=job;f=fs[game];eid=f['provider_event_id'];route='historical/sports/americanfootball_nfl/events/'+eid+'/odds'
 try:
  obj,r=client.get(route,dict(COMMON,markets=markets,date=when),historical=True)
 except Exception as e:
  return dict(game_id=game,at=when,markets=markets,status=type(e).__name__,diagnostic=str(e)[:90])
 event=obj.get('data') or {};ts=obj.get('timestamp') or '';valid=bool(ts and dt(ts)<=dt(when) and identity(f,event) and event.get('id')==eid)
 frame=dict(game_id=game,horizon='dated native listing window',target_utc=when,snapshot_utc=ts,receipt=r,event=event,error='' if valid else 'fixture identity or time mismatch',previous_timestamp=obj.get('previous_timestamp'),next_timestamp=obj.get('next_timestamp'))
 digest=hashlib.sha256(enc(frame)).hexdigest();p=stage/(game+'__'+digest+'.json.gz')
 if valid and not p.exists():p.write_bytes(gzip.compress(enc(frame),mtime=0))
 books=[b for b in event.get('bookmakers',[]) if b.get('key')=='kalshi']
 return dict(game_id=game,at=when,markets=markets,status=r['status'],source_sha256=r['raw_sha256'],snap=ts,validated=valid,book=bool(books),returned_keys=sorted({q['key'] for b in books for q in b.get('markets',[])}),method=sorted(jobs[job]))
results=[]
print('REGISTERED',len(jobs),len(failed),'gapped games',flush=True)
with ThreadPoolExecutor(max_workers=10) as pool:
 for i,item in enumerate(as_completed({pool.submit(one,k):k for k in jobs}),1):
  results.append(item.result())
  if i%100==0:print('Window',i,'/',len(jobs),'wire',client.wire,'credits',client.credits,flush=True)
report=dict(counts=dict(registered=len(jobs),gapped_fixtures=len(failed),wire=client.wire,cache_hits=client.reused,credits=client.credits,credits_remaining=client.remaining,status=dict(Counter(str(r['status']) for r in results)),frames=sum(r.get('validated',False) for r in results),with_book=sum(r.get('book',False) for r in results)),status='COMPLETE',results=sorted(results,key=lambda r:(r['game_id'],r['at'],r['markets'])))
path=work/'source-window.zip'
with ZipFile(path,'w',ZIP_DEFLATED,compresslevel=2) as z:
 for p in sorted(stage.glob('*.json.gz')):z.write(p,'window/'+p.name)
 z.writestr('audit.json.gz',gzip.compress(enc(report),mtime=0))
b=path.read_bytes();digest=hashlib.sha256(b).hexdigest();key='projects/nfl/v15/three-market/forecast-cutoffs/late-window/'+digest+'/paid-windows.zip'
s=boto3.client('s3',region_name='us-west-2');s.put_object(Bucket='sagemaker-sports-edge-lab-560403859723-us-west-2',Key=key,Body=b)
print('COMPLETE',json.dumps(dict(key=key,sha256=digest,bytes=len(b),counts=report['counts'])),flush=True)
