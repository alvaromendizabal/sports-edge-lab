"""Apply registered prior-cohort selectors to signed, already priced NCAA forecasts."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path

POLICIES=('kalshi','fixed_curve','adaptive_curve','half_fixed_market','half_adaptive_market')
LEAGUES=('ncaam','ncaaw')
MARKETS=('winner','spread','total')
ARMS=('regular','tournament','equal')
def read(path):
    with (gzip.open if path.suffix=='.gz' else open)(path,'rt') as f:
        return list(csv.DictReader(f))
def write(path,rows):
    stream=io.StringIO(newline='')
    w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
    w.writeheader();w.writerows(rows);raw=stream.getvalue().encode()
    path.write_bytes(gzip.compress(raw,mtime=0) if path.suffix=='.gz' else raw)
def clock(s):
    return datetime.fromisoformat(s.replace('Z','+00:00'))
def evaluate(rows):
    c=sum(r['pick']==r['actual'] for r in rows)
    k=sum(r['control']==r['actual'] for r in rows)
    a=sum(r['pick']==r['actual']!=r['control'] for r in rows)
    b=sum(r['control']==r['actual']!=r['pick'] for r in rows)
    direct=[r for r in rows if r['route']=='curve']
    assert c-k==a-b
    return dict(correct=c,graded=len(rows),kalshi_correct=k,accuracy=round(c/len(rows),6) if rows else '',direct=len(direct),direct_correct=sum(r['pick']==r['actual'] for r in direct),control_calls=len(rows)-len(direct),model_only=a,kalshi_only=b)
def main():
    ap=argparse.ArgumentParser()
    for name in ('historical','current','pairs','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args()
    priors=[r for r in read(args.historical/'scorecards.csv') if r['season']=='2025-26' and r['cohort'] in ('regular','tournament')]
    historical=[r for r in read(args.historical/'decisions.csv.gz') if r['season']=='2025-26']
    cohorts=read(args.pairs/'cohorts.csv.gz');missing=read(args.pairs/'missing-games.csv.gz')
    index={(r['division'],r['game_id'],r['market'],r['evidence']):r for r in cohorts}
    assert len(index)==len(cohorts)
    policies=json.loads((args.current/'study.json').read_text())['candidate_order']
    choices={};selections=[]
    for league in LEAGUES:
        for market in MARKETS:
            for arm in ARMS:
                available={}
                scores={}
                for scope in ('regular','tournament'):
                    rs=[r for r in priors if (r['league'],r['market'],r['cohort'])==(league,market,scope)]
                    assert set(r['policy'] for r in rs)==set(POLICIES[1:])
                    n=int(rs[0]['matched']);assert all(int(r['matched'])==n and r['kalshi_correct']==rs[0]['kalshi_correct'] for r in rs)
                    available[scope]=n
                    scores[scope]={r['policy']:Fraction(int(r['correct']),n) for r in rs} if n else {}
                    if n:scores[scope]['kalshi']=Fraction(int(rs[0]['kalshi_correct']),n)
                required=('regular','tournament') if arm=='equal' else (arm,)
                result={p:sum(scores[s][p] for s in required)/len(required) for p in POLICIES} if all(available[s] for s in required) else {}
                policy=max(POLICIES,key=result.get) if result else 'kalshi'
                choices[league,market,arm]=policy
                for p in POLICIES:
                    selections.append(dict(division=league,market=market,arm=arm,candidate=p,regular_graded=available['regular'],tournament_graded=available['tournament'],regular_accuracy=str(scores['regular'].get(p,'')),tournament_accuracy=str(scores['tournament'].get(p,'')),selection_score=str(result.get(p,'')),selected=int(p==policy),reason='highest exact score, with registered tie order' if result else 'required prior sample had zero matched contracts'))
    decisions=[];seen=set();tournament_rows=[]
    for league in LEAGUES:
        for r in read(args.current/(league+'-decisions.csv.gz')):
            key=(league,r['game_id'],r['market'],r['evidence'])
            assert key not in seen and key in index;seen.add(key)
            q=index[key]
            assert (r['control'],r['actual'])==(q['kalshi'],q['actual']) and clock(r['cutoff'])==clock(q['cutoff_utc'])
            assert r['ticker'] in (q['contract'],q['native_ticker'])
            for arm in ARMS:
                p=choices[league,r['market'],arm];side=r['control'];route='control';reason='selected shorter-payout control'
                if p!='kalshi':
                    i=policies.index(p);side=r['positive'] if r['positive_picks_bitmap'][i]=='1' else r['negative']
                    src=r['source_bitmap'][i];assert src in ('C','F')
                    route='curve' if src=='C' else 'control'
                    reason='' if src=='C' else r['curve_missing'] or 'no decisive curve probability'
                    if src=='C':assert clock(r['curve_quote_utc'])<=clock(r['curve_snapshot_utc'])<=clock(r['cutoff'])
                if route=='control':assert side==r['control']
                decisions.append(dict(division=league,market=r['market'],evidence=r['evidence'],arm=arm,selected=p,game_id=r['game_id'],contract=q['contract'],native_ticker=q['native_ticker'],cutoff_utc=q['cutoff_utc'],selected_quote_utc=r['selected_quote_utc'],curve_quote_utc=r['curve_quote_utc'] if route=='curve' else '',curve_snapshot_utc=r['curve_snapshot_utc'] if route=='curve' else '',underlying_points_issue_utc=r['original_points_issue_at'],selector_original_issue_utc='',pick=side,actual=r['actual'],control=r['control'],route=route,reason=reason))
        for market in MARKETS:
            pol=choices[league,market,'regular']
            for r in historical:
                if (r['league'],r['cohort'],r['market'],r['policy'])!=(league,'tournament',market,pol if pol!='kalshi' else POLICIES[1]):continue
                side=r['control'] if pol=='kalshi' else r['pick']
                route='curve' if pol!='kalshi' and r['route']=='direct' else 'control'
                tournament_rows.append(dict(division=league,market=market,evidence='provider_observed',arm='regular',selected=pol,game_id=r['game_id'],contract=r['native_ticker'],cutoff_utc=r['cutoff_utc'],selected_quote_utc=r['quote_time'],curve_quote_utc=r['curve_quote_utc'] if route=='curve' else '',pick=side,actual=r['actual'],control=r['control'],route=route))
    assert seen==set(index)
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    grouped=defaultdict(list)
    for r in decisions:grouped[r['division'],r['market'],r['evidence'],r['arm']].append(r)
    cards=[]
    for (league,market,evidence,arm),rs in sorted(grouped.items()):
        miss=sum((r['division'],r['market'],r['evidence'])==(league,market,evidence) for r in missing)
        cards.append(dict(division=league,market=market,evidence=evidence,arm=arm,selected=choices[league,market,arm],completed=len(rs)+miss,missing=miss,**evaluate(rs)))
    assert len(cards)==48
    hist_cards=[]
    for l in LEAGUES:
        for m in MARKETS:
            rs=[r for r in tournament_rows if (r['division'],r['market'])==(l,m)]
            hist_cards.append(dict(division=l,market=m,selected=choices[l,m,'regular'],fixtures=67,missing=67-len(rs),**evaluate(rs)))
    for name,rs in [('current-scorecards.csv',cards),('prior-selection.csv',selections),('current-decisions.csv.gz',decisions),('tournament-forward-check.csv',hist_cards),('tournament-forward-decisions.csv.gz',tournament_rows)]:
        write(out/name,rs)
    print(f'{len(cards)} current cards and {len(decisions)} decisions; {len(hist_cards)} earlier tournament cards and {len(tournament_rows)} decisions; {len(missing)} named current gaps')
if __name__=='__main__':
    main()
