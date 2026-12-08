"""One bounded provider capture per invocation shared by the eight-day board and season audit."""
from collections import defaultdict
import csv
from datetime import datetime, timedelta, timezone
import io
import json
import re
from zoneinfo import ZoneInfo

from nfl_odds_source import dt, now, same_game, Unavailable
from season_census import acquire, build
from t15_support import atomic, digest


def from_csv(raw):
    return list(csv.DictReader(io.StringIO(raw.decode())))


def inventory(client, fixtures, progress):
    existing=getattr(client,'owner_catalog',None)
    if existing is None:
        capture_id = getattr(client,'qualification_capture_id',None) or now()
        try:
            events, observed, receipt = acquire(client,capture_id,workers=client.workers,
                progress=lambda n,t: progress('Full provider event menus',n,t) if progress else None)
        except Unavailable as exc:
            events,observed,receipt = [],{},None
            client.catalog_error = str(exc)
        from previous_event_ids import check
        client.owner_capture_id=capture_id
        direct,extra=check(client,events,client.guard,progress)
        client.direct_event_checks=direct
        client.unfiltered_event_count=len(events)
        events=list(events)
        for eid,record in extra.items():
            event=record['event']
            events.append({k:event.get(k) for k in ('id','sport_key','away_team','home_team','commence_time')})
            observed[eid]=record
        client.owner_catalog = (events,observed,receipt)
    else:
        events,observed,receipt = existing
    matches={}
    for game in fixtures:
        found=[e for e in events if same_game(game,e)]
        if len(found)==1:
            record=dict(observed[found[0]['id']])
            if record.get('event') and not same_game(game,record['event']):
                raise ValueError('Official fixture identity changed between catalog and quote body')
            if record.get('receipt'):
                record['receipt']=dict(record['receipt'],snapshot_utc=None)
        else:
            record={'error': getattr(client,'catalog_error','No unique matching provider event at official kickoff')}
        record.update(inventory_receipt=receipt,metadata={},event_menu_complete_request=bool(record.get('receipt')))
        matches[game['game_id']]=record
    return matches


def write_census(client,fixtures,laws,bundle,public,parent,nearby,progress):
    from odds_current import render
    raw_official=bundle.read('owner-census/official-fixtures.csv')
    official={r['game_id']:r for r in from_csv(raw_official)}
    for f in fixtures:
        g=f['game_id'];prior=official.get(g,{})
        a,h=f.get('teams') or [f.get('away'),f.get('home')]
        if g in official and [a,h]!=[prior.get('away'),prior.get('home')]:
            raise ValueError('Current native schedule conflicts with archived official team identity')
        official[g]={**prior,**f,'away':a,'home':h}
    ev,obs,receipt=getattr(client,'owner_catalog',([],{},None))
    latest=[]
    if parent:
        for name in ('public/fresh-future-previews.json','public/season-census/season-picks.json'):
            path=parent/name
            if path.exists():
                latest.extend(json.loads(path.read_bytes()).get('rows',[]))
    carry=from_csv(bundle.read('owner-census/issued-board.csv'))
    for r in carry:
        if r.get('saved_pick') and r.get('saved_issue_utc'):
            latest.append(r)
    matches=getattr(client,'enriched_season_observations',{})
    issued=now()
    # Issue each current eligible contract only once, using the very same clock as its near-term row.
    full=render(fixtures,laws,matches,issued,horizon_days=None)['rows']
    near={(r['game_id'],r['market']):r for r in nearby}
    full=[near.get((r['game_id'],r['market']),r) for r in full]
    for r in full:
        if r.get('pick') and r.get('issued_utc') and r.get('ticker'):
            latest.append(r)
    output=public/'season-census';output.mkdir(exist_ok=True)
    import gzip
    initial=from_csv(gzip.decompress(bundle.read('owner-census/native-season-contracts.csv.gz')))
    history=from_csv((public/'season-fixtures.csv').read_bytes())
    summary=build(list(official.values()),ev,obs,history_rows=history,prior_rows=latest,asof=issued,output_dir=output,
                  inventory_receipt=receipt,native_listings=initial)
    atomic(output/'season-picks.json',json.dumps({'rows':full,'capture_status':'qualification replay' if client.offline else 'current owner source',
        'source_catalog_sha256':(receipt or {}).get('raw_sha256')},sort_keys=True).encode())
    from owner import rows_csv
    atomic(output/'season-picks.csv',rows_csv(full) if full else b'game_id,market,ticker,pick,issued_utc\n')
    listing=json.loads(bundle.read('owner-census/catalog-summary.json'))
    from owner import rows_csv
    direct=getattr(client,'direct_event_checks',[])
    atomic(output/'archived-event-id-checks.csv',rows_csv(direct) if direct else b'game_id,provider_event_id,status,received_utc\n')
    summary.update(unfiltered_provider_catalog_events=getattr(client,'unfiltered_event_count',len(ev)),
        prior_event_ids_checked=len(direct),direct_events_recovered=sum(r.get('http_status')==200 for r in direct),
        native_listing_capture_utc=listing['capture_utc'],native_listing_snapshot_sha256=digest(bundle.read('owner-census/native-season-events.csv')),
        native_listing_scope='dated exchange listing and game identity snapshot; new prices only from subscribed provider',
        qualification_original_capture=bool(client.offline),current_requested_utc=issued,archive_official_sha256=digest(raw_official),
        scheduled_pregame_game_markets=len(full),timed_model_or_control_issues=sum(bool(r.get('pick')) for r in full),
        catalog_failure=getattr(client,'catalog_error',None))
    atomic(output/'season-census-receipt.json',json.dumps(summary,sort_keys=True,indent=2).encode())
    progress('All official and listing-only fixtures',summary['official_plus_unmatched_rows'],summary['official_plus_unmatched_rows'])
    progress('Game-market dispositions',summary['market_rows'],summary['market_rows'])
    return summary
