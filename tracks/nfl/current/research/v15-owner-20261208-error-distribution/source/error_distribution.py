"""Validate registered score-error distributions and merge the top five on identical native contracts."""
import argparse
import csv
import gzip
import hashlib
import json
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import numpy as np

REGISTRATION='e3e251669093be6ae17d3ca023a41c3d2759cabe'
ELECTION='Earlier settled weekly election of registered score-error models'


def rows(path):
    with (gzip.open(path,'rt',newline='') if path.suffix=='.gz' else path.open(newline='')) as f:
        yield from csv.DictReader(f)


def save(path,items,fields=None):
    if not items and not fields:return
    fields=fields or list(dict.fromkeys(k for x in items for k in x))
    import io
    data=io.StringIO(newline='');w=csv.DictWriter(data,fields,lineterminator='\n')
    w.writeheader();w.writerows(items);b=data.getvalue().encode()
    path.write_bytes(gzip.compress(b,mtime=0) if path.suffix=='.gz' else b)


def read_incumbents(reference):
    rankings,ballots={},defaultdict(dict)
    files=[('frontier-top-five.csv','frontier-game-picks.csv.gz','strict'),
        ('frontier-team-yes-top-five.csv','frontier-team-yes-game-picks.csv.gz','strict team YES'),
        ('all-game-combined-top-five.csv','all-game-combined-picks.csv.gz','actual'),
        ('closest-team-top-five.csv','closest-team-game-picks.csv','actual team YES'),
        ('winner-ticket-top-five.csv','winner-ticket-game-picks.csv.gz','ticket')]
    for rank_file,pick_file,src in files:
        for n,f in enumerate((rank_file,pick_file)):
            if not (reference/f).is_file():raise FileNotFoundError(reference/f)
            for r in rows(reference/f):
                if r.get('roster','combined')!='combined':continue
                if src=='ticket':
                    design='winner ticket '+r['rule'];lane='actual'
                else:
                    design=r.get('comparison') if src=='actual' else r.get('selection')+' team YES' if src=='actual team YES' else src
                    lane='actual' if src.startswith('actual') else r['lane']
                k=(design,r['horizon'],r['market'],lane,r['candidate'])
                if n:ballots[k][r['game_id']]=r
                else:rankings[k]=r
    return rankings,ballots


def team_actual(path,asof):
    from cutoff_rank import clock
    data=defaultdict(list)
    for r in rows(path):
        if not r.get('team_a_ticker') or not r.get('team_b_ticker'):continue
        q=clock(r['quote_utc']);k=clock(r['kickoff_utc']);last=clock(r['bookmaker_update_utc']);settle=clock(r['score_utc'])
        if q>asof:continue
        assert last<=q<k and settle>q and r['team_a_ticker']!=r['team_b_ticker'] and len(r['source_sha256'])==64
        x,y=Fraction(r['team_a_yes_gross']),Fraction(r['team_b_yes_gross'])
        rr=dict(r,design=r['selection']+' team YES',market='winner',nominal_target_utc=r['target_utc'],target_utc=r['quote_utc'],
            quote_utc=r['quote_utc'],ticker=r['team_a_ticker']+' & '+r['team_b_ticker'],yes_label=r['away'],no_label=r['home'],
            control_side='YES' if x<y else 'NO',settled_native_side=r['settlement'] if settle<=asof else '',
            settlement_utc=r['score_utc'],market_p=float((1/x)/(1/x+1/y)),exact=q==clock(r['target_utc']),
            certified=False,can_issue=False)
        data[rr['design'],rr['horizon'],'winner'].append(rr)
    return data


