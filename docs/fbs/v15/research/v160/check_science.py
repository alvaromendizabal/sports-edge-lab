"""Counterfactual chronological invariance and replay independently of outcome."""
import csv,gzip,io,json,sys,zipfile
from pathlib import Path
from collections import Counter
import v160_science as s

def main(archive,dest):
    d=Path(dest)
    with zipfile.ZipFile(archive) as z:m={k:z.read(k) for k in s.INPUTS}
    expected={p.name:p.read_bytes() for p in d.glob('V160_*') if p.name not in ('V160_QUALIFICATION.json','V160_FORWARD_FREEZE.json')};cache=d.parent/'cache'
    warm=s.products(m,cache);assert set(warm)==set(expected) and all(warm[k]==expected[k] for k in warm)
    read=lambda b:list(s.rows_csv(gzip.decompress(b)))
    rows=read(warm['V160_VALIDATION_PICKS.csv.gz']);original=[r for r in read(m['VALIDATION_PICKS.csv.gz']) if r['policy_id'] in (s.RIDGE,s.MARKET)]
    lookup={(r['policy_id'],r['target_sha256']):r for r in rows}
    for r in original:
        y=lookup[(r['policy_id'],r['target_sha256'])]
        for key in ('side','correct','control_correct','method','probability_yes'):
            assert r[key]==y[key] or key=='probability_yes' and r[key] and y[key] and abs(float(r[key])-float(y[key]))<1e-12
    assert all(not r['input_available_utc'] or s.ts(r['input_available_utc'])<=s.ts(r['cutoff_utc']) for r in rows)
    folds=json.loads(gzip.decompress(warm['V160_FOLD_RECEIPTS.json.gz']))
    for f in folds:
        assert not f['latest_admitted_utc'] or s.ts(f['latest_admitted_utc'])<s.ts(f['held_week_utc'])
        for w in f['pool']:assert not w['latest_eligible_settlement_utc'] or s.ts(w['latest_eligible_settlement_utc'])<s.ts(f['held_week_utc'])
    tlist,targets,_,_,_,_=s.extract(m); source=json.loads(m['V15_SOURCE_SCHEDULE.json'])
    allweeks=sorted({r['held_week_utc'] for r in rows});shocked=allweeks[-3]
    ft={t['game_id'] for t in targets.values() if s.iso(s.week(s.ts(t['cutoff_utc'])))==shocked};scores={}
    for g in source:
        if g['game_id'] in ft:
            g['home_score'],g['away_score']='0','101';scores[g['game_id']]=(0,101)
    settles=[json.loads(b) for b in m['settlements.jsonl'].splitlines()];changed=0
    for g in settles:
        if g['game_id'] in ft and g['settlement_status']=='verified':
            truth=s.truth_score(targets[g['target_sha256']],*scores[g['game_id']]);changed+=int(truth!=g['result']);g['result']=truth
    assert changed>0
    shock=s.products(dict(m,**{'V15_SOURCE_SCHEDULE.json':s.enc(source),'settlements.jsonl':b'\n'.join(s.enc(r) for r in settles)}),cache)
    altered=read(shock['V160_VALIDATION_PICKS.csv.gz']);ignored={'correct','control_correct','settlement_utc','result'}
    earlier=[(r,a) for r,a in zip(rows,altered,strict=True) if r['held_week_utc']<=shocked];later=[(r,a) for r,a in zip(rows,altered,strict=True) if r['held_week_utc']>shocked]
    for r,a in earlier:assert all(r[k]==a[k] for k in r.keys()-ignored)
    changed_later=sum(r['side']!=a['side'] for r,a in later);assert changed_later>0
    confirmed=dict(cold_warm_identical_outputs=len(warm),incumbent_and_control_predictions_verified=len(original),held_fold_fingerprints=len(folds),held_predictions_with_clock_checks=len(rows),perturbed_week_utc=shocked,perturbed_game_scores=len(scores),perturbed_native_settlements_changed=changed,predictions_unchanged_through_perturbed_held_week=len(earlier),later_predicted_sides_changed=changed_later,score_first_publication='Public final scores are reconstructed. Each earlier score has a native confirmation and conservative seven-day lag. Source snapshot does not establish the exact first publication time of every box score.',qualification='bounded local actual-return replay; challenger forecasts sealed before joining settlement')
    (d/'V160_QUALIFICATION.json').write_bytes(s.enc(confirmed));print(json.dumps(confirmed))
if __name__=='__main__':main(*sys.argv[1:])
