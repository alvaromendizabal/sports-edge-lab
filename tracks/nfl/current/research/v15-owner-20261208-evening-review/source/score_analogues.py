"""Weekly NFL discrete-score analogues, validated against the same native purchase tickets."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np

HOURS = {'T-5d': 120, 'T-1d': 24, 'T-1h': 1, 'T-15m': .25}
GROUPS = {
    'score line only': (),
    'team scoring': (0, 1),
    'team scoring and form': (0, 1, 2, 3),
    'team scoring, form and rest': (0, 1, 2, 3, 4, 5),
}
# Fixed in football units. No full-season fit of scaling statistics.
SCALE = np.array([7., 6., 6., 6., 3., 3.])
ALIASES = {'LAR':'LA','JAC':'JAX','WSH':'WAS','WFT':'WAS','OAK':'LV','SD':'LAC','STL':'LA'}
def franchise(name):
    return ALIASES.get(name,name)

def dt(text):
    return datetime.fromisoformat(text.replace('Z','+00:00')).timestamp()

def utc(ts):
    return datetime.fromtimestamp(ts,timezone.utc).isoformat().replace('+00:00','Z') if ts else ''

def load(path):
    return json.loads(path.read_text())

def write_csv(path,rows):
    if not rows:
        return
    out=io.StringIO(newline='')
    writer=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    data=out.getvalue().encode()
    path.write_bytes(gzip.compress(data,mtime=0) if path.suffix=='.gz' else data)

class History:
    def __init__(self,scores):
        self.games=sorted((g for g in scores if g['ys'] is not None),key=lambda g:(g['kick'],g['game']))
        self.by_game={g['game']:g for g in self.games}
        self.history=defaultdict(list)
        self.kick=np.array([g['kick'] for g in self.games])
        self.season=np.array([g['season'] for g in self.games])
        self.week=np.array([int(g['game'].split('_')[1]) for g in self.games])
        self.available=np.array([max(g['kick']+72*3600,g.get('score_clock',0)) for g in self.games])
        self.points=np.asarray([g['ys'] for g in self.games])
        for index,g in enumerate(self.games):
            a,h=g['ys']
            self.history[franchise(g['away'])].append((self.available[index],g['kick'],g['season'],a,h))
            self.history[franchise(g['home'])].append((self.available[index],g['kick'],g['season'],h,a))
    @lru_cache(maxsize=None)
    def team(self,name,when,kick,season):
        history=[r for r in self.history[franchise(name)] if r[0]<when and r[2]>=season-1][-10:]
        prior=22.
        weights=[.88**j*(1 if season==r[2] else .5) for j,r in enumerate(reversed(history))]
        den=4+sum(weights)
        points=[(4*prior+sum(w*r[col] for w,r in zip(weights,reversed(history))))/den for col in (3,4)]
        rest=min(14.,(kick-history[-1][1])/86400) if history and history[-1][2]==season else 7.
        return *points,rest,max((r[0] for r in history),default=0)
    def features(self,g,when):
        a=self.team(g['away'],when,g['kick'],g['season']);h=self.team(g['home'],when,g['kick'],g['season'])
        mu_a=(a[0]+h[1])/2;mu_h=(h[0]+a[1])/2
        return np.array([mu_a+mu_h,mu_a-mu_h,a[0]-h[1],h[0]-a[1],a[2],h[2]]),max(a[3],h[3])

def configurations(market):
    return list(product(GROUPS,(48,160),('prior seasons','expanding'),(.25,.75,1.),(False,True) if market=='total' else (False,)))

def name(cfg):
    group,count,bank,alpha,inverse=cfg
    return f'{group} | {count} analogues | {bank} | sport {alpha:g}'+(' | reverse sport' if inverse else '')

def registration():
    return dict(method='Discrete historical NFL score distribution from earlier chronological games near the target matchup. Opposing score combinations preserve football scoring margins. Beta(1,1) smoothing. All donor games retained for score-line-only ablation. Nearest neighbour ties resolved by game chronology.',
        information_time='Target sports features use the actual quote clock. Each historical donor feature vector uses its own original kickoff minus the same horizon. Donor labels must be available before the first weekly decision and come from prior weeks. Result availability is the later of recorded settlement and kickoff plus 72 hours.',
        features=list(GROUPS),scales=SCALE.tolist(),neighbors=[48,160],historical_banks=['prior seasons','expanding'],sport_weight=[.25,.75,1.],threshold=.5,
        reversal='Only totals also test reverse-sport forecast; market direction is preserved.',weekly_election='At least 32 same-market earlier-week native settlements at the lock, choose best cumulative correct, fixed order on ties. Otherwise use the fixed control. Exact and certified are reporting populations only and inherit the same T-15m weekly election.',
        counterfactual='Flip held and future points, re-evaluate the first and last held weeks at all horizons; earlier training history and all frozen predictions must be unchanged.',validation='2026 retrospective. No genuine forward claims.')

def calculate(history,rows,horizon):
    donors=np.stack([history.features(g,g['kick']-HOURS[horizon]*3600)[0] for g in history.games])
    collected={}
    weeks=sorted({int(r['week']) for r in rows})
    locks={w:min([g['kick']-HOURS[horizon]*3600 for g in history.games if g['season']==2026 and int(g['game'].split('_')[1])==w]+[dt(r['quote_utc']) for r in rows if int(r['week'])==w]) for w in weeks}
    for r in rows:
        key=(r['game_id'],r['market'])
        assert key not in collected
        m=r['market'];w=int(r['week']);q=dt(r['quote_utc']);lock=locks[w]
        g=history.by_game.get(r['game_id']) or dict(game=r['game_id'], season=int(r['game_id'][:4]), away=r['away'],home=r['home'],kick=dt(r['official_kickoff_utc']))
        assert Fraction(r['yes_gross'])>0 and Fraction(r['no_gross'])>0
        assert q<=dt(r['target_utc'])<g['kick'] and lock<=q
        x,last=history.features(g,q)
        assert last<q
        yprice=1/Fraction(r['yes_gross']);nprice=1/Fraction(r['no_gross'])
        market=float(yprice/(yprice+nprice));ctl=r['control_side']=='YES'
        assert ctl==(yprice>nprice)
        text=r['yes_label'].split();direction=franchise(text[0])
        if m=='total':
            assert direction=='Over'
            strike=float(Fraction(text[1]));outcome=history.points.sum(axis=1)>strike
            mask=np.ones(len(donors),dtype=bool)
        else:
            assert direction in (franchise(g['away']),franchise(g['home']))
            diff=(history.points[:,0]-history.points[:,1])*(1 if direction==franchise(g['away']) else -1)
            strike= -float(Fraction(text[1])) if m=='spread' else 0.
            outcome=diff>strike
            mask=diff!=0 if m=='winner' else np.ones(len(donors),dtype=bool)
        if m!='winner' and float(strike).is_integer():
            raise ValueError('Expected signed half-point contract')
        probs={};max_seen=0
        for bank in ('prior seasons','expanding'):
            available=(history.available<lock)&((history.season<2026)|((history.week<w)&(bank=='expanding')))&mask
            indices=np.flatnonzero(available)
            assert len(indices)>160
            max_seen=max(max_seen,int(history.available[indices].max()))
            delta=np.square((donors[indices]-x)/SCALE)
            for group,cols in GROUPS.items():
                nearest=indices[np.argsort(delta[:,cols].sum(axis=1),kind='stable')] if cols else indices
                for k in (48,160):
                    group_ids=nearest[:k] if cols else nearest
                    prob=(outcome[group_ids].sum()+1)/(len(group_ids)+2)
                    probs[group,k,bank]=prob
        assert max_seen<lock
        configs=configurations(m)
        votes=[];probabilities=[]
        for group,k,bank,alpha,inverse in configs:
            prob=probs[group,k,bank]
            p=alpha*(1-prob if inverse else prob)+(1-alpha)*market
            votes.append(ctl if abs(p-.5)<1.e-12 else p>.5);probabilities.append(float(p))
        collected[key]=dict(votes=np.array(votes,dtype=bool),probabilities=probabilities,control=ctl,freeze=lock,last=last,max_seen=max_seen,row=r)
    return collected

def wilson(k,n):
    if not n:return '',''
    p=k/n;z=1.95996398454;a=1+z*z/n;b=(p+z*z/(2*n))/a
    d=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/a
    return round(b-d,6),round(b+d,6)

def run(data_dir,out_dir,progress=None,counterfactual=True):
    root=Path(data_dir);out=Path(out_dir);out.mkdir(parents=True,exist_ok=True)
    scores=load(root/'historical-scores.json');contracts=load(root/'matched-contracts.json')
    hist=History(scores)
    spec=registration()
    (out/'registration.json').write_text(json.dumps(spec,indent=2,sort_keys=True)+'\n')
    predictions={};folds=[];ranking=[];decisions=[];stress=0
    for idx,h in enumerate(HOURS):
        use=[r for r in contracts if r['deadline']==(h if h!='T-15m' else h+' at/before')]
        predictions[h]=calculate(hist,use,h)
        if counterfactual:
            for wk in (min(int(r['week']) for r in use),max(int(r['week']) for r in use)):
                changed=[dict(g,ys=[3,72]) if g['season']==2026 and int(g['game'].split('_')[1])>=wk else g for g in scores]
                expected=calculate(History(changed),[r for r in use if int(r['week'])==wk],h)
                for key,r in expected.items():
                    if not np.array_equal(r['votes'],predictions[h][key]['votes']):
                        raise ValueError('Held/future-score counterfactual changed a vote')
                    stress+=len(r['votes'])
        if progress:progress(idx+1,len(HOURS),h)
    for h,batch in predictions.items():
        for m in ('winner','spread','total'):
            rows=[v for (game,market),v in batch.items() if market==m];configs=configurations(m)
            vote=np.stack([x['votes'] for x in rows]);truth=np.array([x['row']['settled_native_side']=='YES' for x in rows])
            week=np.array([int(x['row']['week']) for x in rows]);settled=np.array([dt(x['row']['settlement_utc']) for x in rows])
            matched=vote==truth[:,None]
            for w in sorted(set(week.tolist())):
                members=np.flatnonzero(week==w);lock=rows[members[0]]['freeze'];eligible=(week<w)&(settled<lock)
                assert all(rows[i]['freeze']==lock for i in members)
                chosen=int(np.argmax(matched[eligible].sum(axis=0))) if eligible.sum()>=32 else None
                folds.append(dict(horizon=h,market=m,week=w,freeze_utc=utc(lock),graded_earlier=int(eligible.sum()),latest_eligible_settlement=utc(settled[eligible].max()) if eligible.any() else '',policy=name(configs[chosen]) if chosen is not None else 'Fixed shorter payout',held_games=len(members)))
                for i in members:
                    rows[i]['weekly_side']=bool(vote[i,chosen]) if chosen is not None else rows[i]['control']
            for d in sorted({r['deadline'] for r in contracts if r['deadline'].split()[0]==h}):
                canonical={r['game_id']:r for r in contracts if r['deadline']==d and r['market']==m}
                members=[r for r in rows if r['row']['game_id'] in canonical]
                assert len(members)==len(canonical)
                for r in members:
                    ref=canonical[r['row']['game_id']]
                    assert all(r['row'][k]==ref[k] for k in ('ticker','quote_utc','settled_native_side','control_side'))
                v=np.stack([s['votes'] for s in members]);y=np.array([s['row']['settled_native_side']=='YES' for s in members]);ctrl=np.array([s['control'] for s in members]);n=len(y)
                modes=[name(c) for c in configs]+['Earlier-settled weekly election']
                v=np.column_stack((v,np.array([s['weekly_side'] for s in members])))
                for index,config in enumerate(modes):
                    cor=v[:,index]==y;c=int(sum(cor));ck=int(sum(ctrl==y));lo,hi=wilson(c,n)
                    ranking.append(dict(deadline=d,market=m,policy=config,correct=c,graded=n,control_correct=ck,model_only=int(sum(cor&(ctrl!=y))),control_only=int(sum((~cor)&(ctrl==y))),accuracy=round(c/n,8),wilson_low=lo,wilson_high=hi,independent_grades=0,weekly=config==modes[-1],vote_sha256=hashlib.sha256(json.dumps(sorted((s['row']['game_id'],s['row']['ticker'],s['row']['quote_utc'],bool(yes)) for s,yes in zip(members,v[:,index]))).encode()).hexdigest()))
                for s,ballots in zip(members,v):
                    r=s['row'];decisions.append({**{k:r[k] for k in ('game_id','market','week','ticker','quote_utc','target_utc','settlement_utc','settlement_sha256','quote_source_sha256','yes_label','no_label','settled_native_side','control_side')},'deadline':d,'freeze_utc':utc(s['freeze']),'latest_target_form_result_utc':utc(s['last']),'latest_donor_result_available_utc':utc(s['max_seen']),'weekly_side':'YES' if s['weekly_side'] else 'NO','ordered_votes':''.join('1' if x else '0' for x in ballots)})
    write_csv(out/'scorecards.csv',ranking);write_csv(out/'weekly-freezes.csv',folds);write_csv(out/'held-decisions.csv.gz',decisions)
    report=dict(held_rows=len(decisions),scorecards=len(ranking),weekly_freezes=len(folds),historical_score_games=len(scores),season_counts={str(y):sum(g['season']==y for g in scores) for y in sorted({g['season'] for g in scores})},flipped_future_score_checks=stress,independent_graded=0,registration_sha256=hashlib.sha256((out/'registration.json').read_bytes()).hexdigest(),inputs={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(root.glob('*.json'))})
    (out/'receipt.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    return report

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--data',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    print(json.dumps(run(args.data,args.out,lambda done,total,h:print(f'Score analogues · {h} · {done}/{total}',flush=True)),sort_keys=True))
