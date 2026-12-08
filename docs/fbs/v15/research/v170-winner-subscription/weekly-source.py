import csv,gzip,io,json,sys,hashlib,zipfile
from datetime import datetime,timezone,timedelta
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import boto3
base=Path(__file__).resolve().parent;ed=base/'edition';home=Path.home();apps=[(169,'19b322529817'),(168,'70b52bc077d3'),(167,'dc9a38bed647'),(159,'5d56d5e24b00'),(158,'60a834a575d0'),(149,'64685e3a8efb')];sys.path[:0]=[str(home/f'sports_edge_lab_fbs_v{v}_{sig}.pyz') for v,sig in apps]
from fbs168_provider import QUERY,SPORT,cached_request,collect_candidates,schedule_names,ts,choose,enc,now
from odds167_owner import getkey
sc=json.loads((ed/'source-summary.json').read_bytes());s3=boto3.client('s3',region_name='us-west-2'); bucket='sagemaker-sports-edge-lab-560403859723-us-west-2';bh=sc['owner_board_sha256']; raw=s3.get_object(Bucket=bucket,Key='tracks/ncaaf/derived/fbs_v169/public/v1/sha256/'+bh+'/board.zip')['Body'].read();assert hashlib.sha256(raw).hexdigest()==bh
with zipfile.ZipFile(io.BytesIO(raw)) as z:games=list(csv.DictReader(io.StringIO(z.read('season.csv').decode('utf-8-sig'))))
week=list(csv.DictReader(io.StringIO((ed/'week.csv').read_text()))); rows=[g for g in games if str(g['game_id']) in {r['game_id'] for r in week}];mapper=schedule_names(games);key=getkey();event_q=dict(QUERY,markets='h2h,spreads,totals,alternate_spreads,alternate_totals')
reported=[];all_candidates=[]; start=ts(now());jobs=[]
for g in rows:
 old=[r for r in week if r['game_id']==g['game_id']];ids={r['provider_event_id'] for r in old};assert len(ids)==1
 clocks=[ts(r['subscribed_quote_utc']) for r in old if r['subscribed_quote_utc']];earliest=min(clocks); last_checked=ts(sc['archive_through_utc']);at=earliest.replace(minute=earliest.minute//5*5,second=59,microsecond=0)
 while at<=last_checked:
  jobs.append((g,ids.copy().pop(),at.strftime('%Y-%m-%dT%H:%M:%SZ')));at+=timedelta(minutes=5)
def fetch(job):
 g,eid,date=job;ep='historical/'+SPORT+'/events/'+eid+'/odds';data,rec,reused=cached_request(s3,key,ep,dict(event_q,date=date),'archive');stamp=data['timestamp'];event=data['data'];assert event['id']==eid and ts(stamp)<=ts(date) and abs((ts(event['commence_time'])-ts(g['scheduled_start_utc'])).total_seconds())<=7200
 candidates=collect_candidates(g,event,mapper,rec,stamp);return dict(game_id=g['game_id'],fixture=g['away']+' at '+g['home'],requested_utc=date,snapshot_utc=stamp,source_sha256=rec['sha256'],credits=0 if reused else rec['credits'],reused=reused,bookmakers=[b['key'] for b in event.get('bookmakers',[])],market_kinds=sorted({r['kind'] for r in candidates}),pairs=len(candidates)),candidates
with ThreadPoolExecutor(max_workers=6) as pool:
 for rec,rows in pool.map(fetch,jobs):reported.append(rec);all_candidates.extend(rows)
selected=list(choose(all_candidates).values());report=dict(checked_utc=now(),bookmaker='kalshi',provider='The Odds API',start_utc=start.isoformat(),fixture_markets=len(week),requests=reported,requests_done=len(reported),requests_total=len(jobs),reused=sum(r['reused'] for r in reported),credits=sum(r['credits'] for r in reported),outcome={r['kind']:{k:r[k] for k in ('game_id','quote_utc','snapshot_utc','ticker','paired_contracts') if k in r} for r in selected});report['issued_clocks_unchanged']=all(any(r['game_id']==t['game_id'] and r['kind']==t['kind'] and r['subscribed_quote_utc'] and ts(r['subscribed_quote_utc'])>=ts(t['quote_utc']) for r in week) for t in selected);(ed/'weekly-alternate-history.json').write_bytes(enc(report));(ed/'weekly-alternate-history-selected.private.json').write_bytes(enc(selected));print(json.dumps({k:v for k,v in report.items() if k!='requests'}))
