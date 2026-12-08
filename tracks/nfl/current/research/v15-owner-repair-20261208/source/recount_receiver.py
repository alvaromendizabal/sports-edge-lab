"""Recount the 54 registered NFL receiving-policy validation cuts using shareable sides."""
import argparse
from collections import Counter
import csv, gzip, json
from datetime import datetime
from pathlib import Path

def utc(value):return datetime.fromisoformat(value.replace('Z','+00:00'))
def main(out):
    out.mkdir(parents=True,exist_ok=True)
    scores={};keys=set()
    root=Path(__file__).resolve().parent
    with gzip.open(root/'held-sides.csv.gz','rt') as f:
        for r in csv.DictReader(f):
            key=(r['game'],r['market'],r['arm'])
            if key in keys or not r['ticker']:raise ValueError('Duplicate or unbound held decision')
            keys.add(key)
            if not utc(r['week_freeze_utc'])<=utc(r['quote_utc'])<=utc(r['cutoff_utc'])<utc(r['settlement_utc']):
                raise ValueError('Invalid quote, weekly lock or native settlement clock')
            for pop,eligible in [('exact',r['exact']=='True'),('observed',True),('certified',r['certified']=='True')]:
                if eligible:
                    group=scores.setdefault((r['market'],r['arm'],pop),Counter())
                    group.update(graded=1,correct=int(r['side']==r['result']),kalshi_correct=int(r['control']==r['result']))
    with (root/'scorecards.csv').open() as f:
        for row in csv.DictReader(f):
            count=scores[row['market'],row['policy'],row['population']]
            for n in ('graded','correct','kalshi_correct'):
                if count[n]!=int(row[n]):raise ValueError('Receiver scorecard differs')
    with (out/'recounted.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['market','arm','population','correct','graded','kalshi_correct'])
        for (m,a,p),v in sorted(scores.items()):w.writerow([m,a,p,v['correct'],v['graded'],v['kalshi_correct']])
    print(json.dumps({'decisions':len(keys),'matched_scorecards':len(scores),'base_refits':0}))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);main(p.parse_args().output)
