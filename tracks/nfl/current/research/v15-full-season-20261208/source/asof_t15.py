"""Latest authenticated NFL quote snapshot at or before each official kickoff minus 15 minutes."""
from collections import defaultdict,Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from fractions import Fraction
from pathlib import Path
import csv,io,json,os
from nfl_odds_source import capture,historic_event,dt,stamp,sha,enc,Unavailable
from t15_support import atomic
from nearest_pregame import rows,bool_,native_anchors,matched,freeze_week,registered_primary
IDS={'winner':'V15_AT_OR_BEFORE_T15_WINNER_R1','spread':'V15_AT_OR_BEFORE_T15_SPREAD_MAXIMIN_OBSERVED_R1','total':'V15_AT_OR_BEFORE_T15_TOTAL_MAXIMIN_OBSERVED_R1'}

def distance(stamp_,cut):
    time=dt(stamp_)
    return abs((time-cut).total_seconds()),-time.timestamp()

def provider_selection(games,client,metadata,native,laws,seeds,guard,progress):
    from odds_owner import enrich
    from odds_history import stage
    first=capture(games,client,historical=True,progress=progress)
    cutoff={f['game_id']:dt(f['scheduled_start_utc'])-timedelta(minutes=15) for f in games}
    fs={f['game_id']:f for f in games};chosen={};terms={};hist=defaultdict(set);seen=defaultdict(set);empty=defaultdict(int)
    observed=defaultdict(set);best_distance={};failures=defaultdict(list);queues={};caps={}
    def consume(batch):
        if not batch:return
        for gid,o in batch.items():
            instant=(o.get('receipt') or {}).get('snapshot_utc')
            if instant and dt(instant)>cutoff[gid]:raise ValueError('Provider observation follows registered T-15')
            anchor=(first.get(gid) or {});original=anchor.get('event') or {};event=o.get('event') or {}
            o['historical_event_bound']=bool(original.get('id') and event.get('id')==original['id'] and anchor.get('inventory_receipt'))
        eligible=[fs[gid] for gid in sorted(batch)];enrich(metadata,eligible,batch,native,True)
        rows,registered=stage(eligible,batch,laws,seeds)
        for r in rows:
            gid,m=r['game_id'],r['market'];key=gid,m;f=fs[gid]
            ss=r.get('provider_snapshot_utc');cut=dt(f['scheduled_start_utc'])-timedelta(minutes=15)
            # A missing cutoff book may be followed in the archive by an earlier book with
            # incomplete native terms. Record that observed reason when no full pair qualifies.
            if key not in chosen or (key not in best_distance and r.get('reported_tickers',0)>chosen[key].get('reported_tickers',0)):chosen[key]=r
            if key not in registered:continue
            rank=distance(ss,cut)
            if key not in best_distance or rank<best_distance[key]:
                chosen[key]=r;best_distance[key]=rank;terms[key]=registered[key]
        for gid,o in batch.items():
            r=o.get('receipt') or {};ss=r.get('snapshot_utc')
            if not ss:continue
            observed[gid].add(ss)
            seen[gid].add(ss)
            book=[b for b in (o.get('event') or {}).get('bookmakers',[]) if b.get('key')=='kalshi']
            if not book:empty[gid]+=1
            for b in book:
                for m in b.get('markets',[]):hist[gid].add(m['key'])
            for n in (r.get('previous_timestamp'),):
                if n and n not in seen[gid] and dt(n)<dt(ss)<=cutoff[gid]:queues.setdefault(gid,set()).add(n)
    consume(first)
    # Warm and portable source archives can already contain a more recent usable pregame
    # observation even when an intermediate vendor frame is absent or returned HTTP 429.
    from nfl_odds_source import unpack,same_game
    game_index={o['event']['id']:gid for gid,o in first.items() if o.get('event')}
    archival=defaultdict(list);snapkeys=set()
    for data in client.seeds.values():
        doc,r=unpack(data);route=r['route']
        if not route.endswith('/odds') or not isinstance(doc,dict):continue
        historic=route.startswith('historical/');ev=doc.get('data') if historic else doc
        if not isinstance(ev,dict) or ev.get('id') not in game_index:continue
        g=game_index[ev['id']];f=fs[g];ss=doc.get('timestamp') if historic else r['received_utc']
        if not ss or dt(ss)>cutoff[g] or not same_game(f,ev,historical=True):continue
        if (g,ss,r['raw_sha256']) in snapkeys or ss in observed[g]:continue
        snapkeys.add((g,ss,r['raw_sha256']))
        archival[g].append(dict(event=ev,metadata={},receipt=dict(r,snapshot_utc=ss,previous_timestamp=doc.get('previous_timestamp') if historic else None,next_timestamp=doc.get('next_timestamp') if historic else None)))
    for i in range(max((len(v) for v in archival.values()),default=0)):
        consume({g:v[i] for g,v in archival.items() if i<len(v)})
    def round_(tasks):
        def obtain(item):
            gd,ts=item;event=(first.get(gd) or {}).get('event') or {}
            try:return gd,historic_event(client,event['id'],ts,fs[gd]['scheduled_start_utc'])
            except (Unavailable,KeyError) as ex:
                failures[gd].append(str(ex));return gd,None
        with ThreadPoolExecutor(max_workers=client.workers,thread_name_prefix='nfl-odds-brackets') as pool:
            got=dict(pool.map(obtain,tasks.items()))
        for gd,ts in tasks.items():
            queues.setdefault(gd,set()).discard(ts);seen[gd].add(ts)
        consume({k:v for k,v in got.items() if v})
    search_start=client.wire
    # The source's H2H Kalshi market reports two independent team YES orders; unsupported
    # winner NO quotes cannot be manufactured by searching neighboring polls. Search the
    # available spread and total sides and retain every original H2H receipt.
    max_calls=int(os.environ.get('NFL_ODDS_ADJACENT_WIRE_BUDGET','3000'))
    # A persisted chronological cursor advances even when the next run begins with cached gaps.
    for _ in range(0 if client.offline else 576):
        tasks={}
        for gid,qs in sorted(queues.items()):
            f=fs[gid];cut=dt(f['scheduled_start_utc'])-timedelta(minutes=15)
            candidates=sorted((v for v in qs if v not in seen[gid]),key=lambda v:distance(v,cut))
            if not candidates or failures[gid]:continue
            if int(f['season'])==2024:continue
            active=('spread','total')
            radius=max((best_distance.get((gid,k),(float('inf'),0))[0] for k in active),default=0)
            if distance(candidates[0],cut)[0]<=radius:tasks[gid]=candidates[0]
        if not tasks:break
        if client.wire-search_start>=max_calls or client.terminal or client.throttle_until>__import__('time').time():
            for gid in tasks:caps[gid]='source credit, rate or bounded wire limit'
            break
        guard();round_(tasks)
    output=[]
    for (gid,m),r in sorted(chosen.items()):
        ss=r.get('provider_snapshot_utc');cut=dt(r['cutoff_utc'])
        r.update(target_id=IDS[m],source_lane='The Odds API / Kalshi displayed paired payouts',
            acquired_at_or_before_cutoff_snapshots=len(observed[gid]),absolute_distance_seconds=distance(ss,cut)[0] if ss else None,
            signed_snapshot_offset_seconds=(dt(ss)-cut).total_seconds() if ss else None,
            search_coverage=caps.get(gid) or '; '.join(failures[gid]) or 'verified available provider snapshots',
            exact_native_eligible=False)
        output.append(r)
    return output,terms

