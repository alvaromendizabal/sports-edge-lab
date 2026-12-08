"""Independently recount NCAA probability receiving results from the public CSVs."""
import argparse
import csv
import gzip
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

def read(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', newline='') as stream:
        return list(csv.DictReader(stream))

def utc(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp() if s else 0

def check(source):
    summary=json.loads((source/'transfer213.json').read_bytes())
    names=summary['order']
    votes=read(source/'transfer213-votes.csv.gz')
    led=read(source/'unified-season-games.csv.gz')
    compare={(r['market'],r['game_id']):r for r in led if r['status']=='graded'}
    assert len(compare)==len(votes)==summary['observed_contracts']
    assert len(led)==summary['all_final_market_slots']
    totals=defaultdict(lambda:[0]*7)
    by_month=defaultdict(list)
    for v in votes:
        r=compare[v['market'],v['game_id']]
        for field in ('quote_utc','snapshot_utc','source_sha256','actual','kalshi','contract','cutoff_utc'):
            assert r[field]==v[field],field
        assert len(v['source_sha256'])==64
        assert utc(v['quote_utc'])<=utc(v['snapshot_utc'])<=utc(v['cutoff_utc'])
        assert utc(v['cutoff_utc'])+900==utc(r['scheduled_start'])
        assert max(utc(v['score_input_utc']),utc(v['latest_component_commit_utc']))<=utc(v['cutoff_utc'])-6300
        assert not v['original_receiving_issue'] and v['paired_numeric_price']=='True'
        by_month[v['market']].append(v)
        for i,policy in enumerate(names):
            selected=(v['positive'] if v['votes'][i]=='1' else v['negative'])
            ok=selected==v['actual']; ctl=v['kalshi']==v['actual'];direct=v['direct_bits'][i]=='1'
            for name,include in [('observed',True),('exact',v['native_exact']=='True'),('certified',v['certified']=='True')]:
                if include:
                    k=totals[v['market'],policy,name]
                    for j,value in enumerate([1,ok,ctl,direct,direct and ok,direct and ctl,ok and not ctl]):k[j]+=int(value)
    cards=read(source/'transfer213-cards.csv')
    for r in cards:
        fields=['graded','correct','kalshi_correct','signal_direct','direct_correct','direct_kalshi','model_only']
        assert totals[r['market'],r['policy'],r['subset']]==[int(r[k]) for k in fields]
    locks=read(source/'transfer213-locks.csv')
    for v in locks:
        w=utc(v['week'])
        past=[r for r in by_month[v['market']] if utc(r['week'])<w and utc(r['cutoff_utc'])<utc(r['settled_utc'])<w]
        assert len(past)==int(v['earlier_witnessed'])
        assert int(v['prior_intercept_rows'])>0 and int(v['prior_continuous_rows'])==0
        assert abs(max((utc(r['settled_utc']) for r in past),default=0)-utc(v['latest_training_settlement']))<.001
    for card in read(source/'unified-season-leaders.csv'):
        rows=[r for r in led if r['market']==card['market'] and r['status']=='graded']
        assert len(rows)==int(card['graded'])
        assert sum(r['leader_pick']==r['actual'] for r in rows)==int(card['correct'])
        assert sum(r['kalshi']==r['actual'] for r in rows)==int(card['kalshi_correct'])
        assert sum(r['previous_leader_pick']==r['actual'] for r in rows)==int(card['previous_correct'])
        assert sum(r['weekly_pick']==r['actual'] for r in rows)==int(card['weekly_correct'])
        assert sum(r['leader_used_component']=='True' for r in rows)==int(card['direct'])
    return dict(division=summary['league'],source_bound_contracts=len(votes),independently_recounted_cards=len(cards),validated_weekly_fits=len(locks),all_graded_and_missing=len(led),positive_side_decisions=len(votes)*len(names),independent_issue_clocks=0)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('divisions',nargs='+',type=Path)
    print(json.dumps([check(d) for d in p.parse_args().divisions],indent=2))
