"""Join official NFL identities to the complete subscription catalog and preserve source gaps."""
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from pathlib import Path
from zipfile import ZipFile
from zoneinfo import ZoneInfo
from season_paid_pairs import MARKETS,KEY_MAP,NAMES,opened_book,selected_pair,moment

SOURCE_MARKETS='h2h,spreads,totals,alternate_spreads,alternate_totals'
SPORT='americanfootball_nfl'
PT=ZoneInfo('America/Los_Angeles')
def acquire(client,current_id,workers=6,progress=None):
    """Use the existing native guarded, immutable-cache client. One shared current_id across consumers."""
    root='sports/'+SPORT
    catalog,receipt=client.get(root+'/events',{'dateFormat':'iso'},historical=False,current_id=current_id)
    if len({e['id'] for e in catalog})!=len(catalog):raise ValueError('Provider inventory repeated an event identifier')
    def read(e):
        i=e['id']
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,100}',i):raise ValueError('Unexpected event identity')
        try:
            params={'bookmakers':'kalshi','markets':SOURCE_MARKETS,'oddsFormat':'decimal','dateFormat':'iso','includeLinks':'true','includeSids':'true'}
            body,rec=client.get(root+'/events/'+i+'/odds',params,historical=False,current_id=current_id)
            if body['id']!=i or body['sport_key']!=SPORT:raise ValueError('Paid response identity mismatch')
            return i,{'event':body,'receipt':rec}
        except Exception as exc:
            # Never print a transport exception or request URL containing a subscribed credential.
            return i,{'error':'Event menu retrieval failed: '+type(exc).__name__}
    results={}
    with ThreadPoolExecutor(max_workers=max(1,min(12,workers))) as pool:
        for i,record in pool.map(read,catalog):
            results[i]=record
            if progress:progress(len(results),len(catalog))
    return catalog,results,receipt

def read_snapshot(path):
    """Read the native owner Processing receipt and SHA-guarded body archive without wire access."""
    with ZipFile(path) as z:
        names=z.namelist()
        assert len(names)==len(set(names)) and z.testzip() is None
        manifest=json.loads(z.read('evidence-manifest.json'))
        for name,expected in manifest.items():
            if hashlib.sha256(z.read(name)).hexdigest()!=expected:raise ValueError('Provider archive SHA mismatch')
        catalog=json.loads(z.read('current-events.json'));receipt=json.loads(z.read('current-events.receipt.json'))
        if hashlib.sha256(z.read('current-events.json')).hexdigest()!=receipt['sha256']:raise ValueError('Inventory body mismatch')
        if re.search(r'(commenceTime|eventIds|apiKey)',receipt['url']):raise ValueError('Inventory must be unfiltered and sanitized')
        observed={}
        from urllib.parse import urlsplit,parse_qs
        for e in catalog:
            n='current-'+e['id'];raw=z.read(n+'.json');record=json.loads(z.read(n+'.receipt.json'))
            q=parse_qs(urlsplit(record['url']).query)
            if q.get('bookmakers')!=['kalshi'] or set(q.get('markets',[''])[0].split(','))!=set(SOURCE_MARKETS.split(',')) or 'apiKey' in q:raise ValueError('Noncanonical subscribed source request')
            if hashlib.sha256(raw).hexdigest()!=record['sha256'] or record['status']!=200:raise ValueError('Provider body mismatch')
            body=json.loads(raw,parse_float=str)
            if body['id']!=e['id'] or body['sport_key']!=SPORT:raise ValueError('Wrong event response')
            observed[e['id']]={'event':body,'receipt':record}
        return catalog,observed,receipt

def _clock(value):
    return moment(value).isoformat() if value else ''
def _count(v):
    try:return int(v or 0)
    except (TypeError,ValueError):return 0
def _csv(path,rows,fields=()):
    cols=list(dict.fromkeys(list(fields)+[k for r in rows for k in r]))
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
def _fixture(r):
    teams=r.get('teams') or [r.get('away'),r.get('home')]
    g=r['game_id'];start=r.get('scheduled_start_utc') or r.get('start') or ''
    return {'game_id':g,'official_game_id':r.get('official_game_id') or '', 'season':r.get('season') or g.split('_')[0],
            'season_type':r.get('season_type') or r.get('game_type') or 'REG','week':r.get('week') or (0 if '_PRE_0_' in g else ''),'away':teams[0],'home':teams[1],
            'fixture_status':r.get('fixture_status') or r.get('status') or '', 'scheduled_start_utc':_clock(start),'official_source_url':r.get('source_url') or '',
            'official_source_sha256':r.get('source_sha256') or r.get('schedule_source_sha256') or ''}