def choose(observations):
    valid=[]
    for r in observations:
        if not r.get('ticker') or not r.get('provider_raw_sha256') or not r.get('provider_snapshot_utc'):continue
        s=dt(r['provider_snapshot_utc'])
        if s>dt(r['cutoff_utc']) or s>=dt(r['official_kickoff_utc']):continue
        if r.get('market_update_utc') and dt(r['market_update_utc'])>s:continue
        valid.append(r)
    if not valid:
        for row in observations:
            if not row.get('ticker'):return row
        return dict(observations[0],ticker=None,model_side=None,control_side=None,status='no eligible at-or-before quote',reason='All supplied paired snapshots follow T-15')
    return min(valid,key=lambda r:(*distance(r['provider_snapshot_utc'],dt(r['cutoff_utc'])),not bool_(r.get('native_exact_eligible')),r['ticker']))

def ledger_matched(row):
    """Recognize a closed native binary outcome on a pregame decision, including the serialized status."""
    status=row.get('status')
    if status=='verified native exact grade':row=dict(row,status='matched nearest-pregame grade')
    return bool(matched(row))

def add_registered_frames(candidates,public,bundle):
    """Keep every officially registered past game when provider work is bounded or interrupted."""
    import gzip
    from odds_history import historic_fixtures
    calendar=json.loads(gzip.decompress(bundle.read('odds-2024-calendar.json.gz')))['rows']
    previous,_=historic_fixtures(bundle)
    if len({r['game_id'] for r in calendar})!=285 or len({r['game_id'] for r in previous})!=285:
        raise ValueError('Historical NFL fixture register changed')
    current={r['game_id']:r for r in rows(public/'season-fixtures.csv') if r.get('fixture_status')=='COMPLETED'}
    registered=[(2024,r) for r in calendar]+[(2025,r) for r in previous]+[(2026,r) for r in current.values()]
    for year,r in registered:
        game=r['game_id'];kick=r.get('scheduled_start_utc')
        for market in IDS:
            gid=game,market
            if not candidates[gid]:
                candidates[gid].append(dict(game_id=game,season=year,week=r.get('week') or int(game.split('_')[1]),market=market,
                    cutoff_utc=stamp(dt(kick)-timedelta(minutes=15)) if kick else None,official_kickoff_utc=kick,
                    status='registered game; no verified paired snapshot',reason='No qualifying market row in this execution scope',target_id=IDS[market]))
            elif kick:
                for row in candidates[gid]:
                    if not row.get('official_kickoff_utc'):
                        row['official_kickoff_utc']=kick;row['cutoff_utc']=stamp(dt(kick)-timedelta(minutes=15))

