"""Check the preceding subscribed snapshots for each remaining unpaired FBS spread or total."""
import csv
import gzip
import hashlib
import io
import json
import sys
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from pathlib import Path

PRODUCTION = '8e9e0ed301d1c4bbfce6bf40a8a796ade07754a125359b8041548ff8dfd52ee6'
BUCKET = 'sagemaker-sports-edge-lab-560403859723-us-west-2'
GAPS = {}
DIGESTS = {'168':'70b52bc077d3c0cd17cfccc996b7ad25920909cf836d97bb1a84ca63ac896d5f','167':'dc9a38bed64742a0c653af84d25ddf9dc2fe62005a585259374faaf661881747'}

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def execute():
    import boto3
    s3 = boto3.client('s3',region_name='us-west-2')
    for version, digest in reversed(list(DIGESTS.items())):
        package = Path.home()/f'sports_edge_lab_fbs_v{version}_{digest[:12]}.pyz'
        assert sha(package.read_bytes()) == digest
        sys.path.insert(0,str(package))
    import kalshi_history168 as source
    import observed168 as project
    from vendor_rows import link, schedule_names
    from odds167_owner import getkey
    def read(key, digest):
        raw = s3.get_object(Bucket=BUCKET,Key=key)['Body'].read()
        assert sha(raw)==digest
        return raw
    owner=json.loads(read(f'tracks/ncaaf/derived/fbs_v169/returns/sha256/{PRODUCTION}/MANIFEST.json',PRODUCTION))
    parts=[zipfile.ZipFile(io.BytesIO(read(p['key'],p['sha256']))) for p in owner['parts']]
    def member(name):
        m=owner['logical_members'][name]
        raw=b''.join(next(z.read(t['name']) for z in parts if t['name'] in z.namelist()) for t in m['pieces'])
        assert sha(raw)==m['sha256']
        return raw
    games=project.ids(json.loads(member('V15_SCHEDULE.json')))
    matcher=schedule_names(games.values())
    board_sha='3fc738270cc9891fc9e7a02f89baa046367f9a3762502397b6a0d034136d48d2'
    z=zipfile.ZipFile(io.BytesIO(read('tracks/ncaaf/derived/fbs_v169/public/v1/sha256/'+board_sha+'/board.zip',board_sha)))
    prior=list(csv.DictReader(io.StringIO(gzip.decompress(z.read('v169-provider-earlier-coverage.csv.gz')).decode())))
    from collections import defaultdict
    gapk=defaultdict(set)
    for r in prior:gapk[r['game_id']].add(r['kind'])
    assert Counter(r['kind'] for r in prior)==Counter(spread=271,total=136)
    event_ids={r['game_id']:r['event_id'] for r in json.loads(member('V168_HISTORICAL_SOURCE.json'))['source_requests'] if r.get('game_id') in gapk and r.get('event_id')}
    menus={(m['game_id'],m['kind']):m for m in map(json.loads,gzip.decompress(member('menus.jsonl.gz')).splitlines()) if m['kind'] in gapk.get(m['game_id'],set()) and str(m['season'])=='2026'}
    print('Prepared',len(prior),'missing fixture markets across',len(gapk),'fixtures,',len(event_ids),'authenticated event IDs,',len(menus),'native menus',flush=True)
    assert set(event_ids)==set(gapk) and len(menus)==len(prior)
    api=getkey()
    def check(task):
        gid,mins=task; game=games[gid];cut=project.dt(game['cutoff_utc']);when=source.stamp((cut-timedelta(minutes=mins)).isoformat());eid=event_ids[gid];kinds=gapk[gid]
        ks=[]
        for kind,names in [('spread',['spreads','alternate_spreads']),('total',['totals','alternate_totals'])]:
            if kind in kinds:ks.extend(names)
        endpoint='historical/sports/americanfootball_ncaaf/events/'+eid+'/odds';q=source.record_options(','.join(ks),when);base={'game_id':gid,'required':sorted(kinds),'event_id':eid,'cutoff_utc':game['cutoff_utc'],'request_time':when,'minutes_before_cutoff':mins,'home':game['home'],'away':game['away'],'markets':q['markets']}
        try:rec,doc,hit=source.acquire(s3,lambda:api,endpoint,q)
        except RuntimeError as exc:
            if str(exc)!='Provider HTTP 404':raise
            return dict(base,http_status=404,disposition='event unavailable at requested instant'),[]
        snapshot=doc['timestamp'];event=doc['data'];linked,_=link([game],matcher,[event]);assert project.dt(snapshot)<=project.dt(when)<=cut and event['id']==eid
        base.update(http_status=200,snapshot_utc=snapshot,server_retrieved_utc=rec['retrieved_utc'],previous_snapshot_utc=doc.get('previous_timestamp'),next_snapshot_utc=doc.get('next_timestamp'),source_sha256=rec['sha256'],credits=0 if hit else rec['credits'],original_credits=rec['credits'],reused=hit,source_bytes=rec['bytes'],offered_markets=sorted({m['key'] for b in event.get('bookmakers',[]) if b['key']=='kalshi' for m in b['markets']}))
        if not linked:return dict(base,disposition='event teams or kickoff differ'),[]
        values=[{k:'' if v is None else str(v) for k,v in r.items()} for r in source.normalize(game,*linked[gid],rec,snapshot,matcher,kinds)];valid=[r for r in values if project.correct_clock(r,game)];base['offers']=len(valid);base['by_market']={};hits=[]
        for k in sorted(kinds):
            r=project.target_one(game,k,[v for v in valid if v['kind']==k],menus[gid,k],snapshot,Counter());base['by_market'][k]=r.get('reason') or 'selected'
            if r['status']=='selected':hits.append(r)
        return base,hits
    initial=(0,5,15,30,60,360)
    with ThreadPoolExecutor(max_workers=12) as pool:
        raw=list(pool.map(check,[(g,m) for g in sorted(gapk) for m in initial]));found=defaultdict(list)
        for s,ts in raw:
            for t in ts:found[(s['game_id'],t['kind'])].append(s['minutes_before_cutoff'])
        extras={(g,m) for (g,k),v in found.items() for m in range(5,min(v),5) if m not in initial}
        raw.extend(pool.map(check,sorted(extras)))
    receipts=[s for s,_ in raw];got=defaultdict(list)
    for _,ts in raw:
        for t in ts:got[(t['game_id'],t['kind'])].append(t)
    selected=[max(v,key=lambda t:(project.dt(t['snapshot_utc']),project.dt(t['quote_utc']))) for k,v in sorted(got.items())]
    coverage=[]
    for gid,k in sorted(menus):
        tested=[r for r in receipts if r['game_id']==gid];v=got.get((gid,k),[]);p=next((t for t in selected if (t['game_id'],t['kind'])==(gid,k)),{});coverage.append(dict(game_id=gid,home=games[gid]['home'],away=games[gid]['away'],cutoff_utc=games[gid]['cutoff_utc'],event_id=event_ids[gid],kind=k,requests=len(tested),selection_count=len(v),latest_selected_quote_utc=p.get('quote_utc',''),latest_selected_snapshot_utc=p.get('snapshot_utc',''),recovered_ticker=p.get('ticker',''),final_request_disposition=next((r.get('by_market',{}).get(k) or r.get('disposition','') for r in tested if r['minutes_before_cutoff']==0),'')))
    report={'production_sha256':PRODUCTION,'bookmaker':'kalshi','markets':'only missing event-level standard and alternate families, joined per game','initial_minutes_before_cutoff':initial,'fixtures':len(gapk),'fixture_markets':len(prior),'request_count':len(receipts),'new':sum(not r.get('reused') for r in receipts),'reused':sum(bool(r.get('reused')) for r in receipts),'credits':sum(r.get('credits',0) for r in receipts),'supplemental_five_minute_fill_requests':len(extras),'coverage':coverage,'source_receipts':receipts,'selected':selected}
    blob=json.dumps(report,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode();key='tracks/ncaaf/derived/fbs_v170/preparation/historical-event-alternates/sha256/'+sha(blob)+'/check.json';s3.put_object(Bucket=BUCKET,Key=key,Body=blob);assert read(key,sha(blob))==blob;(Path.home()/'FBS_V170_EVENT_ALTERNATE_SWEEP.json').write_bytes(blob)
    print(json.dumps(dict(key=key,sha256=sha(blob),requests=len(receipts),recovered=dict(Counter(t['kind'] for t in selected)),credits=report['credits'],reused=report['reused'],new=report['new'],extra=len(extras))),flush=True)
if __name__=='__main__':execute()
