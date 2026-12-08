"""Reprice the FBS prior-season and held-week selectors against the eight division-specific populations."""
import argparse
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from replay import TEAM,POINT,GATES,read,write,clock

def main(args):
    root=args.out
    past=[r for r in read(args.historical/'publish/decisions.csv.gz') if r['cohort']=='native-semifinal' and r['policy']=='half_fixed_market']
    assert len(past)==6;prior={(r['league'],r['market']):r for r in past}
    scores=[];locks=[];votes=[];summ=[]
    held=read(root/'held-contracts.csv.gz');gaps=read(root/'missing.csv.gz')
    for f in sorted(root.glob('*.npz')):
        l,m,e=f.stem.split('-');r=prior[l,m];d=np.load(f);n=int(d['width'])
        assert r['pick']==r['control'] and r['evidence'] in ('certified_native','verified_winner')
        assert min(d['archive_commit_epoch'][np.isfinite(d['archive_commit_epoch'])])>clock(r['cutoff_utc'])
        # There is one registered native historical match per division and market.
        # It has no earlier exact matched games for previous native team/error fits or the stack.
        condition=lambda a:(a['league'],a['market'],a['evidence'])==(l,m,e)
        rows=[a for a in held if condition(a)];missing=sum(map(condition,gaps));assert n==len(rows)
        zeros=np.zeros(n,bool);ctl=d['kalshi'];truth=d['actual'];picks=ctl.copy();src=zeros.copy()
        u=lambda b:np.unpackbits(b,axis=-1)[...,:n].astype(bool)
        archive=u(d['archive_direct']);sides=u(d['archive_positive']);team=u(d['team_all_picks']);ts=u(d['team_all_direct'])
        for fr in sorted(set(d['freeze'])):
            train=(d['freeze']<fr)&(d['settlement']<fr);ix=d['freeze']==fr
            ch='kalshi';hits=int((ctl[train]==truth[train]).sum());candidate=ctl;source=zeros
            def attempt(matrix,support,labels):
                nonlocal ch,hits,candidate,source
                perf=(matrix[:,train]==truth[train]).sum(1);i=int(perf.argmax())
                if perf[i]>hits:ch,hits,candidate,source=labels[i],int(perf[i]),matrix[i],support[i]
            if train.sum()>=32:
                attempt(team,ts,['team/'+str(i) for i in range(len(TEAM))])
                if m!='winner':
                    attempt(u(d['points_all_picks']),u(d['points_all_direct']),['points/'+str(i) for i in range(len(POINT))])
                for j,fb in enumerate(['market','curve','stack16']):
                    fallback=u(d['fallback_'+fb]);other=u(d['support_'+fb])
                    for k,g in enumerate(GATES):
                        active=archive&(d['confidence']<=g);ballots=np.where(active,sides,fallback)
                        attempt(ballots,active|other,[f'{fb}/{g}/'+s.decode() for s in d['archive_shas']])
            picks[ix]=candidate[ix];src[ix]=source[ix]
            locks.append(dict(league=l,market=m,evidence=e,freeze_utc=datetime.fromtimestamp(fr,timezone.utc).isoformat(),choice=ch,eligible_settlements=int(train.sum()),latest_epoch=float(d['settlement'][train].max()) if train.any() else '',prior_correct=hits,held=int(ix.sum())))
        for policy,pred,source in [('preseason',ctl,zeros),('portfolio_weekly',picks,src)]:
            acc=pred==truth;c=int(acc.sum());kal=ctl==truth
            scores.append(dict(league=l,market=m,evidence=e,family='fbs_portfolio',policy=policy,correct=c,graded=n,kalshi_correct=int(kal.sum()),model_only=int((acc&~kal).sum()),kalshi_only=int((~acc&kal).sum()),direct=int(source.sum()),direct_correct=int((acc&source).sum()),fallback=int((~source).sum()),fallback_correct=int((acc&~source).sum()),missing=missing,shortfall_to_70=max(0,(7*n+9)//10-c)))
        for i,row in enumerate(rows):
            votes.append(dict(league=l,market=m,evidence=e,game_id=row['game_id'],ticker=row['ticker'],cutoff=row['cutoff_utc'],actual=row['actual'],kalshi_and_preseason=row['kalshi'],weekly=row['positive'] if picks[i] else row['negative'],direct=int(src[i])))
        summ.append(dict(league=l,market=m,evidence=e,historical_game=r['game_id'],ticker=r['native_ticker'],prior_native_games=1,prior_actual=r['actual'],prior_control=r['control'],prior_half_market_curve=r['pick'],earlier_exact_native_games=0,eligible_original_forecast_objects=0,chosen='kalshi'))
    for name,rs in [('fbs-prior-choices.csv',summ),('fbs-scorecards.csv',scores),('fbs-weekly-freezes.csv',locks),('fbs-decisions.csv.gz',votes)]:write(root/name,rs)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path);ap.add_argument('--historical',type=Path);main(ap.parse_args())
