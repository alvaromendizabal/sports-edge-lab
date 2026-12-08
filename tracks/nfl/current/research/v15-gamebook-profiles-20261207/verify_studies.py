"""Independently reconstruct matched scorecards and challenge the final held week."""
import argparse
import csv
import gzip
import hashlib
import json
import tempfile
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from replay_all import HERE, replay, restore_public

STUDIES = ('drive-profile', 'agreement', 'calibration', 'diagnostic')
GRADED = {'provider-observed matched grade', 'verified native exact grade', 'verified native earlier grade'}

def records(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', newline='') as stream:
        return list(csv.DictReader(stream))

def timestamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))

def require(value, label):
    if not value:
        raise ValueError(label)

def recount(public, results):
    ledger = {(r['game_id'], r['market'], r['ticker']): r for r in records(public / 'asof-t15-ledger.csv') if r['season']=='2026' and r['status'] in GRADED}
    require(len(ledger)==578, '2026 target population differs')
    checked = Counter()
    for study in STUDIES:
        groups = defaultdict(Counter)
        unique = set()
        receipt = json.loads((results / (study+'-receipt.json')).read_text())
        for name, expected in receipt['outputs'].items():
            require(hashlib.sha256((results / name).read_bytes()).hexdigest()==expected, name)
        for row in records(results / (study+'-held.csv.gz')):
            gid, market, ticker = (row[k] for k in ('game_id', 'market', 'ticker'))
            native = ledger[gid, market, ticker]
            control = 'YES' if Fraction(native['yes_gross']) < Fraction(native['no_gross']) else 'NO'
            require((row['control'], row['result'])==(control, native['settled_native_side']), 'Signed result or control differs')
            require(timestamp(row['quote_utc'])==timestamp(native['provider_snapshot_utc'])<=timestamp(row['cutoff_utc'])<timestamp(native['settlement_utc']), 'Quote timing differs')
            require(timestamp(row['freeze_utc'])<=timestamp(row['cutoff_utc']), 'Late decision')
            if row.get('source_clock'):
                require(timestamp(row['source_clock'])<timestamp(row['freeze_utc']), 'Late source')
            if 'original_issue_utc' in row:
                require(row['original_issue_utc']==native['original_side_issue_utc'], 'Original issue differs')
            populations = ['observed']
            if native['native_exact_eligible']=='True':
                populations.append('native exact')
            if native['native_marketwide_certified']=='True':
                populations.append('certified')
            if 'population' in row:
                require(row['population'] in populations, 'Cohort membership differs')
                populations=[row['population']]
            policy=row.get('comparison', row.get('setting'))
            choice=row.get('pick', row.get('side'))
            model_hit, market_hit=(v==row['result'] for v in (choice, control))
            for population in populations:
                group=(market,population,policy)
                item=group+(gid,)
                require(item not in unique, 'Duplicate held grade')
                unique.add(item)
                groups[group].update(graded=1,correct=int(model_hit),matched_kalshi_correct=int(market_hit),
                                     model_only=int(model_hit and not market_hit),control_only=int(market_hit and not model_hit))
            checked['signed_held_decisions']+=1
        scores = records(results / (study+'-scores.csv'))
        require(len(scores)==len(groups), 'Missing summary row')
        for row in scores:
            key=row['market'],row['population'],row.get('comparison',row.get('setting'))
            require(all(int(row[k])==v for k,v in groups[key].items()), 'Summary differs '+str(key))
            checked['reconstructed_scorecards']+=1
        for row in records(results / (study+'-freezes.csv')):
            earlier=next((v for k,v in row.items() if k in ('last_prior_settlement_utc','latest_prior_settlement_utc','latest_earlier_settlement') and v), None)
            require(not earlier or timestamp(earlier)<timestamp(row['freeze_utc']), 'Settlement leakage')
            checked['weekly_freezes']+=1
    for r in records(results/'agreement-settings.csv.gz'):
        require(int(r['correct'])-int(r['matched_kalshi_correct'])==int(r['model_only'])-int(r['control_only']), 'Paired counts disagree')
        checked['additional_setting_scorecards']+=1
    return dict(checked)

def causal_projection(path):
    rows = records(path)
    return sorted(tuple(r.get(k,'') for k in ('game_id','market','ticker','population','role','setting','used_setting','p_yes','pick','side','comparison','quote_utc','freeze_utc'))
                  for r in rows if not r.get('comparison','').startswith('Best'))

def perturb(owner, public, results, alt):
    path=public/'asof-t15-ledger.csv'
    rows=records(path)
    last=max(int(r['week']) for r in rows if r['season']=='2026' and r['status'] in GRADED)
    changed=0
    for row in rows:
        if row['season']=='2026' and int(row['week'])==last and row['status'] in GRADED:
            row['settled_native_side']='NO' if row['settled_native_side']=='YES' else 'YES'
            row['model_correct']=str(int(row['model_side']==row['settled_native_side']))
            row['control_correct']=str(int(row['control_side']==row['settled_native_side']))
            changed+=1
    with path.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    replay(owner, public, alt)
    compared=0
    for study in STUDIES:
        name=study+'-freezes.csv'
        require(records(results/name)==records(alt/name), 'Held labels changed a weekly freeze')
        name=study+'-held.csv.gz'
        base=causal_projection(results/name)
        require(base==causal_projection(alt/name), 'Held labels changed an issued side or probability')
        compared+=len(base)
    return {'changed_final_week_labels':changed,'final_week':last,'unchanged_forecast_records':compared}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results',type=Path,default=HERE/'results')
    parser.add_argument('--owner',type=Path,help='Also rerun with all final-week labels reversed')
    parser.add_argument('--receipt',type=Path)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp);public=restore_public(folder/'public')
        checks=recount(public,args.results)
        if args.owner:
            checks.update(perturb(args.owner,public,args.results,folder/'altered'))
    output=json.dumps(checks,indent=2,sort_keys=True)+'\n'
    if args.receipt:
        args.receipt.write_text(output)
    print(output,end='')

if __name__=='__main__':
    main()
