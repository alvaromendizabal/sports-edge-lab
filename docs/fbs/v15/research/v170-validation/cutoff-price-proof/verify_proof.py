"""Independently reproduce the interval-constrained market sides and the per-fixture joint scores."""
import csv,gzip,io,json,zipfile,ast,hashlib
from fractions import Fraction
from itertools import product
from pathlib import Path
import numpy as np

def check(root,ret,old=None):
    load=lambda p:list(csv.DictReader(gzip.open(p,'rt')))
    contracts=load(root/'contract-proof.csv.gz')
    proofs=load(root/'fixture-proof.csv.gz')
    with zipfile.ZipFile(ret) as z:
        orig={(r['game_id'],r['kind'],r['ticker']):r for r in csv.DictReader(io.StringIO(gzip.decompress(z.read('V167_POSSIBLE_NATIVE_CONTRACTS.csv.gz')).decode()))}
        menus={(m['game_id'],m['kind']):m for m in map(json.loads,gzip.decompress(z.read('menus.jsonl.gz')).splitlines()) if str(m['season'])=='2026'}
        archived_rivals=(load(old/'V169_T15_POSSIBLE_COMPETITORS.csv.gz') if old else csv.DictReader(io.StringIO(gzip.decompress(z.read('v169-t15-possible-competitors.csv.gz')).decode())))
        rival={(r['game_id'],r['kind'],r['market_ticker']):r for r in archived_rivals}
    ticks=np.arange(1,101)
    yy,nn=np.meshgrid(ticks,ticks,indexing='ij')
    costs=101*np.maximum(yy,nn)+np.minimum(yy,nn)
    observed={}
    idx={}
    new_forced=0
    for r in contracts:
        key=(r['game_id'],r['kind']);ticker=r['ticker'];id=(*key,ticker)
        if r['observed_incumbent']=='True':
            item=next(m for m in menus[key]['members'] if m['ticker']==ticker)
            y,n=map(Fraction,(item['yes_ask'],item['no_ask']))
            sides={'YES' if y>n else 'NO'}
            assert (y*100).denominator==(n*100).denominator==1
            observed[key]=(int(100*(101*max(y,n)+min(y,n))),ticker)
        else:
            b=rival[id]
            yband,nband=ast.literal_eval(b['bounds'])
            assert all((Fraction(a)*100).denominator==1 for a in yband+nband)
            yl,yu,nl,nu=[int(Fraction(x)*100) for x in yband+nband]
            valid=(yy>=yl)&(yy<=yu)&(nn>=nl)&(nn<=nu)&(yy+nn>=101)
            limit,inc=observed[key]
            a,b1,_=ast.literal_eval(b['conditional_best_rank'])
            lower=100*(101*Fraction(a)+Fraction(b1))
            assert lower.denominator==1
            ok=valid&(costs>=int(lower))&((costs<limit)|((costs==limit)&(ticker<inc)))
            assert np.count_nonzero(ok)==int(r['feasible_tick_pairs'])
            sides=({'YES'} if (ok&(yy>nn)).any() else set())|({'NO'} if (ok&(yy<=nn)).any() else set())
            sides &= set(r['prior_control_sides'].split(','))
        assert sides==set(r['feasible_control_sides'].split(','))
        new_forced+=sides<set(r['prior_control_sides'].split(','))
        idx.setdefault(key,[]).append((orig[id],sides))
    for r in proofs:
        poss=set()
        key=r['game_id'],r['kind'];p=r['policy']
        for src,cs in idx.get(key,[]):
            for result in [src['native_result']] if src['native_result'] else ['YES','NO']:
                for m,c in product(src[p].split(','),cs):
                    poss.add((int(m==result),int(c==result)))
        if not idx.get(key):poss=set(product(range(2),repeat=2))
        assert poss=={tuple(map(int,x.split(','))) for x in r['joint_outcomes'].split('|')}
    return dict(independently_checked_candidate_contracts=len(contracts),conditional_price_grids_checked=sum(bool(r['feasible_tick_pairs']) for r in contracts),independently_reconstructed_game_policy_bounds=len(proofs),narrower_market_sides=new_forced)
if __name__=='__main__':
    root=Path(__file__).resolve().parent
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('return_zip',type=Path,help='ZIP of logical members from the verified FBS V169 production return')
    parser.add_argument('--separate-v169-proofs',type=Path,help='Directory of equivalent separately recovered V169 proof files')
    args=parser.parse_args()
    report=check(root,args.return_zip,args.separate_v169_proofs)
    (root/'verification.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(report)
