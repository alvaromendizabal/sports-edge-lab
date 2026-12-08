"""NBA independent scientific qualification using the frozen owner and native source archive."""
import csv,datetime,functools,gzip,hashlib,importlib,io,json,os,pathlib,shutil,sys,time,traceback,zipfile
import boto3
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
P=pathlib.Path
BK=os.environ['NBA_RESEARCH_BUCKET']; PRE=os.environ['NBA_OWNER_S3_PREFIX'].rstrip('/')+'/'
RID='80cfada589d0cdd7720362ecfe81e67e9a42a8a698835c7074a5d9d07f087722'; MID='c4d44a7371260947a2d2c9f101878626cbb05461eb4be01517795799efb6f805'
NATIVE='75776e084fe15563d3145539310b8c8448d26785fed24c59c87562e96fbcabff'
PREFIX=PRE+'research/2026-12-08/qualified-336-'+RID+'/'; VS=PRE+'research/2026-12-08/fbs-v166-nba-routing/'
s3=boto3.client('s3',region_name='us-west-2');BASE=P('/opt/ml/processing/work');BASE.mkdir(parents=True,exist_ok=True)
OUT=BASE/'run';OUT.mkdir(exist_ok=True);CACHE=BASE/'cache';CACHE.mkdir(exist_ok=True)
CODE=BASE/'release';AS=CODE/'assets';PYZ=BASE/'nba_v15_owner_r1.pyz'
def sha(data):return hashlib.sha256(data).hexdigest()
def pin(p):return sha(p.read_bytes())
def get(key):return s3.get_object(Bucket=BK,Key=key,ExpectedBucketOwner=os.environ['NBA_EXPECTED_BUCKET_OWNER'])['Body'].read()
def fetch(key,path,expected):
 s3.download_file(BK,key,str(path))
 if expected and pin(path)!=expected:raise ValueError('Original object hash mismatch '+key)
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def note(part,total,name):
 e=dict(stage=part,total=total,name=name,utc=stamp());print(e,flush=True);s3.put_object(Bucket=BK,Key=PREFIX+'status.json',Body=json.dumps(e).encode())
def upload(p,path=None):
 name=path or p.name;s3.upload_file(str(p),BK,PREFIX+name);return pin(p)
def save(name,data):
 path=OUT/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(data,sort_keys=True,default=str)+'\n');upload(path,name)
def restore(name,m):
 a=m['files'][name];p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('wb') as f:
  for v in a['parts']:
   data=get(v['key'])
   if 'sha256' in v and sha(data)!=v['sha256']:raise ValueError('Broken original member '+name)
   f.write(data)
 if a.get('sha256') and pin(p)!=a['sha256']:raise ValueError('Broken original file '+name)
 return p
def rows(p):return [json.loads(l) for l in gzip.open(p)]
class Trace:
 def section(self,*a,**k):pass
 def finish(self,*a,**k):pass
 def activity(self,*a,**k):print('Substage',*a,flush=True)
 def update(self,**kw):
  if kw.get('done') in (1,5,15,30,336,1485,5808):print('Progress',str(kw)[:350],flush=True)
 def track(self,name,items,unit):print('Substage',name,len(items),unit,flush=True);return items
