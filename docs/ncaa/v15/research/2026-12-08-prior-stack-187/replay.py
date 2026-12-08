"""Independent NCAA receiving elections on fixed paired prices and dated, earlier outcomes."""
import argparse,csv,gzip,hashlib,io,json,math
from collections import defaultdict
from datetime import datetime,timedelta,timezone
from itertools import product
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

GRID=list(product((0,28,84),(2,8,24),(.5,1.,2.)))
BASE=['kalshi','saved_forecast']+[f'residual_{h}d_{k}_{a:g}' for h,k,a in GRID]
STACK=['stack_full','stack_forecast','stack_residual']
EXTRA=['prior_residual_election','weekly_stack_election','prior_curve_election','weekly_curve_election','earlier_fixed_or_weekly_curve']
NAMES=BASE+STACK+EXTRA+['native_previous_season_election']
CURVES=['market','fixed','adaptive','half_fixed','half_adaptive']
PT=ZoneInfo('America/Los_Angeles')
def read(path):
 with (gzip.open(path,'rt') if str(path).endswith('.gz') else open(path)) as f:return list(csv.DictReader(f))
def write(path,rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 b=s.getvalue().encode();path.write_bytes(gzip.compress(b,mtime=0) if path.suffix=='.gz' else b)
def clock(s):return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp() if s else 0.
def freeze(c):
 d=datetime.fromtimestamp(c,PT);return datetime.combine(d.date()-timedelta(days=d.weekday()),datetime.min.time(),PT).timestamp()
def at(t):return datetime.fromtimestamp(t,timezone.utc).isoformat() if t else ''
def interval(c,n):
 p=c/n;z=1.959963984540054;den=1+z*z/n;mid=(p+z*z/(2*n))/den;err=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
 return round(mid-err,7),round(mid+err,7)
def fit(x,o,y):
 mean=x.mean(0);scale=x.std(0);scale[scale<1e-9]=1
 a=np.column_stack([np.ones(len(x)),(x-mean)/scale]);beta=np.zeros(a.shape[1])
 for _ in range(48):
  p=1/(1+np.exp(-np.clip(o+a@beta,-35,35)));step=np.linalg.solve(a.T@((p*(1-p))[:,None]*a)+8*np.eye(len(beta)),a.T@(p-y)+8*beta);beta-=step
  if abs(step).max()<1e-12:break
 return mean,scale,beta
def elect(votes,y,mask,prefer=0):
 order=[prefer]+[i for i in range(votes.shape[1]) if i!=prefer]
 counts=(votes[mask]==y[mask,None]).sum(0)
 return max(order,key=lambda i:counts[i])
def panel(prior,held):
 rows=prior+held;n=len(rows);start=len(prior);m=rows[0]['market'];lg=held[0]['league'];e=held[0]['evidence']
 y=np.array([r['actual']==r['positive'] for r in rows]);ctrl=np.array([r['control']==r['positive'] for r in rows])
 f=np.array([0 if not r['direct'] else 1 if r['direct']==r['positive'] else -1 for r in rows])
 price=np.array([bool(r['mp'] and r['mid']) for r in rows]);mp=np.array([float(r['mp'] or .5) for r in rows]);mid=np.array([float(r['mid'] or .5) for r in rows]);offset=np.log(mid/(1-mid))
 cut=np.array([clock(r['cutoff_utc']) for r in rows]);quote=np.array([clock(r['quote_utc']) for r in rows]);settle=np.array([clock(r['settled_utc']) for r in rows]);wk=np.array([freeze(t) for t in cut]);pi=np.arange(n)<start;cu=~pi
 early=quote<wk;valid=~early&price
 earlier=pi&(settle>cut)&(settle<wk[cu].min());assert earlier.sum()==len(prior)
 v=np.tile(ctrl[:,None],(1,len(NAMES)-1));d=np.zeros_like(v)
 curves=np.array([[x=='1' for x in r['curve_bits']] for r in rows]);dc=np.array([[x=='1' for x in r['curve_direct']] for r in rows]);curves[early]=ctrl[early,None];dc[early]=False
 feat=np.zeros((n,5));feat[:,0]=f;feat[:,4]=[int(r['orientation']) for r in rows]
 use=(f!=0)&~early;v[use,1]=f[use]>0;d[:,1]=use
 for lock in np.unique(wk):
  old=np.flatnonzero((wk<lock)&(settle>cut)&(settle<lock)&price)
  target=np.flatnonzero((wk==lock)&valid)
  for h in (0,28,84):
   effect=defaultdict(float);weight=defaultdict(float)
   for i in old:
    a,b=rows[i]['team_yes'],rows[i]['team_no']
    if not (a and b):continue
    w=2**(-(lock-settle[i])/86400/h) if h else 1.;delta=(float(y[i])-mp[i])*w
    effect[a]+=delta;effect[b]+=delta*(1 if m=='total' else -1);weight[a]+=w;weight[b]+=w
   for j,(half,k,mult) in enumerate(GRID,2):
    if half!=h:continue
    for i in target:
     a,b=rows[i]['team_yes'],rows[i]['team_no']
     if not (a and b) or mp[i]==.5:continue
     u=(effect[a]/(weight[a]+k)+(1 if m=='total' else -1)*effect[b]/(weight[b]+k))/2
     if weight[a]+weight[b]>0:
      p=mp[i]+mult*u;v[i,j]=ctrl[i] if abs(p-.5)<1e-12 else p>.5;d[i,j]=True
     if (h,k,mult)==(84,8,1):feat[i,1:4]=(u,f[i]*abs(u),abs(mp[i]-.5)*u)
 params=[];fitmask=earlier&valid
 for j,cols in enumerate(([0,1,2,3,4],[0],[1]),len(BASE)):
  if not fitmask.any():continue
  x=feat[:,cols];mu,scale,beta=fit(x[fitmask],offset[fitmask],y[fitmask])
  p=1/(1+np.exp(-np.clip(offset+beta[0]+((x-mu)/scale)@beta[1:],-35,35)))
  v[valid,j]=np.where(np.abs(p[valid]-.5)<1e-12,ctrl[valid],p[valid]>.5);d[valid,j]=True
  params.append(dict(league=lg,market=m,evidence=e,model=NAMES[j],train=int(fitmask.sum()),latest_prior_result_utc=at(settle[fitmask].max()),mean=mu.tolist(),scale=scale.tolist(),coefficient=beta.tolist()))
 i=elect(v[:,:len(BASE)],y,earlier);cr=elect(curves,y,earlier);v[:,-5]=v[:,i];d[:,-5]=d[:,i];v[:,-3]=curves[:,cr];d[:,-3]=dc[:,cr]
 locks=[]
 for lock in np.unique(wk[cu]):
  heldmask=(wk==lock)&cu;past=(wk<lock)&cu&(settle>cut)&(settle<lock)
  w=elect(v[:,:len(BASE+STACK)],y,past,i) if past.sum()>=32 else i
  cw=elect(curves,y,past,cr) if past.sum()>=32 else cr
  v[heldmask,-4]=v[heldmask,w];d[heldmask,-4]=d[heldmask,w];v[heldmask,-2]=curves[heldmask,cw];d[heldmask,-2]=dc[heldmask,cw]
  z=elect(v[:,[-3,-2]],y,past) if past.sum()>=32 else 0
  v[heldmask,-1]=v[heldmask,-3+z];d[heldmask,-1]=d[heldmask,-3+z]
  locks.append(dict(league=lg,market=m,evidence=e,lock_utc=at(lock),earlier_current=int(past.sum()),last_training_utc=at(settle[past].max()) if past.any() else '',prior_fit_rows=int(fitmask.sum()),prior_rows=int(earlier.sum()),prior_portfolio=BASE[i],weekly_portfolio=NAMES[w],prior_curve=CURVES[cr],weekly_curve=CURVES[cw],choice_fixed_weekly=['fixed','weekly'][z],held=int(heldmask.sum())))
 # Six native prior ballots, one per division/market, have no originally issued score
 # or earlier native matched result. The registered 29-way tie returns control.
 v=np.column_stack((v,ctrl));d=np.column_stack((d,np.zeros(n,dtype=bool)))
 scores=[];nheld=len(held);Y=y[cu];C=ctrl[cu];k=int((Y==C).sum())
 for j,policy in enumerate(NAMES):
  pred=v[cu,j];c=int((pred==Y).sum());a=int(((pred==Y)&(C!=Y)).sum());b=int(((pred!=Y)&(C==Y)).sum());lo,hi=interval(c,nheld);direct=int(d[cu,j].sum());assert c-k==a-b
  scores.append(dict(league=lg,market=m,evidence=e,policy=policy,correct=c,graded=nheld,kalshi_correct=k,direct=direct,fallback=nheld-direct,model_only=a,kalshi_only=b,wilson_low=lo,wilson_high=hi,signed_finals=(2014 if lg=='ncaam' else 1963),latest_official_finals=(2014 if lg=='ncaam' else 1964),missing_from_signed_finals=(2014 if lg=='ncaam' else 1963)-nheld,missing_from_latest_finals=(2014 if lg=='ncaam' else 1964)-nheld,extra_to_70=max(0,(7*nheld+9)//10-c),original_issues=0))
 decisions=[]
 for t,r in enumerate(held,start):
  decisions.append({**{k:r[k] for k in ('league','game_id','market','evidence','contract','ticker','cutoff_utc','quote_utc','snapshot_utc','actual','control','positive','negative','original_issue_utc','settled_utc','source_sha256')},'weekly_lock_utc':at(wk[t]),'price_status':r['price_status'],'new_policy_issue_utc':'','votes':''.join(v[t].astype(int).astype(str)),'direct_bits':''.join(d[t].astype(int).astype(str))})
 return scores,decisions,params,locks
def run(src,out):
 native_prior=read(src/'native-prior-elections.csv')
 assert len(native_prior)==6 and all(r['choice']=='kalshi' and not r['original_forecast_clock'] and r['earlier_native_targets']=='0' and clock(r['cutoff_utc'])<clock(r['native_outcome_at']) for r in native_prior)
 allprior=read(src/'prior-input.csv.gz');current=read(src/'current-input.csv.gz');cards=[];decisions=[];fits=[];locks=[];checks={}
 for lg,m,e in sorted({(r['league'],r['market'],r['evidence']) for r in current}):
  p=[r for r in allprior if (r['league'],r['market'])==(lg,m)];h=[r for r in current if (r['league'],r['market'],r['evidence'])==(lg,m,e)]
  c,v,f,l=panel(p,h);cards+=c;decisions+=v;fits+=f;locks+=l
  last=max(freeze(clock(r['cutoff_utc'])) for r in h)
  alt=[dict(r,actual=r['negative'] if r['actual']==r['positive'] else r['positive']) if freeze(clock(r['cutoff_utc']))==last else r for r in h]
  _,vt,ft,lt=panel(p,alt);assert f==ft and l==lt and [r['votes'] for r in v]==[r['votes'] for r in vt]
  checks['/'.join((lg,m,e))]=sum(freeze(clock(r['cutoff_utc']))==last for r in h)
 write(out/'scorecards.csv',cards);write(out/'held-decisions.csv.gz',decisions);write(out/'weekly-locks.csv',locks)
 (out/'prior-fits.json').write_text(json.dumps(fits,indent=2)+'\n')
 (out/'verification.json').write_text(json.dumps(dict(policy_order=NAMES,registration='4fedc15d305de073c2c79b5144c2ba4bf7ec55af',graded_rows=len(decisions),scorecards=len(cards),held_calls=len(decisions)*len(NAMES),prior_rows=len(allprior),last_week_inversion=checks,separate_native_exact_prior_election='one distinct exact native semifinal in each division and market; all 29 settings choose the shorter payout with zero earlier native targets and zero original forecast issues',zero_new_original_issues=True,canonical_promotions=0),indent=2)+'\n')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('source',type=Path);a.add_argument('out',type=Path);v=a.parse_args();v.out.mkdir(exist_ok=True,parents=True);run(v.source,v.out)
