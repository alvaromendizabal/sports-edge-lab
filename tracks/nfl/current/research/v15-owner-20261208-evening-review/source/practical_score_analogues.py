"""Evaluate the same fixed NFL score-analogue grid at the actual signed pregame quote clock."""
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
import statistics
from pathlib import Path

import numpy as np

from compare_score_analogues import rows
from score_analogues import HOURS,History,calculate,configurations,dt,load,name,utc,write_csv

def run(data_dir, cutoffs, output, progress=None):
    cutoffs,output=Path(cutoffs),Path(output)
    history=History(load(Path(data_dir)/'historical-scores.json'))
    archive=rows(cutoffs/'error-top-five.csv')
    ballots=defaultdict(dict)
    for r in rows(cutoffs/'error-game-picks.csv.gz'):
        if r['lane']!='actual' or r['design'] not in ('nearest','ontime-first','winner ticket nearest','winner ticket ontime-first'):continue
        if r['market']=='winner' and not r['design'].startswith('winner ticket'):continue
        key=r['design'].removeprefix('winner ticket '),r['horizon'],r['market'],r['candidate']
        ballots[key][r['game_id']]=r
    winners=rows(cutoffs/'winner-ticket-coverage.csv');cards=[];all_folds=[];best=[];topfive=[];all_picks=[];changed=[];clock_exceptions=[]
    for ds,selection in enumerate(('ontime-first','nearest')):
        native=rows(cutoffs/(selection+'-coverage.csv'))
        for j,h in enumerate(HOURS):
            offered=[r for r in native if r['horizon']==h and r['market']!='winner']+[r for r in winners if r['horizon']==h and r['rule']==selection]
            full=defaultdict(list);source={}
            assert len({(r['game_id'],r['market']) for r in offered})==len(offered)
            for r in offered:
                q=dt(r['quote_utc']);nominal=dt(r['target_utc']);start=dt(r['kickoff_utc'])
                assert q<start and int(q-nominal)==int(r['signed_seconds_from_target']) and len(r['source_sha256'])==len(r['terms_sha256'])==len(r['settlement_sha256'])==64
                assert not r['bookmaker_update_utc'] or dt(r['bookmaker_update_utc'])<=q
                full[r['market']].append(r);source[r['game_id'],r['market']]=r
                if q>nominal:
                    clock_exceptions.append(dict(selection=selection,horizon=h,game_id=r['game_id'],market=r['market'],target_utc=r['target_utc'],quote_utc=r['quote_utc'],late_seconds=int(q-nominal),ticker=r['ticker'],source_sha256=r['source_sha256']))
            # The historical feature decision is explicitly made at the actual quote.
            # Keep the nominal deadline and signed offset for coverage summaries.
            priced=[dict(r,official_kickoff_utc=r['kickoff_utc'],target_utc=r['quote_utc']) for r in offered if r['status']=='Graded']
            predict=calculate(history,priced,h)
            for market in ('winner','spread','total'):
                ctr=[r for (gid,m),r in predict.items() if m==market]
                settled=np.array([dt(p['row']['settlement_utc']) for p in ctr]);w=np.array([int(p['row']['week']) for p in ctr])
                truth=np.array([p['row']['settled_native_side']=='YES' for p in ctr]);control=np.array([p['control'] for p in ctr]);v=np.stack([p['votes'] for p in ctr])
                match=v==truth[:,None];cfgs=configurations(market);chosen=control.copy()
                for wk in sorted(set(w.tolist())):
                    held=np.flatnonzero(w==wk);lock=ctr[held[0]]['freeze'];prior=(w<wk)&(settled<lock)
                    choice=int(np.argmax(match[prior].sum(axis=0))) if prior.sum()>=32 else None
                    if choice is not None:chosen[held]=v[held,choice]
                    all_folds.append(dict(selection=selection,horizon=h,market=market,week=wk,freeze_utc=utc(lock),prior_settled=int(prior.sum()),latest_prior_settlement=utc(float(np.max(settled[prior]))) if prior.any() else '',choice=name(cfgs[choice]) if choice is not None else 'Fixed shorter payout',held=len(held)))
                pool=[];base_correct=int(sum(control==truth));den=len(control)
                v=np.column_stack((v,chosen))
                for ix,policy in enumerate([name(c) for c in cfgs]+['Earlier-settled weekly election']):
                    vote=v[:,ix];n=int(sum(vote==truth));c=dict(selection=selection,deadline=h,market=market,candidate=policy,correct=n,graded=den,kalshi_correct=base_correct,accuracy=round(n/den,8),model_only=int(sum((vote==truth)&(control!=truth))),control_only=int(sum((vote!=truth)&(control==truth))),origin='Historical NFL discrete score analogues')
                    pool.append((1,ix,c,vote));cards.append(c)
                orig=[]
                design=selection if market!='winner' else 'winner ticket '+selection
                for r in archive:
                    if r['roster']!='combined' or (r['design'],r['horizon'],r['market'],r['lane'])!=(design,h,market,'actual'):continue
                    ba=ballots[selection,h,market,r['candidate']]
                    ids=[p['row']['game_id'] for p in ctr]
                    for p,g in zip(ctr,ids):
                        rr=p['row'];record=ba[g]
                        assert (record['ticker'],dt(record['quote_utc']),record['settled_native_side'],record['control_side'])==(rr['ticker'],dt(rr['quote_utc']),rr['settled_native_side'],rr['control_side'])
                    vote=np.array([ba[g]['side']=='YES' for g in ids])
                    n=int(sum(vote==truth));assert (n,den,base_correct)==tuple(int(r[c]) for c in ('correct','graded','control_correct'))
                    c=dict(selection=selection,deadline=h,market=market,candidate=r['candidate'],correct=n,graded=den,kalshi_correct=base_correct,accuracy=round(n/den,8),model_only=r['model_only'],control_only=r['control_only'],origin=r['origin'])
                    orig.append((0,int(r['rank']),c,vote));pool.append(orig[-1])
                prior_leader=min(orig,key=lambda t:t[1]);scientific=sorted(pool,key=lambda t:(-t[2]['correct'],t[0],t[1]));_,_,rec,head=scientific[0];old=prior_leader[3]
                signed=sorted(int(r['signed_seconds_from_target']) for r in full[market]);priced_n=len(signed)
                best.append(dict(selection=selection,deadline=h,market=market,candidate=rec['candidate'],priced=priced_n,correct=rec['correct'],graded=den,kalshi_correct=base_correct,accuracy=rec['accuracy'],on_time=sum(s<=0 for s in signed),later_pregame=sum(s>0 for s in signed),median_signed_seconds=statistics.median(signed),earliest_signed_seconds=min(signed),latest_signed_seconds=max(signed),independent_new_grades=0))
                changed.append(dict(selection=selection,deadline=h,market=market,previous_candidate=prior_leader[2]['candidate'],previous_correct=prior_leader[2]['correct'],new_candidate=rec['candidate'],new_correct=rec['correct'],graded=den,gains=int(sum((head==truth)&(head!=old))),losses=int(sum((head!=truth)&(head!=old)))))
                for p,b in zip(ctr,head):
                    rr=source[p['row']['game_id'],market];k='yes_label' if b else 'no_label'
                    all_picks.append(dict(selection=selection,deadline=h,market=market,game_id=rr['game_id'],week=rr['week'],candidate=rec['candidate'],ticker=rr['ticker'],model_side='YES' if b else 'NO',pick=rr[k],settled_native_side=rr['settled_native_side'],control_side=rr['control_side'],quote_utc=rr['quote_utc'],source_sha256=rr['source_sha256'],target_utc=rr['target_utc'],signed_seconds=int(rr['signed_seconds_from_target']),latest_target_feature_utc=utc(p['last']),weekly_lock_utc=utc(p['freeze'])))
                seen=set()
                for _,_,c,ballot in scientific:
                    sig=ballot.tobytes()
                    if sig in seen:continue
                    seen.add(sig);topfive.append(dict(rank=len(seen),**c))
                    if len(seen)==5:break
            if progress:progress(4*ds+j+1,8,h+' '+selection)
    write_csv(output/'all-193-practical-leaders.csv',best);write_csv(output/'practical-top-five.csv',topfive);write_csv(output/'practical-scorecards.csv',cards);write_csv(output/'practical-earlier-week-freezes.csv',all_folds);write_csv(output/'practical-held-leader-picks.csv.gz',all_picks);write_csv(output/'practical-changes.csv',changed);write_csv(output/'practical-clock-exceptions.csv',clock_exceptions)
    return dict(held_rows=len(all_picks),distinct_policy_scorecards=len(cards),ranked_cells=len(best),weekly_freezes=len(all_folds),later_pregame_rows=len(clock_exceptions))
