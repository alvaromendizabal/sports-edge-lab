"""Audit published winning settings across the exact and earlier observation bins."""
import csv
import gzip
from collections import Counter,defaultdict
from pathlib import Path
def read(p):
    with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as f:return list(csv.DictReader(f))
def write(p, rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)
def build(results,public):
    led={(r['game_id'],r['market'],r['ticker']):r for r in read(public/'asof-t15-ledger.csv') if r['season']=='2026'}
    team=read(results/'team-residual-held.csv.gz')
    archive=read(results/'confidence-held.csv')
    cal=read(public/'probability-stack/weekly-stack-held.csv')
    groups=[('winner','Retrospective best team correction',[r for r in team if r['market']=='winner' and r['setting']=='1']),
            ('winner','Earlier-settled team selector',[r for r in team if r['market']=='winner' and r['setting']=='27']),
            ('spread','Best archived Huber/Ridge with half-market fallback',[r for r in archive if r['market']=='spread' and r['population']=='observed' and r['comparison']=='Best retrospective setting']),
            ('total','Earlier-week probability stack, penalty 16',[r for r in cal if r['market']=='total' and r['penalty']=='16'])]
    out=[];changes=[]
    for market,name,rr in groups:
        counters=defaultdict(Counter)
        for r in rr:
            key=(r['game_id'],market,r['ticker']);x=led[key];side=r.get('side',r.get('pick'))
            if r['control']!=x['control_side'] or r['result']!=x['settled_native_side']:raise ValueError('Matched contract differs')
            bins=['All observed',x['status']]
            if x['native_marketwide_certified']=='True':bins.append('Native market-wide certified')
            for b in bins:counters[b].update(graded=1,correct=int(side==r['result']),kalshi_correct=int(r['control']==r['result']))
            if name=='Earlier-settled team selector' and side!=r['control']:
                changes.append(dict(game_id=r['game_id'],week=r['week'],ticker=r['ticker'],side=side,kalshi_side=r['control'],settled_side=r['result'],
                                    model_correct=side==r['result'],policy_freeze_utc=r['freeze_utc'],quote_utc=r['quote_utc'],settlement_utc=r['settlement_utc']))
        for b,d in counters.items():out.append(dict(market=market,policy=name,population=b,**d))
    write(results/'exact-and-earlier.csv',out);write(results/'weekly-winner-disagreements.csv',changes)
if __name__=='__main__':
    import sys
    build(Path(sys.argv[1]),Path(sys.argv[2]))
