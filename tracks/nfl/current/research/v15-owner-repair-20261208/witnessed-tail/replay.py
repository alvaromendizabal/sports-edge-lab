"""Reprice signed NFL fixtures using native neighboring strikes and independently witnessed NFL scores."""
import argparse
import copy
import csv
import gzip
import hashlib
import json
import math
import random
from collections import Counter,defaultdict
from datetime import datetime,timedelta
from fractions import Fraction as Q
from pathlib import Path
from statistics import NormalDist
from zoneinfo import ZoneInfo

ARMS=('shorter payout','pure witnessed tail','half witnessed tail plus held market','signed archive else half tail','pure native bracket','half native bracket plus held market','signed archive else half bracket','independent tail and bracket agree else market')
SELECT='earlier-week selector'
def dt(text):return datetime.fromisoformat(text.replace('Z','+00:00'))
def iso(text):
    w=dt(text).astimezone(ZoneInfo('America/Los_Angeles')).isocalendar()
    return f'{w.year}-{w.week:02d}'
def sha(data):return hashlib.sha256(data).hexdigest()
def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)
def native_pairs(r):
    return r['native_receipts']
def witness_registry(data):
    games=defaultdict(dict)
    for r in data['rows']:games[r['game']][r['market']]=r
    records=[];gaps=[]
    for official in data['official']:
        g=official['game_id'];spread,total=games[g]['spread'],games[g]['total']
        a,h=spread['away'],spread['home'];s,t=official['away_points'],official['home_points']
        problems=[]
        digs=next(((x,y) for x in native_pairs(spread) for y in native_pairs(total) if x!=y),None)
        if official['phase'] not in ('FINAL','FINAL_OVERTIME'):problems.append('dated Game Center edition did not contain a final')
        if not digs:problems.append('distinct signed spread and total native response witnesses unavailable')
        if 'FINAL' in official['phase']:
            margin=(h==spread['yes_team'] and t-s) if h==spread['yes_team'] else s-t
            tests=[('spread',int(margin)>Q(spread['line']),spread),('total',int(t+s)>Q(total['line']),total)]
            for kind,yes,row in tests:
                if yes!=(row['settled']=='YES'):problems.append(kind+' disagrees with official score')
        if problems:
            gaps.append(dict(game_id=g,official_blob=official['sha'],reason=' | '.join(problems)))
            continue
        mature=max(dt(spread['kickoff_utc'])+timedelta(hours=48),dt(spread['settlement_utc']),dt(total['settlement_utc']),dt(official['published_utc']))
        records.append(dict(game=g,away=a,home=h,a=s,h=t,kick=spread['kickoff_utc'],mature_utc=mature.isoformat(),official_score_utc=official['published_utc'],official_blob=official['sha'],official_commit=official['commit'],spread_ticker=spread['ticker'],spread_settlement_utc=spread['settlement_utc'],spread_witness=digs[0],total_ticker=total['ticker'],total_settlement_utc=total['settlement_utc'],total_witness=digs[1]))
    return records,gaps
def tail(history,r):
    if len(history)<24:return None
    line=Q(r['line']);m=r['market']
    def ex(prior,team=None):
        if m=='total':return int(prior['h']+prior['a']>line)
        if team is None:margin=(prior['h']-prior['a'])*(1 if r['yes_team']==r['home'] else -1)
        else:margin=(prior['h']-prior['a'])*(1 if team==prior['home'] else -1)*(1 if team==r['yes_team'] else -1)
        return int(margin>line)
    pool=[ex(p) for p in history[-272:]];samples=[]
    for team in (r['home'],r['away']):
        sample=[ex(p,team) for p in history if team in (p['away'],p['home'])][-8:]
        if not sample:return None
        samples+=sample
    return (sum(samples)+5*Q(sum(pool),len(pool)))/(len(samples)+5)
def neighbor(frequencies,r):
    b=r['bracket']
    if not b:return None
    left,x,right=b['left'],b['x'],b['right'];counts=frequencies[r['market']]
    w=Q(sum(1+counts[k] for k in range(left,x)),sum(1+counts[k] for k in range(left,right)))
    p=Q(b['p_left'])+(Q(b['p_right'])-Q(b['p_left']))*w
    return p if b['home_yes'] else 1-p
