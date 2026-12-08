"""Apply the NBA/NCAA mandatory earlier-settled weekly selector to all three NFL family ballots."""
import argparse,csv,gzip,hashlib,json,math,random
from collections import defaultdict
from datetime import datetime,time,timedelta,timezone
from pathlib import Path
from fractions import Fraction
from statistics import NormalDist
from zoneinfo import ZoneInfo
import numpy as np
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def mon(s):
    d=dt(s).astimezone(ZoneInfo('America/Los_Angeles'))
    return datetime.combine(d.date()-timedelta(days=d.weekday()),time.min,tzinfo=d.tzinfo).astimezone(timezone.utc)
def write(p,rows):
    with p.open('w',newline='') as h:
        w=csv.DictWriter(h,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def calculate(d):
    cards=[];freezes=[];held=[];ballot_volumes=[]
    for m,pack in d['markets'].items():
        rr=pack['rows'];ctrl=np.array([r['control']=='YES' for r in rr]);truth=np.array([r['result']=='YES' for r in rr])
        names=pack['candidates'];families=np.array(pack['families']);n=len(rr);raw=np.frombuffer(bytes.fromhex(pack['packed_votes_hex']),dtype='u1').reshape(len(names),-1)
        mat=np.unpackbits(raw,axis=1)[:,:n].astype(bool);assert mat.shape==(len(names),n)
        ballot_volumes.append(dict(market=m,fixed_candidates=len(names),distinct_observed_side_vectors=len(np.unique(raw,axis=0)),graded=n))
        mondays=np.array([mon(r['cutoff']) for r in rr],dtype=object);settle=np.array([dt(r['settle']) for r in rr],dtype=object);obs=np.array([dt(r['quote']) for r in rr],dtype=object)
        component_locks=np.array([dt(r['component_freeze']) for r in rr],dtype=object);point_utc=dt(rr[0]['point_fit_source_utc'])
        for timing in ['saved held-game component','all component parameters frozen by Monday']:
            ballot=mat.copy();quote_ready=obs>=mondays
            ballot[:,~quote_ready]=ctrl[~quote_ready]
            if timing.startswith('all'):
                late_comp=component_locks>mondays;late_points=np.array([point_utc>lock for lock in mondays])
                ballot[np.ix_(families!='paired points',late_comp)]=ctrl[late_comp]
                ballot[np.ix_(families=='paired points',late_points)]=ctrl[late_points]
            for pop,mask in [('observed',np.ones(n,bool)),('exact',np.array([r['exact'] for r in rr])),('certified',np.array([r['certified'] for r in rr]))]:
                ii=np.flatnonzero(mask)
                for method in ('mandatory component','allow market on ties'):
                    pred=ctrl.copy();picks={}
                    for week in sorted(set(mondays[ii])):
                        past=np.flatnonzero(mask&(mondays<week)&(settle<week));ix=np.flatnonzero(mask&(mondays==week))
                        selected=-1
                        if len(past)>=32:
                            scores=np.sum(ballot[:,past]==truth[past],axis=1);best=int(np.argmax(scores))
                            if method=='mandatory component' or scores[best]>(ctrl[past]==truth[past]).sum():selected=best
                        if selected>=0:pred[ix]=ballot[selected,ix]
                        selected_name=names[selected] if selected>=0 else 'fixed shorter payout'
                        for j in ix:picks[j]=selected
                        freezes.append(dict(market=m,population=pop,method=method,timing=timing,freeze_utc=week.isoformat(),prior=len(past),
                            latest_prior_settlement=max((settle[j] for j in past),default=None).isoformat() if len(past) else '',selected_candidate=selected_name,held=len(ix)))
                        assert all(settle[j]<week and mondays[j]<week for j in past)
                    a=int(np.sum(pred[ii]==truth[ii]));c=int(np.sum(ctrl[ii]==truth[ii]));N=len(ii);w=int(np.sum((pred[ii]==truth[ii])&(ctrl[ii]!=truth[ii])));l=int(np.sum((pred[ii]!=truth[ii])&(ctrl[ii]==truth[ii])))
                    assert w-l==a-c
                    z=NormalDist().inv_cdf(.975);p=a/N;den=1+z*z/N;mid=(p+z*z/(2*N))/den;half=z*math.sqrt(p*(1-p)/N+z*z/(4*N*N))/den
                    blocks=defaultdict(lambda:[0,0])
                    for j in ii:
                        r=rr[j];s=picks[j];v=blocks[mondays[j]];v[0]+=int(pred[j]==truth[j])-int(ctrl[j]==truth[j]);v[1]+=1
                        held.append(dict(game=r['game'],market=m,ticker=r['ticker'],population=pop,method=method,timing=timing,chosen=names[s] if s>=0 else 'fixed shorter payout',
                                         pick='YES' if pred[j] else 'NO',control=r['control'],result=r['result'],freeze_utc=mondays[j].isoformat(),selected_component_training_clock=(r['point_fit_source_utc'] if s>=0 and families[s]=='paired points' else r['component_freeze'] if s>=0 else ''),
                                         quote_utc=r['quote'],cutoff_utc=r['cutoff'],settlement_utc=r['settle'],historical_archive_forecast_utc=r['original_forecast_utc'],historical_archive_side_issue_utc=r['original_side_issue_utc'],receiver_original_issue_utc=''))
                    rng=random.Random(168);boots=[];groups=list(blocks.values())
                    for _ in range(2000):
                        q=rng.choices(groups,k=len(groups));boots.append(sum(x[0] for x in q)/sum(x[1] for x in q))
                    boots.sort()
                    cards.append(dict(market=m,population=pop,method=method,timing=timing,correct=a,graded=N,kalshi_correct=c,model_only=w,kalshi_only=l,accuracy=round(p,6),wilson_low=round(mid-half,6),wilson_high=round(mid+half,6),
                        paired_week_delta_low=round(boots[49],6),paired_week_delta_high=round(boots[1949],6),additional_to_70=max(0,math.ceil(Fraction(7,10)*N)-a)))
    return cards,freezes,held,ballot_volumes
def run(file,out):
    out.mkdir(parents=True,exist_ok=True);d=json.loads(gzip.decompress(file.read_bytes()));cards,locks,held,volume=calculate(d)
    selected_week=sorted({mon(r['cutoff']) for x in d['markets'].values() for r in x['rows']})[-2]
    for x in d['markets'].values():
        for r in x['rows']:
            if mon(r['cutoff'])==selected_week:r['result']='NO' if r['result']=='YES' else 'YES'
    _,test_locks,test_held,_=calculate(d)
    def sealed(seq):
        return [(r['game'],r['ticker'],r['population'],r['method'],r['timing'],r['chosen'],r['pick']) for r in seq if r['freeze_utc']==selected_week.isoformat()]
    assert sealed(held)==sealed(test_held) and [r for r in locks if r['freeze_utc']==selected_week.isoformat()]==[r for r in test_locks if r['freeze_utc']==selected_week.isoformat()]
    write(out/'scorecards.csv',cards);write(out/'weekly-locks.csv',locks);write(out/'held.csv',held);write(out/'ballot-volumes.csv',volume)
    pic=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    (out/'verification.json').write_text(json.dumps(dict(registered_ballot_replay_sha256=pic(file),fixed_scorecards_reproduced=d['confidence_fixed_scorecards_reproduced'],total_fixed_market_candidates=sum(r['fixed_candidates'] for r in volume),scorecards=len(cards),weekly_policy_locks=len(locks),held_policy_cohort_calls=len(held),decisions_unchanged_under_held_label_flip=len(sealed(held)),held_flip_week=selected_week.isoformat(),new_base_fits=0,independent_issues=0,proven_best=None,output_sha256={p:pic(out/p) for p in ['scorecards.csv','weekly-locks.csv','held.csv','ballot-volumes.csv']}),sort_keys=True,indent=2)+'\n')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('file',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args();run(a.file,a.out)
