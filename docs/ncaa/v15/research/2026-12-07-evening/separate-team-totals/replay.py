"""Evaluate the preregistered NCAA receiver on frozen weekly totals. This program makes no network requests."""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import re
import zipfile
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

PACIFIC = ZoneInfo('America/Los_Angeles')
UTC = dt.timezone.utc
STRENGTHS = (5, 2, 10)
REGISTRATION = '399176eea8595e9714180111032b55fd890e2417'


def moment(value):
    clock = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    if clock.utcoffset() is None:
        raise ValueError('A zoned source timestamp is required')
    return clock.astimezone(UTC)


def monday(cutoff):
    local = cutoff.astimezone(PACIFIC).date()
    return dt.datetime.combine(local - dt.timedelta(days=local.weekday()), dt.time(), PACIFIC)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pin(value):
    return bool(value and re.fullmatch('[0-9a-f]{64}', value))


def records(path):
    with gzip.open(path, 'rt', newline='') as stream:
        return list(csv.DictReader(stream))


def export(path, rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(dict.fromkeys(key for row in rows for key in row)))
    writer.writeheader()
    writer.writerows(rows)
    data = stream.getvalue().encode()
    path.write_bytes(gzip.compress(data, mtime=0) if path.suffix == '.gz' else data)


def wilson(correct, count):
    if not count:
        return None
    rate = correct / count
    z = 1.959963984540054
    scale = 1 + z*z/count
    centre = (rate + z*z/(2*count)) / scale
    radius = z * math.sqrt(rate*(1-rate)/count + z*z/(4*count*count)) / scale
    return [round(centre-radius, 6), round(centre+radius, 6)]


