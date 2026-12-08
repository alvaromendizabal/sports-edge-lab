"""Replay one registered NFL spread/total challenger against signed historic validation contracts."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import random
import zipfile
from collections import defaultdict
from datetime import datetime, time, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from statistics import NormalDist
from zoneinfo import ZoneInfo

def ts(value):
    return datetime.fromisoformat(value.replace('Z','+00:00'))

def monday(kick):
    local=ts(kick).astimezone(ZoneInfo('America/Los_Angeles'))
    return datetime.combine(local.date()-timedelta(days=local.weekday()),time.min,tzinfo=local.tzinfo).astimezone(timezone.utc)

def write(path, records):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,records[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

def prepare(inputs):
    package=inputs/'registered-validation.pyz'
    if hashlib.sha256(package.read_bytes()).hexdigest()!='0614f1c42d196dbed0addb0f7be13e426786bdd7c8894247bf3cd4699156974a':
        raise ValueError('Registered owner replay package has unexpected digest')
    with zipfile.ZipFile(package) as archive:
        raw=archive.read('inputs.json')
        assert hashlib.sha256(raw).hexdigest()==archive.read('inputs.sha256').decode().strip()
        signed=json.loads(raw)['pairs']
    with gzip.open(inputs/'ledger.csv.gz','rt') as f:
        ledger={(r['game_id'],r['market'],r['ticker']):r for r in csv.DictReader(f)}
    rows=[]
    for r in signed:
        if r['market'] not in ('spread','total'):
            continue
        key=r['game_id'],r['market'],r['ticker']
        ref=ledger[key]
        asks=[Fraction(r[k]) for k in ('yes_ask','no_ask')]
        assert list(map(lambda a:1/a,asks))==[Fraction(ref[k]) for k in ('yes_gross','no_gross')]
        assert ref['settled_native_side']==r['settled_native_side'] and ref['control_side']==r['control_side']
        assert ('YES' if asks[0]>asks[1] else 'NO')==r['control_side']
        assert ts(ref['provider_snapshot_utc'])==ts(r['provider_snapshot_utc'])<=ts(r['cutoff_utc'])<ts(r['settlement_utc'])
        teams=r.get('oriented_teams') or []
        if teams:
            assert len(teams)==2 and set(teams)==set(r['game_id'].split('_')[-2:])
        native=ref['source_lane'].startswith('retained') and len(ref['settlement_sha256'])==64
        raw_prob=asks[0]/sum(asks)
        rows.append(dict(key=key,market=r['market'],season=r['season'],game_id=r['game_id'],ticker=r['ticker'],
                         lock=monday(ref['official_kickoff_utc']),observed_utc=ref['provider_snapshot_utc'],
                         cutoff=ref['cutoff_utc'],settled_at=ts(r['settlement_utc']),result=r['settled_native_side'],
                         certified=ref['native_marketwide_certified']=='True',exact=ref['native_exact_eligible']=='True',
                         control=r['control_side'],probability=raw_prob,teams=teams,native=native))
    return rows

def decide(rows):
    markets=('spread','total')
    locks=sorted({r['lock'] for r in rows if r['season']=='2026'})
    result=[]
    snapshots=[]
    for lock in locks:
        for market in markets:
            sign=-1 if market=='spread' else 1
            prior=[r for r in rows if r['market']==market and r['lock']<lock and r['native'] and r['teams'] and r['settled_at']<lock]
            prior.sort(key=lambda r:r['key'])
            residual=defaultdict(float)
            weight=defaultdict(float)
            for r in prior:
                mass=2**(-(lock-r['settled_at']).total_seconds()/(84*86400))
                delta=mass*(int(r['result']=='YES')-float(r['probability']))
                team_yes,team_no=r['teams']
                residual[team_yes]+=delta
                residual[team_no]+=sign*delta
                weight[team_yes]+=mass
                weight[team_no]+=mass
            held=[r for r in rows if r['market']==market and r['season']=='2026' and r['lock']==lock]
            if not held:continue
            snapshots.append(dict(freeze_utc=lock.isoformat(),market=market,earlier_native_games=len(prior),
                                  priors_2025=sum(r['season']=='2025' for r in prior),priors_2026=sum(r['season']=='2026' for r in prior),
                                  latest_eligible_settlement=max((r['settled_at'].isoformat() for r in prior),default=''),held=len(held),
                                  frozen_history_sha256=hashlib.sha256(json.dumps([(r['key'],r['result'],r['settled_at'].isoformat()) for r in prior]).encode()).hexdigest()))
            for r in held:
                assert lock<=ts(r['observed_utc'])<=ts(r['cutoff'])
                p=float(r['probability'])
                direct=bool(r['teams']) and p!=.5
                if direct:
                    a,b=r['teams']
                    direct=bool(weight[a] or weight[b])
                    correction=(residual[a]/(weight[a]+8)+sign*residual[b]/(weight[b]+8))/2
                    p=max(0.,min(1.,p+correction))
                side=r['control'] if abs(p-.5)<=1e-12 else 'YES' if p>.5 else 'NO'
                result.append(dict(game_id=r['game_id'],market=market,ticker=r['ticker'],pick=side,kalshi=r['control'],result=r['result'],
                                   decision_probability=round(p,12),freeze_utc=lock.isoformat(),quote_utc=r['observed_utc'],cutoff_utc=r['cutoff'],
                                   settlement_utc=r['settled_at'].isoformat(),route='direct' if direct else 'matched control fallback',
                                   exact=r['exact'],certified=r['certified'],original_policy_issue_utc=''))
    return result,snapshots

def summary(sub):
    n=len(sub)
    assert len({r['game_id'] for r in sub})==n
    a=sum(r['pick']==r['result'] for r in sub);c=sum(r['kalshi']==r['result'] for r in sub)
    aw=sum(r['pick']==r['result']!=r['kalshi'] for r in sub);cw=sum(r['kalshi']==r['result']!=r['pick'] for r in sub)
    assert a-c==aw-cw
    z=NormalDist().inv_cdf(.975);p=a/n;d=1+z*z/n;m=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    weekly=defaultdict(lambda:[0,0])
    for r in sub:
        v=weekly[r['freeze_utc']]
        v[0]+=int(r['pick']==r['result'])-int(r['kalshi']==r['result']);v[1]+=1
    groups=list(weekly.values());rng=random.Random(151);resampled=[]
    for _ in range(5000):
        sample=rng.choices(groups,k=len(groups));resampled.append(sum(g[0] for g in sample)/sum(g[1] for g in sample))
    resampled.sort()
    return dict(correct=a,graded=n,kalshi_correct=c,accuracy=round(p,6),wilson_low=round(m-h,6),wilson_high=round(m+h,6),
                model_only=aw,control_only=cw,both_correct=a-aw,both_wrong=n-(c+aw),direct=sum(r['route']=='direct' for r in sub),
                fallback=sum(r['route']!='direct' for r in sub),additional_correct_for_70=max(0,(7*n+9)//10-a),
                paired_week_delta_low=round(resampled[124],6),paired_week_delta_high=round(resampled[4874],6))

def run(inputs,out):
    out.mkdir(parents=True,exist_ok=True)
    rows=prepare(inputs);held,freezes=decide(rows);cards=[]
    for market in ('spread','total'):
        m=[r for r in held if r['market']==market]
        for population,sub in [('at_or_before',m),('exact_native',[r for r in m if r['exact']]),('marketwide_certified',[r for r in m if r['certified']])]:
            cards.append(dict(market=market,population=population,**summary(sub)))
    week=sorted({r['lock'] for r in rows if r['season']=='2026'})[-2]
    for r in rows:
        if r['lock']==week:r['result']='NO' if r['result']=='YES' else 'YES'
    changed,changed_f=decide(rows)
    def records(d):
        return [(r['game_id'],r['market'],r['pick'],r['decision_probability']) for r in d if r['freeze_utc']==week.isoformat()]
    assert records(changed)==records(held) and [r for r in freezes if r['freeze_utc']==week.isoformat()]==[r for r in changed_f if r['freeze_utc']==week.isoformat()]
    write(out/'scorecards.csv',cards);write(out/'freezes.csv',freezes);write(out/'held-decisions.csv',held)
    receipt=dict(base_refits=0,observed_receiving_settings=1,parameters_from_existing_registration=True,holdout_policy_issued=0,proven_best=None,canonical_promotion=False,
                 freezes=len(freezes),held_rows=len(held),scorecards=len(cards),label_inversion_held_calls=len(records(held)),label_inversion_week_freeze=week.isoformat(),
                 inputs={k:hashlib.sha256((inputs/k).read_bytes()).hexdigest() for k in ('registered-validation.pyz','ledger.csv.gz')},
                 output_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (out/'scorecards.csv',out/'freezes.csv',out/'held-decisions.csv')})
    (out/'verification.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,default=Path('audit-inputs'))
    ap.add_argument('--output',type=Path,default=Path('checked-lines'))
    ns=ap.parse_args();run(ns.inputs,ns.output)
