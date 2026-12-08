"""Recount the week-frozen policy from each best-observed model family."""
import argparse
import csv
import gzip
from datetime import datetime
from fractions import Fraction
from pathlib import Path

def read(path):
    opener=gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt',newline='') as data:
        return list(csv.DictReader(data))

def write(path, rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

def instant(value):
    return datetime.fromisoformat(value.replace('Z','+00:00'))

def collect(public,out):
    ledger={(r['game_id'],r['market'],r['ticker']):r for r in read(public/'asof-t15-ledger.csv') if r['season']=='2026'}
    families=(
        ('winner','Team market residual','team-residual/team-residual','role','Earlier-settled selector','latest_settlement_utc'),
        ('spread','Archived direction with price confidence','source-confidence/confidence','comparison','Earlier-settled weekly selector','latest_prior_settlement_utc'),
        ('total','Weekly calibrated probability blend','probability-stack/weekly-stack','penalty','16','latest_training_settlement_utc'),
    )
    scores=[];forecasts=[];freezes=[]
    for market, family, base, selector, value, clock in families:
        held_file=public/(base+'-held.csv'+('.gz' if market=='winner' else ''))
        by_week={}
        for row in read(public/(base+'-freezes.csv')):
            if row['market']!=market or market=='total' and row['penalty']!=value:
                continue
            lock=row['freeze_utc'];last=row[clock]
            if last and instant(last)>=instant(lock):
                raise ValueError('Training settlement after lock')
            if row['week'] in by_week:
                raise ValueError('Duplicate weekly policy')
            by_week[row['week']]=lock
            freezes.append(dict(market=market,policy=family,week=row['week'],freeze_utc=lock,last_training_settlement_utc=last))
        selected=[]
        for r in read(held_file):
            if r['market']!=market or r[selector]!=value or r.get('population','observed')!='observed':
                continue
            source=ledger[r['game_id'],market,r['ticker']]
            pick=r.get('side',r.get('pick'))
            fixed='YES' if Fraction(source['yes_gross'])<Fraction(source['no_gross']) else 'NO'
            if (r['control'],r['result'])!=(fixed,source['settled_native_side']):
                raise ValueError('Contract outcome or market differs')
            if instant(r['freeze_utc'])!=instant(by_week[r['week']]) or not instant(r['freeze_utc'])<=instant(r['quote_utc'])<=instant(r['cutoff_utc'])<instant(r['settlement_utc']):
                raise ValueError('Held clock differs')
            selected.append(dict(game_id=r['game_id'],market=market,ticker=r['ticker'],week=r['week'],policy=family,weekly_side=pick,shorter_payout=fixed,settled_side=r['result'],freeze_utc=r['freeze_utc'],quote_utc=r['quote_utc'],cutoff_utc=r['cutoff_utc'],original_model_issue_utc=source['original_model_issue_utc'],original_side_issue_utc=source['original_side_issue_utc'],settlement_utc=r['settlement_utc'],native_exact=source['native_exact_eligible'],certified=source['native_marketwide_certified']))
        if len({x['game_id'] for x in selected})!=len(selected) or len(by_week)!=13:
            raise ValueError('Duplicate fixture or missing weekly freeze')
        forecasts.extend(selected)
        for population,col in [('Observed',None),('Native exact','native_exact'),('Entire menu certified','certified')]:
            data=[r for r in selected if col is None or r[col]=='True']
            n=len(data);hits=sum(r['weekly_side']==r['settled_side'] for r in data);control=sum(r['shorter_payout']==r['settled_side'] for r in data)
            scores.append(dict(market=market,policy=family,population=population,correct=hits,graded=n,accuracy=round(hits/n,8),matched_kalshi_correct=control,target_gap=max(0,(n*7+9)//10-hits)))
    if len(forecasts)!=578 or len(freezes)!=39:
        raise ValueError('Expected the complete 2026 population')
    out.mkdir(exist_ok=True,parents=True)
    for name,rows in [('weekly-scores.csv',scores),('weekly-contracts.csv',forecasts),('weekly-freezes.csv',freezes)]:
        write(out/name,rows)
    print('Verified',len(forecasts),'contracts and',len(freezes),'weekly freezes.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('public',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();collect(args.public,args.out)
