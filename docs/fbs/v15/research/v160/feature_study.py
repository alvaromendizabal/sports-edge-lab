"""Paired validation of frozen annual ridge feature ablations, with shared target proofs."""
import gzip
import io
import json
import zipfile
from collections import Counter,defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from v160_science import sha,enc,ts,exact_mcnemar,wilson,rows_csv,csv_bytes,MARKET
PIN='1904b5b842414c99b53c0656880212ed19ee53ae4aacef6cf1074dc4f3b38b1c'

def decompose(m,up,prevzip,registered):
    if sha(registered)!=PIN:raise ValueError('Unregistered paired feature test')
    spec=json.loads(registered);prefix=spec['policy_prefix'];pairs=spec['arms']
    raw=prevzip.read('evidence/ablation_predictions.jsonl.gz');regb=up['BOUNDED_ABLATION_REGISTRY.json'];reg=json.loads(regb)
    if sha(raw)!=reg['combined_tape_sha256'] or json.loads(prevzip.read('evidence/ablation_registry.json'))!=reg:raise ValueError('Unverified feature tape')
    fits={(r['policy_id'],str(r['season'])):r for r in reg['training_receipts']};tgts=[json.loads(b) for b in m['targets.jsonl'].splitlines()];targets=[t for t in tgts if t['status']=='selected' and t['kind'] in ('winner','spread')]
    for season in ('2024','2025','2026'):
        for k,left,right in pairs:
            a,b=fits[prefix+left,season],fits[prefix+right,season]
            assert all(a[key]==b[key] for key in ['seed','alpha','input_sha256','train_id_sha256','training_first_season','training_last_season','n_train','target_season_earliest_grid_cut','training_info_cutoff_utc','unpenalized_intercept'])
            assert int(a['training_last_season'])<int(season) and ts(a['training_info_cutoff_utc'])<ts(a['target_season_earliest_grid_cut'])
            assert set(a['cols'])<set(b['cols']) and a['fitted_pipeline_sha256']!=b['fitted_pipeline_sha256']
    gfit={};source_counts=Counter();identities=[]
    for b in gzip.decompress(raw).splitlines():
        r=json.loads(b);s=str(r['season']);p=r['policy_id'];f=fits.get((p,s))
        if not f:continue
        assert r['model_sha']==f['fitted_pipeline_sha256'] and r['recipe']==f['fingerprint'] and ts(r['train_cut'])==ts(f['training_info_cutoff_utc'])
        assert (r['game_id'],p) not in gfit;gfit[r['game_id'],p]=r;source_counts[(p,s)]+=1
    for f in fits.values():identities.append({k:f[k] for k in ['policy_id','season','cols','train_id_sha256','training_info_cutoff_utc','training_last_season','fitted_pipeline_sha256','input_sha256','fingerprint','implementation_sha256','seed','alpha']})
    held=[]; checks={}
    for t in targets:
        for family,left,right in pairs:
            h=t['target_sha256'];gid=str(t['game_id']);preds=[];fitsh=[];methods=[];clock=None
            for arm in (left,right):
                p=prefix+arm;r=gfit.get((gid,p));fitsh.append(r['model_sha'] if r else None)
                if r and str(r['season'])==str(t['season']) and (r['home'],r['away'])==(t['home'],t['away']) and max(ts(r['input_available_utc']),ts(r.get('grid_cut_utc',r['input_available_utc'])),ts(r['train_cut']))<=ts(t['cutoff_utc']):
                    margin=Fraction(str(r['margin']))*(1 if t['home']==t['yes_team'] else -1);v=margin+Fraction(t['yes_handicap']) if t['kind']=='spread' else margin
                    yes=v>=0 if t.get('predicate') in ('ge','gte','greater_or_equal') else v>0;side='YES' if yes else 'NO';method='direct';clock=r['input_available_utc']
                else:
                    side=t['control_side'] or ('YES' if t['yes_team']==t['home'] else 'NO') if t['kind']=='winner' else t['control_side'];method='fallback' if side else 'missing'
                preds.append(side);methods.append(method);checks[(h,p)]=(side,method)
            held.append(dict(target_sha256=h,game_id=gid,ticker=t['ticker'],season=str(t['season']),kind=t['kind'],evidence_level=t['evidence_level'],family=family,baseline=prefix+left,alternative=prefix+right,side0=preds[0],side1=preds[1],method0=methods[0],method1=methods[1],fit0=fitsh[0],fit1=fitsh[1],cutoff_utc=t['cutoff_utc'],input_available_utc=clock,control=t['control_side']))
    seal=sha(enc(held));settled={s['target_sha256']:s for b in m['settlements.jsonl'].splitlines() if (s:=json.loads(b))['settlement_status']=='verified'};bins=defaultdict(list)
    for r in held:
        h=r['target_sha256'];st=settled.get(h);r['actual']=st['result'] if st else None;bins[r['season'],r['kind'],r['evidence_level'],r['family']].append(r)
    # Independently verify the candidate decisions against the owner return, while preserving missing issues.
    matched_old=0;disagreed=defaultdict(int)
    with gzip.GzipFile(fileobj=io.BytesIO(m['VALIDATION_PICKS.csv.gz'])) as z:
        import csv
        for r in csv.DictReader(io.TextIOWrapper(z)):
            key=(r['target_sha256'],r['policy_id'])
            if key in checks:
                if checks[key]!=(r['side'] or None,r['method']):disagreed[(r['policy_id'],r['method'])]+=1
                else:matched_old+=1
    if disagreed:raise ValueError('Validation differed from official feature tape: '+str(disagreed))
    metrics=[]
    for s in ('2024','2025','2026'):
        for k,l in [('winner','established'),('spread','certified'),('spread','observed')]:
            for fam,left,right in pairs:
                rows=bins[s,k,l,fam];ss=[r for r in rows if r['actual'] and r['side0'] and r['side1']];n=len(ss)
                ac=sum(r['side0']==r['actual'] for r in ss);bc=sum(r['side1']==r['actual'] for r in ss);both=sum(r['actual']==r['side0']==r['side1'] for r in ss);aonly=ac-both;bonly=bc-both
                market=[r for r in ss if r['control']];mw=sum(r['actual']==r['control'] for r in market);sw=sum(r['actual']==r['side1'] for r in market);bm=sum(r['actual']==r['side1']==r['control'] for r in market);lo,hi=wilson(bc,n)
                metrics.append(dict(season=s,kind=k,evidence_level=l,feature=fam,paired_lineage='same implementation digest' if fits[prefix+left,s]['implementation_sha256']==fits[prefix+right,s]['implementation_sha256'] else 'extension implementation and original differ; matched estimator, alpha, seeds, inputs and training IDs verified; independent transform-code equivalence unverified',baseline=left,with_feature=right,eligible=len(rows),paired_graded=n,baseline_correct=ac,baseline_wrong=n-ac,with_correct=bc,with_wrong=n-bc,with_accuracy=bc/n if n else None,with_wilson_low=lo,with_wilson_high=hi,with_direct=sum(r['method1']=='direct' for r in ss),with_fallback=sum(r['method1']=='fallback' for r in ss),missing=sum(r['actual'] and not (r['side0'] and r['side1']) or 0 for r in rows),with_only_correct=bonly,baseline_only_correct=aonly,net_added=bc-ac,mcnemar=exact_mcnemar(aonly,bonly) if n else None,matched_market_n=len(market),with_correct_vs_market=sw,market_correct=mw,model_only_vs_market=sw-bm,market_only=mw-bm,common_direct=sum(r['method0']==r['method1']=='direct' for r in ss),additional_for_70=max(0,(7*n+9)//10-bc) if n else None))
    ref=json.loads(up['REGISTERED_FEATURE_ABLATIONS.json'])
    inventories=[dict(family=p['name'],earlier_specification=p['input_spec'],retained_matching_columns=p['reference_input_features_observed'],source='REGISTERED_FEATURE_ABLATIONS.json',current_finding=('reconstructed paired later fit' if p['id'] in ['v14_ablate_common_opponents','v14_ablate_venue'] else 'opponent-adjusted graph path verified; separate conference interaction unavailable' if p['id']=='v14_ablate_opponent_conference' else 'no time-bound fold-ready feature in inherited fit or score-tape manifest')) for p in ref['pairs']]
    inventory_info=dict(feature_inventory=inventories,annual_fits=identities,registered_sha256=PIN,saved_tape_sha256=sha(raw),saved_feature_registry_sha256=sha(regb),targets_sha256=sha(m['targets.jsonl']),settlement_sha256=sha(m['settlements.jsonl']),outcome_free_paired_decisions_sha256=seal,withheld_decisions=len(held),previously_sealed_prediction_matches=matched_old,compared_feature_families=4,newly_trained_models=0,diagnostics=json.loads(m['SCIENCE_RECEIPT.json'])['diagnostics'])
    return {'V160_FEATURE_ABLATIONS.csv':csv_bytes(metrics),'V160_FEATURE_LINEAGE.json':enc(inventory_info),'V160_FEATURE_REGISTRATION.json':registered}
if __name__=='__main__':
    import sys
    live,prior,pyz,out=sys.argv[1:];dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(live) as a,zipfile.ZipFile(prior) as b,zipfile.ZipFile(pyz) as c:
        m={k:a.read(k) for k in ['targets.jsonl','settlements.jsonl','VALIDATION_PICKS.csv.gz','SCIENCE_RECEIPT.json']};up={k:b.read(k) for k in ['BOUNDED_ABLATION_REGISTRY.json','REGISTERED_FEATURE_ABLATIONS.json']}
        actual_sha=sha(Path(pyz).read_bytes());assert actual_sha==json.loads(m['SCIENCE_RECEIPT.json'])['inherited_pyz_sha256']
        products=decompose(m,up,c,Path(__file__).with_name('feature_registration.json').read_bytes())
    for k,v in products.items():(dest/k).write_bytes(v)
    print([(k,len(v)) for k,v in products.items()])
