"""Chronologically calibrated continuous score-error distributions for NFL binary contracts."""
from itertools import product
from math import erf, sqrt

import numpy as np
from cutoff_rank import clock, freeze, iso
from frontier_inputs import SEC
from model_laws import team, terms

HEADS = ('F', 'R', 'O', 'median', 'MAE mixture')
KERNELS = ('unconditional', 'location', 'team')
CUTOFFS = (.45, .50, .55)


def normal_tail(shift, scale):
    return .5 * (1 + erf(shift / (scale * sqrt(2))))


def weighted_median(x, w):
    order = np.argsort(x, kind='stable')
    return x[order[np.searchsorted(np.cumsum(w[order]), .5 * w.sum(), side='left')]]


def target_clock(r):
    if r.get('effective_decision_utc'):
        return clock(r['effective_decision_utc'])
    return min(clock(r['target_utc']), clock(r['quote_utc']))


def score_history(h, market, rows, laws, fixtures, locks, asof):
    """Produce each game's dated point projection once at its executable information time."""
    by_game = {r['game_id']: r for r in rows}
    games, record = [], []
    for game,f in fixtures.items():
        if f.get('season_type') != 'REG': continue
        row = by_game.get(game)
        kickoff = clock(f['scheduled_start_utc'])
        if kickoff is None or game not in laws.ys and row is None: continue
        effective = target_clock(row) if row else min(kickoff - SEC[h], asof)
        cutoff = min(effective, kickoff - 7200, asof)
        pts = laws.score_points(game,kickoff,cutoff)
        obs = laws.ys.get(game,{})
        truth = obs.get('ys'); settle=max(kickoff+72*3600,obs.get('score_clock') or kickoff+72*3600) if truth is not None else np.inf
        actual = (sum(truth) if market=='total' else truth[0]-truth[1]) if truth is not None else np.nan
        x = [np.nan]*len(HEADS)
        times = np.zeros(len(HEADS))
        for j,head in enumerate(HEADS[:3]):
            if head not in pts:continue
            p,ts=pts[head]
            if ts>cutoff:raise ValueError('Late score features '+game)
            x[j]=float(p.sum() if market=='total' else p[0]-p[1]);times[j]=ts
        ok=np.isfinite(x[:3])
        if ok.any():
            x[3]=np.nanmedian(x[:3]);times[3]=max(times[:3][ok])
        games.append(game)
        record.append((int(f['week']),actual,settle,x,times,effective,team(f['away']),team(f['home'])))
    order = np.argsort(games,kind='stable')
    games=[games[i] for i in order];rec=[record[i] for i in order]
    week=np.array([v[0] for v in rec]);truth=np.array([v[1] for v in rec]);settle=np.array([v[2] for v in rec])
    loc=np.array([v[3] for v in rec]);times=np.array([v[4] for v in rec]);teams=np.array([v[6:8] for v in rec])
    scale=14.5 if market=='total' else 13.5
    indices={g:i for i,g in enumerate(games)}
    for w in sorted(locks):
        apply=np.flatnonzero(week==w)
        cutoff=locks[w];train=(week<w)&(settle<cutoff)&np.isfinite(truth)
        errors=np.abs(truth[train,None]-loc[train,:3])
        n=np.isfinite(errors).sum(axis=0)
        reg_mae=(np.nansum(errors,axis=0)+24*scale)/(n+24)
        for i in apply:
            available=np.isfinite(loc[i,:3])
            if not available.any():continue
            weights=1/reg_mae[available]**2
            loc[i,4]=np.average(loc[i,:3][available],weights=weights)
            times[i,4]=max(max(times[i,:3][available]),max(settle[train],default=0))
    return indices,week,truth,settle,loc,times,teams


def probabilities(h, market, rows, laws, fixtures, locks, asof):
    """Apply one frozen residual kernel/family per cohort; outcomes enter only permitted fits."""
    idx,week,truth,settle,locations,sources,teams=score_history(h,market,rows,laws,fixtures,locks,asof)
    scale=14.5 if market=='total' else 13.5
    width=10. if market=='total' else 7.
    specs=[(head,'raw','unconditional',0) for head in HEADS]
    specs.extend(product(HEADS,('empirical','robust'),KERNELS,(8,32)))
    probs={k:np.full(len(rows),np.nan) for k in specs}
    witness={k:np.zeros(len(rows)) for k in specs}
    folds=[]
    for w in sorted({int(r['week']) for r in rows}):
        lock=locks[w];train=(week<w)&(settle<lock)&np.isfinite(truth)
        folds.append(dict(horizon=h,market=market,week=w,freeze_utc=iso(lock),training_fixtures=int(train.sum()),
                          last_training_score_available_utc=iso(max(settle[train],default=None)),current_or_later_week_fixtures=int(((week>=w)&train).sum())))
        for n,row in enumerate(rows):
            if int(row['week'])!=w:continue
            game=row['game_id'];i=idx[game];effective=target_clock(row)
            if lock>effective or train[i]:raise ValueError('Forbidden weekly training fixture '+game)
            sign,raw_strike=terms(team(row['away']),team(row['home']),market,row['yes_label'])
            strike=sign*raw_strike if market=='spread' else raw_strike
            for j,head in enumerate(HEADS):
                mu=locations[i,j]
                if not np.isfinite(mu):continue
                source=sources[i,j]
                if source>effective:raise ValueError('Forecast observed after selected quote')
                prior=normal_tail(mu-strike,scale)
                rawkey=(head,'raw','unconditional',0)
                probs[rawkey][n]=prior if sign==1 else 1-prior;witness[rawkey][n]=source
                use=train & np.isfinite(locations[:,j])
                residual=truth[use]-locations[use,j];evidence=max(source,max(settle[use],default=0))
                for name in KERNELS:
                    weights=np.ones(len(residual))
                    if name=='location':
                        weights=np.exp(-np.abs(locations[use,j]-mu)/width)
                    if name=='team':
                        shared=np.isin(teams[use],teams[i]).any(axis=1)
                        weights+=shared
                    total=weights.sum()
                    threshold=strike-mu
                    wins=np.dot(weights,(residual>threshold).astype(float)+.5*(residual==threshold))
                    median=weighted_median(residual,weights) if total else 0.
                    mad=max(.75,1.4826*weighted_median(np.abs(residual-median),weights)) if total else scale
                    for count in (8,32):
                        emp=(wins+count*prior)/(total+count)
                        offset=median*total/(total+count)
                        sd=sqrt((total*mad**2+count*scale**2)/(total+count))
                        robust=normal_tail(mu+offset-strike,sd)
                        for fit,prob in [('empirical',emp),('robust',robust)]:
                            key=(head,fit,name,count);probs[key][n]=prob if sign==1 else 1-prob;witness[key][n]=evidence
    return probs,witness,folds


def candidates(probs,market):
    for key,p in probs.items():
        head,fit,kernel,pseudo=key
        for alpha,threshold,reverse in product((1.,.75),CUTOFFS,((False,True) if market=='total' else (False,))):
            prefix=f'Error distribution / {head} / {fit}'
            label=f'{prefix} / {kernel} / prior {pseudo} / sport {alpha:g} / YES {threshold:.2f}'
            if reverse:label+=' / inverted sport'
            yield label,key,alpha,threshold,reverse


def probability(key,alpha,invert,probs,quotes):
    p=probs[key];return np.where(np.isfinite(p),alpha*(1-p if invert else p)+(1-alpha)*quotes,quotes)
