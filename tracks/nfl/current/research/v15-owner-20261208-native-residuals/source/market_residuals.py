"""Walk-forward calibration of priced NFL margin and total errors on signed native tickets."""
import argparse
import csv
import gzip
import hashlib
import json
import math
from collections import defaultdict
from itertools import product
from pathlib import Path

import numpy as np
from cross_market_scores import digest, label, load, price, team, ts, utc, write

FAMILY='Same-contract residual calibration'
ELECTION='Earlier-settled market residual election'
CONFIG=list(product(('league','regime','team','team+regime'),(3,12),(4,16),('tail','location'),('direct','reverse'),(.45,.50,.55)))
def name(c):
    pool,life,prior,method,mode,threshold=c
    return f'Native residual / {pool} / {life}wk / shrink {prior} / {method} / {mode} / YES {threshold:g}'
def read(path):
    with (gzip.open(path,'rt',newline='') if path.suffix=='.gz' else path.open(newline='')) as fh:
        return list(csv.DictReader(fh))
def jsonfile(path,value):
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
def sigmoid(a):
    return 1/(1+np.exp(-np.clip(a,-28,28)))
def register():
    return {'study':'Market-implied score residual calibration on earlier native NFL contracts','inputs':'Per game: two gross payouts, YES and NO line labels and threshold, teams, official kickoff, source quote timestamp. For donors: actual final score, native settlement time, original target and quote clocks. All donor outcomes must be earlier than the earliest actual or nominal decision in the target week for that horizon and population. The at/before 15 pool trains exact and certified variants.','scale':'Historical 2020–25 standard deviation of league score margins/totals multiplied by sqrt(3)/pi, fixed before 2026. A logistic score probability converts each priced native threshold to its implied score center. Winner margin starts at zero. Opposing team YES offers are treated as separate actual tickets with one native orientation.','estimators':'Continuous location correction using clipped actual minus implied point residuals, or empirical probability that a shifted residual crosses this contract. League, similar implied margin/total, team-matched, or both. Home and away residuals oriented toward the target side. Matched teams receive one vote per donor game, including a rematch. Weights use half-life in NFL weeks; market probability/zero deviation contributes fixed pseudo-observations. Direct and sign-reflected error diagnostics.','grid':dict(pool=['league','regime','team','team+regime'],week_half_life=[3,12],market_prior_games=[4,16],estimate=['tail','location'],direction=['direct','reverse'],yes_threshold=[.45,.5,.55]),'freeze':'Weekly election uses only own-market eligible earlier settled contracts (minimum 32), deterministic declaration order on tied counts, with shorter-payout fallback. Exact/certified inherit at/before 15 nominees.','evaluation':'Probabilities fixed before grading the held week. Season-wide ranks retrospectively selected on 2026. Settled independent forward grades start at zero.'}
def key(r):
    return r['population'],r['deadline'],r['market']
def base(key0):
    pop,d,m=key0
    return (pop,'T-15m at/before' if d in ('T-15m exact','T-15m certified') else d,m)
def freeze_times(rows):
    clocks=defaultdict(list)
    for r in rows:
        pop,d,_=base(key(r))
        clocks[pop,d,int(r['week'])].append(min(ts(r['quote_utc']),ts(r['target_utc'])))
    return {k:min(v) for k,v in clocks.items()}
def shape(r,sigmas):
    m,sign,line=label(r)
    p=price(r)
    scale=sigmas[m]
    shift=scale*math.log(p/(1-p))
    center=(line+shift)*sign
    return p,center,sign,line,scale
def historic_scale(games):
    preseason=np.array([g['ys'] for g in games if g['season']<2026],float)
    scale=lambda x:float(np.std(x,ddof=1))*math.sqrt(3)/math.pi
    return dict(winner=scale(preseason[:,1]-preseason[:,0]),spread=scale(preseason[:,1]-preseason[:,0]),total=scale(preseason.sum(axis=1)))
def donor_records(rows,scores,scales):
    records=[]
    for r in rows:
        p,c,sign,line,scale=shape(r,scales);g=scores[r['game_id']]
        a,h=g['ys'];target=a+h if r['market']=='total' else h-a
        assert (sign*target>line)==(r['settled_native_side']=='YES')
        settle=max(ts(r['settlement_utc']),float(g.get('score_clock') or ts(r['settlement_utc'])))
        assert ts(r['quote_utc'])<ts(r['official_kickoff_utc'])<=settle
        records.append((r['game_id'],int(r['week']),settle,team(r['away']),team(r['home']),c,target-c))
    return records
