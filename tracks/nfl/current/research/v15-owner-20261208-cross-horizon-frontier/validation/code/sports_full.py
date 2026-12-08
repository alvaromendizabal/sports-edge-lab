"""Price-independent football forecasts and retrospective payoff diagnostics on actual named strikes."""
from collections import defaultdict
import math
import numpy as np
from cutoff_rank import clock,iso,read_csv,bounds,digest
from model_laws import team,distribution
from frontier_inputs import H,SEC
SPORT=('F','R','O','N202','Xraw','Xbeta','N231issued','N231sealed','score trio','all available median')
def forecasts(laws,r):
    """Model-only side probabilities; absent numerical source falls back to F, never a price."""
    src=laws.forecast(r);m=r['market'];g=r['game_id'];t=min(clock(r['target_utc']),clock(r['quote_utc']));away,home=r['away'],r['home']
    if m=='winner':
        hd=laws.a['n202']['targets']['margin'];row=hd['games'].get(g)
        if row:
            at=clock(row.get('witness_clock') or row['feature_cutoff_utc'])
            if at<=t:src['N202']=dict(p=distribution(hd['support'],row['pmf'],away,home,m,r['yes_label']),clock=iso(at),issue='',mode='Original raw margin law conditioned on decisive winner')
    res={};raw_ids=('F','R','O','N202','N231issued','N231sealed')+(('Xraw','Xbeta') if m!='total' else ())
    for name in raw_ids:
        e=src.get(name,src['F']);res[name]=(e['p'],name in src,max(clock(e['clock']) or 0,clock(e.get('issue')) or 0),e.get('issue',''),name if name in src else 'F')
    for name,requests in [('score trio',['F','R','O']),('all available median',['F','R','O','N202','Xbeta','N231issued'])]:
        vals=[(k,src[k]) for k in requests if k in src];direct=len(vals)==len(requests) if name=='score trio' else len(vals)>1
        if not direct:vals=[('F',src['F'])]
        p=float(np.median([v['p'] for k,v in vals]));at=max(max(clock(v['clock']) or 0,clock(v.get('issue')) or 0) for k,v in vals)
        res[name]=(p,direct,at,'',' + '.join(k for k,v in vals))
    if m=='total':
        p,ok,at,issue,k=res['N202'];res['N202 inverted']=(1-p if ok else src['F']['p'],ok,at,issue,k if ok else 'F')
    assert all(v[2]<=t for v in res.values());return res
