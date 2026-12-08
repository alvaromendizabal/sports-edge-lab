#!/usr/bin/env python3
"""Replay NBA 183 in the NFL using only earlier, settled, identical contracts for training."""
import argparse,csv,gzip,hashlib,io,json,math
from collections import defaultdict
from datetime import datetime,timedelta,timezone
from fractions import Fraction
from itertools import product
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np

GRID=list(product((0,28,84),(2,8,24),(.5,1.,2.)))
BASE=['control','original forecast']+[f'team residual {h}d/{s}/{v:g}' for h,s,v in GRID]
STACK=['full preseason stack','forecast-only preseason stack','residual-only preseason stack']
POLICIES=BASE+STACK+['prior season pooled election','prior native exact election','earlier-settled weekly election']
PT=ZoneInfo('America/Los_Angeles')
EVIDENCE_SHA='00deaa934aca3a49b787a49b4e1975ecddd6e22aca77fbec48a845b6cfc1a863'
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def sha(b):return hashlib.sha256(b).hexdigest()
def csvfile(path,rows):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def wilson(k,n):
 p=k/n;z=1.959963984540054;c=1+z*z/n;mid=(p+z*z/2/n)/c;r=z*math.sqrt(p*(1-p)/n+z*z/4/n**2)/c
 return round(mid-r,6),round(mid+r,6)
def fit(x,offset,y):
 mean=x.mean(axis=0);scale=x.std(axis=0);scale[scale<1e-9]=1
 design=np.column_stack([np.ones(len(x)),(x-mean)/scale]);b=np.zeros(design.shape[1])
 for _ in range(48):
  p=1/(1+np.exp(-np.clip(offset+design@b,-35,35)));grad=design.T@(p-y)+8*b
  change=np.linalg.solve(design.T@((p*(1-p))[:,None]*design)+8*np.eye(len(b)),grad);b-=change
  if np.max(np.abs(change))<1e-12:break
 return mean,scale,b
def decision(p,control):return np.where(np.abs(p-.5)<1e-12,control,p>.5)
def data(R,fixtures):
 locks={}
 for game,start in fixtures.items():
  if not start:continue
  season,week,*_=game.split('_');key=int(season),int(week);dt=stamp(start).astimezone(PT)
  mon=dt.date()-timedelta(days=dt.weekday());lock=datetime.combine(mon,datetime.min.time(),PT)
  locks[key]=min(lock,locks.get(key,lock))
 for r in R:
  y,n=(1/Fraction(r[k]) for k in ('yes_gross','no_gross'))
  assert 0<y<=1 and 0<n<=1 and y+n>=1 and (y>n)==(r['control_side']=='YES')
  q=stamp(r['provider_snapshot_utc']);cut=stamp(r['cutoff_utc']);settle=stamp(r['settlement_utc'])
  assert q<=cut<settle and len(r['settlement_sha256'])==64 and (r['native_exact_eligible']!='True' or q==cut)
  g=r['game_id'];year=int(r['season']);wk=int(r['week']);away,home=g.split('_')[-2:];labels=r['labels']
  yes,no=(labels or [None,None]) if r['market']!='total' else ((away,home) if labels==['OVER','UNDER'] else (None,None))
  assert bool(r['model_correct']=='True')==(r['model_side']==r['settled_native_side'])
  assert bool(r['control_correct']=='True')==(r['control_side']==r['settled_native_side'])
  r.update(year=year,wk=wk,yes=yes,no=no,home=home,mp=float(y/(y+n)),mid=float((1+y-n)/2),quote=q,cut=cut,settle=settle,
           outcome=r['settled_native_side']=='YES',ctrl=r['control_side']=='YES',actual_saved=r['model_side']=='YES',direct=r['decision_source']=='direct',
           exact=r['native_exact_eligible']=='True',cert=r['native_marketwide_certified']=='True',freeze=locks[year,wk])
 return locks

