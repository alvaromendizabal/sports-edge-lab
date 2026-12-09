"""Export the owner dashboard columns with preserved issue and source clocks."""
import csv
import json
import math
from pathlib import Path
from score_analogues import write_csv
from compare_score_analogues import rows

def export(base,outcomes,out):
    base,outcomes,out=map(Path,(base,outcomes,out))
    out.mkdir(exist_ok=True,parents=True)
    old={ (r['reported_deadline'],r['market'],r['candidate']):r for r in rows(base/'top-five-with-features.csv')}
    new=[];leaders=[]
    for r in rows(outcomes/'combined-top-five.csv'):
        d,m,policy=r['deadline'],r['market'],r['policy'];template=next(v for (day,market,p),v in old.items() if (day,market)==(d,m));row=dict(template)
        source=old.get((d,m,policy),{})
        row.update(rank=r['rank'],candidate=policy,correct=r['correct'],graded=r['graded'],control_correct=r['control_correct'],accuracy=r['accuracy'],model_only=r['model_only'],control_only=r['control_only'],family=r['family'],feature_set=r['features'],origin=r['origin'],direct=r['direct'],fallback=r['fallback'],exact_vote_sha256=source.get('exact_vote_sha256',r['exact_vote_sha256']),wilson_lower=r['wilson_low'],wilson_upper=r['wilson_high'],independent_graded=0)
        new.append(row)
        if r['rank']=='1':
            cor,den=map(int,(r['correct'],r['graded']))
            leaders.append(dict(deadline=d,market=m,policy=policy,correct=cor,graded=den,accuracy=round(cor/den,6),kalshi_correct=r['control_correct'],coverage=f'{den}/193',target_70=10*cor>=7*den,more_correct_needed=max(0,(7*den+9)//10-cor),model_only=r['model_only'],kalshi_only=r['control_only'],independent_new_grades=0))
    orig=rows(base/'all-games-and-exceptions.csv')
    votes={(r['deadline'],r['market'],r['game_id']):r for r in rows(outcomes/'combined-leader-picks.csv')}
    leader_by={(r['deadline'],r['market']):r for r in leaders}
    for r in orig:
        g,m,d=r['game_id'],r['market'],r['deadline']
        policy=leader_by[d,m]['policy']
        if r['policy']==policy:continue
        r['policy']=policy
        if r['grade']!='Graded':continue
        x=votes[d,m,g]
        assert x['ticker']==r['ticker'] and x['correct'] in ('True','False') and x['control_correct']==r['control_correct']
        r.update(model_pick=x['pick'],correct=x['correct'],original_source_model_issue_utc='',original_source_side_issue_utc='')
        if ' & ' in x['ticker']:
            r['actual_purchased_ticker']=x['ticker'].split(' & ')[0 if x['side']=='YES' else 1];r['actual_purchase_side']='YES'
        else:
            r['actual_purchased_ticker']=x['ticker'];r['actual_purchase_side']=x['side']
    write_csv(out/'market-leaders.csv',leaders);write_csv(out/'top-five-with-features.csv',new);write_csv(out/'all-games-and-exceptions.csv',orig)