def league_inputs(league, exact, seed, settlement_csv, owner, fresh, supplement):
    checks = json.loads((exact/'regrade-receipt.json').read_bytes())
    if digest(owner) != checks['prior_return_sha256']:
        raise ValueError('Archive hash differs from the independently reproduced exact native return')
    fixtures = {f['game_id']: f for f in records(exact/'fixtures.csv.gz')}
    grade = [r for r in records(exact/'validation_rows.csv.gz') if r['market']=='total' and r['policy']=='T15_shorter_native']
    targets = defaultdict(dict)
    for row in grade:
        gid = row['game_id']; level = row['coverage']; f = fixtures[gid]
        assert gid not in targets[level] and level in ('certified','observed')
        assert row['league']==league and f['status']=='completed' and row['ticker']==f['total_ticker']
        assert f['total_yes_team']=='Over' and f['total_no_team']=='Under' and row['control']==row['pick']
        assert moment(row['cutoff']) == moment(f['scheduled_start']) - dt.timedelta(seconds=900)
        total = int(f['away_final']) + int(f['home_final']); strike = Fraction(f['total_threshold'])
        assert row['actual']==('YES' if total>strike else 'NO') and f['total_settlement']==row['actual']
        targets[level][gid] = dict(gid=gid,cutoff=moment(row['cutoff']),tip=moment(f['scheduled_start']),
                                     away=f['away'],home=f['home'],away_score=int(f['away_final']),home_score=int(f['home_final']),
                                     total=total,strike=strike,actual=row['actual'],ticker=row['ticker'],control=row['control'])
    assert all(targets['observed'][gid]==r for gid,r in targets['certified'].items())
    cov = json.loads((exact/'coverage.json').read_bytes())['coverage']
    assert all(len(rows)==cov['total_'+level]['native_graded_target'] for level,rows in targets.items())
    sources = defaultdict(dict)
    def add_source(ticker, side, stamp, source_hash):
        if ticker and side in ('YES','NO') and stamp and pin(source_hash):
            sources[ticker,side][moment(stamp),source_hash] = True
    for r in records(settlement_csv):
        add_source(r['ticker'], r['native_result'], r['settled_at'],r['response_sha256'])
    clock_sets = [json.loads((seed/'validation_assets.json').read_bytes()).get('score_clocks',{})]
    market_rows = json.loads((seed/'total.json').read_bytes())
    with zipfile.ZipFile(owner) as z:
        clock_sets.append(json.loads(z.read('state/official_score_clocks.json')))
        roster = {r['game_id']:r for r in json.loads(z.read('state/fixtures.json'))}
        for path in z.namelist():
            if path.startswith('state/tasks/') and path.endswith('.json'):
                job = json.loads(z.read(path)); record = job.get('value') or {}
                if record.get('market')=='total':market_rows.append(record)
    if digest(fresh) != checks['refreshed_fixture_input_sha256'] or digest(supplement) not in checks['prior_capture_archive_sha256']:
        raise ValueError('Official refresh or supplementary capture differs from archived regrade receipt')
    refreshed = {f['game_id']:f for f in json.loads(fresh.read_bytes())}
    with zipfile.ZipFile(supplement) as archive:
        for name in archive.namelist():
            if not name.endswith('-sealed.json'):continue
            r = json.loads(archive.read(name)); gid = r.get('game_id'); target = targets['observed'].get(gid)
            if r.get('league')!=league or r.get('market')!='total' or not target:continue
            if (r['away'],r['home'])!=(target['away'],target['home']) or moment(r['cutoff'])!=target['cutoff']:continue
            if r.get('schedule_sha256')!=refreshed[gid].get('schedule_sha256') or not r.get('target_seal'):continue
            catalog=json.loads(archive.read(name.replace('-sealed.json','-markets.json')))
            for contract in catalog['data']['markets']:
                side=str(contract.get('result') or '').upper()
                if contract.get('ticker')!=target['ticker'] or side!=target['actual']:continue
                if contract.get('status') in ('finalized','settled') and Fraction(str(contract.get('settlement_value_dollars',-1)))==int(side=='YES'):
                    add_source(contract['ticker'],side,contract.get('settlement_ts'),catalog.get('sha256'))
    for r in market_rows:
        gid=r.get('game_id'); target=targets['observed'].get(gid)
        if not target or (r.get('away'),r.get('home'))!=(target['away'],target['home']):continue
        for key in ('certified','observed'):
            c=r.get(key) or {}
            if c.get('ticker')==target['ticker'] and c.get('native_result')==target['actual']:
                add_source(c['ticker'],c['native_result'],c.get('settlement_ts'),c.get('settlement_sha256'))
    training=[]; audit=[]
    for gid,t in targets['observed'].items():
        f=roster.get(gid,{}); t['away_id']=f.get('away_native_id');t['home_id']=f.get('home_native_id')
        if gid in targets['certified']:targets['certified'][gid].update(away_id=t['away_id'],home_id=t['home_id'])
        if f and (f['away'],f['home'])!=(t['away'],t['home']):raise ValueError('Official team identity changed')
        clocks=[]
        for collection in clock_sets:
            c=collection.get(gid,{})
            if (c.get('away'),c.get('home'),c.get('away_points'),c.get('home_points')) != (t['away'],t['home'],t['away_score'],t['home_score']):continue
            if c.get('available_at') and c.get('source_hashes') and all(pin(h) for h in c['source_hashes']):
                clocks.append((moment(c['available_at']),tuple(c['source_hashes'])))
        if not clocks:
            fresh_fixture=refreshed.get(gid,{})
            if fresh_fixture.get('status')=='completed' and (fresh_fixture.get('away'),fresh_fixture.get('home'),fresh_fixture.get('away_points'),fresh_fixture.get('home_points'))==(t['away'],t['home'],t['away_score'],t['home_score']):
                witness=fresh_fixture.get('schedule_observed_at'); src=fresh_fixture.get('source_sha256')
                if witness and pin(src) and moment(witness)>t['tip']:
                    clocks.append((moment(witness),(src,)))
        native=[v for v in sources[t['ticker'],t['actual']] if v[0]>t['tip']]
        if clocks and native and t['away_id'] and t['home_id'] and t['away_id']!=t['home_id']:
            witness,hashes=min(clocks);settled,settlement_hash=max(native)
            mature=max(witness,settled,t['tip']+dt.timedelta(hours=48))
            training.append(dict(**t,mature=mature)); detail=dict(score_witness_at=witness.isoformat(),score_source_sha256=' '.join(hashes),latest_confirmed_settlement=settled.isoformat(),settlement_body_sha256=settlement_hash,tip_plus_48_hours=(t['tip']+dt.timedelta(hours=48)).isoformat(),mature_at=mature.isoformat(),reason='eligible after all three clocks')
        else:
            gaps=[]
            if not clocks:gaps.append('matching dated team scores absent')
            if not native:gaps.append('dated native settlement hash absent')
            if not t['home_id'] or not t['away_id'] or t['home_id']==t['away_id']:gaps.append('distinct native school IDs absent')
            detail=dict(reason=' / '.join(gaps))
        audit.append(dict(league=league,game_id=gid,ticker=t['ticker'],away=t['away'],home=t['home'],away_score=t['away_score'],home_score=t['home_score'],**detail))
    return targets,training,audit