def side(prob,r):
    return r['kalshi'] if prob is None or prob==Q(1,2) else 'YES' if prob>Q(1,2) else 'NO'
def price(data,wit):
    rows=data['rows'];hist=[];picks=[];freezes=[]
    freqs={'spread':Counter(),'total':Counter()}
    for p in data['prior_playoffs']:
        a,b=p['ys'];freqs['spread'].update([a-b,b-a]);freqs['total'].update([a+b])
    for week,raw in sorted(data['week_locks'].items()):
        lock=dt(raw)-timedelta(microseconds=1)
        history=sorted((w for w in wit if dt(w['mature_utc'])<lock),key=lambda w:(dt(w['kick']),w['game']))
        assert all(iso(w['kick'])<week for w in history)
        stamp=sha(json.dumps(sorted((w['game'],w['official_blob'],w['spread_witness'],w['total_witness']) for w in history)).encode())
        for m in ('spread','total'):
            earlier=[p for p in hist if p['market']==m and p['week']<week and dt(p['settlement_utc'])<lock]
            chosen=0 if len(earlier)<32 else max(range(len(ARMS)),key=lambda i:sum(p['sides'][i]==p['settled'] for p in earlier))
            held=[r for r in rows if r['market']==m and iso(r['cutoff_utc'])==week]
            freezes.append(dict(week=week,market=m,freeze_utc=lock.isoformat(),earlier_settled_held_rows=len(earlier),eligible_official_score_triples=len(history),
                latest_eligible_witness_utc=max((w['mature_utc'] for w in history),key=dt,default=''),
                latest_selector_settlement_utc=max((p['settlement_utc'] for p in earlier),key=dt,default=''),earlier_witness_sha256=stamp,chosen=ARMS[chosen],held=len(held)))
            for r in held:
                assert lock<dt(r['quote_utc'])<=dt(r['cutoff_utc'])<dt(r['settlement_utc'])
                pt=tail(history,r);pb=neighbor(freqs,r) if dt(data['prior_origin']['published_utc'])<lock else None
                mp=Q(r['market_probability']);ctl=r['kalshi']
                half=lambda p:(p+mp)/2 if p is not None else None
                arc=r['archive_vote'];sa=side(pt,r);sb=side(pb,r)
                half_tail=side(half(pt),r);half_bracket=side(half(pb),r)
                sides=[ctl,sa,half_tail,arc or half_tail,sb,half_bracket,arc or half_bracket,
                       sa if pt is not None and pb is not None and pt!=Q(1,2) and pb!=Q(1,2) and sa==sb else ctl]
                route=lambda p:'direct' if p is not None and p!=Q(1,2) else 'market fallback'
                tags=['market baseline',route(pt),route(half(pt)),'signed archive' if arc else route(half(pt)),route(pb),route(half(pb)),'signed archive' if arc else route(half(pb)),
                      'direct' if pt is not None and pb is not None and pt!=Q(1,2) and pb!=Q(1,2) and sa==sb else 'market fallback']
                hist.append(dict(market=m,week=week,sides=sides,settled=r['settled'],settlement_utc=r['settlement_utc']))
                for name,sidx in list(zip(ARMS,range(len(ARMS))))+[(SELECT,chosen)]:
                    picks.append(dict(game=r['game'],market=m,ticker=r['ticker'],arm=name,selected_rule=ARMS[sidx],side=sides[sidx],control=ctl,result=r['settled'],
                        source_route=tags[sidx],week=week,week_freeze_utc=lock.isoformat(),quote_utc=r['quote_utc'],cutoff_utc=r['cutoff_utc'],settlement_utc=r['settlement_utc'],
                        archive_model_issue_utc=r['archive_model_issue_utc'],archive_side_issue_utc=r['archive_side_issue_utc'],receiver_original_side_issue_utc='',
                        exact=r['native_exact'],certified=r['certified']))
    return picks,freezes
