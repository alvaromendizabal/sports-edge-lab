"""Reprice the prespecified four ridge penalties at strictly earlier NCAA week freezes."""
import argparse,csv,gzip,json,math
from collections import defaultdict
from pathlib import Path
import numpy as np
from weekly_experts import read,write,moment,interval
PEN=(1,4,16,64)
def feature_rows(l,base,prior_file,component_file,weekly,reg):
    fam=dict(reg['families']);fam.pop('market')
    if l=='ncaaw':fam.pop('component_2')
    prior={}
    for r in read(prior_file):
        if r['route']=='direct' and r['direct_latest_input'] and moment(r['direct_latest_input'])<=moment(r['cutoff']):
            prior[r['game_id'],r['market'],r['evidence'],r['contract'],moment(r['cutoff']),r['method']]=r['pick']
    components={}
    for r in read(component_file):
        if r['policy']=='deployed_mix_calibrated' and r['route']=='direct' and r['p_home_or_native_yes'] and r['saved_points_at'] and r['distribution_available_at']:
            cut=moment(r['cutoff'])
            if max(moment(r['saved_points_at']),moment(r['distribution_available_at']))<=cut:
                components[r['game_id'],r['market'],r['evidence'],r['ticker'],cut]=float(r['p_home_or_native_yes'])
    keys=lambda r:(r['game_id'],r['market'],r['evidence'],r['ticker'],moment(r['cutoff']))
    clock={keys(r):r for r in read(weekly)};groups=defaultdict(list)
    for r in read(base):
        k=keys(r);w=clock[k];archive=json.loads(r['archive_vote_and_last_input']);px=r['selected_market_probability'];p=float(px) if px else None
        curve=float(r['fixed_leave_out']) if r['fixed_leave_out'] else None;score=components.get(k) if 'deployed_mix_calibrated' in archive else None
        consensus=[]
        for names in fam.values():
            opinions=[]
            for name in names:
                if name in archive:
                    pick,ts=archive[name];assert moment(ts)<=k[-1]
                else:pick=prior.get((*k,name),r['control'])
                opinions.append(pick==r['positive'])
            consensus.append(sum(opinions)/len(opinions))
        x=None;off=None;mix=None
        if p is not None:
            assert 0<p<1
            p=min(1-1e-12,max(1e-12,p));off=math.log(p/(1-p));signal=sum(consensus)/len(consensus)-.5
            if curve is not None and score is not None:mix=(p+curve+score)/3
            clip=lambda v:max(-.5,min(.5,v))
            x=[clip(signal),clip(curve-p) if curve is not None else 0.,clip(mix-p) if mix is not None else 0.,clip(signal)*abs(off)]
        groups[k[1],k[2]].append(dict(key=k,freeze=moment(w['held_freeze']),settled=moment(w['settled_at']) if w['settled_at'] else None,
                   positive=r['positive'],negative=r['negative'],ctl=r['control']==r['positive'],act=r['actual']==r['positive'],
                   x=x,off=off,p=p,curve=curve,score=score,mix=mix))
    return groups
def logistic(u):return 1/(1+np.exp(-np.clip(u,-45,45)))
def design(x,rms):
    return np.column_stack((np.ones(len(x)),x/rms))
def fit(a,y,off,penalty):
    w=np.zeros(a.shape[1]);eye=np.eye(a.shape[1])
    for _ in range(60):
        prob=logistic(off+a@w);g=a.T@(prob-y)+penalty*w;h=(a.T*(prob*(1-prob)))@a+penalty*eye
        step=np.linalg.solve(h,g)
        if max(abs(step))<1e-10:break
        obj=np.logaddexp(0,off+a@w).sum()-y@(off+a@w)+penalty*(w@w)/2
        factor=1.
        for _ in range(30):
            trial=w-factor*step;u=off+a@trial;val=np.logaddexp(0,u).sum()-y@u+penalty*(trial@trial)/2
            if val<=obj+1e-10:break
            factor/=2.
        w=trial
    assert max(abs(a.T@(logistic(off+a@w)-y)+penalty*w))<1e-6
    return w
