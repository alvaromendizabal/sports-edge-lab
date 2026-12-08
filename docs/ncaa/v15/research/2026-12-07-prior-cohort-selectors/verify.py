"""Check all public historical-selector comparisons and ensure the clocks and common controls agree."""
from pathlib import Path
import csv,gzip
from collections import Counter
from datetime import datetime
from fractions import Fraction

def read(p):
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt') as f:return list(csv.DictReader(f))

def run():
    p=Path(__file__).parent
    sels=read(p/'prior-selection.csv')
    by={}
    for x in sels:
        k=(x['division'],x['market'],x['arm']);by.setdefault(k,[]).append(x)
    for k,group in by.items():
        chosen=[x for x in group if x['selected']=='1'];assert len(chosen)==1
        if group[0]['selection_score']:
            assert chosen[0]==max(group,key=lambda x:Fraction(x['selection_score']))
        else:assert chosen[0]['candidate']=='kalshi'
    for card,detail in [('current-scorecards.csv','current-decisions.csv.gz'),('tournament-forward-check.csv','tournament-forward-decisions.csv.gz')]:
        rows=read(p/detail);cards=read(p/card)
        seen=set()
        for r in rows:
            k=tuple(r[x] for x in ('division','market','evidence','arm','game_id'))
            assert k not in seen;seen.add(k)
            assert r['selected']==next(x['candidate'] for x in by[r['division'],r['market'],r['arm']] if x['selected']=='1')
            assert datetime.fromisoformat(r['selected_quote_utc'].replace('Z','+00:00'))<=datetime.fromisoformat(r['cutoff_utc'].replace('Z','+00:00'))
            if r['route']=='control':assert r['pick']==r['control']
        n=0
        for c in cards:
            rs=[r for r in rows if all(r[k]==c[k] for k in ('division','market','arm','evidence') if k in c)]
            a=sum(x['pick']==x['actual'] for x in rs);m=sum(x['control']==x['actual'] for x in rs)
            assert len(rs)==int(c['graded']) and a==int(c['correct']) and m==int(c['kalshi_correct'])
            assert a-m==int(c['model_only'])-int(c['kalshi_only'])
            assert c['completed' if 'completed' in c else 'fixtures']==str(len(rs)+int(c['missing']))
            n+=len(rs)
        assert n==len(rows);print(card,len(cards),n)
if __name__=='__main__':run()
