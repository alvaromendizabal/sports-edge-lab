"""Verify chronology, fixed policies, held selector and all paired results from public outputs."""
import csv,gzip,hashlib,json,sys
from collections import Counter,defaultdict
from datetime import datetime
from pathlib import Path
def read(p):
 with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as h:return list(csv.DictReader(h))
def dt(t):return datetime.fromisoformat(t)
def verify(out,l):
 rows=read(out/(l+'-weekly-decisions.csv.gz'));locks=read(out/(l+'-weekly-weights.csv.gz'));cards=read(out/(l+'-weekly-scorecards.csv'))
 names=list(dict.fromkeys(r['rule'] for r in cards));groups=defaultdict(list)
 for r in rows:groups[r['market'],r['evidence']].append(r)
 check=Counter()
 for lock in locks:
  weights=json.loads(lock['weights']);assert abs(sum(weights)-1)<1e-11 and min(weights)>0
  f=dt(lock['freeze']);pool=groups[lock['market'],lock['evidence']]
  hist=[x for x in pool if x['settled_at'] and dt(x['settled_at'])<f and dt(x['held_freeze'])<f]
  assert len(hist)==int(lock['prior_known'])
  if hist:assert max(dt(x['settled_at']) for x in hist)==dt(lock['maximum_prior_settlement'])
  else:assert lock['maximum_prior_settlement']==''
  if len(hist)>=25:
   rnk={i:sum((x['actual']==x['positive'])==(x['positive_bitmaps'][i]=='1') for x in hist) for i in range(8)}
   choice=max((2,0,1,3,4,5,6,7),key=lambda i:rnk[i])
  else:choice=2
  assert names[choice]==lock['selector_choice']
 for (m,e),rr in groups.items():
  for r in rr:
   bits=r['positive_bitmaps'];ix=names.index(r['selector']);assert len(bits)==9 and bits[-1]==bits[ix] and bits[0]==bits[4]
   assert dt(r['held_freeze'])<=dt(r['cutoff'])
  for i,name in enumerate(names):
   c=next(x for x in cards if (x['market'],x['evidence'],x['rule'])==(m,e,name))
   vals=[((r['positive_bitmaps'][i]=='1')==(r['positive']==r['actual']),r['control']==r['actual'])for r in rr]
   assert [len(vals),sum(x for x,k in vals),sum(k for x,k in vals),sum(x and not k for x,k in vals),sum(k and not x for x,k in vals)]==[int(c[k])for k in ('graded','correct','control_correct','model_only','kalshi_only')]
 return dict(division=l,scorecards=len(cards),decisions=len(rows)*len(names),weight_receipts=len(locks),
             rows_sha256=hashlib.sha256((out/(l+'-weekly-decisions.csv.gz')).read_bytes()).hexdigest())
if __name__=='__main__':
 d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
 print(json.dumps([verify(d,l) for l in ('ncaam','ncaaw')],indent=2))
