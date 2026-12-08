"""Horizon-specific candidate generation. Each array belongs to one signed contract panel."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import log,exp,pi,sqrt
from statistics import median,pstdev
import json
import numpy as np
from cutoff_rank import M,clock,iso,yes
from model_laws import team,terms
CONF=(.505,.515,.525,.55,.6,.65,.7,.8,1.);WEIGHTS=(.25,.5,.75,1.);CUTS=(.4,.45,.5,.55,.6);GRID=tuple(product((0,28,84),(2,8,24),(.5,1.,2.)))
def expit(z):return 1/(1+np.exp(-np.clip(z,-40,40)))
def flag(p,c,cut=.5):return np.where(abs(p-cut)<=1e-12,c,p>cut)
def alternate(rs,menus,prior):
    a=[]
    for r in rs:
        g=r['game_id'];m=r['market'];base=r['market_p'];label=r['yes_label'];target=0 if m=='winner' else terms(r['away'],r['home'],m,label)[1]
        pts=defaultdict(list)
        for v in menus.get((g,'spread' if m=='winner' else m),[]):
            if clock(v.get('quote_utc'))!=clock(r['quote_utc']) or v['ticker']==r['ticker'] or not v.get('yes_label'):continue
            try:
                d,strike=terms(r['away'],r['home'],'spread' if m=='winner' else m,v['yes_label']);od,_=terms(r['away'],r['home'],m,label);x,p=(strike,v['market_p']) if od==d else (-strike,1-v['market_p'])
            except (TypeError,ValueError,AssertionError):continue
            if x==target or abs(2*x)%2!=1:continue
            pts[x].append(p)
        if len(pts)<2:a.append((base,False,0));continue
        s=prior['total' if m=='total' else 'spread'];centers=[x+s*log(z/(1-z)) for x,pp in pts.items() for z in [median(pp)]]
        val=1/(1+exp((target-median(centers))/s));a.append((val,True,len(pts)))
    return np.array([v[0] for v in a]),np.array([v[1] for v in a]),np.array([v[2] for v in a])
def prior_calibration(rows,panel,q,x,y):
    p=q.copy();support=np.zeros(len(y),bool);cl=np.zeros(len(y));off=np.log(q/(1-q));folds=[]
    for wk,lock in sorted(panel.locks.items()):
        held=panel.w==wk;past=panel.graded&(panel.w<wk)&(panel.settle<lock);n=past.sum()
        if n<32 or not held.any():continue
        tx=x[past];mu=tx.mean(0);sd=tx.std(0);sd[sd<1e-12]=1.;A=np.column_stack([np.ones(n),(tx-mu)/sd]);b=np.zeros(A.shape[1])
        for i in range(60):
            pp=expit(off[past]+A@b);h=A.T@((pp*(1-pp))[:,None]*A)+16*np.eye(len(b));db=np.linalg.solve(h,A.T@(pp-y[past])+16*b);b-=db
            if max(abs(db))<1e-10:break
        else:raise ArithmeticError('Past-only calibration convergence')
        p[held]=expit(off[held]+b[0]+((x[held]-mu)/sd)@b[1:]);support[held]=True;cl[held]=max(panel.settle[past])
        folds.append((int(wk),int(n),iso(lock),iso(cl[held][0])))
    return p,support,cl,folds
def sports_panel(panel,laws,menus,out):
    rows=panel.rs;n=len(rows);m=panel.m;c=panel.ctrl;q=np.array([r['market_p'] for r in rows]);q_clock=np.array([clock(r['quote_utc']) for r in rows]);conf=np.maximum(q,1-q);false=np.zeros(n,bool);single=np.ones(n,bool)
    owners=[laws.forecast(r) if r['game_id'].startswith('2026_') and '_PRE_' not in r['game_id'] else {} for r in rows]
    origins={'F':'Prior-season fitted score and rest','R':'Earlier eight-game team scoring','O':'Opponent-adjusted eight-game scoring','N202':'N202 prior-trained sport model','N202selected':'N202 already-selected sport model','N231sealed':'N231 archived PMF with independent artifact timestamp','N231issued':'N231 genuinely issued score law','Xraw':'N205 original XGBoost raw empirical margin','Xbeta':'N205 original XGBoost beta-CDF margin'}
    aliases=['F','R','O','N231issued','N231sealed']+(['N202','N202selected'] if m in ('spread','total') else [])+(['Xraw','Xbeta'] if m in ('winner','spread') else [])
    def details(prob,modes,times):return lambda:[dict(p_yes=round(float(p),12),source_mode=str(mode),source_utc=iso(cl)) for p,mode,cl in zip(prob,modes,times)]
    def text_modes(v):return np.array([v]*n,dtype=object)
    def simple(name,p,d,source,feature,tm,md,priority=1):
        panel.add(name,flag(p,c),d,source,feature,details(p,md,tm),priority=priority)
    qmode=text_modes('Shorter-payout native pair');simple('Fixed shorter-payout Kalshi',q,false,'Control','Both signed priced sides',q_clock,qmode)
    scales=laws.a.get('alternate_scale')
    if not scales:
        past=[g for g in laws.a['history'] if g['season']<=2025 and g.get('ys')];scales={k:pstdev([sum(g['ys']) if k=='total' else g['ys'][0]-g['ys'][1] for g in past])*sqrt(3)/pi for k in ('total','spread')}
    curve,curveok,curve_n=alternate(rows,menus,scales);half=(q+curve)/2
    curve_md=np.where(curveok,'Simultaneous eligible alternate-price curve','Fixed price; fewer than two other distinct strikes')
    simple('Simultaneous alternate-price curve',curve,curveok,'Alternate-price curve','Other paired native strikes; scale fitted on 2020–2025 scores',q_clock,curve_md)
    simple('Half-market alternate-price curve',half,curveok,'Alternate-price curve','Equal mix of paired price and alternate curve',q_clock,curve_md)
    data={};dmap={};timemap={};mode={}
    for src in aliases:
        data[src]=np.array([f.get(src,{}).get('p',r['market_p']) for r,f in zip(rows,owners)]);dmap[src]=np.array([src in f for f in owners]);timemap[src]=np.array([clock(f[src]['clock']) if src in f else cl for f,cl in zip(owners,q_clock)]);mode[src]=np.where(dmap[src],origins[src],'Fixed price; eligible source absent')
    flipped=panel.truth.copy();available_weeks=panel.w[panel.graded]
    if len(available_weeks):flipped[panel.w==max(available_weeks)]=~flipped[panel.w==max(available_weeks)]
    empty=np.zeros((n,0));past_p,past_d,past_clock,folds=prior_calibration(rows,panel,q,empty,panel.truth);replay=prior_calibration(rows,panel,q,empty,flipped)
    invariant=(panel.w<=max(available_weeks,default=0));assert np.allclose(past_p[invariant],replay[0][invariant]) and folds==replay[3]
    prior_clock=np.where(past_d,past_clock,q_clock);prior_mode=np.where(past_d,'Earlier-settled own-horizon market calibration','Fixed price; fewer than 32 previous settlements')
    simple('Prior-settled market offset / penalty 16',past_p,past_d,'Past-week probability calibration','Market-logit offset and intercept; minimum 32 earlier own-horizon settlements',prior_clock,prior_mode)
    for w,nn,f,last in folds:out['cutoffs-fit-folds.csv'].append(dict(horizon=panel.h,market=m,week=w,policy='Earlier-only market offset',freeze_utc=f,training_games=nn,last_settlement_utc=last))
    for src in aliases:
        p,avail=data[src],dmap[src]
        out['cutoffs-feature-coverage.csv'].append(dict(horizon=panel.h,market=m,source=src,component=origins[src],quoted=n,observed_graded=int(panel.graded.sum()),direct_graded=int((avail&panel.graded).sum()),direct_pending=int((avail&~panel.graded).sum()),no_source_grade=int((~avail&panel.graded).sum()),earliest_source_utc=iso(min(timemap[src][avail],default=None)),latest_source_utc=iso(max(timemap[src][avail],default=None))))
        for j,r in enumerate(rows):
            ss=owners[j].get(src,{});out['cutoffs-source-per-pick.csv.gz'].append(dict(horizon=panel.h,market=m,game_id=r['game_id'],ticker=r['ticker'],source=src,available=bool(avail[j]),eligible_source_p_yes=ss.get('p',''),source_utc=ss.get('clock',''),original_forecast_utc=ss.get('issue',''),pricing_snapshot=r['quote_utc'],target_utc=r['target_utc'],reason='Verified before quote' if avail[j] else 'Source inputs or issue not verified before this quote'))
        dirs=[('original',p)]+([('inverted',1-p)] if m=='total' else [])
        for (direction,base),alpha,cut in product(dirs,WEIGHTS,CUTS):
            pp=alpha*base+(1-alpha)*q;side=flag(pp,c,cut);recipe=f'{src} / {direction} / sport {alpha:g} / YES {cut:g}';used=np.where(avail,pp,q);feat=f'{origins[src]}; sport weight {alpha:g}; {direction}; YES cutoff {cut:g}'
            panel.add(recipe,np.where(avail,side,c),avail,origins[src],feat,details(used,mode[src],timemap[src]),priority=0)
            # Gate calibration settings of genuine signed-law families, preserving fixed F/R/O alternatives.
            if src not in ('N202','N231issued','N231sealed','Xraw','Xbeta'):continue
            for cutoff in CONF:
                primary=avail&(conf<=cutoff+1e-12)
                for nm,fbp,fbmd,fbclock in [('fixed',q,qmode,q_clock),('alternate half',half,curve_md,q_clock),('prior logistic',past_p,prior_mode,prior_clock)]:
                    v=np.where(primary,side,flag(fbp,c));ppp=np.where(primary,pp,fbp);times=np.where(primary,timemap[src],fbclock);md=np.where(primary,origins[src],fbmd)
                    panel.add(recipe+f' / max price confidence {cutoff:g} / {nm}',v,primary,'Sport with price-confidence gate',feat+f'; price gate {cutoff:g}; fallback {nm}',details(ppp,md,times))
        x=(p-q)[:,None];fit,ok,cl,folds=prior_calibration(rows,panel,q,x,panel.truth);other=prior_calibration(rows,panel,q,x,flipped);assert np.allclose(fit[invariant],other[0][invariant]) and folds==other[3]
        simple(src+' / earlier-settled market-offset ridge16',fit,ok&avail,'Past-week probability calibration',origins[src]+'; standardized sport-minus-market, 32 earlier own-horizon settlements',np.maximum(timemap[src],cl),np.where(ok&avail,'Own-horizon past-settled sport and market calibration',np.where(ok,'Past-settled market intercept','Fixed price warmup')))
    for ids in [('F','R'),('F','R','O'),('F','N202'),('F','N231issued'),('F','N202','N231issued')]:
        if any(k not in data for k in ids):continue
        direct=np.logical_and.reduce([dmap[k] for k in ids]);p=np.where(direct,np.median([data[k] for k in ids],axis=0),q);ts=np.where(direct,np.maximum.reduce([timemap[k] for k in ids]),q_clock)
        simple('Complete median / '+' + '.join(ids),p,direct,'Strict numerical source ensemble','Complete-source median; missing source triggers fixed market',ts,np.where(direct,'All source laws present','Fixed market; incomplete roster'))
    # Signed team residual registry. The same horizon must supply both inputs and prior outcomes.
    grp=[]
    for r in rows:
        if m=='total':grp.append((r['away'],r['home']))
        else:grp.append((team(r['yes_label'].split()[0]),team(r['no_label'].split()[0])))
    resid=panel.truth.astype(float)-q
    tbl=[]
    for hal,shrink,mult in GRID:
        value=q.copy();direct=false.copy();tm=q_clock.copy()
        for w,lock in panel.locks.items():
            train=np.flatnonzero(panel.graded&(panel.w<w)&(panel.settle<lock));held=np.flatnonzero(panel.w==w);effect=defaultdict(float);weight=defaultdict(float)
            for i in train:
                a,b=grp[i];wt=2**(-(lock-panel.settle[i])/(hal*86400)) if hal else 1.;adj=resid[i]*wt;effect[a]+=adj;effect[b]+=adj if m=='total' else -adj;weight[a]+=wt;weight[b]+=wt
            for i in held:
                a,b=grp[i]
                if not(weight[a] or weight[b]) or q[i]==.5:continue
                value[i]=np.clip(q[i]+mult*(effect[a]/(weight[a]+shrink)+(1 if m=='total' else -1)*effect[b]/(weight[b]+shrink))/2,0,1);direct[i]=True;tm[i]=max(panel.settle[train])
        nm=f'Team residual / {hal}d / {shrink} / {mult:g}';fe=f'Paired-price residuals of both teams; {hal}-day half-life, shrinkage {shrink}, multiplier {mult:g}'
        simple(nm,value,direct,'Earlier settled team residual',fe,tm,np.where(direct,'Earlier settled own-horizon team errors','Fixed price warmup or neutral quote'),priority=0);tbl.append((nm,value,direct,tm))
    warm=GRID.index((84,8,1.));v=q.copy();di=false.copy();cl=q_clock.copy();md=qmode.copy()
    for w,lock in panel.locks.items():
        tr=panel.graded&(panel.w<w)&(panel.settle<lock);held=panel.w==w;idx=warm
        if tr.sum()>=32:
            perm=[warm]+[i for i in range(27) if i!=warm];idx=max(perm,key=lambda i:int(sum(flag(tbl[i][1],c)[tr]==panel.truth[tr])))
        name,val,dd,ts=tbl[idx];v[held]=val[held];di[held]=dd[held];cl[held]=ts[held];md[held]=name
    simple('Earlier-settled weekly team residual selector',v,di,'Earlier settled team residual','27 fixed settings; 84d/8/1 warmup, 32 earlier grades for election',cl,md)
    return panel