def panel(rs,market,locks):
 N=len(rs);P=len(POLICIES);votes=np.zeros((N,P),dtype=bool)
 mp=np.array([r['mp'] for r in rs]);mid=np.array([r['mid'] for r in rs]);offset=np.log(mid/(1-mid));ctrl=np.array([r['ctrl'] for r in rs]);y=np.array([r['outcome'] for r in rs])
 original=np.array([r['actual_saved'] if r['direct'] else r['ctrl'] for r in rs]);dflag=np.array([r['direct'] for r in rs]);f=np.where(dflag,np.where(original,1.,-1.),0.)
 feat=np.zeros((N,5));feat[:,0]=f;votes[:]=ctrl[:,None];votes[:,1]=original;locks_report=[]
 for (year,wk),lock in sorted(locks.items()):
  held=[i for i,r in enumerate(rs) if (r['year'],r['wk'])==(year,wk)]
  if not held:continue
  old=[i for i,r in enumerate(rs) if (r['year'],r['wk'])<(year,wk) and r['settle']<lock]
  for half in (0,28,84):
   effect=defaultdict(float);weight=defaultdict(float)
   for i in old:
    r=rs[i];a,b=r['yes'],r['no']
    if not a:continue
    w=2**(-(lock-r['settle']).total_seconds()/86400/half) if half else 1.
    residual=(int(y[i])-mp[i])*w;effect[a]+=residual;effect[b]+=residual*(1 if market=='total' else -1);weight[a]+=w;weight[b]+=w
   for j,(h,s,mult) in enumerate(GRID):
    if h!=half:continue
    for i in held:
     r=rs[i];a,b=r['yes'],r['no']
     if not a or r['quote']<lock or mp[i]==.5:continue
     u=(effect[a]/(weight[a]+s)+(1 if market=='total' else -1)*effect[b]/(weight[b]+s))/2
     pred=mp[i]+mult*u;votes[i,2+j]=ctrl[i] if abs(pred-.5)<1e-12 else pred>.5
     if (h,s,mult)==(84,8,1.):
      feat[i,1]=u;feat[i,2]=f[i]*abs(u);feat[i,3]=abs(mp[i]-.5)*u
  locks_report.append(dict(market=market,season=year,week=wk,weekly_freeze_utc=lock.astimezone(timezone.utc).isoformat(),held=len(held),
   earlier_settlements=len(old),latest_training_settlement=max((rs[i]['settle'].isoformat() for i in old),default=''),earlier_2026=0,incumbent_choice='',weekly_choice=''))
 feat[:,4]=[0 if market=='total' or not r['yes'] else (1 if r['yes']==r['home'] else -1) for r in rs]
 cur=np.array([r['year']==2026 for r in rs]);early=np.array([r['quote']<r['freeze'] for r in rs]);votes[early,:]=ctrl[early,None]
 opening=min(r['freeze'] for r in rs if r['year']==2026)
 prior=np.array([r['year']==2025 and r['settle']<opening for r in rs]);exact=np.array([r['exact'] for r in rs]);cert=np.array([r['cert'] for r in rs])
 elect=[]
 for mask in (prior,prior&exact):
  correct=(votes[mask,:len(BASE)]==y[mask,None]).sum(0);elect.append(int(np.argmax(correct)))
 params=[]
 for j,select in enumerate(([0,1,2,3,4],[0],[1])):
  x=feat[:,select];mean,scale,b=fit(x[prior],offset[prior],y[prior]);pred=1/(1+np.exp(-np.clip(offset+b[0]+((x-mean)/scale)@b[1:],-35,35)))
  votes[:,len(BASE)+j]=decision(pred,ctrl);params.append(dict(stack=STACK[j],coefficients=b.tolist(),mean=mean.tolist(),scale=scale.tolist(),features=list(select)))
 i_pool,i_nat=elect;votes[:,-3]=votes[:,i_pool];votes[:,-2]=votes[:,i_nat];votes[early,:]=ctrl[early,None]
 for record in locks_report:
  if record['season']!=2026:continue
  wk=record['week'];lock=locks[2026,wk]
  ready=np.array([r['year']==2026 and r['wk']<wk and r['settle']<lock for r in rs])
  winner=i_pool;order=[i_pool]+[i for i in range(len(BASE+STACK)) if i!=i_pool]
  if ready.sum()>=32:
   ks=(votes[ready,:len(BASE+STACK)]==y[ready,None]).sum(0);winner=max(order,key=lambda i:ks[i])
  held=np.array([r['year']==2026 and r['wk']==wk for r in rs]);votes[held,-1]=votes[held,winner]
  record.update(earlier_2026=int(ready.sum()),incumbent_choice=POLICIES[i_pool],weekly_choice=POLICIES[winner])
 cards=[]
 for pop,keep in [('observed',cur),('exact_native',cur&exact),('marketwide_certified',cur&cert&exact)]:
  truth=y[keep];c=ctrl[keep];n=len(truth);kc=int(np.sum(c==truth));wks=np.array([r['wk'] for i,r in enumerate(rs) if keep[i]]);uniq=np.unique(wks)
  rsamp=np.random.default_rng(17009).integers(len(uniq),size=(3000,len(uniq)));week_size=np.array([(wks==w).sum() for w in uniq]);den=week_size[rsamp].sum(1)
  for j,name in enumerate(POLICIES):
   v=votes[keep,j];k=int(np.sum(v==truth));model_only=int(np.sum((v==truth)&(c!=truth)));control_only=int(np.sum((c==truth)&(v!=truth)));lo,hi=wilson(k,n)
   deltas=(v==truth).astype(int)-(c==truth).astype(int);agg=np.array([deltas[wks==w].sum() for w in uniq]);d=agg[rsamp].sum(1)/den
   cards.append(dict(market=market,population=pop,policy=name,correct=k,graded=n,accuracy=round(k/n,6),kalshi_correct=kc,model_only=model_only,kalshi_only=control_only,
    both_correct=k-model_only,both_wrong=n-k-control_only,additional_for_70=max(0,math.ceil(n*.70)-k),wilson95_low=lo,wilson95_high=hi,paired_week_bootstrap_low=round(float(np.quantile(d,.025)),6),paired_week_bootstrap_high=round(float(np.quantile(d,.975)),6),independent_issues=0))
 held=[]
 for i,r in enumerate(rs):
  if r['year']!=2026:continue
  held.append(dict(game_id=r['game_id'],market=market,ticker=r['ticker'],quote_utc=r['provider_snapshot_utc'],cutoff_utc=r['cutoff_utc'],original_forecast_utc=r['original_model_issue_utc'],original_side_issue_utc=r['original_side_issue_utc'],settlement_utc=r['settlement_utc'],result=r['settled_native_side'],control=r['control_side'],exact=r['exact'],certified=r['cert'],weekly_freeze_utc=r['freeze'].astimezone(timezone.utc).isoformat(),signed_orientation_available=bool(r['yes']),archived_forecast_direct=r['direct'],registered_votes=''.join('Y' if v else 'N' for v in votes[i])))
 prev=[]
 for mask,label in ((prior,'all 2025'),(prior&exact,'native exact 2025')):
  for j,name in enumerate(BASE):
   prev.append(dict(market=market,prior_scope=label,policy=name,correct=int(np.sum(votes[mask,j]==y[mask])),graded=int(mask.sum()),kalshi_correct=int(np.sum(ctrl[mask]==y[mask])),selected=j==elect[label=='native exact 2025'],last_settlement=max(rs[i]['settlement_utc'] for i in np.flatnonzero(mask))))
 return cards,held,locks_report,prev,params

