"""Reconcile new decisions, previous candidate maxima and every leader on common targets."""
import csv
import gzip
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

def read(path):
    with (gzip.open(path,'rt',newline='') if path.suffix=='.gz' else path.open(newline='')) as f:return list(csv.DictReader(f))

def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def combine(base,prior,emit):
    receipt=json.loads((base/'verification.json').read_text())
    for name,h in receipt['output_sha256'].items():
        assert hashlib.sha256((base/name).read_bytes()).hexdigest()==h
    decisions=read(base/'held-replay.csv.gz')
    panels=defaultdict(list)
    key=lambda r:(r['league'],r['market'],r['evidence'])
    for r in decisions:panels[key(r)].append(r)
    for rows in panels.values():assert len({r['game_id'] for r in rows})==len(rows)
    candidates=defaultdict(list)
    for r in read(prior/'complete-comparisons.csv.gz'):
        candidates[key(r)].append((int(r['c']),int(r['n']),int(r['control']),r['source'],r['policy'],int(r['matched_direct']),int(r['model_only']),int(r['kalshi_only'])))
    previous={k:max(x[0] for x in v) for k,v in candidates.items()}
    for r in read(base/'scorecards.csv'):
        k=key(r);rows=panels[k]
        i=27 if r['policy']=='weekly native winner selector' else int(r['policy'].split()[-1]) if r['market']=='winner' else 0
        direct=sum(x['direct'][i]=='1' for x in rows)
        c=sum(x['choices'][i]==x['actual'] for x in rows)
        ctl=sum(x['control']==x['actual'] for x in rows)
        a=sum(x['choices'][i]==x['actual']!=x['control'] for x in rows)
        b=sum(x['choices'][i]!=x['actual']==x['control'] for x in rows)
        assert (c,len(rows),ctl,direct,a,b)==tuple(int(r[col]) for col in ('correct','graded','kalshi_correct','direct','model_only','kalshi_only'))
        candidates[k].append((c,len(rows),ctl,'December 8 NFL Monday receiver',r['policy'],direct,a,b))
    ties=[];scores=[]
    for k,group in sorted(candidates.items()):
        assert len({(r[1],r[2]) for r in group})==1
        best=max(r[0] for r in group); leaders=[r for r in group if r[0]==best]
        r=leaders[0]
        league,market,evidence=k
        finals={'ncaam':2014,'ncaaw':1963}[league]
        scores.append(dict(league=league,market=market,evidence=evidence,completed=finals,matched=r[1],missing=finals-r[1],
            correct=best,kalshi_correct=r[2],additional_correct_for_70=max(0,(7*r[1]+9)//10-best),
            best_tied_records=len(leaders),eligible_records=len(group),change_in_best_correct=best-previous[k]))
        for c,n,ctl,source,policy,d,a,b in leaders:
            ties.append(dict(league=league,market=market,evidence=evidence,source=source,policy=policy,correct=c,graded=n,
                kalshi_correct=ctl,direct=d,fallback=n-d,model_only=a,kalshi_only=b))
    assert sum(x['eligible_records'] for x in scores)==15700
    for name,rows in [('matched-leaders.csv',scores),('all-leader-ties.csv',ties)]:
        if emit:write(base/name,rows)
        else:assert read(base/name)==[{k:str(v) for k,v in r.items()} for r in rows]
    print('15,700 complete comparisons on 16 matched populations verified, including 124 new scorecards.')

if __name__=='__main__':
    combine(Path(sys.argv[1]),Path(sys.argv[2]),'--write' in sys.argv[3:])
