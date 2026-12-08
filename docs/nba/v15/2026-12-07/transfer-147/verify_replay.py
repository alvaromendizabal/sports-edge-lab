"""Recount every NBA validation score and weekly election from the published decision masks."""
import argparse
import csv
import hashlib
import io
import json
import struct
import zipfile
from collections import defaultdict
from datetime import datetime
from pathlib import Path

def read_archive(path):
    with zipfile.ZipFile(path) as z:
        data={n:z.read(n) for n in z.namelist()}
    expected=json.loads(data.pop('checksums.json'))
    if {n:hashlib.sha256(v).hexdigest() for n,v in data.items()}!=expected:raise ValueError("Decision archive checksum mismatch")
    return data

def audit(path,verbose=True):
    raw=read_archive(path)
    meta=json.loads(raw['panels.json'])
    order=defaultdict(list)
    for r in csv.DictReader(io.StringIO(raw['contracts.csv'].decode())):order[r['panel']].append(r)
    freezes=defaultdict(list)
    for r in csv.DictReader(io.StringIO(raw['weekly.csv'].decode())):freezes[r['panel'],r['method']].append(r)
    total=decisions=locks=0
    votes_known={}
    for i,panel in enumerate(meta):
        rr=order[panel];size=len(rr);full=(1<<size)-1
        assert set(range(size))=={int(r['offset']) for r in rr} and len({r['game'] for r in rr})==size
        ctl=sum(1<<j for j,r in enumerate(rr) if r['control']=='yes')
        truth=sum(1<<j for j,r in enumerate(rr) if r['outcome']=='yes')
        for method,group in meta[panel].items():
            dictionary=[int(x,16) for x in group['votes']]
            seq=struct.iter_unpack('<I',raw[group['indices']]);seq=[d[0] for d in seq]
            forecasts=[dictionary[j] for j in seq]
            correct=bytes.fromhex(group['counts']) if size<256 else bytes.fromhex(group['counts'])
            base=size-(truth^ctl).bit_count()
            for j,(a,b,c) in enumerate(struct.iter_unpack('<HHH',correct)):
                pred=forecasts[j];diff=pred^ctl;gained=(diff & (ctl^truth)).bit_count();lost=diff.bit_count()-gained
                if (a,b,c)!=(size-(pred^truth).bit_count(),gained,lost) or a-base!=b-c:raise ValueError('Matched decision recount differed')
            weekly=0
            for r in freezes[panel,method]:
                p=int(r['prior_mask'],16);h=int(r['held_mask'],16)
                assert not (p&h) and bool(h)
                for k,e in enumerate(rr):
                    if (p>>k)&1:assert e['settlement_utc'] and datetime.fromisoformat(e['settlement_utc'].replace('Z','+00:00'))<datetime.fromisoformat(r['freeze_utc'])
                pj=group['primary'];nfixed=len(forecasts)-1
                if p.bit_count()<32:which=pj
                else:
                    if method.startswith('144'):
                        def key(j,label):return (((forecasts[j]^label)&p).bit_count(),((forecasts[j]^ctl)&p).bit_count(),j)
                    else:
                        def key(j,label):return (((forecasts[j]^label)&p).bit_count(),j!=pj,j)
                    which=min(range(nfixed),key=lambda j:key(j,truth))
                    assert which==min(range(nfixed),key=lambda j:key(j,truth^h))
                chosen=ctl if which is None else forecasts[which]
                assert (chosen & h)==int(r['held_yes_mask'],16)
                weekly|=(chosen & h);locks+=1
            assert weekly==forecasts[-1]
            decisions+=size*len(forecasts);total+=len(forecasts)
        if verbose:print(f'{i+1}/{len(meta)} panels verified · {size} contracts · {total:,} scorecards so far',flush=True)
    return dict(panels=len(meta),scorecards=total,held_decisions=decisions,weekly_elections=locks)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive',nargs='?',default=str(Path(__file__).with_name('decisions.zip')))
    opts=p.parse_args();print(json.dumps(audit(opts.archive),sort_keys=True))