def predict(r,donors,scales):
    p,center,sign,line,scale=shape(r,scales);w=int(r['week']);m=r['market'];a,h=team(r['away']),team(r['home'])
    probs={}
    if not donors:return np.full(len(CONFIG),p)
    _,week,_,away,home,signed,err=zip(*donors)
    err=np.asarray(err);weeks=w-np.asarray(week);delta=(np.asarray(signed)-center)/scale
    aw=np.asarray(away);ho=np.asarray(home)
    aligned=(aw==a)|(ho==h);inverted=(aw==h)|(ho==a)
    team_match=aligned|inverted;team_alignment=np.where(inverted,-1.,1.)
    reg_weight=np.exp(-.5*np.minimum(delta**2,30))
    for pool in ('league','regime','team','team+regime'):
        orient=team_alignment if m!='total' and 'team' in pool else 1.
        residual=err*orient*sign
        for life in (3,12):
            weights=np.exp2(-weeks/life)
            if 'regime' in pool:weights*=reg_weight
            if 'team' in pool:weights*=team_match
            effective=float(weights.sum())
            for mode,s in [('direct',1),('reverse',-1)]:
                samples=s*residual
                tail=float(weights@((sign*center+samples)>line))
                location=float(weights@np.clip(samples,-3*scale,3*scale))
                for prior in (4,16):
                    z=effective+prior
                    probs[pool,life,prior,'tail',mode]=(tail+prior*p)/z
                    probs[pool,life,prior,'location',mode]=float(sigmoid(math.log(p/(1-p))+location/(scale*z)))
    return np.asarray([probs[c[:-1]] for c in CONFIG])
def votehash(rr,picks):
    indexed=sorted((r['game_id'],(r['ticker'],ts(r['quote_utc']),bool(v))) for r,v in zip(rr,picks))
    return digest(json.dumps(indexed,separators=(',',':')).encode())
def features(i):
    if i==len(CONFIG):return 'Fixed earlier-settlement weekly election among native score-error rules'
    pool,life,prior,method,mode,cut=CONFIG[i]
    return f'Earlier settled actual score minus market-implied points; {pool} donor weights, {life}-week half-life, {prior} market pseudo-games, {method} estimate, {mode} error direction, YES threshold {cut:g}'
