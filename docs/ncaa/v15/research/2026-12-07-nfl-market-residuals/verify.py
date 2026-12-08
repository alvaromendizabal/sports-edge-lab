"""Reconstruct all registered scores, authority clocks and the winning weekly choices from published bits."""
import csv,gzip,hashlib,json
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
import numpy as np
from replay import TEAM,POINT,PRIMARY,GATES,clock,read

def check(root):
    files=list(root.glob('*.npz'))
    manifest=read(root/'held-contracts.csv.gz');gaps=read(root/'missing.csv.gz');cards=read(root/'scorecards.csv');locks=read(root/'weekly-freezes.csv')
    key=lambda r:(r['league'],r['market'],r['evidence'])
    unique=lambda r:(*key(r),r['game_id'])
    assert len({unique(r) for r in gaps+manifest})==len(gaps)+len(manifest)
    by=defaultdict(list)
    for r in manifest:by[key(r)].append(r)
    score={(key(r),r['family'],r['policy']):r for r in cards}
    count=0; applications=0;checked=0
    for file in sorted(files):
        scope=tuple(file.stem.split('-'));rows=by[scope];d=np.load(file,allow_pickle=False);n=int(d['width'])
        unpack=lambda packed:np.unpackbits(packed,axis=-1)[...,:n].astype(bool)
        assert n==len(rows); assert n+sum(key(r)==scope for r in gaps)==(2014 if scope[0]=='ncaam' else 1963)
        actual=d['actual'];market=d['kalshi'];assert np.array_equal(actual,[r['actual']==r['positive'] for r in rows]);assert np.array_equal(market,[r['kalshi']==r['positive'] for r in rows])
        assert all(int(r['row'])==i and clock(r['quote_utc'])<=clock(r['cutoff_utc']) for i,r in enumerate(rows))
        votes=unpack(d['archive_positive']);valid=unpack(d['archive_direct']);commits=d['archive_commit_epoch']
        for i,(source,t) in enumerate(zip(d['archive_shas'],commits)):
            times=d['family_latest_input_epoch'] if source.decode()=='registered_fbs_family_vote' else np.full(n,t)
            assert (times[valid[i]]<d['cutoff'][valid[i]]).all()
        gate=d['confidence'];fc=d['confidence_correct'];dif=d['confidence_disagreements'];direct=d['confidence_direct']
        earlier={fr:(d['freeze']<fr)&(d['settlement']<fr) for fr in set(d['freeze'])}
        weekly_choices={fr:[] for fr in earlier}
        for i,opt in enumerate(['market','curve','stack16']):
            fb=unpack(d['fallback_'+opt]);support=unpack(d['support_'+opt])
            for k,lim in enumerate(d['gates']):
                used=valid&(gate<=lim);pred=np.where(used,votes,fb)
                assert np.array_equal((pred==actual).sum(axis=1),fc[i,k])
                assert np.array_equal((pred!=market).sum(axis=1),dif[i,k])
                assert np.array_equal((used|support).sum(axis=1),direct[i,k])
                count+=len(pred);applications+=pred.size
                for fr,seen in earlier.items():
                    if seen.sum()<32:continue
                    hits=(pred[:,seen]==actual[seen]).sum(1);ch=(pred[:,seen]!=market[seen]).sum(1);idx=int(np.where(hits==hits.max(),ch,65535).argmin())
                    weekly_choices[fr].append((-int(hits[idx]),int(ch[idx]),i,k,idx))
        for r in locks:
            if key(r)!=scope or r['family']!='confidence':continue
            fr=clock(r['freeze_utc']);q=weekly_choices[fr]
            if q:
                _,_,i,k,ix=min(q);expected='/'.join([('market','curve','stack16')[i],str(GATES[k]),d['archive_shas'][ix].decode()])
            else:expected='kalshi'
            assert r['choice']==expected
        for (s,fam,pol),r in score.items():
            if s!=scope:continue
            if pol.startswith('best_reviewed') or pol.startswith('primary') or pol=='weekly_selector':
                k=fam+'__'+pol.split('__')[0];pred=unpack(d[k+'_pick']);sup=unpack(d[k+'_direct'])
            else:
                grid=TEAM if fam=='team' else POINT
                i=['/'.join(map(str,item)) for item in grid].index(pol)
                pred=unpack(d[fam+'_all_picks'][i]);sup=unpack(d[fam+'_all_direct'][i])
            assert (pred==actual).sum()==int(r['correct']) and sup.sum()==int(r['direct'])
            assert ((pred==actual)&sup).sum()==int(r['direct_correct'])
            assert ((pred==actual)&(market!=actual)).sum()==int(r['model_only'])
            assert ((pred!=actual)&(market==actual)).sum()==int(r['kalshi_only'])
            checked+=1
    return dict(confidence_settings_checked=count,confidence_application_count=applications,additional_published_summary_and_fixed_scorecards_checked=checked,held_contract_cohort_rows=len(manifest),named_missing_rows=len(gaps),weekly_freezes=len(locks))
if __name__=='__main__':
    print(json.dumps(check(Path(__file__).resolve().parent),indent=2))
