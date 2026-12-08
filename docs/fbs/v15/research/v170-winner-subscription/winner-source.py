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
GAPS = {'401864494': 'winner', '401858432': 'winner', '401856658': 'winner', '401864499': 'winner', '401867973': 'winner', '401856668': 'winner', '401856771': 'winner', '401869129': 'winner', '401860879': 'winner', '401856774': 'winner', '401866411': 'winner', '401858220': 'winner', '401856791': 'winner', '401866413': 'winner', '401858446': 'winner', '401869955': 'winner', '401871046': 'winner', '401856789': 'winner', '401864504': 'winner', '401858455': 'winner', '401858454': 'winner', '401858456': 'winner', '401860890': 'winner', '401856803': 'winner', '401862772': 'winner', '401862777': 'winner', '401858237': 'winner'}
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
    event_ids={r['game_id']:r['event_id'] for r in json.loads(member('V168_HISTORICAL_SOURCE.json'))['source_requests'] if r.get('game_id') in GAPS and r.get('event_id')}
    menus={m['game_id']:m for m in map(json.loads,gzip.decompress(member('menus.jsonl.gz')).splitlines()) if GAPS.get(m['game_id'])==m['kind'] and str(m['season'])=='2026'}
    print('Winner inputs:',len(event_ids),'event IDs and',len(menus),'menus; missing IDs:',sorted(GAPS.keys()-event_ids.keys()),'missing menus:',sorted(GAPS.keys()-menus.keys()),flush=True)
    assert GAPS.keys()==event_ids.keys()==menus.keys()
    api=getkey()
    def check(task):
        game_id,mins=task
        game=games[game_id]; kind=GAPS[game_id]
        cut=project.dt(game['cutoff_utc'])
        requested=(cut-timedelta(minutes=mins)).isoformat()
        date=source.stamp(requested)
        endpoint='historical/sports/americanfootball_ncaaf/events/'+event_ids[game_id]+'/odds'
        markets='h2h'
        q=source.record_options(markets,date)
        summary=dict(game_id=game_id,kind=kind,away=game['away'],home=game['home'],event_id=event_ids[game_id],cutoff_utc=game['cutoff_utc'],request_time=date)
        try:
            rec,doc,reused=source.acquire(s3,lambda:api,endpoint,q)
        except RuntimeError as exc:
            if str(exc)!='Provider HTTP 404': raise
            return dict(summary,http_status=404,disposition='event unavailable at requested time'),None
        stamp=doc['timestamp'];event=doc['data']
        assert project.dt(stamp)<=project.dt(date)<=cut
        assert event['id']==event_ids[game_id]
        linked,_=link([game],matcher,[event])
        if not linked:
            return dict(summary,http_status=200,disposition='event teams or scheduled time differ',snapshot_utc=stamp,source_sha256=rec['sha256'],credits=0 if reused else rec['credits'],reused=reused),None
        normalized=list(source.normalize(game,*linked[game_id],rec,stamp,matcher,{kind}))
        rows=[{k:'' if v is None else str(v) for k,v in row.items()} for row in normalized]
        valid=[r for r in rows if project.correct_clock(r,game)]
        target=project.target_one(game,kind,valid,menus[game_id],stamp,Counter())
        summary.update(http_status=200,snapshot_utc=stamp,prior_snapshot_utc=doc.get('previous_timestamp'),next_snapshot_utc=doc.get('next_timestamp'),source_sha256=rec['sha256'],credits=0 if reused else rec['credits'],original_credits=rec['credits'],reused=reused,rows=len(rows),paired_tickers=target.get('paired_tickers',0),disposition=target['reason'] or 'selected')
        return summary,target if target['status']=='selected' else None
    # Recheck the exact cutoff and each five-minute provider snapshot in the six hours that precede it.
    # From six hours to one week take dated checkpoints, then fill every intervening snapshot if a pair is located.
    minutes=sorted(set(range(0,361,5))|{480,600,720,960,1200,1440,2880,4320,10080})
    tasks=[(g,m) for g in GAPS for m in minutes]
    with ThreadPoolExecutor(max_workers=12) as pool:
        all_rows=list(pool.map(check,tasks))
        extra=[]
        for gid in GAPS:
            discovered=[int((project.dt(games[gid]['cutoff_utc'])-project.dt(s['request_time'])).total_seconds()//60) for s,t in all_rows if s['game_id']==gid and t]
            if discovered and min(discovered)>360:
                extra.extend((gid,m) for m in range(365,min(discovered),5) if m not in minutes)
        all_rows.extend(pool.map(check,extra))
    report={'production_sha256':PRODUCTION,'requested_bookmaker':'kalshi','schedule_and_price_retrieval':'all 27 missing combined winner controls; every five-minute request for preceding six hours and nine earlier checkpoints through seven days','receipts':[r for r,_ in all_rows],'selected':[t for r,t in all_rows if t]}
    blob=json.dumps(report,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    key='tracks/ncaaf/derived/fbs_v170/preparation/historical-winner-subscription/sha256/'+sha(blob)+'/check.json'
    s3.put_object(Bucket=BUCKET,Key=key,Body=blob)
    assert read(key,sha(blob))==blob
    path=Path.home()/'FBS_V170_SUBSCRIBED_WINNER_GAP_RECEIPTS.json'
    path.write_bytes(blob)
    print(json.dumps({'key':key,'sha256':sha(blob),'requests':len(all_rows),'selected':len(report['selected']),'diagnoses':Counter(r['disposition'] for r,_ in all_rows),'credits':sum(r.get('credits',0) for r,_ in all_rows)}),flush=True)
if __name__=='__main__':
    execute()