def run(league, targets, training):
    decisions=[]
    games=sorted(training,key=lambda r:(r['tip'],r['gid']))
    for level,cohort in sorted(targets.items()):
        for freeze in sorted({monday(t['cutoff']) for t in cohort.values()}):
            past=[t for t in games if t['mature']<freeze]
            teams=defaultdict(list)
            for t in past:
                teams[t['home_id']].append(t['total']);teams[t['away_id']].append(t['total'])
            for gid,t in sorted(cohort.items()):
                if monday(t['cutoff'])!=freeze:continue
                assert t['cutoff']>=freeze and all(v['gid']!=gid for v in past)
                home=teams[t['home_id']][-8:];away=teams[t['away_id']][-8:];k=t['strike'];n=len(past)
                league_over=sum(v['total']>k for v in past); home_over=sum(v>k for v in home);away_over=sum(v>k for v in away)
                for strength in STRENGTHS:
                    p=None
                    if n>=24 and home and away:
                        base=Fraction(league_over,n)
                        p=((home_over+strength*base)/(len(home)+strength)+(away_over+strength*base)/(len(away)+strength))/2
                    pred=('YES' if p>Fraction(1,2) else 'NO') if p is not None else t['control']
                    error=(p-int(t['actual']=='YES'))**2 if p is not None else None
                    decisions.append(dict(league=league,coverage=level,strength=strength,game_id=gid,away=t['away'],home=t['home'],freeze_pacific=freeze.isoformat(),cutoff=t['cutoff'].isoformat(),ticker=t['ticker'],threshold=str(k),league_history=n,league_over=league_over,home_history=len(home),home_over=home_over,away_history=len(away),away_over=away_over,p_yes_exact=str(p) if p is not None else '',direct_brier_loss=float(error) if error is not None else None,pick=pred,actual=t['actual'],control=t['control'],route='direct' if p is not None else 'fallback',correct=pred==t['actual'],control_correct=t['control']==t['actual']))
    return decisions


def report(rows,level,strength,league):
    g=[r for r in rows if (r['league'],r['coverage'],r['strength'])==(league,level,strength)]
    direct=[r for r in g if r['route']=='direct']; n=len(g);hits=sum(r['correct'] for r in g)
    ctl=sum(r['control_correct'] for r in g);mo=sum(r['correct'] and not r['control_correct'] for r in g);co=sum(r['control_correct'] and not r['correct'] for r in g)
    assert len({r['game_id'] for r in g})==n and hits-ctl==mo-co
    return dict(league=league,coverage=level,strength=strength,correct=hits,graded=n,accuracy=hits/n,control_correct=ctl,matched=n,net_correct=hits-ctl,model_only_correct=mo,control_only_correct=co,direct=len(direct),fallback=n-len(direct),missing=0,direct_correct=sum(r['correct'] for r in direct),control_on_direct=sum(r['control_correct'] for r in direct),direct_brier=sum(r['direct_brier_loss'] for r in direct)/len(direct) if direct else None,wilson95=wilson(hits,n),additional_correct_for_70=max(0,(7*n+9)//10-hits))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('exact-root','seed-root','settlement-root','owner-root','official-root','supplement','output'):parser.add_argument('--'+arg,type=Path,required=True)
    a=parser.parse_args();a.output.mkdir(exist_ok=True,parents=True); decisions=[];audit=[];summaries=[];inputs={}
    for league in ('ncaam','ncaaw'):
        exact=a.exact_root/league/'exact-regrade';seed=a.seed_root/league;settlement=a.settlement_root/(league+'-settlements.csv.gz');owner=a.owner_root/(league+'.zip')
        fresh=a.official_root/league/'fixtures_refreshed.json'
        targets,training,evidence=league_inputs(league,exact,seed,settlement,owner,fresh,a.supplement)
        decisions.extend(run(league,targets,training));audit.extend(evidence)
        inputs[league]={p.name:digest(p) for p in (owner,settlement,fresh,a.supplement,seed/'total.json',seed/'validation_assets.json',exact/'regrade-receipt.json',exact/'fixtures.csv.gz',exact/'validation_rows.csv.gz')}
        for level in ('certified','observed'):
            for strength in STRENGTHS:summaries.append(report(decisions,level,strength,league))
    export(a.output/'scorecards.csv',summaries);export(a.output/'decisions.csv.gz',decisions);export(a.output/'training-clocks.csv.gz',audit)
    (a.output/'sources.json').write_text(json.dumps(dict(registration_commit=REGISTRATION,input_sha256=inputs,training_eligible={lg:sum(r['league']==lg and bool(r.get('mature_at')) for r in audit) for lg in inputs},training_evidence_gaps={lg:dict(Counter(r['reason'] for r in audit if r['league']==lg and not r.get('mature_at'))) for lg in inputs},original_receiver_sides_issued=0),indent=2)+'\n')
    print(json.dumps(summaries,indent=1))

if __name__=='__main__':main()