def full(a,laws,fixtures,out):
    asof=clock(a.as_of);rec=[]
    for g,f in sorted(fixtures.items()):
        kick=clock(f.get('scheduled_start_utc'));status=f.get('status') or f.get('fixture_status');end=laws.ys.get(g);away,home=team(f['away']),team(f['home'])
        for h in H:
            nominal=kick-SEC[h] if kick is not None else None;act=min(nominal,asof) if nominal is not None else None
            if act is None:
                out['sports-fixture-coverage.csv'].append(dict(game_id=g,horizon=h,week=f['week'],official_status=status,nominal_target_utc='',sports_forecast=False,final_available=bool(end),reason='Schedule has no kickoff timestamp'));continue
            mock=dict(game_id=g,market='winner',kickoff_utc=iso(kick),target_utc=iso(nominal),quote_utc=iso(act),yes_label=away,away=away,home=home);win=forecasts(laws,mock)
            points=laws.score_points(g,kick,min(act,kick-7200));score={};final=end['ys'] if end and end['score_clock']<=asof else None
            for nm,(pt,src) in points.items():
                simulated=np.maximum(0,np.rint(laws.res+pt));score[nm]=tuple(simulated.mean(axis=0))
            # Two original location heads imply mean team scores even when no joint PMF was saved.
            paired={}
            for nm in ('N202','N231issued','N231sealed'):
                mu=[];cl=[]
                for target in ('margin','total'):
                    if nm=='N202':
                        sub=laws.a['n202']['targets'][target];nr=sub['games'].get(g)
                        if not nr:break
                        tm=clock(nr.get('witness_clock') or nr['feature_cutoff_utc'])
                        if tm>act:break
                        mu.append(float(np.dot(sub['support'],nr['pmf'])));cl.append(tm)
                    elif nm=='N231issued':
                        avail=[v for v in laws.a['n231_issues'].get(g+'|'+target,[]) if max(clock(v['issue_utc']),clock(v['feature_utc']))<=act]
                        if not avail:break
                        nr=max(avail,key=lambda z:clock(z['issue_utc']));lo,hi=nr['support'];mu.append(float(np.dot(np.arange(lo,hi+1),nr['pmf'])));cl.append(max(clock(nr['issue_utc']),clock(nr['feature_utc'])))
                    else:
                        sub=laws.a.get('n231_witnessed',{});cr=sub.get('rows',{}).get(g)
                        if not cr:break
                        tm=max(clock(v) for v in (sub['witness'],cr['cutoff_utc'],cr['history_snapshot_utc'],cr['target_schedule_snapshot_utc']) if v)
                        if tm>act:break
                        targetlaw=sub['targets'][target];mu.append(float(np.dot(targetlaw['support'],targetlaw['pmfs'][g])));cl.append(tm)
                if len(mu)==2:paired[nm]=((mu[1]+mu[0])/2,(mu[1]-mu[0])/2,max(cl))
            for n,(p,ok,used,issue,under) in win.items():
                means=score.get(n)
                if n=='score trio' and all(z in score for z in ('F','R','O')):means=tuple(np.median([score[z] for z in ('F','R','O')],axis=0))
                point_origin=n if means is not None else ''
                if n in paired:means=paired[n][:2];point_origin=n+' margin/total expected locations'
                if not ok:means=score['F'];point_origin='F sport fallback'

                pred=away if p>.5 else home;truth=(away if final[0]>final[1] else home if final[0]<final[1] else 'TIE') if final else ''
                r=dict(horizon=h,game_id=g,week=f['week'],away=away,home=home,candidate=n,target_utc=iso(nominal),effective_feature_cutoff_utc=iso(act),latest_source_utc=iso(used),original_forecast_issue_utc=issue,clock_role='Nominal pregame retrospective' if final else 'Preview before target' if asof<nominal else 'Upcoming, milestone passed; retrospective target reconstruction',source=under,direct=bool(ok),p_away=round(p,10),winner_pick=pred,actual_winner=truth,winner_correct=(pred==truth) if truth and truth!='TIE' else '',away_points=f'{means[0]:.5f}' if means is not None else '',home_points=f'{means[1]:.5f}' if means is not None else '',points_source=point_origin,points_source_utc=iso(paired[n][2]) if n in paired else iso(used) if means is not None else '',actual_away=final[0] if final else '',actual_home=final[1] if final else '',issue_utc='' if final else a.as_of,independent_cutoff_eligible=False)
                out['sports-all-games.csv'].append(r);rec.append(r)
            out['sports-fixture-coverage.csv'].append(dict(game_id=g,horizon=h,week=f['week'],official_status=status,nominal_target_utc=iso(nominal),sports_forecast=True,final_available=bool(final),reason='Unpriced straight-up winner and fitted points; official tie excluded from accuracy'))
    by=defaultdict(list)
    for r in rec:by[r['horizon'],r['candidate']].append(r)
    for (h,k),rows in by.items():
        graded=[r for r in rows if r['winner_correct']!=''];k1=sum(r['winner_correct'] for r in graded);ma=[r for r in rows if r['away_points']!='' and r['actual_away']!=''];wd=bounds(k1,len(graded))
        errors=lambda r:(float(r['away_points'])-r['actual_away'],float(r['home_points'])-r['actual_home'])
        es=np.asarray([errors(r) for r in ma])
        out['sports-season.csv'].append(dict(horizon=h,candidate=k,winner_correct=k1,winner_graded=len(graded),direct=sum(r['direct'] for r in graded),fallback=sum(not r['direct'] for r in graded),official_ties=sum(r['actual_winner']=='TIE' for r in rows),independent_graded=0,wilson_low=wd[0],wilson_high=wd[1],points_graded=len(ma),direct_points_graded=sum(r['points_source']!='F sport fallback' for r in ma),away_mae=round(float(np.abs(es[:,0]).mean()),4) if ma else '',home_mae=round(float(np.abs(es[:,1]).mean()),4) if ma else '',total_mae=round(float(np.abs(es.sum(axis=1)).mean()),4) if ma else '',margin_mae=round(float(np.abs(es[:,0]-es[:,1]).mean()),4) if ma else ''))
    rank_sports(rec,out,'sports-top-five.csv',('horizon',),'winner_pick','winner_correct')
