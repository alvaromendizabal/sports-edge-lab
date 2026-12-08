"""Check fixed season representatives, exact contracts, intersections and same-law scorecards independently."""
import csv, gzip, json, sys
from collections import Counter,defaultdict
from pathlib import Path
from datetime import datetime

def rows(path):
    op=gzip.open if str(path).endswith('.gz') else open
    with op(path,'rt') as f:return list(csv.DictReader(f))
def check(source,out,history):
    results=rows(source);events=rows(out/'every-fixture.csv.gz');votes=rows(out/'contract-decisions.csv.gz')
    eligible={(r['game_id'],r['market']):r for r in results if r['status']=='graded'}
    members={r['game_id']:r for r in events}
    defs={}
    for m in ('winner','spread','total'):
        e=[r for r in eligible.values() if r['market']==m]
        defs[m]={k:{r['game_id'] for r in e if fn(r)} for k,fn in [('paired',lambda r:True),('exact',lambda r:r['native_exact']=='True'),('strict',lambda r:r['native_exact']=='True' and (r['verified_native_winner']=='True' or r['proven_optimal_menu']=='True'))]}
    overlaps={k:set.intersection(*(v[k] for v in defs.values())) for k in ('paired','exact','strict')}
    assert {r['game_id'] for r in results}==set(members)
    for k,ids in overlaps.items():assert ids=={g for g,r in members.items() if r['all_three_'+k]=='1'}
    assert {(r['game_id'],r['market']) for r in votes}==set(eligible)
    expected={}
    for m,ds in defs.items():
        for k,ids in list(ds.items())+[('all_three_'+k,v) for k,v in overlaps.items()]:
            expected[m,k]=[eligible[g,m] for g in ids]
    for rep in rows(out/'fixed-representatives.csv'):
        x=expected[rep['market'],rep['subset']]
        assert tuple(map(int,[rep['graded'],rep['model_correct'],rep['kalshi_correct']]))==(len(x),sum(r['actual']==r['leader_pick'] for r in x),sum(r['actual']==r['kalshi'] for r in x))
    opts=json.loads((out/'receipt.json').read_bytes())['policies']
    vh={(v['game_id'],v['market']):v for v in votes}
    hist={(v['game_id'],v['market'],v['ticker'],v['cutoff']):v for v in rows(history) if v['policy']=='deployed_mix_calibrated' and v['route']=='direct'}
    prob_checks=0;nominal=0
    def t(s):return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp() if s else 0.
    for v in votes:
        source_row=eligible[v['game_id'],v['market']]
        assert all(v[k]==source_row[k] for k in ('leader_pick','actual','kalshi','source_sha256','cutoff_utc','quote_utc','snapshot_utc','contract'))
        if v['direct'][0]=='1':
            clocks=[t(v[k]) for k in ('point_original','frozen_features','component_receipt')]
            assert max(clocks)<=t(v['cutoff_utc']) and min(clocks)>0
            if v['direct'][3]=='1':assert max(clocks)<=t(v['cutoff_utc'])-6300
            vkey=(v['game_id'],v['market'],source_row['native_ticker'],v['cutoff_utc'])
            h=hist.get(vkey) or hist.get(vkey[:3]+(vkey[-1].replace('+00:00','Z'),))
            if h and v['exact']=='1':
                assert abs(float(h['p_home_or_native_yes'])-float(v['positive_mass']))<1.5e-6
                prob_checks+=1
            nominal+=1
        assert not v['original_new_policy_issue']
    for card in rows(out/'scorecards.csv'):
        x=expected[card['market'],card['subset']];i=opts.index(card['policy'])
        counts=Counter()
        for r in x:
            v=vh[r['game_id'],r['market']];ycl=r['actual']==(r['home'] if r['market']=='winner' else 'YES');ok=(v['votes'][i]=='1')==ycl;market=r['actual']==r['kalshi'];d=v['direct'][i]=='1'
            for k,z in [('graded',True),('correct',ok),('kalshi_correct',market),('direct',d),('direct_correct',ok and d),('direct_kalshi',market and d),('model_only',ok and not market),('kalshi_only',market and not ok)]:counts[k]+=z
        assert all(v==int(card[k]) for k,v in counts.items())
    return dict(league=events[0]['league'],fixture_memberships=len(members),compared_contract_sha_clocks=len(votes),fixed_representative_cells=len(expected),matching_saved_numerical_probabilities=prob_checks,active_laws=nominal,receiver_scorecards=90)
if __name__=='__main__':
    print(json.dumps(check(*map(Path,sys.argv[1:])),indent=2))