def score(picks):
    output=[]
    for m in ('spread','total'):
        for arm in (*ARMS,SELECT):
            allrows=[r for r in picks if r['market']==m and r['arm']==arm]
            for pop,s in [('observed',allrows),('exact',[r for r in allrows if r['exact']]),('certified',[r for r in allrows if r['certified']])]:
                n=len(s);assert len({r['game'] for r in s})==n
                a=sum(r['side']==r['result'] for r in s);c=sum(r['control']==r['result'] for r in s)
                won=sum(r['side']==r['result']!=r['control'] for r in s);lost=sum(r['control']==r['result']!=r['side'] for r in s)
                assert a-c==won-lost
                z=NormalDist().inv_cdf(.975);p=a/n;den=1+z*z/n;mid=(p+z*z/(2*n))/den;half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
                grouped=defaultdict(lambda:[0,0])
                for r in s:
                    v=grouped[r['week']];v[0]+=int(r['side']==r['result'])-int(r['control']==r['result']);v[1]+=1
                groups=list(grouped.values());rng=random.Random(164);boots=[]
                for _ in range(2000):
                    sm=rng.choices(groups,k=len(groups));boots.append(sum(x[0] for x in sm)/sum(x[1] for x in sm))
                boots.sort()
                output.append(dict(market=m,policy=arm,population=pop,correct=a,graded=n,kalshi_correct=c,accuracy=round(p,6),wilson_low=round(mid-half,6),wilson_high=round(mid+half,6),
                               model_only=won,kalshi_only=lost,both_correct=a-won,both_wrong=n-c-won,direct=sum(r['source_route'] in ('direct','signed archive') for r in s),
                               gaps_to_70=max(0,math.ceil(Q(7,10)*n)-a),paired_week_delta_low=round(boots[49],6),paired_week_delta_high=round(boots[1949],6)))
    return output
def main(evidence,out):
    out.mkdir(parents=True,exist_ok=True)
    d=json.loads(gzip.decompress(evidence.read_bytes()));wit,gaps=witness_registry(d);held,locks=price(d,wit);cards=score(held)
    checkweek=sorted(d['week_locks'])[-2]
    pert=copy.deepcopy(d);pert_w=copy.deepcopy(wit)
    for r in pert['rows']:
        if iso(r['cutoff_utc'])==checkweek:r['settled']='NO' if r['settled']=='YES' else 'YES'
    for w in pert_w:
        if iso(w['kick'])==checkweek:w['a'],w['h']=w['h']+3,w['a']
    altered,altlock=price(pert,pert_w)
    blind=lambda seq:[(r['game'],r['market'],r['arm'],r['side'],r['selected_rule'],r['source_route']) for r in seq if r['week']==checkweek]
    assert blind(held)==blind(altered) and [r for r in locks if r['week']==checkweek]==[r for r in altlock if r['week']==checkweek]
    write(out/'scorecards.csv',cards);write(out/'weekly-locks.csv',locks);write(out/'triangulated-scores.csv',wit);write(out/'missing-witnesses.csv',gaps);write(out/'held.csv',held)
    result=dict(study='NFL_V15_FBS173_NCAA_TRIPLE_SCORE_TAIL_AND_NATIVE_BRACKETS_R1',private_projection_sha256=sha(evidence.read_bytes()),source_run='20261208T062122Z-629683e3b9',official_gamebooks_checked=len(d['official']),
        official_finals=sum('FINAL' in r['phase'] for r in d['official']),triple_witnessed_finals=len(wit),remaining_prior_witness_gaps=len(gaps),earlier_playoff_games=len(d['prior_playoffs']),
        exact_historical_quote_menus_reused=382,weekly_locks=len(locks),held_decisions=len(held),fixed_arm_count=len(ARMS),weekly_arm_count=1,scorecards=len(cards),blind_check_week=checkweek,
        held_forecasts_unchanged_after_label_and_score_perturbation=len(blind(held)),base_model_refits=0,independent_issues=0,proven_best=None,canonical_promotion=False,
        closure_sha256={f:sha((out/f).read_bytes()) for f in ['scorecards.csv','weekly-locks.csv','triangulated-scores.csv','missing-witnesses.csv','held.csv']})
    (out/'verification.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--evidence',type=Path,default=Path('evidence.json.gz'));p.add_argument('--output',type=Path,default=Path('checked'));a=p.parse_args();main(a.evidence,a.output)