def rank_panel(rows_,m,h,design,locks,laws,fixtures,asof,issued,oldr,oldp,out):
    from cutoff_rank import clock,iso,bounds
    from error_models import probabilities,candidates,probability,target_clock
    q=np.array([r['market_p'] for r in rows_]);ctrl=np.array([r['control_side']=='YES' for r in rows_]);truth=np.array([r['settled_native_side']=='YES' for r in rows_]);graded=np.array([r['settled_native_side'] in ('YES','NO') for r in rows_]);exact=np.array([r['exact'] for r in rows_]);cert=np.array([r['certified'] for r in rows_]);weeks=np.array([int(r['week']) for r in rows_]);settles=np.array([clock(r['settlement_utc']) or np.inf for r in rows_]);gids=[r['game_id'] for r in rows_]
    if len(gids)!=len(set(gids)):raise ValueError('Repeated eligible fixture in '+design)
    probs,clocks,folds=probabilities(h,m,rows_,laws,fixtures,locks,asof)
    out['error-fit-folds.csv'].extend(dict(design=design,**r) for r in folds)
    names=[];specs=[];votes=[];directs=[]
    for name,key,alpha,t,invert in candidates(probs,m):
        p=probability(key,alpha,invert,probs,q);di=np.isfinite(probs[key]);v=np.where(di,np.where(p==t,ctrl,p>t),ctrl)
        names.append(name);specs.append((key,alpha,t,invert));votes.append(v);directs.append(di)
    vote=np.asarray(votes);direct=np.asarray(directs);nextvote=ctrl.copy();nextdirect=np.zeros(len(q),bool);nomination={}
    for w in sorted(set(weeks)):
        lock=locks[w];use=(weeks<w)&graded&(settles<lock);idx=None
        if use.sum()>=32:
            wins=(vote[:,use]==truth[use]).sum(axis=1)
            idx=int(np.argmax(wins));nextvote[weeks==w]=vote[idx,weeks==w];nextdirect[weeks==w]=direct[idx,weeks==w]
        nomination[int(w)]=idx;out['error-weekly-freezes.csv'].append(dict(design=design,horizon=h,market=m,week=w,freeze_utc=iso(lock),earlier_graded=int(use.sum()),last_earlier_market_settlement_utc=iso(max(settles[use],default=None)),policy=names[idx] if idx is not None else 'Fixed shorter-payout Kalshi',fit_held_out_current=True))
    names.append(ELECTION);vote=np.vstack((vote,nextvote));direct=np.vstack((direct,nextdirect))
    lanes={'observed':graded,'exact':graded&exact,'certified':graded&exact&cert} if design=='strict' else {'observed':graded,'exact':graded&exact} if design=='strict team YES' else {'actual':graded}
    keys_matched=0
    def detail(i,j):
        if i==len(specs):i=nomination[int(weeks[j])]
        if i is None:return q[j],'Fixed shorter-payout Kalshi',rows_[j]['quote_utc']
        key,a,t,inv=specs[i];p=probs[key][j];w=clocks[key][j]
        if not np.isfinite(p):return q[j],'Fixed shorter-payout Kalshi',rows_[j]['quote_utc']
        return a*(1-p if inv else p)+(1-a)*q[j],key[0],iso(w)
    def attributes(i):
        if i==len(specs):return 'Previously settled weekly election','32 earlier settled binary purchase decisions; per-game fallback is fixed shorter payout'
        (head,fit,kernel,prior),a,t,inv=specs[i]
        heads={'F':'Prior-fitted score regression using shrunk scoring, opponent points allowed, rest and home','R':'Recent eight-game offense and opponent defense average','O':'Recent scores adjusted for prior opponent strength','median':'Median of available score regression and recent ordinary/opponent-adjusted heads','MAE mixture':'Rolling inverse-squared earlier absolute score error across available heads with 24 prior games'}
        return 'Continuous score-error '+fit,heads[head]+f'; {kernel} residual weighting; {prior} prior games; sport weight {a:g}; YES cutoff {t:g}'+('; reverse sport component' if inv else '')
    for lane,mask in lanes.items():
        n=int(mask.sum());inds=np.flatnonzero(mask);oldprefix=(design,h,m,lane)
        out['error-scope.csv'].append(dict(design=design,horizon=h,market=m,lane=lane,paired_rows=len(rows_),graded=n,settings=len(names),eligible_source_games=int(direct[0,mask].sum()),official_ties=int(sum(r['settled_native_side']=='TIE' for r in rows_)),new_independent_grades=0))
        if not n:continue
        correct=(vote[:,mask]==truth[mask]);wins=correct.sum(axis=1)
        base=int((ctrl[mask]==truth[mask]).sum());candidates_=sorted(range(len(names)),key=lambda i:(-wins[i],names[i]));seen={};newbest=[]
        for i in candidates_:
            sig=np.packbits(vote[i,mask],bitorder='little').tobytes()
            if sig not in seen:seen[sig]=1;newbest.append(i)
        for i,name in enumerate(names):
            fingerprint=hashlib.sha256(np.packbits(vote[i,mask],bitorder='little').tobytes()).hexdigest()
            direct_count=int(direct[i,mask].sum())
            out['error-candidate-scores.csv.gz'].append(dict(design=design,horizon=h,market=m,lane=lane,candidate=name,correct=int(wins[i]),graded=n,control_correct=base,direct=direct_count,fallback=n-direct_count,exact_vote_sha256=fingerprint))
        slots=[]
        for i in newbest[:5]:
            family,feature=attributes(i);slots.append((int(wins[i]),1,names[i],vote[i,mask],int(direct[i,mask].sum()),family,feature,i,None))
        legacy=[]
        for k,r in oldr.items():
            if k[:-1]!=oldprefix:continue
            entries=oldp[k];assert set(entries)=={gids[j] for j in inds},(oldprefix,'unequal game sets')
            ballot=[]
            for j in inds:
                hist,rr=entries[gids[j]],rows_[j]
                if any(hist[s]!=rr[s] for s in ('ticker','yes_label','no_label','settled_native_side','control_side')) or clock(hist['quote_utc'])!=clock(rr['quote_utc']):
                    raise ValueError('Different contract or clock for incumbent '+gids[j])
                ballot.append(hist['side']=='YES')
            v=np.array(ballot);score=int((v==truth[mask]).sum());assert score==int(r['correct']) and int(r['control_correct'])==base and int(r['graded'])==n
            keys_matched+=len(v);legacy.append((score,0,r['candidate'],v,int(r['direct']),r['family'],r['feature_set'],int(r['rank']),entries))
        slots+=legacy
        previous=min(legacy,key=lambda x:(-x[0],x[7],x[2])) if legacy else None
        old_peak=previous[0] if previous else None
        old_right=(previous[3]==truth[mask]) if previous else None
        new_right=vote[newbest[0],mask]==truth[mask]
        changes=[int(new_right[weeks[mask]==w].sum()-old_right[weeks[mask]==w].sum()) for w in sorted(set(weeks[mask]))] if previous else []
        out['error-improvement.csv'].append(dict(design=design,horizon=h,market=m,lane=lane,graded=n,control_correct=base,previous_best=old_peak,new_best=int(max(wins)),gain_over_previous=int(max(wins))-old_peak if old_peak is not None else '',best_new_model=names[newbest[0]],frozen_weekly_correct=int(wins[-1]),new_only_vs_incumbent=int((new_right&~old_right).sum()) if previous else '',
            incumbent_only_vs_new=int((~new_right&old_right).sum()) if previous else '',weeks_improved=sum(x>0 for x in changes),weeks_tied=changes.count(0),weeks_worse=sum(x<0 for x in changes),distinct_new_votes=len(newbest),matched_incumbent_votes=sum(len(e[-1]) for e in legacy)))
        completed={}
        for roster,options in [('new score errors',slots[:min(5,len(newbest))]),('combined',slots)]:
            choices=sorted(options,key=lambda e:(-e[0],e[1],e[7] if not e[1] else 0,e[2]));used=set()
            for entry in choices:
                score,new,name,vec,di,family,feat,idx,entries=entry
                signature=np.packbits(vec,bitorder='little').tobytes()
                if signature in used:continue
                used.add(signature);rank=len(used);cw=vec==truth[mask];mw=ctrl[mask]==truth[mask];lo,hi=bounds(score,n)
                out['error-top-five.csv'].append(dict(design=design,horizon=h,market=m,lane=lane,roster=roster,rank=rank,candidate=name,correct=score,graded=n,control_correct=base,accuracy=round(score/n,8),model_only=int((cw&~mw).sum()),control_only=int((~cw&mw).sum()),direct=di,fallback=n-di,feature_set=feat,family=family,origin='New score-error study' if new else 'Retained',exact_vote_sha256=hashlib.sha256(signature).hexdigest(),wilson_lower=lo,wilson_upper=hi,independent_graded=0))
                if roster=='combined':
                    completed[name]=rank
                    for jj,j in enumerate(inds):
                        rr=rows_[j];old=(entries or {}).get(gids[j],{})
                        p,src,source_clock=detail(idx,j) if new else (old.get('p_yes',''),old.get('source_mode',''),old.get('source_utc',''))
                        if new and clock(source_clock)>target_clock(rr):raise ValueError('Forecast source beyond effective decision')
                        out['error-game-picks.csv.gz'].append(dict(design=design,horizon=h,market=m,lane=lane,rank=rank,candidate=name,game_id=gids[j],week=rr['week'],ticker=rr['ticker'],yes_label=rr['yes_label'],no_label=rr['no_label'],side='YES' if vec[jj] else 'NO',pick=rr['yes_label'] if vec[jj] else rr['no_label'],control_side=rr['control_side'],settled_native_side=rr['settled_native_side'],correct=bool(cw[jj]),control_correct=bool(mw[jj]),purchased_ticker=(rr['ticker'].split(' & ')[0 if vec[jj] else 1] if ' & ' in rr['ticker'] else rr['ticker']),purchased_native_side='YES' if ' & ' in rr['ticker'] or vec[jj] else 'NO',p_yes=round(p,10) if isinstance(p,float) else p,source_mode=src,source_utc=source_clock,target_utc=rr.get('nominal_target_utc',rr['target_utc']),quote_utc=rr['quote_utc'],fit_lock_utc=iso(locks[int(weeks[j])]) if new else '',original_model_issue_utc=rr.get('original_model_issue_utc') or rr.get('original_source_model_issue_utc',''),original_side_issue_utc=rr.get('original_side_issue_utc') or rr.get('original_source_side_issue_utc',''),source_sha256=rr.get('source_sha256',''),term_sha256=rr.get('term_sha256') or rr.get('native_terms_sha256') or rr.get('terms_sha256',''),settlement_sha256=rr.get('settlement_sha256') or rr.get('official_score_sha256',''),origin='New retrospective score-error fit' if new else 'Retained source-matched validation'))
                    for w in sorted(set(weeks[mask])):
                        inweek=weeks[mask]==w;out['error-weekly.csv'].append(dict(design=design,horizon=h,market=m,lane=lane,rank=rank,candidate=name,week=w,correct=int(cw[inweek].sum()),graded=int(inweek.sum()),control_correct=int(mw[inweek].sum())))
                if rank==5:break
        if design in ('strict','strict team YES') and lane in ('observed','exact'):
            for i in newbest[:5]:
                for j,r in enumerate(rows_):
                    if not r.get('can_issue') or clock(r['kickoff_utc'])<=clock(issued):continue
                    prob,source,ts=detail(i,j);side='YES' if vote[i,j] else 'NO'
                    out['error-future.csv'].append(dict(design=design,horizon=h,market=m,lane=lane,game_id=r['game_id'],week=r['week'],candidate=names[i],combined_rank=completed.get(names[i],''),beats_incumbent=old_peak is not None and wins[i]>old_peak,ranked_correct=int(wins[i]),ranked_graded=n,ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],side=side,pick=r['yes_label' if vote[i,j] else 'no_label'],purchased_ticker=(r['ticker'].split(' & ')[0 if side=='YES' else 1] if ' & ' in r['ticker'] else r['ticker']),purchased_native_side='YES' if ' & ' in r['ticker'] else side,p_yes=round(prob,10),quote_utc=r['quote_utc'],target_utc=r['target_utc'],source_mode=source,source_utc=ts,issue_utc=issued,original_served_side_issue_utc=r.get('existing_issue_utc') or r.get('original_side_issue_utc',''),source_sha256=r.get('source_sha256',''),fit_lock_utc=iso(locks[int(weeks[j])]),independent_graded=0))
    return keys_matched


