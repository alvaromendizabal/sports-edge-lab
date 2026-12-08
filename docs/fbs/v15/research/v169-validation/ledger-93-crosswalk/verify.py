"""Verify every public row count and frozen decision hash using Python's standard library."""
from pathlib import Path
import csv,gzip,io,json,hashlib
from collections import Counter,defaultdict
r=json.loads(Path('results.json').read_bytes());raw=list(csv.DictReader(io.StringIO(gzip.decompress(Path('decisions.csv.gz').read_bytes()).decode())))
def binary(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
counts=defaultdict(Counter);prior=set();sealed=[]
for v in raw:
    for k in ('direct','support'):v[k]=int(v[k])
    key=v['market'],v['panel'],v['policy']
    ident=(v['target_sha256'],v['policy']);assert ident not in prior;prior.add(ident)
    assert v['side'] in ('YES','NO') and v['control'] in ('YES','NO') and v['result'] in ('YES','NO')
    assert v['direct'] or v['side']==v['control']
    c=counts[key];correct=v['side']==v['result'];market=v['control']==v['result']
    for label,x in [('graded',1),('model',correct),('kalshi',market),('direct',v['direct']),('direct_correct',correct*v['direct']),('direct_kalshi',market*v['direct']),('fallback',1-v['direct']),('model_only',correct and not market),('kalshi_only',market and not correct)]:c[label]+=x
    sealed.append({k:v[k] for k in v if k!='result'})
assert hashlib.sha256(binary(raw)).hexdigest()==r['graded_decision_sha256']
assert hashlib.sha256(binary(sealed)).hexdigest()==r['seal_before_grade_sha256']
for v in r['scorecards']:
    key=v['market'],v['panel'],v['policy']
    assert all(v[k]==x for k,x in counts[key].items())
assert len(counts)==len(r['scorecards'])==21 and len(raw)==r['decision_count']==15993
for t,v in r['history_by_week'].items():
    assert not v['source_utc'] or v['source_utc']<t
    assert not v['last_maturity'] or v['last_maturity']<t
print('Verified',len(raw),'decisions and',len(counts),'scorecards')
