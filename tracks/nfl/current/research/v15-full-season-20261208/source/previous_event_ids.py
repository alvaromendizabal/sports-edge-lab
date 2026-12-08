"""Check earlier verified event identifiers once when they fall outside the current provider catalog."""
from concurrent.futures import ThreadPoolExecutor
import json
import re
from nfl_odds_source import dt, now, COMMON, MARKETS, SPORT, Unavailable


def check(client,reported,guard,progress):
    catalog_ids={e['id'] for e in reported}
    registered={r['provider_event_id']:r for r in client.owner_provider_ids if r['provider_event_id'] not in catalog_ids}
    if any(not re.fullmatch('[A-Za-z0-9_-]{1,100}',k) for k in registered):
        raise ValueError('Invalid retained provider identifier')
    signed={r['provider_event_id']:r for r in client.prior_direct_checks}
    def one(item):
        eid,origin=item
        previous=signed.get(eid)
        # Qualification replays only the original directly observed response. Preserve its clock and HTTP status.
        if client.offline and previous:
            receipt=previous.get('receipt') or {}
            return eid,dict(game_id=origin['game_id'],provider_event_id=eid,identity_basis=origin['identity_basis'],
                    status=previous.get('status'),http_status=receipt.get('http_status'),received_utc=receipt.get('received_utc'),
                    source_sha256=receipt.get('sha256'),source='authenticated archived direct event receipt',live_http=False),None
        guard()
        try:
            body,r=client.get('sports/'+SPORT+'/events/'+eid+'/odds',dict(COMMON,markets=MARKETS),
                               historical=False,current_id=client.owner_capture_id)
        except Unavailable as exc:
            return eid,dict(game_id=origin['game_id'],provider_event_id=eid,identity_basis=origin['identity_basis'],
                status=str(exc),http_status=(404 if 'HTTP 404' in str(exc) else None),received_utc=now(),source='current provider direct event request',live_http=not client.offline),None
        if body.get('id')!=eid or body.get('sport_key')!=SPORT:
            raise ValueError('Direct provider identifier or sport changed')
        return eid,dict(game_id=origin['game_id'],provider_event_id=eid,identity_basis=origin['identity_basis'],status='Provider event recovered',
                http_status=200,received_utc=r['received_utc'],source_sha256=r['raw_sha256'],source='current provider direct event response',live_http=not client.offline),dict(event=body,receipt=r)
    rows=[];extra={}
    with ThreadPoolExecutor(max_workers=client.workers,thread_name_prefix='nfl-registered-events') as pool:
        for eid,status,body in pool.map(one,sorted(registered.items())):
            rows.append(status)
            if body:extra[eid]=body
            if progress:progress('Prior provider event IDs checked',len(rows),len(registered))
    return rows,extra