def run(data_dir,output,progress=None):
    data,out=Path(data_dir),Path(output);out.mkdir(exist_ok=True,parents=True)
    report=progress or (lambda *args:None)
    registration=register();jsonfile(out/'registration.json',registration)
    games=load(data/'historical-scores.json.gz');rows=load(data/'signed-study.json.gz')['rows'];scales=historic_scale(games);scores={g['game']:g for g in games};groups=defaultdict(list)
    old_rank=defaultdict(list)
    for r in read(data/'previous-top-five.csv'):old_rank[key(r)].append(r)
    previous={(key(r),r['game_id']):r for r in read(data/'previous-selected.csv.gz')}
    for r in rows:groups[key(r)].append(r)
    repriced=[];indexed={}
    for k,rr in groups.items():
        rr.sort(key=lambda r:(int(r['week']),r['game_id']))
        old=np.zeros(len(rr),bool);ctrl=np.zeros(len(rr),bool);truth=ctrl.copy()
        for i,r in enumerate(rr):
            prev=previous[k,r['game_id']]
            assert (r['ticker'],r['quote_source_sha256'],r['control_side'],r['settled_native_side'])==tuple(prev[c] for c in ('ticker','quote_source_sha256','control_side','settled_native_side'))
            assert ts(r['quote_utc'])==ts(prev['quote_utc'])<ts(r['official_kickoff_utc'])
            old[i]=prev['side']=='YES';ctrl[i]=r['control_side']=='YES';truth[i]=r['settled_native_side']=='YES'
        first=old_rank[k][0];assert first['rank']=='1'
        assert (int(first['correct']),int(first['graded']),int(first['control_correct']))==(int(sum(old==truth)),len(rr),int(sum(ctrl==truth))),k
        assert votehash(rr,old)==first['distinct_native_vote_sha256']
        indexed[k]=old,ctrl,truth
        repriced.append(dict(population=k[0],deadline=k[1],market=k[2],prior_policy=first['candidate'],correct=int(sum(old==truth)),graded=len(rr),control_correct=int(sum(ctrl==truth))))
    write(out/'repriced.csv',repriced);report(1,45,'Repriced every prior leader and control on the original signed contracts')
    clocks=freeze_times(rows);donors={k:donor_records(rr,scores,scales) for k,rr in groups.items() if k==base(k)}
    thresholds=np.array([c[-1] for c in CONFIG]);names=[name(c) for c in CONFIG]+[ELECTION]
    folds=[];cards=[];leaders=[];ballots=[];selected=[];combined=[];placements=[];head_changes=[]
    elected={};mutation_count=0;future_blocks=0
    for step,k in enumerate(sorted(groups,key=lambda k:(k!=base(k),k)),2):
        rr=groups[k];pop,d,m=k;bk=base(k);old,ctrl,y=indexed[k]
        pp=[];last=[];weeks=np.array([int(r['week']) for r in rr]);settled=np.array([ts(r['settlement_utc']) for r in rr])
        for r in rr:
            wk=int(r['week']);lock=clocks[bk[0],bk[1],wk]
            all_donors=donors[bk];earlier=[z for z in all_donors if z[1]<wk and z[2]<lock]
            assert all(z[0]!=r['game_id'] for z in earlier) and lock<=ts(r['quote_utc'])
            v=predict(r,earlier,scales);pp.append(v);last.append(max((z[2] for z in earlier),default=0))
            if wk in (1,7,13) and r is rr[np.where(weeks==wk)[0][0]]:
                # Rerun after poisoning unavailable terminal scores and adding a current-week donor.
                corrupt=[(*z[:-1],1000.+z[-1]) if z[1]>=wk or z[2]>=lock else z for z in all_donors]
                corrupt.append(('future',wk,lock+60,team(r['away']),team(r['home']),500.,-500.))
                v2=predict(r,[z for z in corrupt if z[1]<wk and z[2]<lock],scales)
                assert np.array_equal(v,v2);mutation_count+=len(v);future_blocks+=1
        pp=np.stack(pp);votes=pp>thresholds+1e-12;weekly=ctrl.copy()
        for wk in sorted(set(weeks.tolist())):
            lk=clocks[bk[0],bk[1],wk];prior=(weeks<wk)&(settled<lk);held=weeks==wk
            if k==bk:
                ix=int(np.argmax((votes[prior]==y[prior,None]).sum(axis=0))) if prior.sum()>=32 else None
                elected[bk,wk]=(ix,int(prior.sum()),float(max(settled[prior],default=0)))
            ix,n,latest=elected[bk,wk]
            if ix is not None:weekly[held]=votes[held,ix]
            folds.append(dict(population=pop,deadline=d,market=m,week=wk,freeze_utc=utc(lk),prior_settled=n,latest_used_settlement=utc(latest),nominated=names[ix] if ix is not None else 'Fixed shorter payout',held_count=int(held.sum()),inherits=bk[1]))
        votes=np.column_stack((votes,weekly));acc=(votes==y[:,None]).sum(axis=0);early_correct=int(sum(weekly==y));order=sorted(range(len(names)),key=lambda ix:(-int(acc[ix]),ix));best=order[0];old_first=old_rank[k][0];prior_score=int(old_first['correct']);best_side=votes[:,best];wins=int(acc[best]);upgrade=wins>prior_score;chosen=best_side if upgrade else old;title=names[best] if upgrade else old_first['candidate'];nc=int(sum(ctrl==y))
        sigs={};new_options=[];old_sigs={v['distinct_native_vote_sha256'] for v in old_rank[k]}
        for i in order:
            c=dict(population=pop,deadline=d,market=m,candidate=names[i],correct=int(acc[i]),graded=len(y),accuracy=round(float(acc[i])/len(y),8),control_correct=nc,model_only=int(sum((votes[:,i]==y)&(ctrl!=y))),control_only=int(sum((votes[:,i]!=y)&(ctrl==y))),prior_correct=prior_score,gains_vs_incumbent=int(sum((votes[:,i]==y)&(old!=y))),losses_vs_incumbent=int(sum((votes[:,i]!=y)&(old==y))),independent_graded=0)
            cards.append(c)
            if len(new_options)<5:
                h=votehash(rr,votes[:,i])
                if h not in sigs and h not in old_sigs:
                    sigs[h]=i;new_options.append(dict(population=pop,deadline=d,market=m,rank=0,candidate=names[i],correct=c['correct'],graded=len(y),accuracy=c['accuracy'],control_correct=nc,features=features(i),family=FAMILY,origin=FAMILY,distinct_native_vote_sha256=h,independent_graded=0))
        merged=sorted(old_rank[k]+new_options,key=lambda x:-int(x['correct']))[:5]
        for order_ix,row in enumerate(merged,1):
            item=dict(row,rank=order_ix);combined.append(item)
            if item['origin']==FAMILY:placements.append(item)
        assert merged[0]['candidate']==title
        leader=dict(population=pop,deadline=d,market=m,priced=193 if pop!='strict' else len(y),graded=len(y),control_correct=nc,prior_correct=prior_score,prior_policy=old_first['candidate'],challenger_correct=wins,challenger=names[best],new_correct=max(wins,prior_score),gains_vs_incumbent=int(sum((best_side==y)&(old!=y))),losses_vs_incumbent=int(sum((best_side!=y)&(old==y))),weekly_correct=early_correct,late_fallback=sum(ts(r['quote_utc'])>ts(r['target_utc']) for r in rr),independent_graded=0)
        leaders.append(leader)
        if upgrade:head_changes.append(leader)
        for i,r in enumerate(rr):
            prior=previous[k,r['game_id']]
            keep=dict(prior,prior_policy=old_first['candidate'],prior_side=prior['side'],selected=title,side='YES' if chosen[i] else 'NO',pick=r['yes_label'] if chosen[i] else r['no_label'],correct=bool(chosen[i]==y[i]))
            selected.append(keep);wk=int(r['week'])
            ballots.append(dict(population=pop,deadline=d,market=m,week=wk,game_id=r['game_id'],ticker=r['ticker'],quote_utc=r['quote_utc'],quote_source_sha256=r['quote_source_sha256'],weekly_lock_utc=utc(clocks[bk[0],bk[1],wk]),latest_donor_settlement=utc(last[i]),ordered_votes=np.packbits(votes[i,:-1],bitorder='big').tobytes().hex(),weekly_side='YES' if weekly[i] else 'NO',settled_native_side=r['settled_native_side'],control_side=r['control_side']))
        report(step,45,f'{pop} {d} {m} · {len(rr)} graded')
    outputs={'scorecards.csv':cards,'leader-comparison.csv':leaders,'weekly-freezes.csv':folds,'candidate-fixture-votes.csv.gz':ballots,'selected-fixture-picks.csv.gz':selected,'combined-top-five.csv':combined,'new-rank-placements.csv':placements}
    for nm,rs in outputs.items():
        if rs:write(out/nm,rs)
        elif nm=='new-rank-placements.csv':(out/nm).write_text(','.join(combined[0])+'\n')
    report(44,45,'Checked clock-locked views and native vote-vector identities')
    info=dict(finite_strategies=len(CONFIG),scorecards=len(cards),weekly_freezes=len(folds),repriced=len(rows),game_market_panels=len(groups),ranked_settings=len(combined),new_top_five_placements=len(placements),improved_panels=len(head_changes),mutated_outcome_probability_checks=mutation_count,injected_future_donor_checks=future_blocks,donor_games_2020_25=sum(g['season']<2026 for g in games),independent_graded=0,registration_sha256=digest((out/'registration.json').read_bytes()),output_sha256={n:digest((out/n).read_bytes()) for n in ['repriced.csv',*outputs]},data_sha256={p.name:digest(p.read_bytes()) for p in sorted(data.iterdir()) if p.is_file()})
    jsonfile(out/'verification.json',info);report(45,45,'Verified registered residual study and output hashes');return info
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    print(json.dumps(run(a.data,a.out,lambda n,t,s:print(f'{n}/{t} {s}',flush=True))))