def rank_sports(rows,out,filename,cols,side,correct):
    grouped=defaultdict(lambda:defaultdict(list))
    for r in rows:
        if r[correct]!='':grouped[tuple(r[c] for c in cols)][r['candidate']].append(r)
    for key,models in grouped.items():
        seen=set()
        for nm,rs in sorted(models.items(),key=lambda z:(-sum(r[correct] for r in z[1]),z[0])):
            bit=tuple((r['game_id'],r[side]) for r in sorted(rs,key=lambda r:r['game_id']))
            if bit in seen:continue
            seen.add(bit);n=sum(r[correct] for r in rs);f=sum(r['direct'] for r in rs)
            out[filename].append(dict(zip(cols,key))|dict(rank=len(seen),candidate=nm,correct=n,graded=len(rs),direct=f,fallback=len(rs)-f,control_correct=sum(r.get('control_correct',0) for r in rs) if 'control_correct' in rs[0] else '',distinct_vote_sha256=digest(repr(bit).encode()),independent_graded=0))
            if len(seen)==5:break
def bridge(a,laws,out):
    if not a.nearest or not a.nearest.is_file():return
    scores=defaultdict(list);positions=set()
    for row in read_csv(a.nearest):
        g,h,m=row['game_id'],row['horizon'],row['market'];key=(g,h,m)
        if key in positions:raise ValueError('Duplicate bridge fixture and market')
        positions.add(key);t=clock(row['target_utc']);q=clock(row['quote_utc']);k=clock(row['kickoff_utc']);assert t<k and q<k
        if not row['ticker'] or row['settled_native_side'] not in ('YES','NO','TIE'):continue
        fake=dict(row,quote_utc=iso(t));src=forecasts(laws,fake)
        for name,(p,ok,at,issue,under) in src.items():
            side='YES' if p>.5 else 'NO';truth=row['settled_native_side'];good=truth==side if truth in ('YES','NO') else ''
            r=dict(horizon=h,market=m,candidate=name,game_id=g,week=row['week'],ticker=row['ticker'],yes_label=row['yes_label'],no_label=row['no_label'],nominal_target_utc=row['target_utc'],sports_input_utc=iso(at),original_sport_issue_utc=issue,actual_quote_utc=row['quote_utc'],quoted_after_target=q>t,price_offset_seconds=int(q-t),p_yes=round(p,10),side=side,source=under,direct=bool(ok),settled_native_side=truth,correct=good,control_side=row['control_side'],control_correct=row['control_side']==truth if good!='' else '',independent_graded=0)
            out['sports-on-real-strikes.csv.gz'].append(r);scores[h,m,name].append(r)
    for (h,m,name),rs in scores.items():
        b=[r for r in rs if r['correct']!=''];late=sum(r['quoted_after_target'] for r in b)
        out['sports-strikes-scorecards.csv'].append(dict(horizon=h,market=m,candidate=name,correct=sum(r['correct'] for r in b),graded=len(b),control_correct=sum(r['control_correct'] for r in b),direct=sum(r['direct'] for r in b),later_priced=late,timely_priced=len(b)-late,exact_nominal_prices=sum(r['price_offset_seconds']==0 for r in b),independent_graded=0,role='Sports inputs frozen by nominal deadline; contract and market comparison use actual observed strike and price clock'))

    rank_sports(out['sports-on-real-strikes.csv.gz'],out,'sports-strikes-top-five.csv',('horizon','market'),'side','correct')
