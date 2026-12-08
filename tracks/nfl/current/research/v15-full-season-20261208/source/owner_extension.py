"""Reconcile registered held decisions with this invocation's actual same-contract NFL ledger."""
import csv
from collections import Counter
from datetime import datetime
import gzip
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile

from t15_support import atomic, digest


def clock(value):
    at = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if at.tzinfo is None:
        raise ValueError('Timezone missing from contract timestamp')
    return at


def table(path):
    with path.open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def csv_bytes(rows, fields):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def checked_assets(bundle, cache):
    raw = bundle.read('owner-extension-studies.zip')
    root = cache / 'owner-extension-inputs' / digest(raw)
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for name in archive.namelist():
            target = root / name
            if Path(name).is_absolute() or '..' in Path(name).parts or '\\' in name:
                raise ValueError('Invalid registered input member')
            data = archive.read(name)
            if not target.exists() or digest(target.read_bytes()) != digest(data):
                atomic(target, data)
    return root


def run_registered(name, command, asset_root, work, budget, guard):
    registration = asset_root / name
    inputs = [(p.relative_to(registration).as_posix(), digest(p.read_bytes()))
              for p in sorted(registration.rglob('*')) if p.is_file()]
    key = digest(json.dumps(inputs).encode())
    dest = work / name / key
    proof = dest / 'checksums.json'
    if proof.is_file():
        hashes = json.loads(proof.read_bytes())
        if all((dest / p).is_file() and digest((dest / p).read_bytes()) == h for p,h in hashes.items()):
            return dest, True
    guard()
    dest.mkdir(parents=True, exist_ok=True)
    environment = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', NUMEXPR_NUM_THREADS='1')
    args = [x.replace('{out}', str(dest)).replace('{src}', str(registration)) for x in command]
    with (dest / 'execution.log').open('w') as logfile:
        proc = subprocess.run([sys.executable,'-u',*args], cwd=registration, env=environment,
            timeout=max(1,budget.snapshot()['remaining_seconds']-10), stdout=logfile, stderr=subprocess.STDOUT)
    if proc.returncode:
        raise RuntimeError(f'Registered program {name} exited {proc.returncode}: '+(dest/'execution.log').read_text()[-450:])
    hashes = {p.relative_to(dest).as_posix():digest(p.read_bytes()) for p in sorted(dest.rglob('*'))
              if p.is_file() and p != proof}
    atomic(proof, json.dumps(hashes, sort_keys=True).encode())
    return dest, False


def held_row(program, row):
    numeric = lambda v: {'1':'YES', '0':'NO'}.get(v, v)
    if program == 'committee':
        return row['rule'], row['game'], row['market'], row['ticker'], numeric(row['pick']), numeric(row['control']), numeric(row['actual']), row['quote'], ('observed','exact','certified')
    if program == 'mandatory':
        return row['timing']+' / '+row['method'], row['game'], row['market'], row['ticker'], row['pick'], row['control'], row['result'], row['quote_utc'], (row['population'],)
    if program == 'phase':
        return row['policy'], row['game'], row['market'], row['ticker'], row['side'], row['control'], row['result'], row['quote_utc'], ('observed','exact','certified')
    if program == 'transfer':
        return row['arm'], row['game'], row['market'], row['ticker'], row['side'], row['control'], row['result'], row['quote_utc'], ('observed','exact','certified')
    raise ValueError('Missing registered reader for '+program)


