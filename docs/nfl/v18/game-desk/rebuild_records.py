"""Rebuild public historical comparisons from an authenticated grade export on final or run intake.

Takes no network actions. Each registry describes one frozen cohort of models. Do not use
this historical display order to change a model, a deadline or a forward issue.
"""
import argparse, csv, gzip, hashlib, io, json, os, tempfile
from collections import defaultdict, Counter
from fractions import Fraction
from pathlib import Path

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def rows(p):
    with (gzip.open if p.suffix=='.gz' else open)(p, 'rt', encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f)

def read_finals(p):
    ids=[r['game'] for r in rows(p) if r['season']=='2026']
    require(ids and len(ids)==len(set(ids)), 'Empty or repeated final IDs')
    return set(ids)

def audit(finals, registry, source):
    by=defaultdict(dict)
    keys=set()
    for r in registry:
        k=(r['panel'],int(r['rank']),r['model'])
        require(k not in keys and k[2], 'Duplicate or unnamed model')
        keys.add(k)
    require(keys and len(keys)==len({k[:2] for k in keys}), 'Missing or ambiguous frozen slots')
    reasons=Counter()
    for row in source:
        key=(row['panel'],int(row['rank']),row['model'])
        game=row['game']
        require(key in keys and game in finals, 'Model identity or final outside the frozen input')
        require(game not in by[key], 'Duplicate game in the same model slot')
        require(row['graded'] in ('True','False') and row['late'] in ('True','False'),'Bad grade or timing flag')
        if row['graded']=='True':
            require(row['control'] and row['pick'] and not row['reason'], 'Missing same-question call or control')
            require(all(row[f] in ('True','False') for f in ('correct','control_correct','direct')), 'Invalid decisive grade')
            kind=key[0].split('|')[2]
            if kind in ('total','spread'):
                a,b=row['pick'].split(),row['control'].split()
                require(len(a)==len(b)==2, 'Missing strike')
                x,y=map(Fraction,(a[1],b[1]))
                require(x==y if kind=='total' or a[0]==b[0] else x==-y,'Mismatched model and control lines')
        else:
            require(row['reason'] and not row['correct'] and not row['control_correct'],'Unexplained gap or missing call scored as loss')
            reasons[row['reason']]+=1
        by[key][game]=row
    require(set(by)==keys,'Dropped model')
    for key, games in by.items():
        require(set(games)==finals, 'Incomplete fixture census for '+str(key))
    panels=defaultdict(list)
    for key in sorted(keys):
        panels[key[0]].append(key)
    output=[]
    for panel,roles in sorted(panels.items()):
        for basis in ('strict','all'):
            sets=[{game for game,r in by[key].items() if r['graded']=='True' and (basis=='all' or r['late']=='False')} for key in roles]
            shared=set.intersection(*sets)
            for game in shared:
                require(len({(by[key][game]['control'],by[key][game]['control_correct'],by[key][game]['deadline']) for key in roles})==1,'Shared controls differ')
            hits=[sum(by[k][g]['correct']=='True' for g in shared) for k in roles]
            for k,eligible,w in zip(roles,sets,hits):
                output.append(dict(panel=panel,mode=basis,original_slot=k[1],model=k[2],finals=len(finals),
                    correct=sum(by[k][g]['correct']=='True' for g in eligible),graded=len(eligible),excluded=len(finals)-len(eligible),
                    matched_correct=w,matched=len(shared),market_correct=sum(by[k][g]['control_correct']=='True' for g in shared),
                    replay_rank=1+sum(h>w for h in hits) if shared else ''))
    return output,dict(sorted(reasons.items()))

def rebuild(finals, registry, ledger, target):
    report,reasons=audit(read_finals(finals),list(rows(registry)),rows(ledger))
    buf=io.StringIO(newline='')
    table=csv.DictWriter(buf,fieldnames=list(report[0]),lineterminator='\n')
    table.writeheader()
    table.writerows(report)
    b=buf.getvalue().encode()
    if not target.exists() or target.read_bytes()!=b:
        with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as tmp:
            tmp.write(b)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp.name,target)
    return dict(rows=len(report),finals=report[0]['finals'],ungraded_slots=reasons,sha256=hashlib.sha256(b).hexdigest())
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('finals','registry','ledger','target'):
        p.add_argument(arg,type=Path)
    a=p.parse_args()
    print(json.dumps(rebuild(**vars(a)),indent=2))
