"""Score registered NCAA policies on The Odds API Kalshi rows observed by T-15. No network or main run."""
import argparse,collections,csv,datetime as dt,gzip,hashlib,io,json,math,sys,zipfile
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo
import shared_provider as provider

def read(p):return json.loads(p.read_bytes())
def writecsv(path,rows):
    rows=list(rows);cols=list(dict.fromkeys(k for r in rows for k in r))
    with (gzip.open if path.suffix=='.gz' else open)(path,'wt',newline='') as st:
        writer=csv.DictWriter(st,cols);writer.writeheader();writer.writerows(rows)
def dated_rec(receipt,event,history):
    raw=receipt['data']
    return dict(receipt,data={**raw,'data':event} if history else event)
def prepare(args):
    root=Path(args.out).resolve();root.mkdir(parents=True,exist_ok=True)
    sys.path.insert(0,str(Path(args.owner_pyz).resolve()))
    import validation,saved_distributions
    owner=zipfile.ZipFile(args.owner_zip);pyz=zipfile.ZipFile(args.owner_pyz)
    fixtures=read(Path(args.fixtures));fixtures=fixtures if isinstance(fixtures,list) else list(fixtures.get('fixtures',fixtures).values())
    seeds='seeds/'+args.league+'/'
    assets=json.loads(pyz.read(seeds+'validation_assets.json'))
    before=json.loads(owner.read('state/fixtures.json'));base={f['game_id']:f for f in before}
    for k,v in json.loads(owner.read('state/asset_updates.json')).items():assets.setdefault(k,{}).update(v)
    if 'state/official_score_clocks.json' in owner.namelist():assets['score_clocks'].update(json.loads(owner.read('state/official_score_clocks.json')))
    for f in fixtures:
        g=f['game_id'];old=assets['score_clocks'].get(g)
        if f.get('status')!='completed' or None in (f.get('away_points'),f.get('home_points')) or not f.get('schedule_observed_at') or not f.get('source_sha256'):continue
        if old and (old.get('home_points'),old.get('away_points'))==(f['home_points'],f['away_points']):continue
        assets['score_clocks'][g]=dict(home=f['home'],away=f['away'],home_points=f['home_points'],away_points=f['away_points'],available_at=f['schedule_observed_at'],source_hashes=[f['source_sha256']],source='official observed final')
    asof=dt.datetime.now(dt.timezone.utc);history=validation.score_history(fixtures,assets,asof)
    by_day=collections.defaultdict(list);uniq=collections.Counter((f.get('source_date'),f.get('home_native_id'),f.get('away_native_id')) for f in fixtures)
    for f in fixtures:
        f['verified_unique_pair_date']=bool(f.get('home_native_id') and f.get('away_native_id') and uniq[f.get('source_date'),f['home_native_id'],f['away_native_id']]==1)
        by_day[f.get('source_date')].append(f)
    accepted={};missing=collections.defaultdict(set);attempted=set();altattempt=set();query_ids=set();n_queries=0;fees=0;sources=[];n_failed=0
    receipts=Path(args.odds_dir)
    def rank(r):return provider.moment(r['snapshot_time']),provider.moment(r['quote_time']),r['observed_pairs'],r['event_level'],r['source_sha256']
    for p in sorted(receipts.glob('*.json')):
        rec=read(p); params=rec.get('params',{})
        if not rec.get('route','').startswith('historical/') or params.get('bookmakers')!='kalshi':continue
        n_queries+=1;fees+=int(rec.get('cost') or 0);request_t=provider.moment(params['date']);attempted.add(request_t);event_level='/events/' in rec['route']
        body=receipts/'bodies'/(rec['sha256']+'.json')
        if not body.exists() or hashlib.sha256(body.read_bytes()).hexdigest()!=rec['sha256']:raise ValueError('provider response hash mismatch '+p.name)
        sources.append(dict(file=p.name,request_time=params['date'],received_at=rec['received_at'],snapshot=(rec['data'].get('timestamp') if isinstance(rec['data'],dict) else None),markets=params.get('markets'),source_sha256=rec['sha256'],http_status=rec.get('http_status'),cost=rec.get('cost')))
        if rec.get('http_status',200)!=200:n_failed+=1;continue
        data=rec.get('data',{});events=data.get('data',[]) if isinstance(data,dict) else []
        if isinstance(events,dict):events=[events]
        for e in events:
            if not e.get('commence_time'):continue
            day=provider.moment(e['commence_time']).astimezone(ZoneInfo('America/New_York')).date().isoformat()
            ms=[f for f in by_day.get(day,[]) if provider.matches(f,e)]
            if len(ms)!=1:continue
            f=ms[0];gid=f['game_id'];tip=provider.moment(f['scheduled_start']);cut=tip-dt.timedelta(minutes=15)
            if f['status']!='completed' or cut!=request_t:continue
            query_ids.add(gid)
            if event_level:altattempt.add(gid)
            scope=dated_rec(rec,e,True)
            for m in ('winner','spread','total'):
                key=(gid,m);out=provider.select(f,scope,m,cutoff=cut)
                if not out.get('selection'):
                    missing[key].add(out.get('reason') or 'no two prices for same winner comparison');continue
                # Require the alternate surface for a full provider line search. Bulk gets a separately marked restricted view.
                if m!='winner' and (not event_level or 'alternate_'+{'spread':'spreads','total':'totals'}[m] not in params.get('markets','').split(',')):
                    missing[key].add('event-level alternate surface not retrieved or lacks usable opposing offer');continue
                out['event_level']=event_level;out['request_file']=p.name
                if key not in accepted or rank(out)>rank(accepted[key]):accepted[key]=out
    decisions=[];targets=[];gaprows=[];stats=collections.defaultdict(list);fixture_targets=collections.defaultdict(dict)
    for f in sorted(fixtures,key=lambda f:(f.get('source_date',''),f['game_id'])):
        if f['status']!='completed':continue
        gid=f['game_id'];tip=validation.timestamp(f.get('scheduled_start'));cut=tip-dt.timedelta(minutes=15) if tip else None
        x,_=validation.clocked_issues(f,assets,cut,asof);previous=history.get(gid,{})
        official=dict(game_id=gid,away=f['away'],home=f['home'],away_final=f.get('away_points'),home_final=f.get('home_points'),cutoff_utc=provider.iso(cut) if cut else None,schedule_known_at=f.get('schedule_published_at'))
        for m in ('winner','spread','total'):
            key=(gid,m);d=accepted.get(key)
            if not d:
                reason='historical provider request for official cutoff missing' if cut not in attempted else 'no uniquely matched Kalshi market for this fixture and cutoff'
                if gid in query_ids and m!='winner' and gid not in altattempt:reason='event-level alternate menu unavailable'
                gaprows.append(dict(**official,market=m,reason=' / '.join(sorted(missing[key])) or reason));continue
            s=dict(d['selection']);s['threshold']=float(Fraction(str(s['threshold']))) if s.get('threshold') is not None else None
            ctl=s['shorter_side'];predx=x.get('winner_pick') if m=='winner' else None
            if not predx:predx=validation.forecast_side(m,x.get('home_margin'),x.get('predicted_total'),f,s)[0]
            hs={k:validation.forecast_side(m,previous.get(k,{}).get('margin'),previous.get(k,{}).get('total'),f,s) for k in (2,5,10)}
            if m=='winner':ctl=s['yes_team'] if ctl=='YES' else s['no_team'] if ctl=='NO' else None
            actual=None;home,away=f.get('home_points'),f.get('away_points')
            if home is not None and away is not None:
                if m=='winner' and home!=away:actual=f['home'] if home>away else f['away']
                if m!='winner' and s.get('ticker') and Fraction(s['threshold']).denominator==2:
                    actual=validation.forecast_side(m,home-away,home+away,f,s)[0]
            row=dict(**official,market=m,event_id=d['event_id'],ticker=s.get('ticker'),source_market=s.get('source_market'),provider_contract_id=s['provider_contract_id'],line=s['threshold'],yes_label=s['yes_label'],no_label=s['no_label'],yes_gross=s['yes_gross'],no_gross=s['no_gross'],observed_pairs=d['observed_pairs'],native_identity_class=s.get('identity_class'),native_order_for_yes_label=s.get('native_order_for_yes_label'),native_order_for_no_label=s.get('native_order_for_no_label'),control_missing_reason='equal payout with unverified native NO orientation' if not ctl else None,provider_snapshot_utc=d['snapshot_time'],provider_quote_utc=d['quote_time'],quote_age_at_cutoff_seconds=(cut-provider.moment(d['quote_time'])).total_seconds(),request_receipt_utc=d['received_at'],source_sha256=d['source_sha256'],original_score_issue_at=x.get('forecast_issued_at'),last_feature_at=x.get('latest_feature_at'),provider_control=ctl,official_score_side=actual,exact_t15_proven=False,full_native_menu_proven=False,issue_class='retrospective repricing at last provider observation by T−15')
            targets.append(row);fixture_targets[gid][m]=row
            if not actual:
                gaprows.append(dict(**official,market=m,reason='official numeric score, shared native instrument identifier or unambiguous opposing half-point terms unavailable'));continue
            votes={}
            for pol in validation.POLICIES:
                if pol=='reverse_score5_total_else_market' and m!='total':continue
                votes[pol]=validation.choose(pol,predx,hs,m,ctl)
            if m!='winner':
                law=saved_distributions.reprice(args.league,f,cut,s,m,assets);side=(law or {}).get('side')
                votes['frozen_residual_distribution']=(side,'direct')
                votes['frozen_residual_else_market']=(side or ctl,'direct' if side else 'fallback')
            for pol,(pick,route) in votes.items():
                rec=dict(**row,policy=pol,pick=pick,actual=actual,control=ctl,correct=pick==actual if pick else None,route=route if pick else 'missing')
                stats[(m,pol)].append(rec);decisions.append(rec)
    totals={m:{p:validation.statistics(rows) for (mk,p),rows in stats.items() if mk==m} for m in ('winner','spread','total')}
    leaders={}
    for m,pols in totals.items():
        eligible=[(p,z) for p,z in pols.items() if z['graded'] and z['graded']==z['eligible_settled']]
        if eligible:
            p,z=min(eligible,key=lambda t:(-t[1]['correct'],t[0]));leaders[m]=dict(policy=p,**z)
    triple=set.intersection(*[{r['game_id'] for r in decisions if r['market']==m and r['policy']=='timely_saved_points' and r['pick'] is not None and r['control'] is not None} for m in ('winner','spread','total')])
    common={m:validation.statistics([r for r in decisions if r['market']==m and r['policy']=='timely_saved_points' and r['game_id'] in triple]) for m in ('winner','spread','total')}
    census=sum(f['status']=='completed' for f in fixtures);registered=len({r['policy'] for r in decisions});total_counts=dict(collections.Counter(t['market'] for t in targets));gap_counts={m:dict(collections.Counter(x['reason'] for x in gaprows if x['market']==m)) for m in ('winner','spread','total')}
    summary=dict(league=args.league,as_of_utc=provider.iso(asof),announced=len(fixtures),completed=census,cohort='Historical The Odds API Kalshi observation at or before official T−15',grading='Official final scores determine which named team or half-point term won. Both line legs carry the same native ticker. Unresolved equal-payout native-NO orientation leaves the control missing. Native settlement, execution, and complete market universe remain unverified.',queries=n_queries,query_failures=n_failed,credits_summed=fees,distinct_cutoff_requests=len(attempted),uniquely_matched_fixtures=len(query_ids),fixtures_with_event_level_response=len(altattempt),observed_targets=total_counts,resolved_named_sides=dict(collections.Counter(r['market'] for r in targets if r['official_score_side'] is not None)),unresolved_equal_payout_controls=dict(collections.Counter(r['market'] for r in targets if not r['provider_control'])),gaps=gap_counts,policy_scorecards=totals,full_resolved_leaders=leaders,matched_three_market_saved_points=common,registered_policies_evaluated=registered,independent_forward_issues=0)
    writecsv(root/'provider-validation-rows.csv.gz',decisions);writecsv(root/'provider-targets.csv',targets);writecsv(root/'provider-gaps.csv.gz',gaprows);writecsv(root/'provider-receipts.csv.gz',sources)
    writecsv(root/'provider-validation.csv',[dict(market=m,policy=p,**z) for m,pp in totals.items() for p,z in pp.items()])
    (root/'provider-scorecard.json').write_text(json.dumps(summary,indent=2,default=str)+'\n')
    md=['# '+('Women’s' if args.league=='ncaaw' else 'Men’s')+' observed Kalshi prices from The Odds API','',f'{len(fixtures):,} announced fixtures and {census:,} finals. {n_queries:,} historical responses covered {len(attempted):,} distinct requested T−15 timestamps. {len(altattempt):,} matched fixtures had an event-level response that requested alternate lines. Each target retained the latest eligible provider snapshot, both opposing labels and its original update time. The two gross payouts reflect displayed provider prices.','','| Market | Targets | Saved forecast correct / graded | Model vs shorter payout on matched rows | Full resolved leader |','|---|---:|---:|---:|---|']
    for m in ('winner','spread','total'):
        z=totals[m].get('timely_saved_points',{});lead=leaders.get(m,{})
        md.append(f"| {m} | {total_counts.get(m,0)} | {z.get('correct',0)}/{z.get('graded',0)} | {z.get('matched_model_correct',0)} vs {z.get('matched_control_correct',0)} / {z.get('matched_control',0)} | "+(f"{lead['policy']} · {lead['correct']}/{lead['graded']}" if lead else 'Unavailable')+' |')
    md+=['','Each market uses its own denominator. Full resolved leaders were selected on the current season. The [registered policy scorecard](provider-validation.csv) includes direct and fallback support, disagreement counts, 95% Wilson intervals and the number of additional correct picks needed for 70%.','','[Selected provider targets and clocks](provider-targets.csv) · [Matched rows](provider-validation-rows.csv.gz) · [All missing fixtures and inputs](provider-gaps.csv.gz) · [Source receipt hashes](provider-receipts.csv.gz) · [Three-market common rows](provider-scorecard.json)']
    (root/'provider-scorecard.md').write_text('\n'.join(md)+'\n')
    print(json.dumps(dict(league=args.league,completed=census,targets=total_counts,queries=n_queries,registered=registered,common=len(triple),leaders={m:[v['policy'],v['correct'],v['graded'],v['matched_control_correct']] for m,v in leaders.items()})),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('league','owner-zip','owner-pyz','odds-dir','fixtures','out'):ap.add_argument('--'+k,required=True)
    prepare(ap.parse_args())