def independently_check(out,assets,current):
 from collections import Counter,defaultdict
 from fractions import Fraction
 from nba_global_historical import populations
 from nba_archived_laws import direct_ballots,targets_by_seal
 from v15_models import control
 from datetime import datetime,timezone,timedelta
 import sqlite3,statistics
 src=lambda n:csv.DictReader(gzip.open(out/n,'rt') if n.endswith('.gz') else (out/n).open())
 h=defaultdict(lambda:[0,0])
 for (year,tid),grp in populations(current,assets).items():h[year,tid]=[len(grp),sum(g['market']==g['settled_side'] for g in grp.values())]
 reg=json.loads((out/'full_historical_registration.json').read_bytes());db=sqlite3.connect(':memory:');db.execute('create table perf(y,t,k,c,d,f,a,b, primary key(y,t,k)) without rowid')
 for name in reg['source_tables']:
  arr=[]
  for r in src(name):
   n,m=h[r['season'],r['target_id']];identifier=r['method']
   if r.get('negative_control')=='True' or r.get('eligible_contender')=='False' or r.get('representation') in ('control','as_issued_conditional') or 'opposite_score_edge' in identifier or identifier in ('shorter_gross_buy_ask_payout','shorter_gross_payout'):continue
   c,d,f,a,b=(int(r.get(k) or 0) for k in ('correct','direct','fallback','model_only_correct','control_only_correct'))
   if not n or int(r['matched'] or 0)!=n or int(r['graded'] or 0)!=n or d+f!=n or int(r['matched_control_correct'] or 0)!=m:continue
   if name.startswith('direct_family_vote'):identifier='/'.join([r['timing_lane'],r['group'],identifier])
   arr.append([r['season'],r['target_id'],name.split('.')[0]+'/'+identifier,c,d,f,a,b])
  db.executemany('insert or replace into perf values(?,?,?,?,?,?,?,?)',arr)
 grades={(r['season'],r['target_id'],r['method']):r for r in src('full_historical_validation.csv')};yes=no=0
 for r in src('full_historical_choices.csv'):
  years=json.loads(r['training_seasons']);tid=r['target_id'];yr=r['held_season'];n,m=h[yr,tid]
  if not n or any(not h[y,tid][0] for y in years):
   assert r['status'].startswith('missing');no+=1;continue
  if len(years)==1:
   scores=dict(db.execute('select k,c from perf where y=? and t=? and d>0',(years[0],tid)));mark=h[years[0],tid][1]
  else:
   a,ka=h[years[0],tid];b,kb=h[years[1],tid];scores=dict(db.execute('select l.k,l.c*?+r.c*? from perf l join perf r using(k,t) where l.y=? and r.y=? and l.t=? and l.d>0 and r.d>0',(b,a,*years,tid)));mark=ka*b+kb*a
  scores['fixed_native_shorter_payout']=mark;best=max(scores.values());ties=sorted(k for k,s in scores.items() if s==best);win='fixed_native_shorter_payout' if mark==best else ties[0]
  assert len(scores)==int(r['candidates']) and win==r['nomination'] and ties==json.loads(r['historical_tied_ids']);held=grades[yr,tid,'nba_full_historical_single_'+str(len(years))+'_prior']
  val=db.execute('select c,d,f,a,b from perf where y=? and t=? and k=?',(yr,tid,win)).fetchone() or (m,0,n,0,0)
  assert val==tuple(int(held[k]) for k in ('correct','direct','fallback','model_only_correct','control_only_correct'));yes+=1
 db.close()
 fbs=json.loads(gzip.decompress((out/'fbs_grid_ballots.json.gz').read_bytes()));v=0
 for tid,group in fbs.items():
  names=group['names'];w=(len(names)+7)//8;packed=bytes.fromhex(group['packed_yes_rows']);options=[]
  for name in names:
   _,sp,bias,pull,mode=name.split(':');options.append((tuple(map(int,sp.split(','))),int(bias),int(pull),mode))
  for i,r in enumerate(group['contract_order']):
   source=r['points'];available=[p for p in source if p is not None];ctl=r['control']=='yes'
   if available:
    med=statistics.median(available);a,b,c=(p if p is not None else med for p in source);ori=1 if r['home']==r['yes_team'] else -1;strike=-float(Fraction(r['yes_handicap']))*ori;A,B,C=[(x-strike)*ori>0 for x in (a,b,c)];pull_dir=1 if ctl==(ori==1) else -1
   for j,((x,y,z),bias,pull,mode) in enumerate(options):
    pred=ctl
    if available:
     bucket=x*A+y*B+z*C;pred=((x*a+y*b+z*c)/4+bias+pull*pull_dir-strike)*ori>0
     if mode=='sign' and bucket!=2:pred=bucket>2
     if mode=='disagree_gross' and 0<bucket<4:pred=ctl
    assert bool((packed[i*w+j//8]>>(j%8))&1)==pred
    v+=1
 noms={(r['season'],r['market'],int(r['week']),r['selector']):r for r in src('nfl_week_grid_weeks.csv')}
 targets=targets_by_seal(current,assets)
 with gzip.open(out/'nfl_week_grid_decisions.jsonl.gz','rt') as f:heldn=list(map(json.loads,f))
 ids={r['nominee'].split('_')[3] for r in heldn if r['nominee']!='fixed_native_market'}
 direct=direct_ballots(out,targets,ids,{'raw','calibrated'});calls=0
 for r in heldn:
  t=targets[r['row_key']];p=float(control(t)[1]);side=t['control_side'];active=False
  snapshot=noms[r['season'],t['market_type'],int(r['week']),r['method'].removeprefix('nba_nfl_week_')];nom=snapshot['nomination'];assert nom==r['nominee']
  if snapshot['latest_prior_settlement']:assert datetime.fromisoformat(snapshot['latest_prior_settlement'].replace('Z','+00:00'))<datetime.fromisoformat(snapshot['earliest_cutoff_utc'].replace('Z','+00:00'))
  if nom!='fixed_native_market':
   _,_,_,rid,rep,ww,th,how=nom.split('_');item=direct.get((r['row_key'],rid,rep))
   if item:
    weight=float(Fraction(ww));p=weight*(1-item[1] if how=='inverted' else item[1])+(1-weight)*p;side='yes' if p>float(Fraction(th)) else 'no';active=True
  assert abs(float(r['p_yes'])-p)<1e-12 and r['vote']==side and active==(r['mode']=='direct');calls+=1
 return dict(historical_sqlite_selections=yes,historical_explicit_missing=no,fbs_scalar_policy_sides=v,nfl_selected_individual_calls=calls,nfl_chronology_snapshots=len(noms),mismatches=0)

def main():
 note(1,21,'Recover hash-bound original owner, 336 fixture census and scientific release')
 fetch(PRE+'releases/sha256/'+RID+'/nba_v15_owner_r1.pyz',PYZ,RID)
 with zipfile.ZipFile(PYZ) as z:z.extractall(CODE)
 sys.path.insert(0,str(CODE))
 from target_adapter import NativeArchive,collect_game
 from nba_alternate_markets import MarketArchive,SEED
 from nba_market_coverage import publish_coverage
 from owner_v15 import tables,science_rows
 from owner_reporting import publish_result
 from storage import put_lines,get_lines,verified_older_issues
 from nba_transfer_batch import run_transfers
 from nba_transfer_inventory import reconcile
 raw=get(PRE+'returns/manifests/sha256/'+MID+'.json')
 if sha(raw)!=MID:raise ValueError('Parent return manifest changed')
 m=json.loads(raw)
 for n in ('fixture_census.jsonl.gz','schedule_source_receipt.json','eligible_original_conditions.jsonl.gz','source/capsule.zip','latest_pregame_board.jsonl.gz','following_week_pregame_board.jsonl.gz','published_pregame_versions.jsonl.gz','published_pregame_grades.jsonl.gz','published_pregame_scorecards.json','target_manifest.jsonl.gz','settlement_ledger.jsonl.gz'):
  if n in m['files']:restore(n,m)
 original_targets=rows(OUT/'target_manifest.jsonl.gz')
 official=rows(OUT/'fixture_census.jsonl.gz');universe={g['game_id']:g for g in official};finals=[g for g in official if g['status']=='final']
 if len(finals)!=336:raise ValueError('Source does not contain 336 final games')
 cache=CACHE/'native_source';cache.mkdir(exist_ok=True)
 for p in (AS/'native_cache.zip',OUT/'source/capsule.zip'):
  with zipfile.ZipFile(p) as z:
   for name in z.namelist():
    if name.startswith('manifests/') or name.endswith('/'):continue
    if name.startswith('/') or '..' in P(name).parts:raise ValueError('Invalid source member path')
    z.extract(name,cache)
 provider=BASE/'provider_evidence.zip';fetch(os.environ['NBA_NATIVE_ARCHIVE_KEY'],provider,NATIVE)
 note(2,21,'Resolve every available native choice at exact scheduled tip minus fifteen minutes')
 native=NativeArchive(provider);alt=MarketArchive(AS/SEED);current=[]
 def one(g):return collect_game(g,cache,archive=native,online=False,alternate_archive=alt,assets_dir=AS)
 with ThreadPoolExecutor(max_workers=2) as executor:
  for i,targets in enumerate(executor.map(one,finals),1):
   if len(targets)!=5:raise ValueError('Incomplete fixture target set')
   current+=targets
   if i%48==0 or i==336:print('Sealed fixtures',i,'/336',flush=True)
 put_lines(OUT/'targets.jsonl.gz',current)
 cov=tables(OUT,universe,json.loads((OUT/'schedule_source_receipt.json').read_bytes()),current)
 coverage=publish_coverage(universe,current,cache,OUT)
 old={(t['game_id'],t['target_id']):t for t in original_targets}
 diff=Counter(r['target_id'] for r in current if r.get('ticker')!=old[r['game_id'],r['target_id']].get('ticker'))
 for n in ('targets.jsonl.gz','target_manifest.jsonl.gz','settlement_ledger.jsonl.gz','fixture_census.jsonl.gz','market_coverage.json'):upload(OUT/n)
 if (OUT/'shareable').exists():
  for p in (OUT/'shareable').glob('*'):
   if p.is_file():upload(p,'shareable/'+p.name)
 for p in (AS/'historical_sources').glob('odds-api-20261207.*'):upload(p,'historical-sources/'+p.name)
 save('capture_verification.json',dict(fixtures=len(finals),game_target_rows=len(current),native_source=NATIVE,alternate_asset=pin(AS/SEED),parent_return=MID,qualified_owner=RID,ticker_changes=dict(diff),coverage=coverage,seal_sha256=pin(OUT/'targets.jsonl.gz')))
 note(3,21,'Reprice original saved score laws before any transfer study')
 index={p.relative_to(CODE).as_posix():pin(p) for p in CODE.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='release_index.json'}
 originals=rows(OUT/'eligible_original_conditions.jsonl.gz');known={json.dumps(x,sort_keys=True) for x in originals}
 originals += [x for x in verified_older_issues(AS,current) if json.dumps(x,sort_keys=True) not in known]
 rt=Trace();scientific=science_rows(current,universe,AS,OUT,originals,CACHE,index,rt)
 note(4,21,'Reconcile donor registry and evaluate registered season-market challengers')
 reconcile(AS,OUT,CACHE,qualification=True);transfers=run_transfers(current,universe,AS,OUT,CACHE,index)
 plan=[('weekly_selector','weekly_selector'),('score_transport','score_transport'),('saved_review','saved_review'),('b101_replay','b101'),('pair_policy','pair_policy'),('direct_family_vote','direct_family_vote'),('native_neighbors','neighbors'),('four_way','four_way'),('sparse_tail','sparse_tail'),('womens_shrink','womens_shrink'),('nfl_tail','nfl_tail'),('fbs_points','fbs_points'),('fbs_grid','fbs_grid'),('nfl_week_grid','nfl_week_grid'),('fbs_archive_pool','fbs_archive_pool'),('global_historical','global_historical'),('full_historical','full_historical')]
 import gc
 for j,(key,fn) in enumerate(plan,5):
  note(j,21,'Evaluate '+key)
  transfers[key]=getattr(importlib.import_module('nba_'+key),'run_'+fn)(current,AS,OUT,CACHE,index,progress=rt);gc.collect()
 receipt=publish_result(OUT,universe,current,cov,scientific,transfers,stamp())
 save('independent_scalar_verification.json',dict(target_sha256=pin(OUT/'targets.jsonl.gz'),**independently_check(OUT,AS,current)))
 names=['full_historical','fbs_archive_pool','fbs_points','fbs_grid','nfl_week_grid','b101','saved_method','global_historical','v15_current_leaders','v15_science_summary','direct_family_vote','pair_policy','native_neighbors','nfl_tail','empirical_tail','womens_score_shrink','four_way','weekly_selector','score_transport','transfer_validation']
 dig={}
 for p in sorted(OUT.iterdir()):
  if p.is_file() and (any(p.name.startswith(n) for n in names) or p.name in ('owner_result.json','owner_report.md','saved_model_inventory.csv','saved_additional_game_decisions.csv.gz','v15_policy_game_rows.csv.gz','saved_historical_game_decisions.jsonl.gz','target_manifest.jsonl.gz','settlement_ledger.jsonl.gz')):dig[p.name]=upload(p)
 for k in ('completed-fixtures.csv','target-ledger.csv','scorecard.csv'):
  p=OUT/'shareable'/k
  if p.is_file():dig['shareable/'+k]=upload(p,'shareable/'+k)
 save('scientific_verification.json',dict(qualified_owner=RID,prior_return=MID,work_type='standalone full native scientific validation; no owner launch or production pointer write',source_coverage=coverage,fixture_count=336,fixture_target_rows=1680,as_of_utc=stamp(),parent_board_clocks='rendered from parent 23:22 UTC snapshot for scientific reporting only',target_seal_sha256=pin(OUT/'targets.jsonl.gz'),scores=receipt['scores'],goals=receipt['separate_70pct_spread_total'],summary={k:{n:v for n,v in s.items() if n in ('task_count','scored_comparisons','decisions','new_fits','scored_directly_current_recipes','model_ledgers','new_tasks','reused_tasks')} for k,s in transfers.items() if isinstance(s,dict)},files=dig))
 note(21,21,'All originally registered scientific work saved; validating post-freeze mapped routing supplement')
 extra=BASE/'postfreeze';extra.mkdir(exist_ok=True)
 for n,pin0 in [('registration.json','c7cd036d34356034e3c54d1641bc217ce01d5b89a9010ad5cbbf0ea16f1a5308'),('v166_routing.py','3a8dd75185fa45da452c7be464ca3eb43b7d73802806ffe92bb3ab4f671ffe3e')]:fetch(VS+n,extra/n,pin0)
 import runpy
 runpy.run_path(str(extra/'v166_routing.py'))['go'](OUT,PYZ,extra/'registration.json',extra/'results')
 for p in sorted((extra/'results').glob('*')):s3.upload_file(str(p),BK,VS+'results/'+p.name)
 note(21,21,'Complete: regraded all 336, published research tables and post-freeze supplemental results')
if __name__=='__main__':
 try:main()
 except BaseException as error:
  safe=dict(utc=stamp(),message=str(error),traceback=traceback.format_exc());print(safe,flush=True);s3.put_object(Bucket=BK,Key=PREFIX+'failure.json',Body=json.dumps(safe).encode());raise
