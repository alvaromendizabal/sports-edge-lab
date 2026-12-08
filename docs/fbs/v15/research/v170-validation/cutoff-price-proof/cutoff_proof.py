"""Bound paired model and market accuracy at exact T-15 on the same possible contracts."""
import ast
import csv
import gzip
import hashlib
import io
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

POLICIES=('ridge2016_local160','ridge2020_local160','trees2020_local160')
CONTROL='shorter_gross_ask_payout'
KINDS=('spread','total')
PREVIOUS='8e9e0ed301d1c4bbfce6bf40a8a796ade07754a125359b8041548ff8dfd52ee6'
NAMES=('V167_POSSIBLE_NATIVE_CONTRACTS.csv.gz','V167_NATIVE_OUTCOME_BOUNDS.json','menus.jsonl.gz','v169-t15-gap-audit.json','v169-t15-gaps.csv.gz','v169-t15-possible-competitors.csv.gz')
def rows(data):
    return csv.DictReader(io.StringIO(gzip.decompress(data).decode()))
def write(rows):
    stream=io.StringIO(newline='')
    writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()
def integer_ticks(raw):
    a,b=map(Fraction,raw)
    low=-(-(a*100).numerator//(a*100).denominator)
    high=(b*100).numerator//(b*100).denominator
    return max(1,low),min(100,high)
@lru_cache(maxsize=None)
def sides_for_grid(yl,yh,nl,nh,cut_high,cut_low,win_tie,floor_hi,floor_lo):
    sides=set()
    count=0
    for y in range(yl,yh+1):
        for n in range(max(nl,101-y),nh+1):
            pair=max(y,n),min(y,n)
            if pair<(floor_hi,floor_lo) or pair>(cut_high,cut_low) or (pair==(cut_high,cut_low) and not win_tie):
                continue
            sides.add('YES' if y>n else 'NO')
            count+=1
    return frozenset(sides),count
def cents_pair(a,b):
    values=tuple(Fraction(x)*100 for x in (a,b))
    return tuple(x.numerator if x.denominator==1 else x for x in values)
def binary(s):
    sides=set(s.split(','))
    assert sides and sides<={'YES','NO'},s
    return sides
def evaluate(inputs):
    digests={n:hashlib.sha256(inputs[n]).hexdigest() for n in NAMES}
    older=json.loads(inputs['v169-t15-gap-audit.json'])
    certified={(r['kind'],r['policy']):r['certified_correct'] for r in json.loads(inputs['V167_NATIVE_OUTCOME_BOUNDS.json'])['scorecards']}
    certified_n={r['kind']:r['certified'] for r in older['whole_season_score_bounds']}
    candidates=defaultdict(dict)
    for r in rows(inputs['V167_POSSIBLE_NATIVE_CONTRACTS.csv.gz']):
        candidates[r['game_id'],r['kind']][r['ticker']]=r
    markets={(m['game_id'],m['kind']):m for m in map(json.loads,gzip.decompress(inputs['menus.jsonl.gz']).splitlines()) if str(m['season'])=='2026'}
    rivals={(v['game_id'],v['kind'],v['market_ticker']):v for v in rows(inputs['v169-t15-possible-competitors.csv.gz'])}
    details=[];contracts=[];counts=Counter()
    for gap in rows(inputs['v169-t15-gaps.csv.gz']):
        gid,k=key=gap['game_id'],gap['kind']
        market=markets[key]
        assert market['cutoff_utc']==gap['cutoff_utc']
        members={m['ticker']:m for m in market['members']}
        incumbent=gap['incumbent_ticker']
        possible=([incumbent]+[t for t in gap['remaining_competing_tickers'].split('|') if t]) if incumbent else []
        assert gap['complete_native_menu']=='True'
        values={p:set() for p in POLICIES}
        old_controls=set()
        if incumbent:
            inc=members[incumbent]
            assert inc['state']=='exact' and inc['quote_utc']==gap['cutoff_utc']
            inc_high,inc_low=sorted(cents_pair(inc['yes_ask'],inc['no_ask']),reverse=True)
            assert set(possible)<=set(candidates[key])
        for ticker in possible:
            item=candidates[key][ticker]
            assert item['native_result'] in ('YES','NO','') and len(item['settlement_source_sha256'])==64
            old=binary(item['possible_market_sides'])
            control=old.copy()
            witness_count=''
            if ticker==incumbent:
                computed={'YES' if Fraction(inc['yes_ask'])>Fraction(inc['no_ask']) else 'NO'}
                assert computed==old
            else:
                r=rivals[gid,k,ticker]
                assert r['disposition']=='rival remains possible' and r['cutoff_utc']==gap['cutoff_utc']
                if r['bounds'] and len(r['source_sha256'])==64:
                    intervals=ast.literal_eval(r['bounds'])
                    rank=ast.literal_eval(r['conditional_best_rank'])
                    assert rank[2]==ticker
                    lo=cents_pair(*rank[:2])
                    allowed,witness_count=sides_for_grid(*integer_ticks(intervals[0]),*integer_ticks(intervals[1]),inc_high,inc_low,ticker<incumbent,*lo)
                    control=old.intersection(allowed)
                    assert control,(gid,k,ticker)
                    counts[k,'cent grid rivals evaluated']+=1
            outcome=item['native_result']
            outcomes=(outcome,) if outcome else ('YES','NO')
            old_controls.update(int(s==o) for o,s in product(outcomes,old))
            counts[k,'rivals with fewer possible control directions']+=int(control<old)
            contracts.append(dict(game_id=gid,kind=k,cutoff_utc=gap['cutoff_utc'],ticker=ticker,observed_incumbent=ticker==incumbent,prior_control_sides=','.join(sorted(old)),feasible_control_sides=','.join(sorted(control)),feasible_tick_pairs=witness_count,settlement=outcome,settlement_source_sha256=item['settlement_source_sha256']))
            for p in POLICIES:
                values[p].update((int(m==o),int(c==o)) for o,m,c in product(outcomes,binary(item[p]),control))
        for p,v in values.items():
            if not incumbent:
                v.update(product((0,1),repeat=2))
                old_controls.update((0,1))
            ms,cs=zip(*v);ds=[m-c for m,c in v]
            details.append(dict(game_id=gid,kind=k,policy=p,away=gap['away'],home=gap['home'],cutoff_utc=gap['cutoff_utc'],incumbent=incumbent,possible_contracts=len(possible),target_sha256=gap['target_sha256'],menu_sha256=gap['menu_sha256'],model_min=min(ms),model_max=max(ms),market_min=min(cs),market_max=max(cs),paired_delta_min=min(ds),paired_delta_max=max(ds),old_market_min=min(old_controls),old_market_max=max(old_controls),certain_market_grade_gained=int(len(old_controls)>1 and min(cs)==max(cs)),joint_outcomes='|'.join(f'{m},{c}' for m,c in sorted(v))))
    cards=[]
    for k,p in product(KINDS,POLICIES):
        sample=[r for r in details if r['kind']==k and r['policy']==p]
        c_model=certified[k,p];c_market=certified[k,CONTROL]
        assert certified_n[k]+len(sample)==901
        card=dict(market=k,policy=p,completed=901,certified=certified_n[k],certified_model=c_model,certified_kalshi=c_market,unresolved=len(sample),pair_existence_unknown=sum(not u['incumbent'] for u in sample),additional_fixed_kalshi_grades=sum(x['certain_market_grade_gained'] for x in sample))
        for name,base,col in [('model',c_model,'model'),('kalshi',c_market,'market'),('model_minus_kalshi',c_model-c_market,'paired_delta')]:
            for fn in ['min','max']:
                card[name+'_'+fn]=base+sum(u[col+'_'+fn] for u in sample)
        old=next(r for r in older['whole_season_score_bounds'] if r['kind']==k and r['policy']==p)
        assert (card['model_min'],card['model_max'])==(old['minimum_correct'],old['maximum_correct'])
        old=next(r for r in older['whole_season_score_bounds'] if r['kind']==k and r['policy']==CONTROL)
        assert old['minimum_correct']<=card['kalshi_min']<=card['kalshi_max']<=old['maximum_correct']
        card.update(old_kalshi_min=old['minimum_correct'],old_kalshi_max=old['maximum_correct'],would_need_for_seventy=631)
        cards.append(card)
    summary=dict(study='FBS_V170_CONDITIONAL_TICK_CONTROL_R1',production_manifest=PREVIOUS,input_sha256=digests,qualified_pairs='Cent-grid outer bounds conditional on a single rival outranking the incumbent. With no certified pair, either outcome remains possible. Full-season bounds do not impute eligible contract existence.',counts={a+'/'+b:v for (a,b),v in sorted(counts.items())},scorecards=cards)
    return summary,details,contracts
