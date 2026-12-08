"""Recount paired NCAA decisions and audit prior phase clocks using a frozen repo checkout."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from statistics import NormalDist

LEAGUES = ('ncaam', 'ncaaw')
MARKETS = ('winner', 'spread', 'total')
PHASES = ('regular', 'tournament', 'equal')
POLICIES = ('kalshi', 'fixed_curve', 'adaptive_curve', 'half_fixed_market', 'half_adaptive_market')
RETURNS = {'ncaam':'20261208T154356296288Z', 'ncaaw':'20261208T154313870858Z'}
RESEARCH = 'research/'
SOURCES = {
    'contracts': 'current/paired-validation-dec07/cohorts.csv.gz',
    'missing': 'current/paired-validation-dec07/missing-games.csv.gz',
    'curves': RESEARCH+'2026-12-07-prior-cohort-selectors/current-decisions.csv.gz',
    'weekly': RESEARCH+'2026-12-08-native-monday/held-replay.csv.gz',
    'curve_priors': RESEARCH+'2026-12-07-historical-curves/decisions.csv.gz',
    'prior_policies': RESEARCH+'2026-12-07-prior-cohort-selectors/prior-selection.csv',
    'prior_clocks': RESEARCH+'2026-12-07-nfl-market-residuals/prior-price-and-score-clocks.csv',
    'curve_cards': RESEARCH+'2026-12-07-prior-cohort-selectors/current-scorecards.csv',
    'weekly_cards': RESEARCH+'2026-12-08-native-monday/scorecards.csv',
}
for league,run in RETURNS.items():
    SOURCES[league+'_fixtures']='owner-runs/'+league+'/'+run+'/fixtures.csv.gz'

def read(path):
    with (gzip.open(path,'rt',newline='') if path.suffix=='.gz' else path.open(newline='')) as f:
        return list(csv.DictReader(f))

def write(path,rows):
    buf=io.StringIO(newline='')
    w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    content=buf.getvalue().encode()
    path.write_bytes(gzip.compress(content,mtime=0) if path.suffix=='.gz' else content)

def clock(s):
    x=datetime.fromisoformat(s.replace('Z','+00:00'))
    assert x.utcoffset() is not None
    return x

def digest(data):
    return hashlib.sha256(data).hexdigest()

def key(r):
    return (r.get('division') or r['league'],r['game_id'],r['market'],r['evidence'])

def rate_interval(correct,n):
    if not n:
        return None,None
    p=correct/n
    z=NormalDist().inv_cdf(.975)
    denom=1+z*z/n
    center=(p+z*z/(2*n))/denom
    radius=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/denom
    return round(center-radius,6),round(center+radius,6)

def prior_audit(data):
    decisions=[r for r in data['curve_priors'] if r['season']=='2025-26' and r['cohort'] in ('regular','tournament')]
    targets=defaultdict(dict)
    for r in decisions:
        k=(r['league'],r['game_id'],r['market'],r['cohort'])
        assert r['policy'] not in targets[k]
        targets[k][r['policy']]=r
    sources={(r['league'],r['game'],r['market'],r['cohort']):r for r in data['prior_clocks']}
    assert len(sources)==len(data['prior_clocks'])
    selected_rows={(r['division'],r['market'],r['arm']):r for r in data['prior_policies'] if r['selected']=='1'}
    report=[]
    full=[]
    for league in LEAGUES:
        for market in MARKETS:
            available=defaultdict(list)
            current_cutoff=min(clock(r['cutoff_utc']) for r in data['contracts'] if r['division']==league and r['market']==market)
            tournament_start=min(clock(v['fixed_curve']['cutoff_utc']) for k,v in targets.items() if (k[0],k[2],k[3])==(league,market,'tournament'))
            for k,group in targets.items():
                l,g,m,phase=k
                if (l,m)!=(league,market):continue
                assert set(group)==set(POLICIES)-{'kalshi'}
                r=group['fixed_curve']
                source=sources.get(k)
                if source:
                    assert source['home']==r['home'] and source['away']==r['away']
                    assert source['quote_sha256']==r['selected_source'] and len(source['recap_sha256'])==64
                    assert clock(r['quote_time'])<=clock(source['snapshot'])<=clock(r['cutoff_utc'])<clock(source['score_available'])
                deadline=tournament_start if phase=='regular' else current_cutoff
                verified=bool(source and clock(source['score_available'])<deadline)
                ballots={p:group[p]['pick']==r['actual'] for p in POLICIES[1:]}
                assert all(v['control']==r['control'] and v['actual']==r['actual'] and v['cutoff_utc']==r['cutoff_utc'] for v in group.values())
                ballots['kalshi']=r['control']==r['actual']
                available[phase].append((ballots,verified))
                full.append(dict(league=l,game_id=g,market=m,phase=phase,cutoff_utc=r['cutoff_utc'],phase_check_before=deadline.isoformat(),
                    outcome_publication_utc=source['score_available'] if source else '',official_recap_hash=source['recap_sha256'] if source else '',
                    publication_status='verified official result before selection deadline' if verified else 'no verified official result publication before selection deadline',
                    native_settlement_timestamp_status='not documented on provider selection row'))
            for arm in PHASES:
                scopes=('regular','tournament') if arm=='equal' else (arm,)
                aa={s:available[s] for s in scopes}
                def select(clocked):
                    rows={s:[b for b,known in g if not clocked or known] for s,g in aa.items()}
                    if not all(rows.values()):return 'kalshi'
                    s={p:sum(Fraction(sum(r[p] for r in group),len(group)) for group in rows.values())/len(rows) for p in POLICIES}
                    return max(POLICIES,key=s.get)
                orig=select(False)
                assert orig==selected_rows[league,market,arm]['candidate']
                report.append(dict(league=league,market=market,selector=arm,earlier_games=len(available['regular']),earlier_official_result_verified=sum(x[1] for x in available['regular']),
                    tournament_games=len(available['tournament']),tournament_official_result_verified=sum(x[1] for x in available['tournament']),
                    original_choice=orig,choice_on_recap_witnessed_inputs=select(True),first_tournament_cutoff=tournament_start.isoformat(),first_current_cutoff=current_cutoff.isoformat()))
    return full,report

def main(root,out):
    files={n:root/p for n,p in SOURCES.items()}
    data={n:read(p) for n,p in files.items()};out.mkdir(exist_ok=True,parents=True)
    contracts={key(x):x for x in data['contracts']}
    gaps={key(x):x for x in data['missing']}
    assert len(contracts)==len(data['contracts'])==9054 and len(gaps)==len(data['missing'])==22762
    final={league:{r['game_id']:r for r in data[league+'_fixtures'] if r['status']=='completed'} for league in LEAGUES}
    chosen={};missing=[]
    for l in LEAGUES:
        for g,fixture in final[l].items():
            for m in MARKETS:
                exact='verified' if m=='winner' else 'observed'
                native=(l,g,m,exact);provider=(l,g,m,'provider_observed')
                if native in contracts:
                    chosen[l,g,m]=native
                elif provider in contracts:
                    chosen[l,g,m]=provider
                else:
                    missing.append(dict(league=l,game_id=g,market=m,away=fixture['away'],home=fixture['home'],cutoff_utc=fixture['cutoff_utc'],
                        exact_matched_gap=gaps[native]['reason'],provider_matched_gap=gaps[provider]['reason']))
    assert len(chosen)+len(missing)==sum(map(len,final.values()))*3
    curve=defaultdict(dict)
    for r in data['curves']:
        k=key(r)
        assert r['arm'] not in curve[k]
        curve[k][r['arm']]=r
    week={key(x):x for x in data['weekly']}
    assert curve.keys()==week.keys()==contracts.keys() and len(week)==len(data['weekly'])
    def policies(k):
        c=contracts[k];w=week[k]
        pos,neg=w['positive'],w['negative']
        assert (c['actual'],c['kalshi'])==tuple(pos if w[col]=='1' else neg for col in ('actual','control'))
        assert w['contract'] in (c['contract'],c['native_ticker']) and clock(c['cutoff_utc'])==clock(w['cutoff_utc'])
        assert w['original_policy_issue_utc']==''
        for ph in PHASES:
            x=curve[k][ph]
            assert (x['contract'],x['actual'],x['control'])==(c['contract'],c['actual'],c['kalshi'])
            assert clock(x['cutoff_utc'])==clock(c['cutoff_utc']) and x['selector_original_issue_utc']==''
            yield ('phase_'+ph,x['pick'],x['route']=='curve')
        labels=(['winner preset '+str(i) for i in range(27)]+['weekly native winner selector']) if k[2]=='winner' else ['fixed native line residual']
        assert len(labels)==len(w['choices'])==len(w['direct'])
        for lab,p,d in zip(labels,w['choices'],w['direct']):
            yield (lab,pos if p=='1' else neg,d=='1')
    prior_cells=defaultdict(Counter);mixed=defaultdict(Counter);rows=[];tiers=defaultdict(Counter)
    for k,c in contracts.items():
        l,g,m,e=k
        keep=chosen.get((l,g,m))==k
        cands=list(policies(k))
        for pol,pick,direct in cands:
            right=pick==c['actual'];ctl=c['kalshi']==c['actual']
            flags=dict(correct=int(right),graded=1,kalshi=int(ctl),direct=int(direct),fallback=int(not direct),model_only=int(right and not ctl),kalshi_only=int(ctl and not right))
            prior_cells[l,m,e,pol].update(flags)
            if keep:mixed[l,m,pol].update(flags)
        if keep:
            tiers[l,m][e]+=1
            w=week[k]
            orig_clocks={r['underlying_points_issue_utc'] for r in curve[k].values()}-{''}
            assert len(orig_clocks)<=1
            source='native cutoff' if e!='provider_observed' else 'provider at or before cutoff'
            if e=='provider_observed':
                assert c['provider_quote_utc'] and clock(c['provider_quote_utc'])<=clock(c['provider_snapshot_utc'])<=clock(c['cutoff_utc'])
            rows.append(dict(league=l,game_id=g,market=m,evidence=source,selected_contract=c['contract'],native_ticker=c['native_ticker'],cutoff_utc=c['cutoff_utc'],
                quote_utc=w['quote_utc'],provider_snapshot_utc=c['provider_snapshot_utc'],freeze_utc=w['freeze'],positive=w['positive'],negative=w['negative'],actual=c['actual'],control=c['kalshi'],
                phase_choices='|'.join(curve[k][a]['pick'] for a in PHASES),phase_direct=''.join(str(int(curve[k][a]['route']=='curve')) for a in PHASES),
                monday_choices=w['choices'],monday_direct=w['direct'],original_component_points_issue_utc=next(iter(orig_clocks),''),original_receiving_policy_issue_utc=''))
    checked=Counter()
    for n in ['curve_cards','weekly_cards']:
        for x in data[n]:
            l=x.get('division') or x['league'];m,e=x['market'],x['evidence'];pol='phase_'+x['arm'] if n=='curve_cards' else x['policy']
            v=prior_cells[l,m,e,pol]
            assert [v[k] for k in ('graded','correct','kalshi','direct','model_only','kalshi_only')]==[int(x[k]) for k in ('graded','correct','kalshi_correct','direct','model_only','kalshi_only')]
            checked[n]+=1
    assert checked=={'curve_cards':48,'weekly_cards':124}
    summary=[]
    for (l,m,p),v in sorted(mixed.items()):
        n=v['graded'];c=v['correct'];a,b=rate_interval(c,n);native=tiers[l,m]['verified' if m=='winner' else 'observed']
        assert v['model_only']-v['kalshi_only']==c-v['kalshi'] and v['direct']+v['fallback']==n==native+tiers[l,m]['provider_observed']
        summary.append(dict(league=l,market=m,policy=p,finals=len(final[l]),exact_matched=native,provider_only_matched=n-native,missing=len(final[l])-n,**dict(v),
            both_correct=c-v['model_only'],both_wrong=n-v['kalshi']-v['model_only'],wilson95_low=a,wilson95_high=b,extra_correct_for_70=max(0,(7*n+9)//10-c)))
    audit,phases=prior_audit(data)
    for name,output in [('scorecards.csv',summary),('held-targets.csv.gz',rows),('missing.csv.gz',missing),('historical-outcome-clocks.csv.gz',audit),('prior-selection-check.csv',phases)]:
        write(out/name,output)
    receipt=dict(register_cutoff=176,register_source='28c5cbf65a60328aecfb3f557d6306784a9d926a',registration='c6b26ff2cf9ad2781a60beea7c9d62e95ae75317',returns=RETURNS,
        exact_and_provider_original_populations=16,original_complete_register_comparisons=15716,prior_scorecards_reconciled=dict(checked),mixed_supplemental_populations=6,
        supplemental_scorecards=len(summary),supplemental_decisions=sum(r['graded'] for r in summary),unique_mixed_game_market_rows=len(rows),named_missing_mixed_game_market_rows=len(missing),
        historical_phase_sample_rows=len(audit),witnessed_prior_results=sum(bool(r['outcome_publication_utc']) for r in audit),
        confirmed_native_settlement_timestamp_in_prior_provider_export=0,independent_receiving_issues=0,base_refits=0,canonical_promotion=False,
        source_hashes={n:digest(p.read_bytes()) for n,p in files.items()},output_hashes={name:digest((out/name).read_bytes()) for name in ('scorecards.csv','held-targets.csv.gz','missing.csv.gz','historical-outcome-clocks.csv.gz','prior-selection-check.csv')})
    (out/'verification.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k not in ('source_hashes','output_hashes')}))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('repository',type=Path);ap.add_argument('out',type=Path);args=ap.parse_args()
    main(args.repository/'docs/ncaa/v15',args.out)
