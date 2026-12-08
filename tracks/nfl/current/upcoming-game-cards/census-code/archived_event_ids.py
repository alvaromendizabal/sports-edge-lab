"""Resolve previously recorded NFL provider UUIDs and check absent IDs with the owner's existing client."""
import csv,hashlib,io,json,re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from season_paid_pairs import NAMES,moment
from season_census import SOURCE_MARKETS,SPORT

def get_missing(client,current_id,official_rows,catalog,archived_rows,workers=6,progress=None):
    """Return dated public dispositions, additional catalog-like metadata and successful private observations."""
    live={e['id'] for e in catalog};fixtures={f['game_id']:f for f in official_rows}
    by_id=defaultdict(list)
    for r in archived_rows:
        g=r.get('game_id');uid=r.get('provider_event_id') or ''
        if g not in fixtures or uid in live or not re.fullmatch(r'[a-fA-F0-9]{32}',uid):continue
        f=fixtures[g];teams=f.get('teams') or [f.get('away'),f.get('home')]
        if [NAMES.get(r.get('away_team')),NAMES.get(r.get('home_team'))]!=teams:continue
        if not re.fullmatch(r'[0-9a-f]{64}',r.get('first_receipt_sha256','')):continue
        by_id[uid].append(r)
    output=[];success=[];observations={}
    def one(item):
        uid,linked=item;gids={v['game_id'] for v in linked}
        result={'provider_event_id':uid,'game_id':','.join(sorted(gids)),'archived_identity_basis':linked[0]['identity_basis'],'source':'Verified archived event ID','request_started_utc':datetime.now(timezone.utc).isoformat()}
        if len(gids)!=1:return dict(result,status='Ambiguous archived fixture identity'),None,None
        r=linked[0];params={'bookmakers':'kalshi','markets':SOURCE_MARKETS,'oddsFormat':'decimal','dateFormat':'iso','includeLinks':'true','includeSids':'true'}
        try:body,receipt=client.get('sports/'+SPORT+'/events/'+uid+'/odds',params,historical=False,current_id=current_id)
        except Exception as exc:
            code=re.search(r'\bHTTP (\d{3})\b',str(exc))
            # Never forward a generic transport message. It can contain a credential-bearing request URL.
            result.update(status='Provider HTTP '+code[1] if code else 'Source unavailable',http_status=int(code[1]) if code else None,received_utc=datetime.now(timezone.utc).isoformat())
            return result,None,None
        if body.get('id')!=uid or body.get('sport_key')!=SPORT or [body.get('away_team'),body.get('home_team')]!=[r['away_team'],r['home_team']]:
            return dict(result,status='Returned identity mismatch',received_utc=receipt.get('received_utc')),None,None
        meta={k:body.get(k) for k in ('id','sport_key','commence_time','away_team','home_team')}
        result.update(status='Direct event response',http_status=200,received_utc=receipt['received_utc'],response_sha256=receipt['raw_sha256'])
        return result,meta,{'event':body,'receipt':receipt,'archived_identity_basis':r['identity_basis']}
    with ThreadPoolExecutor(max_workers=max(1,min(12,workers))) as pool:
        for row,meta,obs in pool.map(one,sorted(by_id.items())):
            output.append(row)
            if meta:success.append(meta);observations[meta['id']]=obs
            if progress:progress(len(output),len(by_id))
    return output,success,observations
