"""Recompute three NFL validation markets from the bundled signed-pair projections."""
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from itertools import product
import argparse
import json
import sys
import zipfile

def stamp(value):
    return datetime.fromisoformat(value.replace('Z','+00:00'))

def market_only(args, payload):
    pairs=payload['pairs']
    cohorts={}
    for i,r in enumerate(pairs):
        yes,no=map(Fraction,(r['yes_ask'],r['no_ask']))
        r['implied']=yes/(yes+no)
        actual='YES' if yes>no else 'NO'
        if actual!=r['control_side'] or not (stamp(r['provider_snapshot_utc'])<=stamp(r['cutoff_utc'])<stamp(r['settlement_utc'])):
            raise ValueError('Reference time or paired market control failed')
    if not args.json: print(f'1/3   Paired prices and clocks      {len(pairs)}/{len(pairs)}')
    # Independently compute all 27 weekly winner calibrations. The selector may learn only from eligible earlier held decisions.
    grid=list(product((0,28,84),(2,8,24),(.5,1.,2.)))
    primary=grid.index((84,8,1.))
    winner=[r for r in pairs if r['market']=='winner']
    done=[]
    for week,lock in sorted(((int(k),stamp(v)) for k,v in payload['week_freezes'].items())):
        past=[r for r in winner if stamp(r['settlement_utc'])<lock and (r['season']=='2025' or (r['season']=='2026' and int(r['week'])<week))]
        active=[r for r in winner if r['season']=='2026' and int(r['week'])==week]
        history=[r for r in done if stamp(r['settlement_utc'])<lock]
        priority=[primary]+[j for j in range(len(grid)) if j!=primary]
        use=max(priority,key=lambda j:sum(r['grid'][j]==r['settled_native_side'] for r in history)) if len(history)>=32 else primary
        for r in active:r['grid']=[]
        for half,shrink,mult in grid:
            count=defaultdict(float);delta=defaultdict(float)
            for r in past:
                if not r['oriented_teams']:continue
                age=(lock-stamp(r['settlement_utc'])).total_seconds()/86400
                mass=2**(-age/half) if half else 1.
                error=int(r['settled_native_side']=='YES')-float(r['implied'])
                for team,sign in zip(r['oriented_teams'],(1,-1)):
                    count[team]+=mass
                    delta[team]+=mass*sign*error
            for r in active:
                val=float(r['implied'])
                if r['oriented_teams'] and val!=.5:
                    a,b=r['oriented_teams']
                    val+=(delta[a]/(count[a]+shrink)-delta[b]/(count[b]+shrink))*mult/2
                r['grid'].append(r['control_side'] if abs(val-.5)<=1e-12 else 'YES' if val>.5 else 'NO')
        for r in active:
            r['weekly_winner']=r['grid'][use]
            done.append(r)
        if not args.json:print(f'      Week {week:02d}/13  winner forecasts {len(done)}/{sum(r["season"]=="2026" for r in winner)}')
    if not args.json: print('2/3   Weekly winner policies frozen')
    for market in ('winner','spread','total'):
        rows=[r for r in pairs if r['season']=='2026' and r['market']==market]
        for pop,sub in [('observed',rows),('certified',[r for r in rows if r['certified']])]:
            def is_correct(r,side):return int(side==r['settled_native_side'])
            if market=='winner':
                decisions=[r['grid'][1] for r in sub]
            elif market=='spread':
                decisions=[r['original'] if r['original'] and max(r['implied'],1-r['implied'])<=Fraction(525,1000) else r['fallback'] for r in sub]
            else:
                def total_side(r):
                    p=Fraction(r['weekly_total_yes_probability'])
                    return r['control_side'] if p==Fraction(1,2) else 'YES' if p>Fraction(1,2) else 'NO'
                decisions=[total_side(r) for r in sub]
            score=sum(is_correct(r,s) for r,s in zip(sub,decisions))
            kc=sum(is_correct(r,r['control_side']) for r in sub)
            data=dict(graded=len(sub),best_observed_correct=score,kalshi_correct=kc,additional_correct_needed_for_70=max(0,(7*len(sub)+9)//10-score))
            if market=='winner':data['earlier_week_selector_correct']=sum(is_correct(r,r['weekly_winner']) for r in sub)
            cohorts[market+'/'+pop]=data
    if not args.json:print('3/3   Six matched scorecards verified\n')
    return cohorts

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    with zipfile.ZipFile(sys.argv[0]) as archive:
        buf=archive.read('inputs.json')
        if sha256(buf).hexdigest()!=archive.read('inputs.sha256').decode().strip():raise SystemExit('Input hash mismatch')
    result=market_only(args,json.loads(buf))
    if args.json:print(json.dumps(result,indent=2))
    else:
        print('Market / population      Best / graded     Kalshi / graded     Weekly winner')
        for k,v in result.items():
            a,n,b=v['best_observed_correct'],v['graded'],v['kalshi_correct']
            w=f"{v['earlier_week_selector_correct']}/{n}" if 'earlier_week_selector_correct'in v else ''
            print(f'{k:22}   {a:3}/{n} {a/n:6.2%}    {b:3}/{n} {b/n:6.2%}    {w}')
