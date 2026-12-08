"""Combine saved three-witness score tails with same-source, native same-clock brackets."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from replay import digest, interval, monday, read, stamp, ts, write

NAMES=('kalshi','pure_tail','half_tail','archive_else_half_tail','pure_native_bracket','half_native_bracket','archive_else_half_native_bracket','independent_agreement')
def run(root,out):
    folder=root/'research';held=folder/'2026-12-07-nfl-market-residuals/held-contracts.csv.gz';inputs=[held]
    fixed=[];freezes=[];scorecards=[]
    for league in ('ncaam','ncaaw'):
        name=league+'-decisions.csv.gz';a=folder/'2026-12-07-fbs173-binary-score-tail'/name;b=folder/'2026-12-07-expanded-provider-cohort/neighbors'/name;inputs.extend((a,b))
        key=lambda r:(r['game_id'],r['market'],r['evidence'])
        tails={key(x):x for x in read(a)};neighbors={key(x):x for x in read(b)}
        panels=defaultdict(list)
        for x in read(held):
            if x['league']!=league or x['market']=='winner':continue
            k=key(x);t=tails[k];n=neighbors[k]
            assert all(x[f]==t[f]==n[f] for f in ('game_id','market','evidence','ticker','actual','positive','negative','kalshi'))
            assert ts(x['cutoff_utc'])==ts(t['cutoff_utc'])==ts(n['cutoff_utc'])
            ctr=x['kalshi'];sides=[x['negative'],x['positive']];cut=ts(x['cutoff_utc']);quote=ts(x['quote_utc'])
            valid=bool(x['evidence'] in ('observed','certified') and n['bracket'] and n['p_neighbors'] and n['original_frozen_menu_seal'] and n['menu_proof_sha256']==n['original_frozen_menu_seal'] and n['menu_quote_utc'] and ts(n['menu_quote_utc'])==quote==cut)
            votes=[ctr]*8;routes=['F']*8
            for i in (1,2):
                if t['routes'][i-1]=='D':
                    assert t['tail_p'] and t['latest_witness_at'] and ts(t['latest_witness_at'])<ts(t['weekly_freeze'])<=cut
                    routes[i]='D';votes[i]=sides[int(t['picks'][i-1])]
            if valid:
                for i,j in ((4,0),(5,1)):
                    if n['routes'][j]=='D':routes[i]='D';votes[i]=sides[int(n['picks'][j])]
            for i,j in ((3,2),(6,5)):
                side=t['matched_original_deployed_side']
                if side and t['routes'][2]=='A' and t['original_side_issue_at'] and ts(t['original_side_issue_at'])<=cut:
                    assert side in sides;votes[i]=side;routes[i]='A'
                else:votes[i]=votes[j];routes[i]=routes[j]
            if routes[1]=='D' and routes[4]=='D' and votes[1]==votes[4]:votes[7]=votes[1];routes[7]='D'
            record=dict(league=league,game_id=x['game_id'],market=x['market'],evidence=x['evidence'],ticker=x['ticker'],cutoff_utc=x['cutoff_utc'],quote_utc=x['quote_utc'],settlement_epoch=x['settlement_epoch'],original_side_issue_utc=t['original_side_issue_at'],original_points_issue_utc=t['original_points_issue_at'],latest_tail_witness_utc=t['latest_witness_at'],native_menu_digest=n['original_frozen_menu_seal'] if valid else '',bracket_vote_eligible=int(valid and routes[4]=='D'),tail_vote_eligible=int(routes[1]=='D'),actual=x['actual'],new_original_issue_utc='',fixed_routes=''.join(routes))
            record.update(dict(zip(NAMES,votes)));panels[x['market'],x['evidence']].append(record)
        for (m,e),rs in panels.items():
            weeks=defaultdict(list)
            for r in rs:weeks[monday(ts(r['cutoff_utc']))].append(r)
            past=[]
            for week,group in sorted(weeks.items()):
                lock=min(ts(r['cutoff_utc']).timestamp() for r in group)
                earlier=[r for r in past if r['settlement_epoch'] and float(r['settlement_epoch'])<lock]
                election=max(NAMES,key=lambda name:sum(r[name]==r['actual'] for r in earlier)) if len(earlier)>=32 else NAMES[0]
                freezes.append(dict(league=league,market=m,evidence=e,lock_utc=stamp(lock),eligible_earlier=len(earlier),held=len(group),selected=election,latest_admitted_settlement=max((float(r['settlement_epoch']) for r in earlier),default='')))
                for r in group:
                    elected=election if ts(r['quote_utc']).timestamp()>=lock else 'kalshi';r['weekly_selected']=elected;r['weekly_pick']=r[elected];r['weekly_lock_utc']=stamp(lock);r['weekly_route']=r['fixed_routes'][NAMES.index(elected)]
                past.extend(group)
            for i,policy in enumerate((*NAMES,'weekly_pick')):
                n=len(rs);c=sum(r[policy]==r['actual'] for r in rs);k=sum(r['kalshi']==r['actual'] for r in rs);a=sum(r[policy]==r['actual']!=r['kalshi'] for r in rs);b=sum(r[policy]!=r['actual']==r['kalshi'] for r in rs)
                routes=[r['fixed_routes'][i] if i<len(NAMES) else r['weekly_route'] for r in rs];lo,hi=interval(c,n);assert c-k==a-b
                scorecards.append(dict(league=league,market=m,evidence=e,policy=policy,correct=c,graded=n,kalshi_correct=k,model_only=a,kalshi_only=b,direct=routes.count('D'),archive=routes.count('A'),fallback=routes.count('F'),missing_completed=(2014 if league=='ncaam' else 1963)-n,wilson95_low=lo,wilson95_high=hi,additional_correct_to_70=max(0,(7*n+9)//10-c)))
            fixed.extend(rs)
    assert len(scorecards)==108 and len(fixed)==6609
    write(out/'agreement-scorecards.csv',scorecards);write(out/'agreement-held.csv.gz',fixed);write(out/'agreement-locks.csv',freezes)
    (out/'agreement-verification.json').write_text(json.dumps(dict(donor_registration='tracks/nfl/current/research/v15-owner-repair-20261208/witnessed-tail/registration.json',ncaa_registration='7979ab4bef95e187f71a131ea493032533745044',frozen_intake=183,held=len(fixed),fixed_and_weekly_decisions=len(fixed)*9,scorecards=len(scorecards),source_sha256={str(p.relative_to(root)):digest(p) for p in inputs},output_sha256={p.name:digest(p) for p in [out/'agreement-scorecards.csv',out/'agreement-held.csv.gz',out/'agreement-locks.csv']},canonical_promotions=0,prospective_issues=0),indent=2,sort_keys=True)+'\n')
    print(len(fixed),len(scorecards))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('repo',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args();run(a.repo/'docs/ncaa/v15',a.out)
