"""Reprice signed NCAA Extra Trees totals, with all residual fits and nominations locked on prior settlements."""
import csv,gzip,io,json,os,sys,zipfile,datetime as dt,hashlib
from collections import defaultdict,Counter
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo
here=Path(__file__).parent
runtime=Path(os.getenv('NCAA_REVIEWED_WORK', 'science_work/reviewed')).resolve()
sys.path[:0]=[str(runtime),str(runtime/'runtime'),os.getenv('NCAA_REVIEW_DEPS','/dev/shm/ncaa_review_deps')]
from archive_panel import fixture_bindings
import numpy as np
import duckdb
pt=ZoneInfo('America/Los_Angeles')
controls=('ordinary_point','inverse_point','inverse_probability_045','inverse_probability_050','ordinary_probability_050')
def ts(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp() if s else float('nan')
def midnight(d):return dt.datetime.combine(dt.date.fromisoformat(d),dt.time.min,pt)
def csv_read(path):
 with (gzip.open(path,'rt') if str(path).endswith('.gz') else path.open()) as f:return list(csv.DictReader(f))
def output(path,rows):
 with (gzip.open(path,'wt',newline='') if str(path).endswith('.gz') else path.open('w',newline='')) as h:
  w=csv.DictWriter(h,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def bit(a):return np.packbits(a,bitorder='little').tobytes().hex()
def files():
 out={}
 for lg in ('ncaam','ncaaw'):
  pri=runtime/lg;src=Path(os.getenv('NCAA_ARCHIVE_INPUTS','science_work/intake200'));base=Path(os.getenv('NCAA_SIGNED_INPUTS','/dev/shm/ncaa_release1326/base'))
  with zipfile.ZipFile(base/(lg+'.zip')) as z:
   fixtures={x['game_id']:x for x in json.loads(z.read('state/fixtures.json'))}
  with zipfile.ZipFile(src/(lg+'_archive_inputs.zip')) as z:
   meta=json.loads(z.read('index.json'));assert hashlib.sha256(z.read('predictions.parquet')).digest()==hashlib.sha256((src/(lg+'.parquet')).read_bytes()).digest()
  gr=csv_read(pri/'reviewed-grades.csv.gz');fr={r['game_id']:r for r in csv_read(pri/'fixtures.csv')};out[lg]=(fixtures,meta,gr,fr,src/(lg+'.parquet'))
 return out
def study(lg,inputs,outdir):
 fi,meta,grades,fr,path=inputs;binding=fixture_bindings(fi,meta['events']);rows=sorted((r for r in grades if r['market']=='total' and r['status']=='graded'),key=lambda r:r['game_id']);n=len(rows)
 obj={i:m for i,m in enumerate(meta['models']) if m['family']=='extra_trees' and m['target']=='total' and set(m['training_seasons'] or []) and max(map(int,m['training_seasons']))<=2026}
 assert obj
 obs=np.array([r['actual']=='YES' for r in rows]);ctl=np.array([r['kalshi']=='YES' for r in rows]);indices=np.array([binding.get(r['game_id'],-1) for r in rows])
 truth=np.array([int(r['home_final'])+int(r['away_final']) for r in rows]);line=np.array([float(Fraction(r['threshold'])) for r in rows])
 assert np.all(obs==(truth>line))
 cut=np.array([ts(r['cutoff_utc']) for r in rows]);bound=np.array([(c if fr[r['game_id']]['stored_asof_schedule_verified']=='True' else min(c,midnight(r['date_pacific']).timestamp())) for r,c in zip(rows,cut)])
 wk=np.array([(midnight(r['date_pacific'])-dt.timedelta(days=midnight(r['date_pacific']).weekday())).timestamp() for r in rows]);settled=np.array([ts(r['native_settled_or_official_result_observed_at']) for r in rows])
 assert np.all(np.isnan(settled)|(settled>cut))
 groups={'observed':np.ones(n,bool),'exact':np.array([r['native_exact']=='True' for r in rows]),'certified':np.array([r['proven_optimal_menu']=='True' for r in rows])}
 # Calibration and direction steps below cannot see the outcome of the held week.
 dat=duckdb.sql('select model,event,prediction from read_parquet(?)',params=[str(path)]).fetchall()
 vs=defaultdict(dict)
 for i,j,p in dat:
  if i in obj:vs[i][j]=p
 cards=[];votes=[];locks=[];heads={};ballots={};trained=[];weights={}
 def scorecard(key,track,recipe,arm,commit,picks,support,qualification):
  for name,mask in groups.items():
   direct=mask&support
   cards.append(dict(division=lg,track=track,recipe=recipe,archive_object=key,policy=arm,cohort=name,correct=int(((picks==obs)&mask).sum()),graded=int(mask.sum()),kalshi_correct=int(((ctl==obs)&mask).sum()),direct=int(direct.sum()),direct_correct=int(((picks==obs)&direct).sum()),direct_kalshi=int(((ctl==obs)&direct).sum()),fallback=int((mask&~support).sum()),committed_utc=commit,qualification=qualification))
  votes.append(dict(division=lg,track=track,recipe=recipe,archive_object=key,policy=arm,positive_ballot=bit(picks),direct_mask=bit(support)))
 for i,m in sorted(obj.items()):
  key=m['prediction_sha256'];t=ts(m['committed_at']);v=np.array([vs[i].get(j,np.nan) for j in indices]);good=(indices>=0)&np.isfinite(v)&(t<=bound)
  p=np.full(n,np.nan)
  for w in sorted(set(wk)):
   train=(wk<w)&(settled<w)&good;hold=(wk==w)&good;cnt=int(train.sum())
   if not hold.any():continue
   trained.append(dict(division=lg,archive_object=key,week=dt.datetime.fromtimestamp(w,pt).date().isoformat(),earlier_eligible=cnt,held=int(hold.sum()),available=cnt>=16,latest_training_settlement_utc=dt.datetime.fromtimestamp(settled[train].max(),dt.timezone.utc).isoformat() if cnt else ''))
   if cnt>=16:
    residual=np.sort(truth[train]-v[train]);p[hold]=(cnt-np.searchsorted(residual,line[hold]-v[hold],side='right'))/cnt
  for arm in controls:
   direct=good if arm.endswith('point') else (good&np.isfinite(p))
   direction={'ordinary_point':v>line,'inverse_point':~(v>line),'inverse_probability_045':(1-p)>.45,'inverse_probability_050':(1-p)>.5,'ordinary_probability_050':p>.5}[arm]
   picks=np.where(direct,direction,ctl);branch=(key,arm);ballots[branch]=(m['track'],t,picks,direct);scorecard(key,m['track'],m['recipe_id'],arm,m['committed_at'],picks,direct,m['qualification'])
 # All candidate comparisons retain identical same-contract controls throughout.
 for track in sorted({m['track'] for m in obj.values()}):
  elected=ctl.copy();direct=np.zeros(n,bool)
  for w in sorted(set(wk)):
   train=(wk<w)&(settled<w);held=(wk==w)
   pool=[(int((p[train]==obs[train]).sum()),key,arm,p,d) for (key,arm),(k,t,p,d) in ballots.items() if k==track and t<w and (d&train).any()]
   best=sorted(pool,key=lambda x:(-x[0],x[1],x[2]))[0] if pool else None
   if best:
    c,key,arm,p,d=best;elected[held]=p[held];direct[held]=d[held]
   else:c,key,arm='','','paired Kalshi'
   locks.append(dict(division=lg,track=track,week=dt.datetime.fromtimestamp(w,pt).date().isoformat(),candidate_settings=len(pool),earlier=int(train.sum()),correct_on_earlier=c,archive_object=key,policy=arm,held=int(held.sum())))
  scorecard('',track,'weekly nomination','weekly earlier-only election','',elected,direct,'receiving-policy retrospective')
 # Compare fixed leaders on the FBS common three-market within-five-minute sensitivity.
 bygame=defaultdict(dict)
 for r in grades:bygame[r['game_id']][r['market']]=r
 near=[];counts={m:[0,0,0] for m in ('winner','spread','total')}
 for gid,rs in sorted(bygame.items()):
  eligible={m:x['status']=='graded' and 0<=ts(x['cutoff_utc'])-ts(x['snapshot_utc'])<=300 for m,x in rs.items()}
  common=len(eligible)==3 and all(eligible.values())
  record=dict(division=lg,game_id=gid,common=common)
  for m,x in rs.items():
   record[m+'_eligible']=eligible[m];record[m+'_gap']='' if eligible[m] else (x.get('missing_input') or x.get('audited_primary_missing_input') or 'Eligible snapshot exceeds five-minute difference'); record[m+'_model']=x.get('pick','') if common else '';record[m+'_control']=x['kalshi'] if common else ''
   if common:counts[m][0]+=int(x['pick']==x['actual']);counts[m][1]+=int(x['kalshi']==x['actual']);counts[m][2]+=1
  near.append(record)
 outdir.mkdir(parents=True,exist_ok=True)
 output(outdir/'scorecards.csv.gz',cards);output(outdir/'votes.csv.gz',votes);output(outdir/'residual-locks.csv.gz',trained);output(outdir/'nominations.csv',locks);output(outdir/'five-minute-fixtures.csv.gz',near)
 output(outdir/'contract-order.csv.gz',[dict(index=i,game_id=r['game_id'],scheduled_start=r['scheduled_start'],cutoff_utc=r['cutoff_utc'],line=r['threshold'],native_ticker=r['native_ticker'],actual=r['actual'],kalshi=r['kalshi'],exact=r['native_exact'],certified=r['proven_optimal_menu']) for i,r in enumerate(rows)])
 summary=dict(division=lg,objects=len(obj),object_track_counts=dict(Counter(m['track'] for m in obj.values())),settings=len(votes),scorecards=len(cards),source_dates=len(set(r['game_id'] for r in rows)),cohorts={},common_within_five=counts,registry_through=225,fit_rows=sum(r['available'] for r in trained),weekly_locks=len(locks),eligible_masks_hash=hashlib.sha256(b''.join(bytes.fromhex(r['direct_mask']) for r in votes)).hexdigest())
 for name in groups:
  eligible=[c for c in cards if c['cohort']==name];summary['cohorts'][name]={}
  for arm in [*controls,'weekly earlier-only election']:
   chosen=[c for c in eligible if c['policy']==arm];best=min(chosen,key=lambda c:(-c['correct'],c['archive_object'],c['track']))
   summary['cohorts'][name][arm]={k:best[k] for k in ('correct','graded','kalshi_correct','direct','direct_correct','direct_kalshi','archive_object','track','recipe')}
 (outdir/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 print(lg,summary['objects'],summary['common_within_five'],[(k,(v['correct'],v['direct'])) for k,v in summary['cohorts']['observed'].items()],summary['fit_rows'],flush=True)
if __name__=='__main__':
 for l,docs in files().items():study(l,docs,here/l)
