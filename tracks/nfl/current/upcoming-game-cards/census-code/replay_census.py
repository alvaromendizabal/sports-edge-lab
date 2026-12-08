#!/usr/bin/env python3
"""Build season CSVs from private verified receipts or the owner's existing paid NFL source adapter."""
import argparse,csv,gzip,hashlib,sys,json
from datetime import datetime,timezone
from pathlib import Path
from season_census import build,read_snapshot,acquire

def rows(path):
    if path is None:return []
    opener=gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt',newline='',encoding='utf-8-sig') as f:return list(csv.DictReader(f))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--snapshot',type=Path,help='Owner Processing paid receipt ZIP, including its evidence manifest')
    source.add_argument('--owner-pyz',type=Path,help='Authenticated native NFL owner zipapp supplying the licensed client')
    parser.add_argument('--owner-sha256',help='Required for native live mode')
    parser.add_argument('--official',type=Path,required=True)
    parser.add_argument('--native-contracts',type=Path)
    parser.add_argument('--history',type=Path,nargs='*',default=[])
    parser.add_argument('--prior-issues',type=Path,nargs='*',default=[])
    parser.add_argument('--score-projections',type=Path)
    parser.add_argument('--archived-ids',type=Path,help='Verified archived-future-provider-ids.csv; supplies direct fallback in live mode')
    parser.add_argument('--direct-receipts',type=Path,nargs='*',default=[],help='Frozen direct-event check JSON receipts for offline mode')
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--asof',help='Score/issue cutoff; defaults to current UTC')
    parser.add_argument('--private-cache',type=Path)
    parser.add_argument('--workers',type=int,default=6)
    a=parser.parse_args();now=datetime.now(timezone.utc).isoformat()
    if a.asof and not a.snapshot:parser.error('--asof is available only with a recorded snapshot')
    checks=[];extra=[]
    if a.snapshot:
        events,observed,inv=read_snapshot(a.snapshot)
        for filename in a.direct_receipts:
            doc=json.loads(filename.read_text())
            for r in doc['checks']:
                checks.append(dict(game_id=r['game_id'],provider_event_id=r['provider_event_id'],http_status=r['receipt']['http_status'],received_utc=r['receipt']['received_utc'],status=r['status']))
    else:
        if not a.owner_sha256 or hashlib.sha256(a.owner_pyz.read_bytes()).hexdigest()!=a.owner_sha256:parser.error('The specified native owner executable must match its expected SHA-256')
        if a.private_cache is None or a.private_cache.resolve()==a.output.resolve() or a.output.resolve() in a.private_cache.resolve().parents:parser.error('Choose a private cache outside the public output tree')
        sys.path.insert(0,str(a.owner_pyz.resolve()))
        from nfl_odds_source import Client
        current_id=datetime.now(timezone.utc).replace(second=0,microsecond=0).isoformat()
        src=Client(a.private_cache,a.private_cache/'receipt-store',lambda:None,workers=a.workers)
        events,observed,inv=acquire(src,current_id,workers=a.workers)
        if a.archived_ids:
            from archived_event_ids import get_missing
            checks,extra,more=get_missing(src,current_id,rows(a.official),events,rows(a.archived_ids),workers=a.workers)
            observed.update(more)
    def multiple(files):return [r for p in files for r in rows(p)]
    summary=build(rows(a.official),events,observed,multiple(a.history),multiple(a.prior_issues),a.asof or now,a.output,inv,rows(a.native_contracts),rows(a.score_projections),checks,extra)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