def run(bundle, public, cache, budget, guard, progress):
    assets = checked_assets(bundle,cache)
    registrations = json.loads((assets / 'programs.json').read_bytes())
    signed = table(public / 'asof-t15-ledger.csv')
    latest = {(r['game_id'],r['market']):r for r in signed if r['season']=='2026'}
    if len(latest) != sum(r['season']=='2026' for r in signed):
        raise ValueError('Duplicate current ledger fixture and market')
    counts = Counter()
    rows, exceptions, runs = [],[],[]
    output=public/'registered-continuation'
    output.mkdir(exist_ok=True)
    for i,spec in enumerate(registrations,1):
        guard()
        name=spec['id']
        dest,reused=run_registered(name,spec['command'],assets,cache/'owner-extension-work',budget,guard)
        run={'study':name, 'cached_results_reused':reused, 'output_sha256':digest((dest/'checksums.json').read_bytes())}
        if spec.get('reader')=='own':
            # The native-receiver replay has a strict label/cutoff binding function of its own.
            program=assets/name
            check=subprocess.run([sys.executable,str(program/'verify_live.py'),str(program/'evidence.json.gz'),str(public/'asof-t15-ledger.csv')],
                capture_output=True,text=True,check=True,timeout=max(1,budget.snapshot()['remaining_seconds']-10))
            report=json.loads(check.stdout)
            atomic(output/'prior-year-custody.json',json.dumps(report,sort_keys=True).encode())
            run['matched_replay']=report
            if report['same_study_inputs']:
                for path in sorted(dest.glob('*.csv')):
                    if path.name in ('scorecards.csv','weekly-locks.csv'):
                        atomic(output/('prior-year-'+path.name),path.read_bytes())
            run['current_scorecards_published']=report['same_study_inputs']
        else:
            unique=set()
            for record in table(dest/spec['held']):
                arm,g,m,t,model,control,actual,q,pops=held_row(name,record)
                if any(s not in ('YES','NO') for s in (model,control,actual)):
                    raise ValueError('Nonbinary registered outcome')
                r=latest.get((g,m))
                if (not r or r['ticker']!=t or r['control_side']!=control or r['settled_native_side']!=actual
                    or not r['provider_snapshot_utc'] or clock(q)!=clock(r['provider_snapshot_utc'])
                    or clock(q)>clock(r['cutoff_utc']) or not r['settlement_utc'] or clock(r['settlement_utc'])<=clock(r['cutoff_utc'])):
                    exceptions.append({'study':name,'policy':arm,'game_id':g,'market':m,'source_ticker':t,'reason':'Current signed contract, quote clock, control or settlement differs'})
                    continue
                eligible={'observed':True,'exact':r['native_exact_eligible']=='True' and clock(q)==clock(r['cutoff_utc']),
                          'certified':r['native_marketwide_certified']=='True' and clock(q)==clock(r['cutoff_utc'])}
                for population in pops:
                    if not eligible.get(population):continue
                    key=(name,arm,population,g,m)
                    if key in unique: raise ValueError('Duplicate held-policy decision')
                    unique.add(key)
                    for flag in ('graded','correct','control_correct'):
                        counts[name,arm,population,m,flag]+=int(flag=='graded' or (model if flag=='correct' else control)==actual)
            run['matched_game_policy_population_rows']=len(unique)
        runs.append(run)
        progress('Registered continuation studies',i,len(registrations))
    for study,arm,pop,m,flag in sorted(counts):
        if flag=='graded':
            rows.append(dict(study=study,policy=arm,population=pop,market=m,graded=counts[study,arm,pop,m,flag],
                correct=counts[study,arm,pop,m,'correct'],matched_control_correct=counts[study,arm,pop,m,'control_correct']))
    atomic(output/'validation.csv',csv_bytes(rows,['study','policy','population','market','graded','correct','matched_control_correct']))
    atomic(output/'exceptions.csv',csv_bytes(exceptions,['study','policy','game_id','market','source_ticker','reason']))
    report={'current_ledger_sha256':digest((public/'asof-t15-ledger.csv').read_bytes()),'studies':runs,
        'verified_candidate_scorecards':len(rows),'changed_contract_records_excluded':len(exceptions),
        'frozen_2026_ledger_fixture_markets':len(latest),'validation_only':True,'holdout_independent_forward':False}
    atomic(output/'receipt.json',json.dumps(report,sort_keys=True).encode())
    return report
