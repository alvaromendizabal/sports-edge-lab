"""Replay the frozen NCAA feature-arm comparison on authenticated 2026–27 inputs.

The default reads the original Parquet from the verified prediction ZIP. --arrays
accepts the verified NumPy conversion of those identical three columns.
"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np

REGISTRATION = '9088337de87a56ee067f0cae410398a3711573ae'
SOURCE = {
    'ncaam': {
        'pack': '18f0b114ed4ac871b5017da5feba990023f4814d2de89bd36e448cdb1330413e',
        'receipt': '9245e7898354ccec4ab67b261d2e5383c10019c667d87ccba0d57571a5587011',
        'arrays': '6d12920b039388abd96a3b5aeb564be59e26f62e5c9a82a7146e475fcfcbec55',
    },
    'ncaaw': {
        'pack': '87c13632fb9ac65bca8ab36759dca430b09e0fdcccdb4ab9068467643c4af2c0',
        'receipt': '9b53cb4bd6a9eee73ad2de5931adc0e277eb2df7297e25d56ba838a91c37eba9',
        'arrays': '21b62d3e2fbebb1517f48320e1bed2a4aede8a5fa18a0dd9616c65c9f4101477',
    },
}
MATCH = ('track','family','target','training_seasons','history_window','parameter_variant')
SCOPES = [('winner','verified'),('winner','provider_observed'),('spread','certified'),
          ('spread','observed'),('spread','provider_observed'),('total','certified'),
          ('total','observed'),('total','provider_observed')]
DECISION_COLS = ['target_row','pair','feature_positive','baseline_positive']
TARGET_COLS = ['target_row','game_id','market','evidence','ticker','cutoff_utc','threshold',
               'positive_side','settlement','kalshi_control','source_target_index']

def sha(data):
    return hashlib.sha256(data).hexdigest()

def micros(clock):
    value = datetime.fromisoformat(clock.replace('Z','+00:00'))
    if value.utcoffset() is None:
        raise ValueError('Unzoned forecast or cutoff')
    duration = value - datetime(1970,1,1,tzinfo=timezone.utc)
    return (duration.days*86400+duration.seconds)*1000000+duration.microseconds

def signed_rows(z, league, receipt, name):
    key = 'science/'+name+'.csv.gz'
    raw = z.read(league+'/'+key)
    pin = receipt['members'][key]
    assert sha(raw)==pin['sha256'] and len(raw)==pin['bytes']
    return list(csv.DictReader(io.StringIO(gzip.decompress(raw).decode())))

def write_rows(dest, rows, columns=None):
    columns = columns or list(rows[0])
    output = io.StringIO(newline='')
    writer = csv.DictWriter(output,fieldnames=columns,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    dest.write_bytes(gzip.compress(output.getvalue().encode(),compresslevel=9,mtime=0))

def data_inputs(league, pack, signed, arrays):
    pins=SOURCE[league]
    raw=pack.read_bytes()
    assert sha(raw)==pins['pack']
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        meta=json.loads(z.read('index.json'))
        assert meta['league']==league
        if arrays:
            raw=arrays.read_bytes()
            assert sha(raw)==pins['arrays']
            with np.load(io.BytesIO(raw),allow_pickle=False) as arr:
                cols={k:arr[k] for k in ('model','event','prediction')}
        else:
            import pyarrow.parquet as pq
            tab=pq.read_table(io.BytesIO(z.read('predictions.parquet')),columns=['model','event','prediction'])
            cols={k:tab[k].to_numpy() for k in tab.column_names}
    nmodel, nevent = len(meta['models']),len(meta['events'])
    mi,ei,values=(cols[k] for k in ('model','event','prediction'))
    assert len(mi)==len(ei)==len(values)==meta['rows']
    assert min(mi)>=0 and max(mi)<nmodel and min(ei)>=0 and max(ei)<nevent
    assert len(np.unique(mi.astype(np.int64)*nevent+ei))==len(mi)
    predicted=np.full((nmodel,nevent+1),np.nan)
    predicted[mi,ei]=values
    with zipfile.ZipFile(signed) as z:
        rec_raw=z.read(league+'/owner-receipt.json')
        assert sha(rec_raw)==pins['receipt']
        receipt=json.loads(rec_raw)
        assert receipt['league']==league
        targets=signed_rows(z,league,receipt,'archive_target_coverage')
        grades=signed_rows(z,league,receipt,'archive_model_scorecards')
    return meta,predicted,targets,grades,receipt

def paired_models(models):
    def key(m):
        return tuple(json.dumps(m.get(n),sort_keys=True) for n in MATCH)
    core=defaultdict(list)
    for i,m in enumerate(models):
        if m.get('feature_arm')=='core_all_sources':
            core[key(m)].append(i)
    result=[]
    for i,m in enumerate(models):
        if m.get('target') not in ('margin','win','total') or not m.get('feature_arm') or m['feature_arm']=='core_all_sources':
            continue
        pool=core[key(m)]
        if not pool:
            raise ValueError('No registered core edition for '+m['prediction_sha256'])
        clock=micros(m['committed_at'])
        partner=min(pool,key=lambda j:(abs(micros(models[j]['committed_at'])-clock),models[j]['prediction_sha256']))
        result.append((i,partner,len(pool)))
    return sorted(result,key=lambda entry:models[entry[0]]['prediction_sha256'])

def run(league, pack, signed, out, arrays=None):
    meta,values,targets,grades,receipt=data_inputs(league,pack,signed,arrays)
    models=meta['models']
    assert all(r['gid'].startswith(league+':') for r in targets)
    card={(r['object'],r['market'],r['coverage']):r for r in grades}
    byscope=defaultdict(list)
    for i,r in enumerate(targets):
        byscope[r['m'],r['level']].append((i,r))
    pairs=paired_models(models)
    registry=[]
    for k,(i,j,editions) in enumerate(pairs):
        a,b=models[i],models[j]
        registry.append(dict(pair=k,feature_arm=a['feature_arm'],track=a['track'],family=a['family'],
            model_target=a['target'],training_seasons=json.dumps(a['training_seasons']),history_window=a['history_window'],
            parameter_variant=a['parameter_variant'],feature_recipe=a['recipe_id'],baseline_recipe=b['recipe_id'],
            feature_prediction_sha256=a['prediction_sha256'],baseline_prediction_sha256=b['prediction_sha256'],
            feature_committed_at_utc=a['committed_at'],baseline_committed_at_utc=b['committed_at'],
            absolute_commit_difference_microseconds=abs(micros(a['committed_at'])-micros(b['committed_at'])),
            baseline_candidates=editions))
    cells=[]; decisions=[]; supported_targets={}; checks=0
    for market,evidence in SCOPES:
        population=byscope[market,evidence]
        rows=[r for _,r in population]
        ids=np.array([int(r['event_index']) for r in rows])
        assert (ids>=-1).all() and (ids<len(meta['events'])).all()
        clocks=np.array([micros(r['cutoff']) for r in rows])
        actual=np.array([r['actual']==r['positive'] for r in rows])
        control=np.array([r['control']==r['positive'] for r in rows])
        has_control=np.array([bool(r['control']) for r in rows])
        threshold=np.array([float(r['threshold']) for r in rows])
        home_yes=np.array([r['home_yes']=='True' for r in rows])
        ballots={}
        def ballot(i):
            nonlocal checks
            if i in ballots:
                return ballots[i]
            m=models[i]
            raw=values[i,ids]
            valid=np.isfinite(raw)&(ids>=0)&(micros(m['committed_at'])<clocks)&has_control
            if m['target']=='win':
                valid&=(raw>=0)&(raw<=1);pred=raw<=0.5
            elif market=='winner':
                pred=raw<=0
            elif market=='spread':
                pred=np.where(home_yes,-raw,raw)>threshold
            else:
                pred=raw>threshold
            signed_card=card[m['prediction_sha256'],market,evidence]
            observed=(int(valid.sum()),int(((pred==actual)&valid).sum()),int(((control==actual)&valid).sum()))
            recorded=tuple(int(signed_card[c]) for c in ('direct_matched','direct_matched_model','direct_matched_control'))
            if observed!=recorded:
                raise ValueError('Single-object direct control mismatch '+str((league,market,evidence,m['prediction_sha256'],observed,recorded)))
            ballots[i]=(valid,pred);checks+=1
            return ballots[i]
        for index,(i,j,_) in enumerate(pairs):
            kind=models[i]['target']
            if (market=='winner' and kind not in ('win','margin')) or (market=='spread' and kind!='margin') or (market=='total' and kind!='total'):
                continue
            af,ap=ballot(i);bf,bp=ballot(j)
            joint=af&bf
            ar=ap==actual;br=bp==actual;kr=control==actual
            count=lambda mask:int((mask&joint).sum())
            n=int(joint.sum())
            cells.append(dict(pair=index,market=market,evidence=evidence,direct_both=n,
                feature_correct=count(ar),baseline_correct=count(br),kalshi_correct=count(kr),
                feature_only=count(ar&~br),baseline_only=count(br&~ar),
                feature_only_vs_kalshi=count(ar&~kr),kalshi_only_vs_feature=count(kr&~ar),
                baseline_only_vs_kalshi=count(br&~kr),kalshi_only_vs_baseline=count(kr&~br),
                feature_with_control=int(af.sum()),baseline_with_control=int(bf.sum()),
                disposition='matched both direct' if n else 'no common direct before cutoff with settled control'))
            for ix in np.flatnonzero(joint):
                pos,r=population[ix]
                token=r['ticker'] or (r['gid']+'|winner' if market=='winner' else '')
                assert token
                supported_targets[pos]=dict(target_row=pos,game_id=r['gid'],market=market,evidence=evidence,ticker=token,
                    cutoff_utc=r['cutoff'],threshold=r['threshold'],positive_side=r['positive'],settlement=r['actual'],
                    kalshi_control=r['control'],source_target_index=r['event_index'])
                decisions.append(dict(target_row=pos,pair=index,feature_positive=int(ap[ix]),baseline_positive=int(bp[ix])))
    out.mkdir(parents=True,exist_ok=True)
    for name,rows,columns in [('pair-registry',registry,None),('scorecards',cells,None),('decisions',decisions,DECISION_COLS),
                              ('targets',[v for _,v in sorted(supported_targets.items())],TARGET_COLS)]:
        write_rows(out/(league+'-'+name+'.csv.gz'),rows,columns)
    support=[c for c in cells if c['direct_both']]
    return dict(league=league,registered_commit=REGISTRATION,receipt_sha256=SOURCE[league]['receipt'],
                owner_run=receipt['run_id'],owner_archive_sha256=receipt['archive_sha256'],
                prediction_pack_sha256=SOURCE[league]['pack'],pairs=len(pairs),feature_arms=len({r['feature_arm'] for r in registry}),
                commit_mismatch_pairs=sum(bool(r['absolute_commit_difference_microseconds']) for r in registry),
                cells=len(cells),supported_cells=len(support),zero_support_cells=len(cells)-len(support),
                direct_game_appearances=len(decisions),unique_games=len({r['game_id'] for r in supported_targets.values()}),
                distinct_game_market_evidence_rows=len(supported_targets),reconciled_individual_scorecards=checks,
                feature_higher=sum(c['feature_correct']>c['baseline_correct'] for c in support),
                tied=sum(c['feature_correct']==c['baseline_correct'] for c in support),
                feature_lower=sum(c['feature_correct']<c['baseline_correct'] for c in support))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--league',choices=tuple(SOURCE),required=True)
    p.add_argument('--predictions',type=Path,required=True)
    p.add_argument('--signed-science',type=Path,required=True)
    p.add_argument('--arrays',type=Path)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    report=run(args.league,args.predictions,args.signed_science,args.out,args.arrays)
    (args.out/(args.league+'-summary.json')).write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print(json.dumps(report),flush=True)
