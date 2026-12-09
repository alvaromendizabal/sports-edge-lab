"""Match each released forecast against its prior issue and attest all seven forecast tables."""
import csv,gzip,json,sys,hashlib
from datetime import datetime
from pathlib import Path
from collections import defaultdict
here=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(here/'src'),str(here.parent/'base/owner')]
from cutoff_issue_history import identity
from datetime import datetime
def rows(path):
    with gzip.open(path,'rt') if path.suffix=='.gz' else path.open() as f:return list(csv.DictReader(f))
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
receipt={}
for n in ('cutoffs-future.csv','team-yes-future.csv','frontier-future.csv','frontier-team-yes-future.csv','error-future.csv','frontier-live-inference.csv.gz','sports-all-games.csv'):
    old=rows(here/'frozen/previous'/n);new=rows(here/'reference'/n)
    priors={}
    for r in old:
        if r.get('issue_utc'):
            k=identity(r);v=stamp(r['issue_utc']);priors[k]=min(v,priors.get(k,v))
    inherited=fresh=0;bad=[]
    for r in new:
        if not r.get('issue_utc'):continue
        k=identity(r);t=stamp(r['issue_utc'])
        if k in priors:
            if priors[k]!=t:bad.append((r.get('game_id'),r.get('candidate'),r['issue_utc']))
            inherited+=1
        else:fresh+=1
    receipt[n]=dict(unchanged_predictions=inherited,new_or_changed_predictions=fresh,mismatches=bad[:8],mismatch_count=len(bad))
(here/'checks/forward-continuity.json').write_text(json.dumps(receipt,indent=2)+'\n')
assert not any(r['mismatch_count'] for r in receipt.values()),receipt
print(json.dumps(receipt))
