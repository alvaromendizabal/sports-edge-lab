"""Reconstruct holdout offset probabilities, uncertainty counts and prior-only fit gradients."""
import csv,gzip,hashlib,json,sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import numpy as np
def read(p):
 with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as h:return list(csv.DictReader(h))
def dt(s):return datetime.fromisoformat(s)
def ok(p):return 1/(1+np.exp(-np.clip(p,-45,45)))
def audit(out,l):
 dec=read(out/(l+'-offset-decisions.csv.gz'));weights=read(out/(l+'-offset-weights.csv.gz'));cards=read(out/(l+'-offset-scorecards.csv'));groups=defaultdict(list)
 for r in dec:groups[r['market'],r['evidence']].append(r)
 for w in weights:
  f=dt(w['freeze']);m=w['market'];e=w['evidence'];pen=int(w['penalty']);j=[1,4,16,64].index(pen);g=groups[m,e];past=[r for r in g if r['market_probability'] and r['settled_at'] and dt(r['settled_at'])<f and dt(r['freeze'])<f];assert len(past)==int(w['training'])
  held=[r for r in g if dt(r['freeze'])==f];assert len(held)==int(w['held'])
  if past:assert dt(w['latest_settlement'])==max(dt(r['settled_at'])for r in past)
  if len(past)<25:
   assert not w['coefficients'] and all(r['fitted']=='0' for r in held);continue
  x=np.asarray([json.loads(r['features'])for r in past]);y=np.array([r['positive']==r['actual']for r in past],dtype=float);p=np.asarray([float(r['market_probability'])for r in past])
  rms=np.maximum(.1,np.sqrt(np.mean(x*x,axis=0)));np.testing.assert_allclose(rms,json.loads(w['rms']))
  a=np.column_stack((np.ones(len(past)),x/rms));c=np.array(json.loads(w['coefficients']));grad=a.T@(ok(np.log(p/(1-p))+a@c)-y)+pen*c
  assert max(abs(grad))<1e-6
  for r in held:
   if not r['market_probability']:assert r['fitted']=='0';continue
   p=float(r['market_probability']);x=np.array([1]+list(np.array(json.loads(r['features']))/rms));prob=ok(np.log(p/(1-p))+x@c)
   assert abs(prob-json.loads(r['probabilities'])[j])<1e-10
 for card in cards:
  j=[1,4,16,64].index(int(card['penalty']));rr=groups[card['market'],card['evidence']]
  s=[((r['positive_bits'][j]=='1')==(r['positive']==r['actual']),r['control']==r['actual'],r['fitted']=='1') for r in rr]
  assert [len(s),sum(a for a,b,f in s),sum(b for a,b,f in s),sum(a and not b for a,b,f in s),sum(b and not a for a,b,f in s),sum(f for a,b,f in s)]==[int(card[k])for k in ('graded','correct','control_correct','model_only','kalshi_only','fitted')]
 return dict(division=l,scorecards=len(cards),decisions=4*len(dec),freezes=len(weights),decisions_sha256=hashlib.sha256((out/(l+'-offset-decisions.csv.gz')).read_bytes()).hexdigest())
if __name__=='__main__':
 out=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).parent
 print(json.dumps([audit(out,l)for l in ('ncaam','ncaaw')],indent=2))
