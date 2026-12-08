"""FBS airport forecast receiving test for saved NFL season-held score predictions."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

SOURCE_EDITION = '2026-09-09T23:45:12Z'
MARKETS = ('winner','spread','total')
FAMILIES = {'saved receiver':(), 'outdoor intercept':(0,), 'full weather':(0,1,2,3),
            'omit wind':(0,2,3), 'omit gust':(0,1,3), 'omit precipitation':(0,1,2)}
GRADES = {'verified native exact grade','verified native earlier grade','provider-observed matched grade'}
def sha(data):
    return hashlib.sha256(data).hexdigest()
def utc(value):
    return datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(timezone.utc)
def iso(value):
    return utc(value).isoformat().replace('+00:00','Z')
def records(path):
    data=path.read_bytes()
    if path.suffix=='.gz':
        data=gzip.decompress(data)
    return list(csv.DictReader(io.StringIO(data.decode())))
def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def fit(training,indices,target):
    if not indices:
        return []
    n=len(indices)
    system=[[sum(z[i]*z[j] for z in training)+(32 if i==j and i!=0 else 0)
             for j in indices]+[sum(z[i]*z[target] for z in training)] for i in indices]
    for col in range(n):
        pivot=max(range(col,n),key=lambda k:abs(system[k][col]))
        system[col],system[pivot]=system[pivot],system[col]
        div=system[col][col]
        if abs(div)<1e-10:
            raise ValueError('insufficient training variation')
        system[col]=[v/div for v in system[col]]
        for i in range(n):
            if i!=col:
                factor=system[i][col];system[i]=[v-factor*q for v,q in zip(system[i],system[col])]
    return [line[-1] for line in system]
def inputs(r):
    if not r.get('product'):
        return None
    assert len(r['product_sha256'])==64 and 0<=float(r['distance_km'])<=50
    assert utc(r['taf_issue_utc'])<=utc(r['decision_utc'])<utc(r['kickoff_utc'])
    assert utc(r['coverage_start_utc'])<=utc(r['prevailing_start_utc'])<=utc(r['kickoff_utc'])<utc(r['coverage_end_utc'])
    return [1,float(r['wind_kt'])/10,float(r['gust_excess_kt'])/10,float(r['precipitation'])]
def line_and_sign(r,teams):
    away,home=teams
    yes,no=r['yes_label'].split(),r['no_label'].split()
    if r['market']=='total':
        assert [yes[0].lower(),no[0].lower()]==['over','under'] and Fraction(yes[1])==Fraction(no[1])
        return float(Fraction(yes[1])),1
    assert {yes[0],no[0]}=={away,home}
    if r['market']=='spread':
        assert Fraction(yes[1])==-Fraction(no[1])
        return -float(Fraction(yes[1])), 1 if yes[0]==home else -1
    return 0.,1 if yes[0]==home else -1
def run(public,assets,progress=None):
    """Read the owner's current quote ledger and season-held predictions, then grade."""
    public=Path(public);assets=Path(assets);out=public/'airport-taf';out.mkdir(exist_ok=True)
    manifest=json.loads((assets/'manifest.json').read_bytes())
    for name,digest in manifest.items():
        assert sha((assets/name).read_bytes())==digest
    weather=records(assets/'airport-taf.csv.gz')
    by_clock={(r['game_id'],r['decision_utc']):r for r in weather}
    source=records(public/'schedule-heads'/'held-season-score-tape.csv.gz')
    base={};teams={}
    for r in source:
        if r['panel']!='Full schedule and form' or r['season'] not in ('2025','2026'):
            continue
        assert int(r['training_through_season'])<int(r['season'])
        av,hm=[sum(float(r[key+'_'+side]) for key in ('ridge20','tree20','ridge16'))/3 for side in ('away','home')]
        base[r['game_id']]=(hm-av,hm+av);teams[r['game_id']]=(r['away'],r['home'])
    labels={r['game_id']:r for r in records(assets/'airport-scores-2025.csv.gz')}
    train=[];train_ids=[]
    for r in weather:
        if r['season']!='2025':
            continue
        x=inputs(r);gid=r['game_id']
        if x is None or gid not in base or gid not in labels:
            continue
        assert utc(r['kickoff_utc'])<utc(SOURCE_EDITION)
        h,a=int(labels[gid]['home_score']),int(labels[gid]['away_score'])
        margin,total=base[gid];train.append([*x,h-a-margin,h+a-total]);train_ids.append(gid)
    assert len(set(train_ids))==len(train_ids) and train
    coefficient={family:[fit(train,idx,t) for t in (4,5)] for family,idx in FAMILIES.items()}
    ledger=[r for r in records(public/'asof-t15-ledger.csv') if r['season']=='2026']
    terms={(r['game_id'],r['market'],r['ticker']):r for r in records(public/'season-targets.csv') if r['yes_label'] and r['no_label']}
    freeze={}
    for row in records(public/'schedule-heads'/'weekly-freezes.csv'):
        if row['panel']=='Full schedule and form':
            k=(row['week'],row['market']);freeze[k]=row['freeze_utc']
            if row['latest_2026_feature_witness_utc']:
                assert utc(row['latest_2026_feature_witness_utc'])<utc(freeze[k])
    roll=defaultdict(Counter);coverage=[];decisions=[]
    for i,r in enumerate(ledger,1):
        gid=r['game_id'];m=r['market'];q=r['provider_snapshot_utc'] or r['cutoff_utc']
        w=by_clock.get((gid,iso(q)),{}) if q else {}
        if w and utc(w['kickoff_utc'])!=utc(r['official_kickoff_utc']):
            w={}
        x=inputs(w);reason=w.get('source_result','new decision clock outside saved airport archive')
        observed=r['status'] in GRADES
        row=dict(game_id=gid,week=r['week'],market=m,contract=r['ticker'],quote_utc=q,
                 original_archived_issue_utc=r['original_model_issue_utc'] or r['original_side_issue_utc'],
                 weather_available=int(x is not None),weather_result=reason,station=w.get('station',''),
                 forecast_issued_utc=w.get('taf_issue_utc',''),product_sha256=w.get('product_sha256',''),
                 selection_status=r['status'],grading_status='graded' if observed and gid in base else (r['status'] if not observed else 'saved score forecast unavailable'))
        coverage.append(row)
        if progress:
            progress(i,len(ledger))
        if not observed or gid not in base:
            continue
        assert utc(q)<=utc(r['cutoff_utc'])<utc(r['official_kickoff_utc'])<utc(r['settlement_utc'])
        frozen=freeze[r['week'],m];assert utc(SOURCE_EDITION)<utc(frozen)<=utc(q)
        yes,no=Fraction(r['yes_gross']),Fraction(r['no_gross'])
        fixed=int(yes<no);assert fixed==int(r['control_side']=='YES')
        assert r['settled_native_side'] in ('YES','NO')
        actual=int(r['settled_native_side']=='YES');t=r if r['yes_label'] and r['no_label'] else terms[gid,m,r['ticker']]
        line,sgn=line_and_sign(t,teams[gid])
        exact=r['native_exact_eligible'].lower()=='true' and utc(q)==utc(r['cutoff_utc'])
        certified=r['native_marketwide_certified'].lower()=='true'
        for fam,idx in FAMILIES.items():
            target=int(m=='total');mu=base[gid][target];beta=coefficient[fam][target]
            if x is not None:
                mu+=sum(x[j]*v for j,v in zip(idx,beta))
            tied=abs(sgn*mu-line)<1e-10
            pred=fixed if tied else int(sgn*mu>line)
            for pop in ['observed']+(['verified exact'] if exact else [])+(['market-wide certified'] if certified else [])+(['market-wide certified exact'] if certified and exact else []):
                c=roll[fam,m,pop];c.update(graded=1,correct=int(pred==actual),control_correct=int(fixed==actual),direct_weather=int(x is not None),prediction_ties=int(tied))
            decisions.append(dict(**row,policy=fam,freeze_utc=frozen,settlement_utc=r['settlement_utc'],exact=int(exact),marketwide_certified=int(certified),picked_yes=pred,control_yes=fixed,settled_yes=actual,score_projection=round(mu,8),prediction_tie=int(tied)))
    scoreboard=[dict(policy=fam,market=m,population=pop,**counts,accuracy=f'{counts["correct"]/counts["graded"]:.8f}',control_accuracy=f'{counts["control_correct"]/counts["graded"]:.8f}') for (fam,m,pop),counts in roll.items()]
    locks=[dict(week=wk,market=m,freeze_utc=t,training_season=2025,weather_fit_games=len(train),latest_training_source_edition_utc=SOURCE_EDITION,prior_fit_ids_sha256=sha('\n'.join(sorted(train_ids)).encode())) for (wk,m),t in sorted(freeze.items(),key=lambda i:(int(i[0][0]),i[0][1]))]
    write(out/'coverage.csv',coverage);write(out/'decisions.csv',decisions);write(out/'scorecards.csv',scoreboard);write(out/'weekly-freezes.csv',locks)
    receipt={'registered_policies':len(FAMILIES),'distinct_2026_games':len(set(r['game_id'] for r in coverage)),
             'historical_weather_fit_games':len(train),'2025_regular_games':len(labels),'independent_forward_issues':0,
             'direct_weather_2026_games':len(set(r['game_id'] for r in coverage if r['weather_available'])),
             'graded_decisions':len(decisions),'scorecards':len(scoreboard),'coverage_rows':len(coverage),'weekly_freezes':len(locks),
             'weather_archives':len(json.loads((assets/'source-index.json').read_bytes())['archives']),
             'coefficients_margin_total':coefficient,'input_digests':manifest,
             'outputs':{name:sha((out/name).read_bytes()) for name in ['scorecards.csv','decisions.csv','coverage.csv','weekly-freezes.csv']}}
    (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('public',type=Path);p.add_argument('assets',type=Path);args=p.parse_args();print(json.dumps(run(args.public,args.assets),indent=2))
