"""Pregame source transforms and regularized forecasts from past settled game groups."""
from collections import Counter,defaultdict
from itertools import product
import numpy as np
from cutoff_rank import clock,iso
from cutoff_models import flag
from frontier_inputs import H,SOURCES,canon,project,logit,logistic
SPEC={'prices':2,'consensus':4,'individual':4+2*len(SOURCES)}
def numerical(rows,laws,out):
    history=defaultdict(list);allrec=[r for table in rows.values() for r in table]
    train=[g for g in laws.a['history'] if g['season']<=2025 and g.get('ys')]
    scales={m:float(np.std([sum(g['ys']) if m=='total' else g['ys'][0]-g['ys'][1] for g in train])*np.sqrt(3)/np.pi) for m in ('spread','total','winner')}
    for r in allrec:
        r['orient'],r['strike']=canon(r);r['qc']=project(r['market_p'],r['orient']);r['quote_time']=clock(r['quote_utc']);r['feature']=laws.forecast(r)
        assert all(max(clock(v['clock']) or 0,clock(v.get('issue')) or 0)<=r['quote_time'] for v in r['feature'].values())
        history[r['design'],r['market'],r['game_id']].append(r)
    for r in allrec:
        key=r['design'],r['market'],r['game_id'];i=H.index(r['horizon']);old=[o for o in history[key] if H.index(o['horizon'])<i and o['quote_time']<=r['quote_time']]
        old.sort(key=lambda o:(o['quote_time'],H.index(o['horizon'])))
        prior=[];seen=set()
        for o in old:
            # Identical source identity seen under multiple horizon labels is one observation.
            ident=o['ticker'],o['quote_time'],o['source_sha256']
            if ident in seen:continue
            seen.add(ident);p=logistic(logit(o['qc'])+(o['strike']-r['strike'])/scales[r['market']])
            if o['ticker']==r['ticker'] and (o['strike']!=r['strike'] or o['orient']!=r['orient']):raise ValueError('Native identity has differing signed terms')
            prior.append((o,float(p)))
        r['prior_prices']={};r['prior_trace']=''
        if prior:
            r['prior_prices']={'earliest':prior[0][1],'latest':prior[-1][1],'median':float(np.median([z for o,z in prior]))}
            same=[p for o,p in prior if r['ticker']==o['ticker'] and r['strike']==o['strike'] and r['orient']==o['orient']]
            if same:r['prior_prices']['same ticker']=same[-1]
            r['prior_trace']='|'.join(o['horizon']+'@'+o['quote_utc']+'@'+o['ticker'] for o,p in prior)
        src=r['feature'];u={k:project(v['p'],r['orient']) for k,v in src.items()};core=[u[k] for k in ('F','R','O') if k in u];alls=[u[k] for k in ('F','R','O','N202','Xbeta','N231issued') if k in u];r['sport']=u
        r['mixtures']={'score trio':float(np.median(core)) if len(core)==3 else None,'available sport median':float(np.median(alls)) if alls else None}
        if r['market']=='total':r['mixtures']['inverse-tree consensus']=float(np.median(core+[1-u['N202']])) if 'N202' in u and core else None
        q=r['qc'];z=r['prior_prices'];sport=r['mixtures']['available sport median'];value=q if sport is None else sport;a=z.get('latest',q);base=[float(logit(q)),float(logit(a)-logit(q)),float(logit(value)-logit(q)),float(bool(z))]
        full=base+[float(logit(u[k])-logit(q)) if k in u else 0. for k in SOURCES]+[float(k in u) for k in SOURCES]
        r['x']=full;r['earlier_count']=len(prior)
        out['frontier-feature-evidence.csv.gz'].append(dict(design=r['design'],horizon=r['horizon'],market=r['market'],game_id=r['game_id'],ticker=r['ticker'],target_utc=r['target_utc'],quote_utc=r['quote_utc'],canonical_yes=r['orient'],canonical_strike=r['strike'],source_count=len(src),source_features='|'.join(sorted(src)),source_origins='|'.join(k+':'+v['clock']+('@'+v['issue'] if v.get('issue') else '') for k,v in sorted(src.items())),earlier_prices=len(prior),same_ticker='same ticker' in z,price_provenance=r['prior_trace']))
