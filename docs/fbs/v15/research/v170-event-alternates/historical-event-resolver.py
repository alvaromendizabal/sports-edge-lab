"""Reuse verified Kalshi returns and recover FBS event IDs independently of the featured quote feed."""
import csv
import gzip
import io
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import kalshi_history168 as archive
from vendor_rows import link, moment, schedule_names

EVENTS = 'historical/sports/americanfootball_ncaaf/events'
MARKETS = 'h2h,spreads,totals,alternate_spreads,alternate_totals'
KINDS = ('winner', 'spread', 'total')


def resolve(calendar, s3, manifest, p=None, workers=8):
    featured, alternates, audit = archive.resolve(calendar, s3, manifest, p, workers)
    rows = calendar['rows'] if isinstance(calendar, dict) else calendar
    games = {str(r['game_id']): r for r in rows if str(r['season']) == '2026' and r['status'] == 'completed' and r.get('cutoff_utc')}
    known_ids = {str(r['game_id']) for r in audit['source_requests'] if r.get('event_id')}
    missing = sorted(set(games) - known_ids)
    if not missing:
        return featured, alternates, audit
    groups = defaultdict(list)
    for gid in missing:
        groups[archive.stamp(games[gid]['cutoff_utc'])].append(games[gid])
    api = lru_cache(maxsize=1)(archive.getkey)
    names = schedule_names(rows)
    def discover(item):
        cutoff, group = item
        receipt, snapshot, reused = archive.acquire(s3, api, EVENTS, {'date': cutoff, 'dateFormat': 'iso'})
        if moment(snapshot['timestamp']) > moment(cutoff):
            raise ValueError('Historical event listing after cutoff')
        joined, gaps = link(group, names, snapshot['data'], cutoff)
        source = dict(cutoff_utc=cutoff, snapshot_utc=snapshot['timestamp'], source_sha256=receipt['sha256'], event_ids={gid:entry[0]['id'] for gid,entry in joined.items()}, unmatched=gaps, reused=reused, credits=0 if reused else receipt.get('credits',0))
        return source
    def complete(item):
        gid, eid = item
        g = games[gid]
        cutoff = archive.stamp(g['cutoff_utc'])
        rec, snapshot, reused = archive.acquire(s3, api, EVENTS+'/'+eid+'/odds', archive.record_options(MARKETS, cutoff))
        joined, _ = link([g], names, [snapshot['data']], cutoff)
        if gid not in joined or joined[gid][0]['id'] != eid or moment(snapshot['timestamp']) > moment(cutoff):
            raise ValueError('Independent historical event identity, teams or schedule changed')
        prices = list(archive.normalize(g, *joined[gid], rec, snapshot['timestamp'], names, set(KINDS)))
        src = dict(scope='alternate', game_id=gid, cutoff_utc=cutoff, event_id=eid, kinds=list(KINDS), origin='V170 independent event listing', snapshot_utc=snapshot['timestamp'], offers=len(prices), source_sha256=rec['sha256'], credits=rec.get('credits',0), reused=reused)
        return prices,src
    def observed(call, item):
        try:
            return call(item), None
        except (RuntimeError, archive.ClientError, OSError, TimeoutError) as error:
            label = item[0]
            detail = str(error)[:95] if isinstance(error,RuntimeError) else type(error).__name__
            return None, {'source':'independent event listing' if call is discover else 'identified event menu', 'item':label, 'error_type':type(error).__name__, 'detail':detail}
    errors = []
    listings = []
    event_ids = {}
    expanded = []
    receipts = []
    with ThreadPoolExecutor(max_workers=max(1,min(int(workers),12))) as pool:
        for value, failure in pool.map(lambda i:observed(discover,i),sorted(groups.items())):
            if failure:
                errors.append(failure)
            else:
                listings.append(value)
                event_ids.update(value['event_ids'])
        for value, failure in pool.map(lambda i:observed(complete,i), sorted(event_ids.items())):
            if failure:
                errors.append(failure)
            else:
                prices, receipt = value
                expanded.extend(prices)
                receipts.append(receipt)
    updated = dict(audit)
    updated['independent_event_listings'] = listings
    updated['independent_event_list_errors'] = errors
    updated['errors'] = list(audit['errors']) + [e for e in errors if e['detail']!='Provider HTTP 404']
    updated['matched_events'] = len(known_ids | set(event_ids))
    updated['coverage_gaps'] = [r for r in audit['coverage_gaps'] if str(r.get('game_id')) not in event_ids]
    updated['source_requests'] = list(audit['source_requests']) + receipts
    updated['provider_requests_this_invocation'] = audit['provider_requests_this_invocation'] + sum(not r['reused'] for r in listings + receipts)
    updated['provider_requests_for_edition'] = audit['provider_requests_for_edition'] + len(listings) + len(receipts)
    updated['alternate_offers'] = audit['alternate_offers'] + len(expanded)
    if expanded:
        old = list(csv.DictReader(io.StringIO(gzip.decompress(alternates).decode())))
        alternates = archive.gzwrite(archive.csv_bytes(old + expanded))
    identity = [audit['signature'], [[r['cutoff_utc'],r['source_sha256']] for r in listings],[[r['game_id'],r['source_sha256']] for r in receipts], errors]
    updated['signature'] = archive.digest(archive.canonical(identity))
    return featured, alternates, updated
