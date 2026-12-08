"""Join official NCAA owner fixture ledgers to Kalshi event metadata and separately dated prices."""
import argparse
import csv
import gzip
import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

MARKETS = ('winner','spread','total')
EAST = ZoneInfo('America/New_York')
PACIFIC = ZoneInfo('America/Los_Angeles')


def rows(path):
    opener = gzip.open if str(path).endswith('.gz') else open
    with opener(path,'rt',encoding='utf-8',newline='') as file:
        return list(csv.DictReader(file))


def write(path, records, fields):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8',newline='') as file:
        writer = csv.DictWriter(file,fieldnames=fields,extrasaction='ignore',lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def stamp(s):
    return datetime.fromisoformat(s.replace('Z','+00:00'))


def key(s):
    s = unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
    s = re.sub(r'\bst\.?\b','state',s)
    return re.sub('[^a-z0-9]','',s)


def event_id(ticker):
    return '-'.join((ticker or '').split('-')[:2]) if '-' in (ticker or '') else ''


def date_on_ticker(ticker):
    match = re.search(r'-(\d{2}[A-Z]{3}\d{2})',ticker)
    if match:
        try:
            return datetime.strptime(match.group(1),'%y%b%d').date().isoformat()
        except ValueError:
            pass
    return ''


def sides(title):
    base = title.split(':')[0].strip()
    parts = re.split(r'\s+vs\.?\s+',base,flags=re.I)
    if len(parts)==1:
        parts=re.split(r'\s+at\s+',base,flags=re.I)
    return parts if len(parts)==2 else []


def joined(values):
    return ' | '.join(sorted(set(filter(None,values))))


def build(args):
    evidence=args.evidence
    fixtures={}
    for league,path in [('ncaam',args.men_fixtures),('ncaaw',args.women_fixtures)]:
        for row in rows(path):
            if row['league']!=league or row['game_id'] in fixtures:raise ValueError('Duplicate fixture or wrong division')
            row['owner_status']=row['status']
            row['owner_scheduled_start']=row.get('scheduled_start','')
            fixtures[row['game_id']]=row
    for league, week_file in [('ncaam',getattr(args,'men_week',None)),('ncaaw',getattr(args,'women_week',None))]:
        if not week_file:continue
        seen=set()
        for row in rows(week_file):
            gid=row['game_id']
            if gid in seen or gid not in fixtures or row['league']!=league:
                raise ValueError('Quote issue overlay has a duplicate or unknown fixture')
            seen.add(gid)
            fixture=fixtures[gid]
            if any(fixture.get(k,'')!=row.get(k,'') for k in ('home','away','scheduled_start')):
                raise ValueError('Quote issue overlay differs from owner fixture identity')
            for key_,value in row.items():
                if key_.startswith('pregame_'):
                    fixture[key_]=value
            if row.get('as_of_utc'):fixture['market_board_as_of_utc']=row['as_of_utc']
    witness_path=getattr(args,'school_clocks',None)
    witnesses={r['game_id']:r for r in rows(witness_path) if not r.get('conflict') and r.get('status')=='authenticated pregame school publication'} if witness_path else {}
    refresh=rows(args.official) if args.official else []
    for r in refresh:
        gid=r['game_id']
        if gid not in fixtures:
            fixtures[gid]=dict(league=r['league'],game_id=gid,owner_status='',season=args.season)
        f=fixtures[gid]
        if f.get('as_of_utc') and stamp(r['official_observed_utc']) < stamp(f['as_of_utc']):continue
        f.update({k:r[k] for k in ('away','home','status','scheduled_start','official_observed_utc')})
        f['official_source_sha256']=r['source_sha256']
        f['official_presence']=r.get('official_presence','returned on dated NCAA scoreboard')
        f['ncaa_reported_tip_utc']=r['scheduled_start']
        f['school_witness_url']=''
        if r['status']=='completed' and r.get('home_final','')!='' and r.get('away_final','')!='':
            f['home_final'],f['away_final']=r['home_final'],r['away_final']
        witness=witnesses.get(gid)
        if witness:
            if witness['school_tip_utc']!=f['owner_scheduled_start'] or r['scheduled_start'] or not witness['school_url']:
                raise ValueError('Independent school time disagrees with signed fixture or official current source')
            f['scheduled_start']=witness['school_tip_utc']
            f['school_witness_url']=witness['school_url']
        f['official_eastern_date']=r['date_eastern']
        if f['scheduled_start']:f['date_pacific']=stamp(f['scheduled_start']).astimezone(PACIFIC).date().isoformat()
        elif not f.get('date_pacific'):f['date_pacific']=r['date_eastern']
    normalize=json.loads((evidence/'normalized-name-aliases.json').read_text())
    def norm(s):
        value=key(s)
        return normalize.get(value,value)
    aliases=defaultdict(set)
    for r in rows(evidence/'team-aliases.csv.gz'):
        aliases[(r['league'],r['official'])].add(norm(r['alias']))
    by_day=defaultdict(list)
    for gid,r in fixtures.items():
        start=r.get('scheduled_start')
        r['official_eastern_date']=r.get('official_eastern_date') or (stamp(start).astimezone(EAST).date().isoformat() if start else r['date_pacific'])
        for day in set((r['official_eastern_date'],r['date_pacific'])):
            by_day[(r['league'],day)].append(gid)
        for role in ('home','away'):aliases[r['league'],r[role]].add(norm(r[role]))
    binding=defaultdict(set)
    for b in rows(evidence/'prior-bindings.csv.gz'):
        if b['game_id'] in fixtures:binding[b['event_ticker']].add(b['game_id'])
    hist={}
    recovered_provider = {}
    if getattr(args,'recovered_provider',None):
        for r in rows(args.recovered_provider):
            gid = r['game_id']
            marker = (gid,r['market'])
            if marker in recovered_provider or gid not in fixtures or r['market'] not in MARKETS:
                raise ValueError('Duplicate or invalid recovered historical market')
            if stamp(r['cutoff_utc']) != stamp(fixtures[gid]['cutoff_utc']) or stamp(r['provider_snapshot_utc'])>stamp(r['cutoff_utc']):
                raise ValueError('Recovered provider snapshot falls beyond the owner cutoff')
            if r['provider_quote_utc'] and stamp(r['provider_quote_utc'])>stamp(r['provider_snapshot_utc']):
                raise ValueError('Recovered price is later than its source snapshot')
            recovered_provider[marker] = r
    prior_provider = rows(evidence/'provider-observations.csv.gz')
    for r in prior_provider+[r for r in recovered_provider.values() if r['provider_quote_utc']]:
        gid=r['game_id']
        if gid not in fixtures:continue
        if r['ticker']:binding[event_id(r['ticker'])].add(gid)
        k=(gid,r['market'])
        if k in hist and hist[k]!=r:raise ValueError(f'Conflict in historical provider row {k}')
        hist[k]=r
    for gid,r in fixtures.items():
        for m in MARKETS:
            for col in (m+'_ticker',m+'_original_native_ticker','pregame_'+m+'_ticker'):
                t=event_id(r.get(col))
                if t:binding[t].add(gid)
    start=int(args.season[:4]); early=f'{start}-07-01';late=f'{start+1}-06-30'
    events=[]
    def match_pair(gid,pair):
        if len(pair)!=2:return False
        r=fixtures[gid];a,h=aliases[r['league'],r['away']],aliases[r['league'],r['home']]
        x,y=map(norm,pair)
        return x!=y and ((x in a and y in h) or (x in h and y in a))
    catalog=rows(args.catalog)
    # Extend the dated name registry using two-team events already bound by their IDs.
    # A known opposing team anchors the orientation, and conflicting new aliases are excluded.
    inferred=defaultdict(set)
    for e in catalog:
        prior=binding.get(e['event_ticker'],set())
        pair=sides(e['title'])
        if len(prior)!=1 or len(pair)!=2:continue
        r=fixtures[next(iter(prior))]
        if date_on_ticker(e['event_ticker']) not in {r['official_eastern_date'],r['date_pacific']}:continue
        x,y=map(norm,pair)
        if x==y:continue
        for this,other in [('home','away'),('away','home')]:
            known=aliases[r['league'],r[this]]
            otherknown=aliases[r['league'],r[other]]
            for a,b in ((x,y),(y,x)):
                if a in known and a not in otherknown and b not in known:
                    inferred[r['league'],b].add(r[other])
    for (l,a),names in inferred.items():
        if len(names)==1:aliases[l,next(iter(names))].add(a)
    for e in catalog:
        day=date_on_ticker(e['event_ticker'])
        if day and not early<=day<=late:continue
        pair=sides(e['title'])
        found={g for g in by_day[e['league'],day] if match_pair(g,pair)}
        prior=binding[e['event_ticker']]
        if len(prior)==1 and (not found or found==prior):
            g=next(iter(prior))
            if day in {fixtures[g]['official_eastern_date'],fixtures[g]['date_pacific']} or match_pair(g,pair):
                found=prior;method='recorded native event or instrument tied to an official game ID'
            else:found=set();method='prior binding lacks matching date or named teams'
        elif prior and found!=prior:found=set();method='conflicting prior identity records'
        elif len(found)==1:method='unique official fixture on listed date with two registered team aliases'
        else:method='both named opponents unavailable in exchange title' if not pair else 'unique same-date two-team identity unavailable'
        e.update(event_date=day,game_id=next(iter(found)) if len(found)==1 else '',join_basis=method,
                 candidate_game_ids=joined(prior|found),title_pair=tuple(sorted(key(k) for k in pair)))
        events.append(e)
    # Keep nearby date candidates visible as unresolved; never merge events on proximity.
    exact_days=defaultdict(set)
    for r in fixtures.values():exact_days[r['league']].add(r['official_eastern_date'])
    groups=defaultdict(set)
    def group(e):
        return (e['league'],e['event_date'],e['title_pair'])
    for e in events:
        if e['game_id'] and len(e['title_pair'])==2:groups[group(e)].add(e['game_id'])
    for e in events:
        anchors=groups[group(e)]
        if not e['game_id'] and len(anchors)==1 and not e['candidate_game_ids'] and len(e['title_pair'])==2:
            e['game_id']=next(iter(anchors))
            e['join_basis']='same named two teams and original date as independently bound companion series'
    for e in events:
        if e['game_id'] or not e['event_date']:continue
        day=date.fromisoformat(e['event_date'])
        nearer=set()
        for other in exact_days[e['league']]:
            if not other or abs((date.fromisoformat(other)-day).days)>3:continue
            nearer.update(gid for gid in by_day[e['league'],other] if match_pair(gid,sides(e['title'])))
        if nearer:
            e['candidate_game_ids']=joined(nearer | set(filter(None,e['candidate_game_ids'].split(' | '))))
            e['join_basis']='same named teams on a nearby date; reschedule identity unverified'
    milestone_file = getattr(args,'milestones',None)
    verified_milestones = []
    if milestone_file:
        by_ticker = {event['event_ticker']:event for event in events}
        reviewed = set()
        for record in rows(milestone_file):
            ticker = record['event_ticker']
            if ticker in reviewed or ticker not in by_ticker:
                raise ValueError('Duplicate or unknown milestone event')
            reviewed.add(ticker)
            event = by_ticker[ticker]
            if event['league'] != record['league'] or event['market'] != record['market']:
                raise ValueError('Milestone division or market differs from event')
            gid = record['official_game_id']
            if gid:
                fixture = fixtures[gid]
                if (not record['milestone_id'] or not record['source_sha256'] or
                    record['official_away'] != fixture['away'] or record['official_home'] != fixture['home'] or
                    stamp(record['official_tip_utc']) != stamp(fixture['scheduled_start']) or
                    stamp(record['milestone_start_utc']) != stamp(fixture['scheduled_start']) or
                    fixture['league'] != record['league'] or
                    (event['game_id'] and event['game_id'] != gid)):
                    raise ValueError('Conflicting milestone and official fixture identity')
                event['game_id'] = gid
                event['join_basis'] = 'native milestone and official fixture share both registered teams and exact start'
                event['candidate_game_ids'] = gid
                verified_milestones.append(record)
    assert len(events)==len({e['event_ticker'] for e in events})
    evidence_rows=defaultdict(list)
    for e in events:
        if e['game_id']:evidence_rows[e['game_id'],e['market']].append(e)
    uncertain_dates={(e['league'],e['event_date'],e['market']) for e in events if not e['game_id']}
    official=[]; market_rows=[]
    for gid,f in sorted(fixtures.items(), key=lambda item:(item[1]['league'],item[1].get('date_pacific',''),item[1].get('scheduled_start',''),item[0])):
        out={k:f.get(k,'') for k in ('league','season','game_id','date_pacific','scheduled_start','official_eastern_date','status','away','home','away_final','home_final','predicted_away_score','predicted_home_score','as_of_utc','official_observed_utc','official_presence','ncaa_reported_tip_utc','school_witness_url','official_source_sha256')}
        out['official_contest_id']=gid.rsplit(':',1)[-1]
        known_markets=0
        for m in MARKETS:
            es=evidence_rows[gid,m]
            p='pregame_'+m+'_'
            old=hist.get((gid,m),{})
            ids=joined(e['event_ticker'] for e in es)
            active=joined(e['event_ticker'] for e in es if e['open_in_scan']=='1')
            private_t=event_id(f.get(m+'_ticker')) or event_id(f.get(m+'_original_native_ticker')) or event_id(f.get(p+'ticker'))
            confirmed=bool(es or private_t or old or (f.get(p+'model_pick') and f.get(p+'quote_observed_at')))
            known_markets+=int(confirmed)
            if active:listing='open in exchange scan'
            elif ids:listing='listed in all-status scan; outside open results'
            elif confirmed:listing='earlier market evidence; no matched exchange event in scan'
            elif any((f['league'],d,m) in uncertain_dates for d in (f['official_eastern_date'],f.get('date_pacific',''),'')):
                listing='unresolved; an unassigned exchange event shares fixture date or lacks a date'
            elif not f.get('official_eastern_date'):
                listing='unresolved; official date unavailable'
            else:listing='no listing for this fixture on its dates in the completed series scan'
            if m=='winner':
                exact='native winner and outcome verified' if f.get('winner_settlement') else 'unverified'
                if f.get('winner_validation_quote_utc') and f.get('winner_control'):exact+='; paired cutoff price'
            else:
                exact=('certified maximum at exact cutoff' if f.get(m+'_is_certified')=='True' and f.get(m+'_ticker') else
                       'observed pair at exact cutoff' if f.get(m+'_quote_as_of') and f.get(m+'_ticker') else 'unverified')
            if f.get('owner_scheduled_start') and f.get('scheduled_start')!=f['owner_scheduled_start']:
                exact='owner cutoff schedule superseded; new target required'
            qp=f.get(p+'model_pick','');qtime=f.get(p+'quote_observed_at','');iutc=f.get(p+'side_issued_at','');gross=f.get(p+'provider_gross','')
            basis=f.get(p+'state','')
            gap=f.get(p+'refresh_issue','')
            if not qp and m=='winner' and f.get('pregame_winner_pick'):
                qp=f['pregame_winner_pick'];qtime='';iutc=f.get('pregame_forecast_issued_at','');gross='';basis='score forecast; no verified modeled-side price'
            if not basis and f['status']=='completed':basis='historical evidence'
            if not gap and not qp and f['status']=='completed':gap=f.get(m+'_observed_missing_reason') or f.get('winner_verified_missing_reason','') if m=='winner' else f.get(m+'_observed_missing_reason','')
            if not qp and not gap and f['status']=='completed':gap='no original priced decision in this owner ledger'
            if not qp and not gap and f['status']!='completed':
                gap='official start unverified' if not f.get('scheduled_start') else 'no priced pregame issue in saved owner return'
            out[m+'_listing']=listing
            out[m+'_events']=ids or private_t
            out[m+'_exact_evidence']=exact
            out[m+'_pick']=qp
            out[m+'_issue_utc']=iutc
            out[m+'_quote_utc']=qtime
            out[m+'_gross']=gross
            out[m+'_pick_basis']=basis
            out[m+'_gap']=gap
            out[m+'_provider_history_quote_utc']=old.get('provider_quote_utc','')
            out[m+'_exact_quote_utc']=f.get(m+'_validation_quote_utc' if m=='winner' else m+'_quote_as_of','')
            detail=dict(league=f['league'],game_id=gid,market=m,listed_event_tickers=ids,open_event_tickers=active,
                        earlier_native_event=private_t,provider_event_id=old.get('event_id',''),provider_ticker=old.get('ticker',''),provider_snapshot_utc=old.get('provider_snapshot_utc',''),provider_quote_utc=old.get('provider_quote_utc',''),
                        provider_line=old.get('line',''),provider_yes_label=old.get('yes_label',''),provider_no_label=old.get('no_label',''),provider_yes_gross=old.get('yes_gross',''),provider_no_gross=old.get('no_gross',''),provider_source_sha256=old.get('source_sha256',''),
                        exact_cutoff_utc=f.get('cutoff_utc',''),exact_evidence=exact,selected_native_ticker=f.get(m+'_ticker',''),exact_quote_utc=out[m+'_exact_quote_utc'],
                        original_native_side=f.get(m+'_original_native_side',''),original_native_issue_utc=f.get(m+'_original_native_issued_at',''),original_native_ticker=f.get(m+'_original_native_ticker',''),
                        recent_issue_pick=qp,recent_issue_basis=basis,recent_quote_utc=qtime,recent_issue_utc=iutc,recent_picked_gross=gross,missing_input=gap)
            market_rows.append(detail)
        out['matched_catalog_events']=sum(len(evidence_rows[gid,m]) for m in MARKETS)
        out['matched_open_events']=sum(e['open_in_scan']=='1' for m in MARKETS for e in evidence_rows[gid,m])
        out['market_evidence']=int(known_markets>0)
        official.append(out)
    out=args.out
    first=['league','game_id','official_contest_id','date_pacific','scheduled_start','status','away','home','matched_catalog_events','matched_open_events','market_evidence']
    fields=first+[c for c in official[0] if c not in first]
    event_fields=['league','market','event_ticker','title','subtitle','event_date','game_id','join_basis','candidate_game_ids','open_in_scan','all_observed_utc','open_observed_utc','event_updated_utc','series','all_page','open_page']
    listing_labels={
        'open in exchange scan':'open','listed in all-status scan; outside open results':'listed',
        'earlier market evidence; no matched exchange event in scan':'earlier',
        'unresolved; an unassigned exchange event shares fixture date or lacks a date':'unresolved',
        'unresolved; official date unavailable':'no_date',
        'no listing for this fixture on its dates in the completed series scan':'none_on_date'}
    evidence_labels={'unverified':'unverified','certified maximum at exact cutoff':'certified',
        'observed pair at exact cutoff':'observed_exact','native winner and outcome verified':'settled',
        'native winner and outcome verified; paired cutoff price':'settled_paired','unverified; paired cutoff price':'priced_outcome_unverified',
        'owner cutoff schedule superseded; new target required':'schedule_changed'}
    reduced=[]
    for raw in official:
        record={k:raw[k] for k in first}
        record.update({k:raw[k] for k in ('away_final','home_final','predicted_away_score','predicted_home_score','official_presence','official_observed_utc','official_source_sha256','ncaa_reported_tip_utc','school_witness_url')})
        for m in MARKETS:
            record[m+'_listing']=listing_labels[raw[m+'_listing']]
            record[m+'_events']=raw[m+'_events']
            record[m+'_cutoff_evidence']=evidence_labels[raw[m+'_exact_evidence']]
            for suffix in ('pick','quote_utc','issue_utc','gross'):
                record[m+'_'+suffix]=raw[m+'_'+suffix]
        reduced.append(record)
    write(out/'fixtures.csv',reduced,list(reduced[0]))
    write(out/'kalshi-games.csv',(r for r in reduced if r['market_evidence']),list(reduced[0]))
    write(out/'kalshi-events.csv',events,event_fields)
    write(out/'unmatched-events.csv',(e for e in events if not e['game_id']),event_fields)
    write(out/'open-events.csv',(e for e in events if e['open_in_scan']=='1'),event_fields)
    write(out/'market-evidence.csv',market_rows,list(market_rows[0]))
    if verified_milestones:
        market_by_id = {(row['game_id'],row['market']):row for row in market_rows}
        recovery = []
        for milestone in verified_milestones:
            detail = market_by_id[milestone['official_game_id'],milestone['market']]
            combined = {key:milestone[key] for key in ('league','market','event_ticker','milestone_id',
                        'milestone_title','native_game_status','official_game_id','official_tip_utc')}
            combined.update({key:detail[key] for key in ('exact_cutoff_utc','exact_evidence','exact_quote_utc',
                            'selected_native_ticker','provider_event_id','provider_snapshot_utc','provider_quote_utc',
                            'provider_ticker','provider_yes_label','provider_no_label','provider_yes_gross',
                            'provider_no_gross','provider_source_sha256','missing_input')})
            found = recovered_provider.get((milestone['official_game_id'],milestone['market']),{})
            for field in ('evidence','reason','observed_pairs','native_identity_class','team_win_contracts',
                          'provider_contract_id','requested_markets','provider_received_utc','source_sha256'):
                combined['recovered_'+field] = found.get(field,'')
            combined['native_identity_proven_by'] = milestone['basis']
            combined['milestone_source_utc'] = milestone['observed_utc']
            combined['milestone_source_sha256'] = milestone['source_sha256']
            recovery.append(combined)
        write(out/'milestone-market-evidence.csv',recovery,list(recovery[0]))

    months=defaultdict(list)
    for r in official:months[r['league'],r['date_pacific'][:7]].append(r)
    for (league,month),rs in months.items():
        write(out/'months'/f'{league}-{month}.csv',rs,first+[m+'_events' for m in MARKETS]+[m+'_listing' for m in MARKETS])
    info={}
    for l in ('ncaam','ncaaw'):
        ff=[r for r in official if r['league']==l];ee=[r for r in events if r['league']==l]
        info[l]=dict(fixtures=len(ff),finals=sum(r['status']=='completed' for r in ff),official_status=dict(Counter(r['status'] for r in ff)),market_evidence=sum(r['market_evidence'] for r in ff),
                     matched_games=sum(bool(r['matched_catalog_events']) for r in ff),open_games=sum(bool(r['matched_open_events']) for r in ff),
                     unavailable=sum(not r['market_evidence'] for r in ff), unresolved_unlisted_games=sum(not r['market_evidence'] and any(r[m+'_listing'].startswith('unresolved') for m in MARKETS) for r in ff), event_types={m:dict(all=sum(r['market']==m for r in ee),open=sum(r['market']==m and r['open_in_scan']=='1' for r in ee),
                     linked=sum(r['market']==m and bool(r['game_id']) for r in ee),unmatched=sum(r['market']==m and not r['game_id'] for r in ee)) for m in MARKETS},
                     undecodable_tickers=[r['event_ticker'] for r in ee if not r['event_date']])
    (out/'counts.json').write_text(json.dumps(info,indent=2)+'\n')
    return info

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for flag in ('men-fixtures','women-fixtures','catalog','evidence','out'):p.add_argument('--'+flag,required=True,type=Path)
    p.add_argument('--men-week',type=Path,help='Optional newer issued men’s Kalshi week CSV')
    p.add_argument('--women-week',type=Path,help='Optional newer issued women’s Kalshi week CSV')
    p.add_argument('--recovered-provider',type=Path,help='Additional historical provider observations or documented menu gaps')
    p.add_argument('--school-clocks',type=Path,help='Independently witnessed pregame school tip times with public source URLs')
    p.add_argument('--milestones',type=Path,help='Dated output of reconcile_milestones.py')
    p.add_argument('--official',type=Path,help='Optional dated official eight-day refresh CSV')
    p.add_argument('--season',default='2026-27')
    print(json.dumps(build(p.parse_args()),indent=2))
