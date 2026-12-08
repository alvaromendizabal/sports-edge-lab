"""Apply a preceding-season pooled election to the eligible five-setting NCAA curve matrix."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from replay import digest, interval, read, ts, write

RULES=('kalshi','fixed_curve','adaptive_curve','half_fixed_market','half_adaptive_market')
def run(root,out):
    studies=root/'research';historical=studies/'2026-12-07-historical-curves/decisions.csv.gz'
    clocks=studies/'2026-12-08-fbs-intake-176/historical-outcome-clocks.csv.gz'
    held=studies/'2026-12-07-2230-repricing';definitions=held/'study.json'
    full=studies/'2026-12-07-nfl-market-residuals/held-contracts.csv.gz'
    inputs=[historical,clocks,definitions,full];components=json.loads(definitions.read_text())['candidate_order']
    current={};prior=defaultdict(dict);settled={}
    for r in read(full):current[r['league'],r['market'],r['evidence'],r['game_id']]=r
    first={}
    for (lg,m,e,g),r in current.items():
        clock=ts(r['cutoff_utc']);first[lg,m]=min(first.get((lg,m),clock),clock)
    for r in read(clocks):
        if r['outcome_publication_utc'] and r['official_recap_hash']:
            instant=ts(r['outcome_publication_utc'])
            if instant<first[r['league'],r['market']]:settled[r['league'],r['market'],r['game_id'],r['phase']]=instant
    for r in read(historical):
        if r['cohort'] not in ('regular','tournament'):continue
        key=(r['league'],r['market'],r['game_id'],r['cohort'])
        assert r['policy'] not in prior[key] and r['season']=='2025-26' and ts(r['quote_time'])<=ts(r['cutoff_utc'])<first[key[:2]]
        prior[key][r['policy']]=r
    assert all(set(v)==set(RULES[1:]) for v in prior.values())
    elections=[];results=[];scores=[];selected={}
    for lg,m in sorted(first):
        for arm in ('pooled_available','pooled_official_publication'):
            eligible=[(k,v) for k,v in prior.items() if k[:2]==(lg,m) and (arm=='pooled_available' or k in settled)]
            assert len({k[2] for k,v in eligible})==len(eligible)
            grades=Counter()
            for k,v in eligible:
                assert len({(r['actual'],r['control'],r['native_ticker'],r['cutoff_utc']) for r in v.values()})==1
                baseline=v['fixed_curve'];grades['kalshi']+=baseline['actual']==baseline['control']
                for name,r in v.items():grades[name]+=r['pick']==r['actual']
            choice=max(RULES,key=lambda name:grades[name])
            selected[lg,m,arm]=choice
            for pos,name in enumerate(RULES):
                elections.append(dict(league=lg,market=m,portfolio=arm,policy=name,tie_priority=pos,selected=int(name==choice),
                  correct=grades[name],graded=len(eligible),regular=sum(k[-1]=='regular' for k,v in eligible),tournament=sum(k[-1]=='tournament' for k,v in eligible),
                  first_current_cutoff_utc=first[lg,m].isoformat(),latest_witnessed_result_utc=max((settled[k].isoformat() for k,v in eligible if k in settled),default='')))
    for lg in ('ncaam','ncaaw'):
        path=held/f'{lg}-decisions.csv.gz';inputs.append(path)
        for r in read(path):
            m=r['market'];e=r['evidence'];g=r['game_id'];saved=current[lg,m,e,g]
            assert (r['ticker'],r['actual'],r['control'],r['positive'],r['negative'])==(saved['ticker'],saved['actual'],saved['kalshi'],saved['positive'],saved['negative'])
            assert ts(r['cutoff'])==ts(saved['cutoff_utc']) and ts(r['selected_quote_utc'])<=ts(r['cutoff'])
            d=dict(league=lg,market=m,evidence=e,game_id=g,ticker=r['ticker'],quote_utc=r['selected_quote_utc'],cutoff_utc=r['cutoff'],curve_quote_utc=r['curve_quote_utc'],original_points_issue_utc=saved['original_points_issue_at'],component_original_side_utc=saved['original_side_issue_at'],kalshi=r['control'],actual=r['actual'],new_original_issue_utc='')
            for arm in ('pooled_available','pooled_official_publication'):
                choice=selected[lg,m,arm];v=r['control'];direct=False
                if choice!='kalshi':
                    i=components.index(choice);v=r['positive'] if r['positive_picks_bitmap'][i]=='1' else r['negative'];direct=r['source_bitmap'][i]=='C'
                    assert (direct and ts(r['curve_quote_utc'])<=ts(r['curve_snapshot_utc'])<=ts(r['cutoff'])) or (not direct and v==r['control'])
                d[arm]=v;d[arm+'_choice']=choice;d[arm+'_direct']=int(direct)
            results.append(d)
    for lg,m,e in sorted({(x['league'],x['market'],x['evidence']) for x in results}):
        rows=[x for x in results if (x['league'],x['market'],x['evidence'])==(lg,m,e)]
        for arm in ('pooled_available','pooled_official_publication'):
            c=sum(x[arm]==x['actual'] for x in rows);k=sum(x['kalshi']==x['actual'] for x in rows);n=len(rows);lo,hi=interval(c,n)
            a=sum(x[arm]==x['actual']!=x['kalshi'] for x in rows);b=sum(x[arm]!=x['actual']==x['kalshi'] for x in rows);assert c-k==a-b
            direct=sum(x[arm+'_direct'] for x in rows)
            scores.append(dict(league=lg,market=m,evidence=e,selector=arm,selected=selected[lg,m,arm],correct=c,graded=n,kalshi_correct=k,model_only=a,kalshi_only=b,direct=direct,fallback=n-direct,
              missing_completed=(2014 if lg=='ncaam' else 1963)-n,wilson95_low=lo,wilson95_high=hi,additional_correct_to_70=max(0,(7*n+9)//10-c)))
    assert len(elections)==60 and len(results)==9054 and len(scores)==32
    write(out/'prior-elections.csv',elections);write(out/'prior-scorecards.csv',scores);write(out/'prior-held-decisions.csv.gz',results)
    receipt=dict(registration='7f679277259141075f8105d2fe154e0b97c3d902',prior_unique_market_rows=len(prior),
       dated_prior_unique_market_rows=len([k for k in prior if k in settled]),earlier_fixed_candidates=list(RULES),new_fixed_prior_choices=len(selected),held_rows=len(results),held_policy_decisions=2*len(results),scorecards=len(scores),
       prior_scope='Historical signed regular and tournament samples. Overlapping native semifinal sensitivity is a separate source class and was already tested.',canonical_promotions=0,independent_issues=0,
       input_sha256={str(p.relative_to(root)):digest(p) for p in inputs},output_sha256={p.name:digest(p) for p in [out/'prior-elections.csv',out/'prior-scorecards.csv',out/'prior-held-decisions.csv.gz']})
    (out/'prior-verification.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(len(prior),receipt['dated_prior_unique_market_rows'],len(results),len(scores))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('repo',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args();run(a.repo/'docs/ncaa/v15',a.out)