def finish(public,bundle=None,parent=None):
    from odds_history import write_csv
    from math import sqrt
    public=Path(public);candidates=defaultdict(list)
    for r in rows(public/'odds-api-historical-ledger.csv'):candidates[r['game_id'],r['market']].append(r)
    recovered = bundle.read('historical-native-recovered.json.gz') if bundle is not None and 'data/historical-native-recovered.json.gz' in bundle.manifest else None
    for key,r in native_anchors(public,recovered).items():candidates[key].append(dict(r,target_id=IDS[key[1]]))
    # Preserve entire native historical frame when a provider panel was unavailable.
    for file,year in [('historical-2025-full-census.csv',2025),('extension-fixtures.csv',2026)]:
        for s in rows(public/file):
            key=s['game_id'],s['market'];cut=s.get('cutoff_utc')
            if key not in candidates:
                candidates[key].append(dict(game_id=key[0],market=key[1],season=year,week=int(key[0].split('_')[1]),cutoff_utc=cut,
                    official_kickoff_utc=stamp(dt(cut)+timedelta(minutes=15)) if cut else None,status='no verified paired snapshot',target_id=IDS[key[1]],reason=s.get('reason') or s.get('target_reason')))
    if bundle:
        if 'data/verified-paid-grades.json.gz' in bundle.manifest:
            from historical_native_carry import add_paid
            add_paid(candidates,bundle.read('verified-paid-grades.json.gz'))
            if 'data/verified-current-paid-grades.json.gz' in bundle.manifest:
                add_paid(candidates,bundle.read('verified-current-paid-grades.json.gz'),season=2026)
        if 'data/earlier-winner-settlement.json' in bundle.manifest:
            from native_earlier_winner import add as add_earlier_native
            add_earlier_native(candidates,public,bundle)
        add_registered_frames(candidates,public,bundle)
    from checkpoint_lineage import add_live_parent
    add_live_parent(candidates,parent,public)
    chosen=[dict(choose(v),target_id=IDS[k[1]]) for k,v in sorted(candidates.items())]
    groups=defaultdict(list)
    for r in chosen:
        r['season']=int(r['season']);r['week']=int(r['week'] or r['game_id'].split('_')[1])
        if r.get('ticker'):
            r['observed_clock_basis']='native exact recovered book' if bool_(r.get('native_exact_eligible')) else ('earlier native paired snapshot' if r.get('status')=='verified native earlier grade' else 'provider snapshot, displayed gross')
            if r.get('original_model_issue_utc') and dt(r['original_model_issue_utc'])>dt(r['provider_snapshot_utc']):raise ValueError('Forecast after selected game decision')
            if matched(r) and dt(r['settlement_utc'])<=dt(r['provider_snapshot_utc']):raise ValueError('Settlement did not follow decision')
        groups[r['season'],r['week'],r['market']].append(r)
    history=defaultdict(list);freezes=[]
    for (year,week,m),group in sorted(groups.items()):
        if not any(r.get('official_kickoff_utc') for r in group):continue
        q=freeze_week([r for r in group if r.get('official_kickoff_utc')],history[year,m]);freezes.append(q)
        for r in group:
            r['weekly_policy']=q['selected_policy'];r['weekly_freeze_utc']=q['freeze_utc']
            r['weekly_policy_side']=r.get('model_side') if q['selected_policy']=='registered saved forecast' else r.get('control_side')
        history[year,m].extend(group)
    score=[]
    for (year,m),group in sorted(history.items()):
        for pop,g in [('observed',group),('native certified',[r for r in group if bool_(r.get('native_marketwide_certified'))])]:
            for rule,col in [('two-policy weekly challenger','weekly_policy_side'),('2024-only held-out model' if year==2025 else 'saved-law replay','model_side')]:
                v=[r for r in g if matched(r)];n=len(v)
                count=sum(r[col]==r['settled_native_side'] for r in v);control=sum(r['control_side']==r['settled_native_side'] for r in v)
                z=1.959963984540054
                if n:
                    rate=count/n;d=1+z*z/n;radius=z*sqrt(rate*(1-rate)/n+z*z/(4*n*n))/d;ctr=(rate+z*z/(2*n))/d
                    lo=max(0.,ctr-radius);hi=min(1.,ctr+radius)
                else:rate=lo=hi=None
                score.append(dict(season=year,market=m,target_id=IDS[m],population=pop,rule=rule,registered_fixture_markets=len(group),paired=len([r for r in g if r.get('ticker')]),
                    matched=n,correct=count,wrong=n-count,control_correct=control,control_wrong=n-control,accuracy=rate,control_accuracy=control/n if n else None,
                    model_only=sum(r[col]==r['settled_native_side']!=r['control_side'] for r in v),control_only=sum(r['control_side']==r['settled_native_side']!=r[col] for r in v),
                    wilson_lower=lo,wilson_upper=hi,extra_correct_for_70=max(0,(7*n+9)//10-count) if n else None,
                    exactly_at_reference=sum(float(r['absolute_distance_seconds'])==0 for r in v),independent_forward=0))
    incumbent,locks=registered_primary(chosen,bundle,public) if bundle else ([],[])
    for records in (incumbent,locks):
        for r in records:r['target_id']=IDS[r['market']]
    exact,supplement=verified_scores(chosen)
    write_csv(public/'asof-t15-exact-verification.csv',exact)
    write_csv(public/'asof-t15-registered-validation.csv',supplement)
    write_csv(public/'asof-t15-primary.csv',incumbent);write_csv(public/'asof-t15-primary-folds.csv',locks)
    # The shared legacy native adapter supplies its previous status label internally.
    # Expose the actual evidentiary status on this independently dated public ledger.
    for r in chosen:
        if r['status']=='matched nearest-pregame grade':r['status']='verified native exact grade'
    write_csv(public/'asof-t15-ledger.csv',chosen);write_csv(public/'asof-t15-weekly-freezes.csv',freezes);write_csv(public/'asof-t15-scores.csv',score)
    report=dict(timing='latest verified paired snapshot at or before the official T-15 cutoff; native exact evidence preferred at equal observation time',target_ids=IDS,
        assessed_fixture_markets=len(chosen),fixture_count=len(set(r['game_id'] for r in chosen)),source_populations=dict(Counter(r.get('source_lane') or 'unresolved' for r in chosen)),
        weekly_registration='Two fixed alternatives: saved forecast with registered market fallback or shorter payout. Within-season earlier-week same-market settlements before week opening and every eligible held observation. Ties retain saved forecast. Retrospective walk-forward evaluation.',
        exact_native_verification=exact,registered_validation=supplement,independent_forward_file='forward-validation.csv',incumbent_policy='earlier_week_original',scorecard=incumbent+[r for r in score if r['rule']=='2024-only held-out model'],challenger_scorecard=score)
    atomic(public/'asof-t15-summary.json',enc(report));return report


def verified_scores(chosen):
    """Score the already frozen primary on matched observed, exact native and proven native subsets."""
    from validation import interval
    from collections import Counter
    reports=[];exact=[]
    for year in sorted({r['season'] for r in chosen}):
        for m in ('winner','spread','total'):
            frame=[r for r in chosen if r['season']==year and r['market']==m]
            for pop in ('observed','exact native observed','exact native certified'):
                subset=frame
                if pop!='observed':
                    subset=[r for r in subset if bool_(r.get('native_exact_eligible')) and r.get('provider_snapshot_utc') and dt(r['provider_snapshot_utc'])==dt(r['cutoff_utc'])]
                if pop=='exact native certified':subset=[r for r in subset if bool_(r.get('native_marketwide_certified'))]
                grade=[r for r in subset if matched(r)]
                side='incumbent_weekly_side' if year==2026 else 'model_side'
                if any(r.get(side) not in ('YES','NO') for r in grade):raise ValueError('A verified grade is missing its registered decision')
                n=len(grade);w=sum(r[side]==r['settled_native_side'] for r in grade);c=sum(r['control_side']==r['settled_native_side'] for r in grade)
                lo,hi=interval(w,n) if n else (None,None)
                score=dict(season=year,market=m,target_id=IDS[m],population=pop,registered_fixture_markets=len(frame),paired=sum(bool(r.get('ticker')) for r in subset),
                    graded=n,correct=w,wrong=n-w,matched_control_correct=c,control_wrong=n-c,accuracy=w/n if n else None,control_accuracy=c/n if n else None,
                    model_only=sum(r[side]==r['settled_native_side']!=r['control_side'] for r in grade),
                    control_only=sum(r['control_side']==r['settled_native_side']!=r[side] for r in grade),wilson_lower=lo,wilson_upper=hi,
                    more_correct_for_70=max(0,(7*n+9)//10-w) if n else None,
                    native_exact_selected=sum(bool_(r.get('native_exact_eligible')) for r in grade),same_contract_subscription_selected=sum(not bool_(r.get('native_exact_eligible')) for r in grade),
                    original_pregame_forecast_clocks=sum(bool(r.get('original_model_issue_utc')) for r in grade),new_independent_forward_issues=0)
                reports.append(score)
                if pop!='observed':exact.append(score)
    return exact,reports