def run(l,groups,out):
    locks=[];dec=[];cards=[]
    for (m,e),rows in sorted(groups.items()):
        for wk in sorted({r['freeze'] for r in rows}):
            past=[r for r in rows if r['x'] is not None and r['settled'] and r['settled']<wk and r['freeze']<wk]
            held=[r for r in rows if r['freeze']==wk]
            y=np.asarray([r['act'] for r in past],float);off=np.asarray([r['off'] for r in past]);coefs={};rms=None
            if len(past)>=25:
                x=np.asarray([r['x']for r in past]);rms=np.maximum(.1,np.sqrt(np.mean(x*x,axis=0)));a=design(x,rms)
                coefs={p:fit(a,y,off,p)for p in PEN}
            maximum=max((r['settled'].isoformat() for r in past),default='')
            for pen in PEN:
                locks.append(dict(league=l,market=m,evidence=e,freeze=wk.isoformat(),penalty=pen,held=len(held),training=len(past),
                    latest_settlement=maximum,rms=json.dumps(rms.tolist()) if rms is not None else '',coefficients=json.dumps(coefs[pen].tolist()) if coefs else ''))
            for r in held:
                xs=design(np.asarray([r['x']]),rms)[0] if r['x'] is not None and rms is not None else None
                probs=[float(logistic(r['off']+xs@coefs[p])) if xs is not None else None for p in PEN]
                outs=[r['ctl'] if p is None or abs(p-.5)<1e-12 else p>.5 for p in probs]
                dec.append(dict(league=l,game_id=r['key'][0],market=m,evidence=e,ticker=r['key'][3],cutoff=r['key'][-1].isoformat(),
                   freeze=wk.isoformat(),settled_at=r['settled'].isoformat() if r['settled'] else '',prior_known=len(past),latest_settlement=maximum,
                   positive=r['positive'],negative=r['negative'],control=r['positive'] if r['ctl'] else r['negative'],actual=r['positive'] if r['act'] else r['negative'],
                   market_probability=r['p'],curve_probability=r['curve'],score_probability=r['score'],three_way_probability=r['mix'],features=json.dumps(r['x']),
                   fitted=int(xs is not None),probabilities=json.dumps(probs),positive_bits=''.join(str(int(v)) for v in outs)))
        pool=[r for r in dec if r['market']==m and r['evidence']==e];n=len(pool)
        for j,pen in enumerate(PEN):
            vals=[((r['positive_bits'][j]=='1')==(r['positive']==r['actual']),r['control']==r['actual'],r['fitted'])for r in pool]
            c=sum(a for a,k,f in vals);control=sum(k for a,k,f in vals);d=sum(f for a,k,f in vals)
            cards.append(dict(league=l,market=m,evidence=e,penalty=pen,correct=c,graded=n,control_correct=control,model_only=sum(a and not k for a,k,_ in vals),
                kalshi_only=sum(k and not a for a,k,_ in vals),fitted=d,fallback=n-d,direct_correct=sum(a and f for a,k,f in vals),direct_control_correct=sum(k and f for a,k,f in vals),
                explicit_three_way=sum(r['three_way_probability'] is not None for r in pool),wilson95=interval(c,n),needed_for_70=max(0,math.ceil(7*n/10)-c)))
    write(out/(l+'-offset-weights.csv.gz'),locks);write(out/(l+'-offset-decisions.csv.gz'),dec);write(out/(l+'-offset-scorecards.csv'),cards)
    print(l,len(cards),len(dec)*4,len(locks))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('registration','decisions','prior','components','weekly','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--division',required=True,choices=('ncaam','ncaaw'));a=p.parse_args()
    run(a.division,feature_rows(a.division,a.decisions,a.prior,a.components,a.weekly,json.loads(a.registration.read_text())),a.out)