def run(path,out):
 raw=path.read_bytes()
 if sha(raw)!=EVIDENCE_SHA:raise ValueError('Unrecognized evidence capsule')
 d=json.loads(gzip.decompress(raw));R=d['rows'];locks=data(R,d['fixtures']);out.mkdir(exist_ok=True,parents=True)
 cards=[];held=[];weeks=[];prior=[];fits={};invariance={}
 for index,m in enumerate(('winner','spread','total'),1):
  rows=sorted([r for r in R if r['market']==m],key=lambda r:(r['year'],r['wk'],r['game_id']))
  a,b,c,e,coef=panel(rows,m,locks);cards.extend(a);held.extend(b);weeks.extend(c);prior.extend(e);fits[m]=coef
  # Perturb only final held week outcomes; no future week can affect its own decisions.
  latest=max(r['wk'] for r in rows if r['year']==2026)
  modified=[dict(r,outcome=not r['outcome']) if r['year']==2026 and r['wk']==latest else r for r in rows]
  _,rerun,c2,e2,coef2=panel(modified,m,locks)
  assert [(v['game_id'],v['registered_votes']) for v in b]==[(v['game_id'],v['registered_votes']) for v in rerun] and c==c2 and coef==coef2 and e==e2
  invariance[m]=sum(r['game_id'].split('_')[1]==str(latest).zfill(2) for r in b)*len(POLICIES)
  print(f'Market {index}/3 · {m} · {len(a)} complete scorecards · {len(b)} held contracts',flush=True)
 for name,values in [('scorecards.csv',cards),('held-votes.csv',held),('weekly-locks.csv',weeks),('prior-elections.csv',prior)]:csvfile(out/name,values)
 (out/'stack-fit.json').write_text(json.dumps(fits,indent=2)+'\n');(out/'policy-order.json').write_text(json.dumps(POLICIES,indent=2)+'\n')
 missing=[dict(game_id=g,market=m,status=s,reason=r) for g,m,s,r in d['exceptions']];csvfile(out/'all-ungraded.csv',missing)
 orients=[dict(game_id=r['game_id'],market=r['market'],ticker=r['ticker'],season=r['year'],consequence='team calculation uses fixed market fallback') for r in R if r['labels'] is None];csvfile(out/'missing-orientation.csv',orients) if orients else (out/'missing-orientation.csv').write_text('game_id,market,ticker,season,consequence\n')
 summary=dict(source_sha256=EVIDENCE_SHA,checkpoint=d['checkpoint'],prior_graded=sum(r['year']==2025 for r in R),held_contracts=len(held),held_policy_calls=len(held)*len(POLICIES),registered_candidates=len(POLICIES),scorecards=len(cards),previous_season_ballot_scores=len(prior),weekly_market_folds=sum(r['season']==2026 for r in weeks),prior_only_stack_fits=9,component_base_refits=0,inversion_checks=invariance,original_issues_for_new_rules=0,proven_best=None)
 (out/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--evidence',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();run(a.evidence,a.output)