def fit_ridge(X,q,y,gids,lam,need,checks):
    ids,cnt=np.unique(gids,return_counts=True);ct=dict(zip(ids,cnt));w=np.array([1./ct[g] for g in gids]);assert abs(w.sum()-len(ids))<1e-9
    mu=np.average(X,axis=0,weights=w);sc=np.sqrt(np.average((X-mu)**2,axis=0,weights=w));sc[sc<1e-8]=1.
    x=np.column_stack([np.ones(len(X)),(X-mu)/sc]);xo=np.column_stack([np.ones(len(need)),(need-mu)/sc]);b=np.zeros(x.shape[1]);prior=np.eye(len(b))*lam
    for _ in range(70):
        p=logistic(q+x@b);step=np.linalg.solve(x.T@((p*(1-p)*w)[:,None]*x)+prior,x.T@((p-y)*w)+prior@b);b-=step
        if np.max(np.abs(step))<1e-8:break
    else:raise ArithmeticError('Grouped likelihood failed convergence')
    checks['group_weight_tests']+=1;return xo@b
def designs(panel,group,out,checks):
    rs=panel.rs;n=len(rs);q=np.array([r['qc'] for r in rs]);orient=np.array([r['orient'] for r in rs]);base=np.array([r['market_p'] for r in rs]);at=np.array([r['quote_time'] for r in rs]);c=panel.ctrl
    def add(name,canon,ok,family,features,cut=.5,why='Eligible prequote operands'):
        prob=np.where(orient==1,canon,1-canon);prob=np.where(ok,prob,base);pred=np.where(ok,flag(prob,c,cut),c)
        modes=np.where(ok,why,'Fixed shorter-payout fallback')
        def desc():return [dict(p_yes=round(float(p),11),source_utc=iso(ts),source_mode=str(msg)) for p,ts,msg in zip(prob,at,modes)]
        panel.add('Frontier / '+name,pred,ok,family,features,desc,priority=2)
    for mode,weight in product(('earliest','latest','median','same ticker'),(0,.25,.5,.75,1)):
        vals=np.array([r['prior_prices'].get(mode,r['qc']) for r in rs]);ok=np.array([mode in r['prior_prices'] for r in rs])
        add(f'prior price {mode} / weight {weight:g}',weight*vals+(1-weight)*q,ok,'Cross-horizon price projection',f'{mode} eligible earlier native prices, pre-2026 score dispersion and current paired price')
    cats=['score trio','available sport median']+(['inverse-tree consensus'] if panel.m=='total' else [])
    for name,weight,cut in product(cats,(.25,.5,.75,1),(.4,.45,.5,.55,.6)):
        vals=np.array([r['mixtures'].get(name) if r['mixtures'].get(name) is not None else r['qc'] for r in rs]);ok=np.array([r['mixtures'].get(name) is not None for r in rs])
        add(f'{name} / sport {weight:g} / YES {cut:g}',weight*vals+(1-weight)*q,ok,'Repriced multi-source sport consensus',f'{name}, current normalized market and locked weight {weight:g}',cut)
    if panel.m=='total':
        avail=np.array(['N202' in r['sport'] for r in rs]);original=np.array([r['sport'].get('N202',r['qc']) for r in rs]);inv=np.where(avail,1-original,q)
        direction=original.copy();before=flag(np.where(orient==1,original,1-original),c);rev=flag(np.where(orient==1,inv,1-inv),c)
        for wk,lock in sorted(panel.locks.items()):
            tr=panel.graded&(panel.w<wk)&(panel.settle<lock);held=panel.w==wk
            a=int(((before==panel.truth)&tr).sum());b=int(((rev==panel.truth)&tr).sum())
            choose='inverse' if b>a else 'original';direction[held]=(inv if b>a else original)[held]
            out['frontier-donor-direction-weeks.csv'].append(dict(horizon=panel.h,week=int(wk),freeze_utc=iso(lock),eligible_earlier=int(tr.sum()),original_prior_correct=a,inverse_prior_correct=b,selected=choose,receiver='NFL',source_register_row=233))
        for name,prob in [('original',original),('inverse',inv),('earlier settled selection',direction)]:
            side=np.where(avail,flag(np.where(orient==1,prob,1-prob),c),c)
            add('donor 233 / Extra Trees '+name,prob,avail,'Cross-sport prior-week Extra Trees direction','Original fitted N202 Extra Trees total CDF, fixed threshold 0.50, raw-to-same-ticker inversion with price fallback')
            for lane,mask in [('observed',panel.graded),('exact',panel.graded&panel.exact),('certified',panel.graded&panel.cert)]:
                out['frontier-donor-direction.csv'].append(dict(horizon=panel.h,lane=lane,market=panel.m,policy=name,correct=int(((side==panel.truth)&mask).sum()),graded=int(mask.sum()),control_correct=int(((c==panel.truth)&mask).sum()),direct=int((avail&mask).sum()),independent_graded=0))
    # Fitted coefficient vectors see each fixture only after a strictly earlier week and settlement.
    pool=group;X=np.array([r['x'] for r in pool]);Q=logit(np.array([r['qc'] for r in pool]));truth=np.array([int((r['settled_native_side']=='YES')==(r['orient']==1)) for r in pool],dtype=float)
    weeks=np.array([int(r['week']) for r in pool]);gi=np.array([r['game_id'] for r in pool]);horiz=np.array([r['horizon'] for r in pool]);cl=np.array([clock(r['settlement_utc']) or np.inf for r in pool]);graded=np.array([r['settled_native_side'] in ('YES','NO') for r in pool]);heldX=np.array([r['x'] for r in rs]);heldg=np.array([r['game_id'] for r in rs])
    for pooling in ('own horizon','grouped horizons'):
        shifts={(src,ridge):np.zeros(n) for src in SPEC for ridge in (4,16,64)};ok=np.zeros(n,bool)
        for wk,lock in sorted(panel.locks.items()):
            held=(panel.w==wk);tr=graded&(weeks<wk)&(cl<lock)
            if pooling=='own horizon':tr&=(horiz==panel.h)
            if not held.any():continue
            # Deduplicate a receipt entered for two cutoffs, retaining the earlier nominal track on a tie.
            unique={}
            for i in np.flatnonzero(tr):
                r=pool[i];key=(r['game_id'],r['ticker'],r['quote_utc'],r['source_sha256']);unique.setdefault(key,i)
            idx=np.array(list(unique.values()),dtype=int);num=len(set(gi[idx]));last=max(cl[idx],default=0.)
            out['frontier-fit-folds.csv'].append(dict(design=rs[0]['design'],horizon=panel.h,market=panel.m,week=int(wk),training=pooling,freeze_utc=iso(lock),unique_fixtures=num,distinct_quotes=len(idx),eligible_for_fit=num>=32,last_training_settlement_utc=iso(last) if last else '',duplicates_removed=int(tr.sum())-len(idx)))
            if num<32:continue
            assert set(heldg[held]).isdisjoint(gi[idx]) and max(weeks[idx])<wk and max(cl[idx])<lock
            ok[held]=True
            for form,cols in SPEC.items():
                for ridge in (4,16,64):
                    value=fit_ridge(X[idx,:cols],Q[idx],truth[idx],gi[idx],ridge,heldX[held,:cols],checks);shifts[form,ridge][held]=value
                    if wk==max(panel.w[panel.graded],default=0) and form=='individual' and ridge==16:
                        reversed_y=truth.copy();reversed_y[weeks>=wk]=1-reversed_y[weeks>=wk]
                        alternative=fit_ridge(X[idx,:cols],Q[idx],reversed_y[idx],gi[idx],ridge,heldX[held,:cols],checks);assert np.array_equal(value,alternative);checks['reversal_tests']+=1
        for (form,ridge),shift in shifts.items():
            for scale,cut in product((.5,1),(.45,.5,.55)):
                p=logistic(logit(q)+scale*shift)
                add(f'{pooling} / {form} / ridge {ridge} / shrink {scale:g} / YES {cut:g}',p,ok,'Chronological penalized logistic model',f'{pooling}, {form}, inverse game quote multiplicity weights, ridge {ridge}, update {scale:g}',cut,'Prior-settled logistic coefficients and current prequote inputs')