def build(official_rows,events,observed,history_rows=(),prior_rows=(),asof=None,output_dir='.',inventory_receipt=None,native_listings=(),score_forecasts=(),direct_checks=(),additional_events=()):
    """Emit one row per official fixture and per catalog-only event; status separates absence from source failure."""
    folder=Path(output_dir);folder.mkdir(parents=True,exist_ok=True)
    history_rows=list(history_rows);prior_rows=list(prior_rows)
    checked=asof or datetime.now(timezone.utc).isoformat()
    if isinstance(checked,datetime):checked=checked.isoformat()
    by_id={};teams=defaultdict(list)
    for raw in official_rows:
        f=_fixture(raw);g=f['game_id']
        if g in by_id:
            if by_id[g]!=f:raise ValueError('Inconsistent official fixture '+g)
            continue
        by_id[g]=f;teams[(f['away'],f['home'])].append(f)
    prior={};history=defaultdict(list);native=defaultdict(set);active=defaultdict(set);native_events=defaultdict(set)
    for r in history_rows:
        if r.get('market') in MARKETS:history[r.get('game_id'),r['market']].append(r)
    for r in prior_rows:
        k=r.get('game_id'),r.get('market');t=r.get('saved_issue_utc') or r.get('issued_utc')
        if not t or not (r.get('saved_pick') or r.get('pick')):continue
        if moment(t)>moment(checked):continue
        prev=prior.get(k)
        if prev is None or moment(t)>moment(prev.get('saved_issue_utc') or prev['issued_utc']):prior[k]=r
    for r in native_listings:
        k=r.get('game_id'),r.get('market');t=r.get('native_ticker') or r.get('ticker') or r.get('event_ticker')
        if t and k[0] and k[1] in MARKETS:
            native[k].add(t)
            if str(r.get('status_at_scan','')).lower() in ('active','open'):active[k].add(t)
            if r.get('event_ticker'):native_events[k].add(r['event_ticker'])
    projections={r['game_id']:r for r in score_forecasts if r.get('forecast_issue_utc') and moment(r['forecast_issue_utc'])<=moment(checked)}
    archived_checks=defaultdict(list)
    for r in direct_checks:archived_checks[r.get('game_id')].append(r)
    base_ids={e['id'] for e in events};combined=list(events)+[e for e in additional_events if e.get('id') not in base_ids]
    catalog=[];bymatch={}
    if len({e['id'] for e in events})!=len(events):raise ValueError('Duplicate provider event')
    for event in combined:
        eid=event['id'];a=NAMES.get(event.get('away_team'),event.get('away_team',''));h=NAMES.get(event.get('home_team'),event.get('home_team',''))
        t=_clock(event.get('commence_time'));possible=teams.get((a,h),[]);exact=[f for f in possible if t and f['scheduled_start_utc']==t]
        if event.get('sport_key')!=SPORT:raise ValueError('Wrong sport in the NFL catalog')
        if len(exact)==1:
            f=exact[0];g=f['game_id'];mapping='Official teams and kickoff matched';linked=g
            if g in bymatch:raise ValueError('Multiple subscribed events map to the same official fixture')
        else:
            mapping='Ordered teams match; official kickoff unresolved or different' if possible else 'No verified official team and kickoff match'
            g='PROVIDER_'+eid;linked='';f={'game_id':g,'official_game_id':'','season':'','season_type':'PROVIDER ONLY','week':'','away':a,'home':h,'fixture_status':'Provider event','scheduled_start_utc':t,'official_source_url':'','official_source_sha256':''}
            by_id[g]=f
        capture=observed.get(eid) or observed.get(g) or {};receipt=capture.get('receipt') or {};body=capture.get('event');err=capture.get('error')
        fp=receipt.get('raw_sha256') or receipt.get('sha256') or '';when=receipt.get('received_utc') or ''
        if body and (body.get('id')!=eid or body.get('sport_key')!=SPORT or body.get('away_team')!=event.get('away_team') or body.get('home_team')!=event.get('home_team') or _clock(body.get('commence_time'))!=t):body=None;err='Paid event body and catalog identity conflict'
        if body and (not when or not re.fullmatch(r'[a-f0-9]{64}',fp)):body=None;err='Paid event response lacks a verified clock or digest'
        books=[b for b in (body or {}).get('bookmakers',[]) if b.get('key')=='kalshi']
        offered=sorted({m['key'] for b in books for m in b.get('markets',[])})
        row={'provider_event_id':eid,'discovery':'Unfiltered current inventory' if eid in base_ids else 'Archived ID checked directly','game_id':linked,'provider_away':event.get('away_team',''),'provider_home':event.get('home_team',''),'provider_kickoff_utc':t,'identity_status':mapping,'possible_official_ids':','.join(x['game_id'] for x in possible),'event_response_utc':when,'event_response_sha256':fp,'kalshi_book_present':bool(books) if body else '', 'provider_markets':','.join(offered),'source_gap':str(err or '') if body is None else ''}
        catalog.append(row);bymatch[g]=(row,body,receipt)
    fixtures=[];markets=[]
    for g,f in sorted(by_id.items(),key=lambda x:(x[1]['season_type'],str(x[1]['scheduled_start_utc'] or '9999'),x[0])):
        ev,body,rec=bymatch.get(g,({},None,{}));three=[]
        for m in MARKETS:
            hist=history.get((g,m),[]);p=prior.get((g,m),{});nat=native.get((g,m),set())
            ht=next((r for r in hist if r.get('native_representative') or r.get('native_exact_target_available')=='1'),{})
            hp=[r for r in hist if _count(r.get('reported_tickers')) or _count(r.get('same_contract_pairs'))]
            histproof=bool(ht or hp or nat or p)
            row=dict(game_id=g,market=m,season=f['season'],season_type=f['season_type'],week=f['week'],away=f['away'],home=f['home'],scheduled_start_utc=f['scheduled_start_utc'],fixture_status=f['fixture_status'],provider_event_id=ev.get('provider_event_id',''),calendar_identity=ev.get('identity_status',''),kalshi_book_present=ev.get('kalshi_book_present',''),market_keys='',listed_tickers=0,same_ticker_pairs=0,one_sided_tickers=0,selected_ticker='',yes_terms='',no_terms='',yes_gross='',no_gross='',lower_gross='',control='',offer_quote_utc='',captured_utc=ev.get('event_response_utc',''),source_sha256=ev.get('event_response_sha256',''),reason='',prior_listing_or_issue=histproof,historical_selected_ticker=ht.get('native_representative',''),historical_native_target_status=ht.get('native_target_status',''),historical_binary_grade=ht.get('binary_grade_available',''),historical_paid_tickers=max([_count(r.get('reported_tickers')) for r in hp] or [0]),native_listed_contracts=len(nat),native_active_contracts=len(active.get((g,m),set())),native_event_tickers=",".join(sorted(native_events.get((g,m),set()))),latest_model_pick=p.get('saved_pick') or p.get('pick',''),latest_model_quote_utc=p.get('saved_quote_utc') or p.get('quote_observed_utc',''),latest_model_issue_utc=p.get('saved_issue_utc') or p.get('issued_utc',''),original_forecast_utc=p.get('original_forecast_utc') or p.get('forecast_issued_utc',''),current_offer_eligible_for_completed_validation=False)
            if not ev:row['current_status']='Outside current provider event inventory' if inventory_receipt else 'Current provider inventory unavailable'
            elif body is None:row.update(current_status='Event response unavailable',reason=ev.get('source_gap',''))
            else:
                markets_on_book=[x for b in body.get('bookmakers',[]) if b['key']=='kalshi' for x in b.get('markets',[]) if KEY_MAP.get(x['key'])==m]
                row['market_keys']=','.join(sorted(set(x['key'] for x in markets_on_book)))
                book=opened_book({'away':f['away'],'home':f['home'],'start':ev['provider_kickoff_utc']},m,body,rec,allow_inplay=True)
                pair=selected_pair(book['pairs'],m)
                row.update(listed_tickers=book['listed'],same_ticker_pairs=len(book['pairs']),one_sided_tickers=len({k[0] for k in book['single']}-set(book['pairs'])),reason=book['reason'] or '')
                if pair:
                    y,n=pair['yes_gross'],pair['no_gross']
                    row.update(current_status='Two-sided same-ticker offer',selected_ticker=pair['ticker'],yes_terms=pair['yes_label'],no_terms=pair['no_label'],yes_gross=str(y),no_gross=str(n),lower_gross=str(min(y,n)),control=pair['yes_label'] if y<n else pair['no_label'],offer_quote_utc=pair['clock'])
                elif markets_on_book:row['current_status']='Offered with no verified two-sided ticker'
                elif ev['kalshi_book_present']:row['current_status']='Market absent on current Kalshi book'
                else:row['current_status']='Kalshi bookmaker absent on this event'
            checks=archived_checks.get(g,[]);row.update(archived_direct_ids=','.join(sorted({r['provider_event_id'] for r in checks if r.get('provider_event_id')})),archived_direct_status=','.join(sorted({str(r.get('http_status') or r.get('status','')) for r in checks})),archived_direct_last_response_utc=max([r.get('received_utc','') for r in checks] or ['']))
            forecast=projections.get(g,{})
            row.update(projected_away_points=forecast.get('away_score',''),projected_home_points=forecast.get('home_score',''),score_model_issue_utc=forecast.get('forecast_issue_utc',''),score_model_status=forecast.get('forecast_status',''))
            three.append(row);markets.append(row)
        forecast=projections.get(g,{})
        fixtures.append(dict(**f,projected_away_points=forecast.get('away_score',''),projected_home_points=forecast.get('home_score',''),score_model_issue_utc=forecast.get('forecast_issue_utc',''),score_model_status=forecast.get('forecast_status',''),provider_event_id=ev.get('provider_event_id',''),provider_capture_utc=ev.get('event_response_utc',''),current_inventory=ev.get('provider_event_id') in base_ids,archived_direct_ids=three[0]['archived_direct_ids'],archived_direct_status=three[0]['archived_direct_status'],archived_direct_last_response_utc=three[0]['archived_direct_last_response_utc'],has_current_kalshi_book=ev.get('kalshi_book_present',''),current_offered_markets=sum(bool(r['market_keys']) for r in three),current_paired_markets=sum(bool(r['same_ticker_pairs']) for r in three),ever_observed_market_or_issued=sum(bool(r['prior_listing_or_issue'] or r['listed_tickers']) for r in three),native_listed_markets=sum(bool(r['native_listed_contracts']) for r in three),native_active_markets=sum(bool(r['native_active_contracts']) for r in three),native_listed_contracts=sum(r['native_listed_contracts'] for r in three),**{r['market']+'_native_contracts':r['native_listed_contracts'] for r in three},**{r['market']+'_status':r['current_status'] for r in three},**{r['market']+'_pick':r['latest_model_pick'] for r in three}))
    _csv(folder/'season-fixture-census.csv',fixtures)
    _csv(folder/'season-market-census.csv',markets)
    direct_only=[r for r in catalog if r['provider_event_id'] not in base_ids]
    _csv(folder/'additional-direct-events.csv',direct_only,('provider_event_id','game_id','identity_status','kalshi_book_present','provider_markets'))
    catalog=[r for r in catalog if r['provider_event_id'] in base_ids]
    _csv(folder/'provider-events.csv',catalog,('provider_event_id','game_id','identity_status'))
    _csv(folder/'unmatched-provider-events.csv',[r for r in catalog if not r['game_id']],('provider_event_id','provider_away','provider_home','provider_kickoff_utc','identity_status','possible_official_ids','kalshi_book_present','provider_markets'))
    summary={'asof_utc':checked,'inventory_scope':'Complete current NFL provider event index, without time or club filters','inventory_proven':bool(inventory_receipt),'inventory_receipt_utc':(inventory_receipt or {}).get('received_utc'),'inventory_sha256':(inventory_receipt or {}).get('raw_sha256') or (inventory_receipt or {}).get('sha256'),'official_fixtures':sum(r['season_type']!='PROVIDER ONLY' for r in fixtures),'official_by_phase':dict(Counter(r['season_type'] for r in fixtures if r['season_type']!='PROVIDER ONLY')),'catalog_events':len(catalog),'additional_direct_events':len(direct_only),'archived_direct_checks':sum(len(cs) for cs in archived_checks.values()),'matched_catalog_events':sum(bool(r['game_id']) for r in catalog),'unmatched_catalog_events':sum(not r['game_id'] for r in catalog),'kalshi_books_now':sum(r['kalshi_book_present'] is True for r in catalog),'paid_event_responses':sum(bool(r['event_response_sha256']) for r in catalog),'official_plus_unmatched_rows':len(fixtures),'market_rows':len(markets),'offered_markets':dict(Counter(r['market'] for r in markets if r['market_keys'])),'two_sided_markets':dict(Counter(r['market'] for r in markets if r['same_ticker_pairs'])),'ever_observed_official_games':sum(bool(r['ever_observed_market_or_issued']) and r['season_type']!='PROVIDER ONLY' for r in fixtures),'source_errors':[r for r in catalog if r['source_gap']],'files':{f:hashlib.sha256((folder/f).read_bytes()).hexdigest() for f in ('season-fixture-census.csv','season-market-census.csv','provider-events.csv','unmatched-provider-events.csv')}}
    (folder/'season-census-receipt.json').write_text(json.dumps(summary,indent=2)+'\n')
    return summary