def calculate(a):
    sys.path.insert(0,str((a.root/'scripts').resolve()))
    from actual_clock import lane_data
    from cutoff_rank import clock,iso,freeze
    from frontier_inputs import H,read_data,panel_rows,steps
    a.assets=a.root/'assets.json.gz';a.ranking=a.root/'ranking-input.json.gz';a.quotes_dir=a.quotes;a.nearest=a.reference/'nearest-coverage.csv'
    cap=json.loads(gzip.decompress(a.ranking.read_bytes()))
    laws,fixtures=read_data(a)
    base,clocks,_=panel_rows(a,laws,fixtures,cap)
    data={};locks={}
    for (design,h,m),rs in base.items():
        name='strict' if design=='native' else 'strict team YES'
        data[name,h,m]=rs;locks[name,h]=clocks[design,h]
    for design in ('nearest','ontime-first'):
        dd,when=lane_data(a.reference/(design+'-coverage.csv'),design,clock(a.as_of))
        data.update(dd)
        for h,w in when.items():locks[design,h]=w
    actual=team_actual(a.reference/'closest-team-coverage.csv',clock(a.as_of));data.update(actual)
    for (design,h,m),rs in actual.items():locks[design,h]=freeze(rs)
    ticket_dates=defaultdict(list)
    for r in rows(a.reference/'winner-ticket-coverage.csv'):
        k=('winner ticket '+r['rule'],r['horizon'])
        ticket_dates[k].append(r)
        if not r['ticker']:continue
        if clock(r['quote_utc'])>clock(a.as_of):continue
        r=dict(r,target_utc=r['effective_decision_utc'],market_p=float(r['market_p']),
               exact=r['exact'].lower()=='true',certified=r['certified'].lower()=='true',can_issue=False)
        if clock(r['settlement_utc'])>clock(a.as_of):r['settled_native_side']=''
        data.setdefault((*k,'winner'),[]).append(r)
    for k,rs in ticket_dates.items():
        locks[k]=freeze(rs)
    old,op=read_incumbents(a.reference);out=defaultdict(list);matched=0
    for i,((design,h,m),rs) in enumerate(sorted(data.items())):
        rs.sort(key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id']))
        matched+=rank_panel(rs,m,h,design,locks[design,h],laws,fixtures,clock(a.as_of),a.issued_at,old,op,out)
        steps('Evaluate continuous score errors and match incumbent decisions',i+1,len(data),design=design,horizon=h,market=m)
    for h in H:
        for m in ('winner','spread','total'):
            if ('strict',h,m) not in data:
                out['error-scope.csv'].append(dict(design='strict',horizon=h,market=m,lane='observed',paired_rows=0,graded=0,settings=0,eligible_source_games=0,official_ties=0,new_independent_grades=0))
    a.output.mkdir(parents=True,exist_ok=True)
    old_issues=a.root/'previous/error-future.csv'
    if old_issues.is_file():
        fingerprint=('game_id','market','horizon','design','lane','candidate','ticker','side','p_yes','source_utc','quote_utc','source_sha256')
        previous={tuple(str(r.get(k,'')) for k in fingerprint):r['issue_utc'] for r in rows(old_issues)}
        for rec in out['error-future.csv']:
            prior=previous.get(tuple(str(rec.get(k,'')) for k in fingerprint))
            if prior and clock(rec['source_utc'])<=clock(prior)<=clock(rec['issue_utc']):rec['issue_utc']=prior
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    receipt=dict(registration=REGISTRATION,as_of_utc=a.as_of,issued_at_utc=a.issued_at,matched_prior_game_votes=matched,
        input_sha256={str(p.name):digest(p) for p in (a.assets,a.ranking,a.ledger,a.live,a.fixtures,*(a.quotes/(s+'.csv') for s in H[:-1]),a.quotes/'team-yes.csv',
         *(a.reference/n for n in ('nearest-coverage.csv','ontime-first-coverage.csv','closest-team-coverage.csv','frontier-game-picks.csv.gz','frontier-team-yes-game-picks.csv.gz','all-game-combined-picks.csv.gz','closest-team-game-picks.csv','winner-ticket-coverage.csv','winner-ticket-top-five.csv','winner-ticket-game-picks.csv.gz')))},outputs={},independent_current_grades=0)
    if old_issues.is_file():receipt['previous_error_issue_sha256']=digest(old_issues)
    with tempfile.TemporaryDirectory(dir=a.output) as folder:
        temp=Path(folder)
        for name,items in out.items():
            save(temp/name,items)
            if (temp/name).is_file():receipt['outputs'][name]=digest(temp/name)
        (temp/'error-verification.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
        for path in sorted(temp.iterdir(),key=lambda p:p.name.endswith('verification.json')):path.replace(a.output/path.name)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('root','quotes','ledger','fixtures','live','reference','output'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--as-of',required=True)
    parser.add_argument('--issued-at',required=True)
    calculate(parser.parse_args())
