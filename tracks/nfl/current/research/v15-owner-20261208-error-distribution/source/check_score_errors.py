"""Mutate all test-week and subsequent final scores and compare held-out decisions on real captured NFL contracts."""
import argparse
import csv
import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


def verify(root, reference, output):
    sys.path.insert(0,str((root/'scripts').resolve()))
    from cutoff_rank import clock,freeze
    from error_models import probabilities,candidates,probability
    from model_laws import Laws
    from frontier_inputs import read_data
    from types import SimpleNamespace

    options=SimpleNamespace(assets=root/'assets.json.gz',ledger=root/'ledger.csv',quotes_dir=root/'quotes',fixtures=root/'official-fixtures.csv')
    laws,fixtures=read_data(options)
    with (reference/'ontime-first-coverage.csv').open() as f:source=list(csv.DictReader(f))
    asof=clock(json.loads((root/'configuration.json').read_bytes())['release_as_of_utc'])
    from actual_clock import lane_data
    data,locks=lane_data(reference/'ontime-first-coverage.csv','ontime-first',asof)
    receipt=[]
    for w in (4,8,13):
        synthetic=[]
        for game in laws.ys.values():
            new=game.copy(); f=fixtures.get(game['game'],{})
            if int(f.get('week') or 0)>=w and game['season']==2026:
                new['ys']=[67,1] if game['ys']!=[67,1] else [1,67]
            synthetic.append(new)
        assets=dict(laws.a,history=synthetic)
        changed=Laws(assets)
        for (design,h,m),rows in data.items():
            if h not in ('T-5d','T-15m'):continue
            challenge=[r for r in rows if int(r['week'])==w]
            if not challenge:continue
            old,_,_=probabilities(h,m,challenge,laws,fixtures,locks[h],asof)
            new,_,_=probabilities(h,m,challenge,changed,fixtures,locks[h],asof)
            q=np.array([r['market_p'] for r in challenge])
            ctrl=np.array([r['control_side']=='YES' for r in challenge])
            total=0
            for name,key,alpha,t,invert in candidates(old,m):
                p=probability(key,alpha,invert,old,q);p2=probability(key,alpha,invert,new,q)
                if not np.array_equal(p,p2,equal_nan=True):raise ValueError(f'Held-week score perturbation changed {name} {h} {m} W{w}')
                total+=len(p)
            receipt.append(dict(week=w,horizon=h,market=m,held_games=len(challenge),unchanged_candidate_probabilities=total))
    output.write_text(json.dumps(dict(test='Final scores of all fixtures from the chosen test week onward replaced by divergent synthetic scores; empirical, robust and unadjusted probabilities remained identical for every tested specification.',cases=receipt,total=sum(r['unchanged_candidate_probabilities'] for r in receipt)),indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('root','reference','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();verify(a.root,a.reference,a.output)
