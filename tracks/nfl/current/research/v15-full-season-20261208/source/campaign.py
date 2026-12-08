"""Run the finite validated policies and lookups while the exchange admits reads."""
import csv, datetime as dt, io, json, os, re, threading, time, concurrent.futures as cf
from collections import Counter
from pathlib import Path
from t15_support import atomic,digest
from t15_runtime import ResourceController
import t15_source as native
import t15_three_market_schedule as calendar
import durable
from resume_v15 import restore_latest
from progress_v15 import verify_execution
import native_queue
import odds_owner
def enc(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def write(p,v):atomic(p,enc(v))
def dep(x):return digest(enc(x))
def receipt(*,new=0,reused=0,blocked=0,deferred=0,failed=0,fits=0,proof,details):
    return dict(tasks=sum((new,reused,blocked,deferred,failed)),new=new,reused=reused,blocked=blocked,deferred=deferred,
                failed=failed,new_fits=fits,dependency_sha256=proof,details=details)
def package_input(bundle,cache,name):
    value=bundle.read(name);h=digest(value)
    p=cache/'capsules'/h/Path(name).name
    if not p.exists():atomic(p,value,immutable=True)
    if digest(p.read_bytes())!=h:raise ValueError('capsule checksum changed')
    return p
def checkpoint_science(cache,out):
    for name in ('qb-empirical','team-fits','historical-jobs','frontier','validation-settlements','cross-sport','season-score-fits','forward-slates','score-witnesses','epa-validation','native-curve','close-gate','qb-weekly-score','saved-weekly'):
        for p in (cache/name).glob('*.json'):
            if not re.fullmatch('[0-9a-f]{64}',p.stem):continue
            to=out/'checkpoints'/name/p.name
            if not to.exists():atomic(to,p.read_bytes(),immutable=True)
def known_science(bundle,cache):
    for n in bundle.manifest:
        if re.fullmatch('data/team-fits/[0-9a-f]{64}\\.json',n):
            p=cache/'team-fits'/Path(n).name
            if not p.exists():atomic(p,bundle.read(n[5:]),immutable=True)
def current_board_rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode())))
def record_season_census(public, result, fixtures):
    """Bind the score report to the retained fixture ledger, including finals missing model inputs."""
    final_ids = sorted(f['game_id'] for f in fixtures if calendar.done(f))
    if len(final_ids) != len(set(final_ids)):
        raise ValueError('duplicate final in NFL season census')
    path = public / 'season-score-validation.csv'
    raw = path.read_bytes()
    if digest(raw) != result['score_sha256']:
        raise ValueError('season-score validation artifact differs from its receipt')
    rows = current_board_rows(raw)
    if not rows or not any(r['season'] == '2026' for r in rows):
        raise ValueError('season-score validation table has no current-season records')
    for row in rows:
        if row['season'] == '2026':
            if int(row['graded']) > len(final_ids):
                raise ValueError('season-score grades exceed the verified NFL fixture census')
            row['completed_census'] = str(len(final_ids))
    table = io.StringIO(newline='')
    writer = csv.DictWriter(table, fieldnames=rows[0])
    writer.writeheader()
    writer.writerows(rows)
    raw = table.getvalue().encode()
    atomic(path, raw)
    result = dict(result, score_sha256=digest(raw), completed_2026_fixtures=len(final_ids),
                  completed_2026_fixture_ids_sha256=dep(final_ids))
    write(public/'season-score-receipt.json', result)
    return result
def write_validation_summary(public, summary, historical):
    summary['independent_validation_years'] = dict(season_2024=historical.get('season_2024'),
        season_2025=historical.get('season_2025'), canonical=historical.get('canonical_50_50'))
    complete = historical.get('full_2025_discovery') or {}
    if complete.get('full_scores'):
        summary['independent_validation_years']['original_23_fixture_panel_2025'] = summary['independent_validation_years']['season_2025']
        summary['independent_validation_years']['season_2025'] = dict(fixtures=complete['registered_2025_fixtures'],
            registered_markets=complete['registered_market_rows'], market_scores=[row for row in complete['full_scores'] if row['cohort']=='all_285'],
            ledger='historical-2025-full-census.csv')
    summary['forward_grade_file'] = 'forward-validation.csv'
    write(public/'owner-validation-summary.json', summary)
def native_status(q):
    c=q['dispositions']
    return receipt(new=c.get('new_selected',0)+c.get('resolved_absence',0),reused=c.get('reused_selected',0)+c.get('reused_absence',0),
        failed=c.get('failed',0),blocked=c.get('source_blocked',0),
        deferred=c.get('rate_deferred',0)+c.get('deferred_before_request',0),proof=dep(q['rows']),
        details=dict(registered=q['registered_T15_fixture_market_jobs'],provider_wire_attempts=q['real_http'],dispositions=c,
                     throttle_events=q['rate_events'],queue_receipt='native-source-queue.json'))
def science_summary(r,name):
    total=int(r.get('registered_jobs',r.get('total_tasks',r.get('tasks',0)))); new=int(r.get('new_fits',0));reused=int(r.get('reused_jobs',r.get('reused_tasks',0)))
    failed=int(r.get('failed_jobs',r.get('failed',0))); blocked=int(r.get('blocked_jobs',r.get('insufficient_fit_data',0)));other=int(r.get('new_jobs',r.get('new_tasks',new)))
    if 'new_tasks' in r:
        # New and reused are cache dimensions in the learner; incomplete fits get one terminal classification.
        other=max(0,other-(failed+blocked))
        reused=min(reused,max(0,total-other-failed-blocked))
    if new>other:raise ValueError('new fits exceed accepted model jobs')
    d=total-reused-other-failed-blocked
    if d<0:raise ValueError('inconsistent registered job tally for '+name)
    return receipt(new=other,reused=reused,failed=failed,blocked=blocked,deferred=d,fits=new,
        proof=dep(r),details={'program':name,'registered_jobs':total,'result_files':r.get('files',r.get('outputs',{})),'status':r.get('status')})
def combined(rows):
    keys=('new','reused','failed','blocked','deferred')
    return receipt(**{k:sum(x[k] for x in rows) for k in keys},fits=sum(x['new_fits'] for x in rows),
                   proof=dep(rows),details={'families':rows})
def copy_native_objects(client,out):
    for r in client.receipts:
        h=r.get('raw_sha256')
        if not h or not re.fullmatch('[0-9a-f]{64}',h):continue
        b=(client.cache/'objects'/(h+'.json')).read_bytes()
        if digest(b)!=h:raise ValueError('source response checksum failed')
        p=out/'checkpoints'/'source-objects'/(h+'.json')
        if not p.exists():atomic(p,b,immutable=True)
def source_clients(cache,run,guard,offline):
    shared={'calls':0};lock=threading.Lock()
    def request():
        guard()
        with lock:
            if shared['calls']>=4000:raise RuntimeError('INVOCATION_NATIVE_REQUEST_CEILING')
            shared['calls']+=1
    def disabled(url,timeout):
        return (404,{'Content-Type':'application/json'},b'{"offline_qualification":true}')
    from source_admission import Admission
    from odds_native_terms import MetadataClient as FairNativeClient
    kwargs=dict(timeout=8,attempts=1,read_spacing_seconds=3,before_request=request,admission=Admission(guard))
    if offline:kwargs.update(fetch=disabled,read_spacing_seconds=.1,rate_state=cache/'offline-source-rate.json')
    older=(Path('/home/sagemaker-user/sports-edge-lab-work/nfl/research/NFL_V14_T15_THREE_MARKET_R8_RELEASE/three_market_source_cache'),)
    c=FairNativeClient(cache/'native',immutable_caches=older,**kwargs)
    h=FairNativeClient(cache/'historical-native',immutable_caches=older,**kwargs)
    w=FairNativeClient(cache/'current-preview'/run,**kwargs)
    s=FairNativeClient(cache/'settlement-queries'/run,**kwargs)
    return c,h,w,s,shared
def execute(args,bundle,cache,out,budget,resources,status,guard,old,recovery,remote,*,qualification,offline,handle):
    from frontier import run as run_frontier
    from team_effects import run_team_effects
    from historical_v15 import run_history
    from v15_weekly_live import refresh_weekly_previews,preserve_prior_previews,render_previews
    from validation_extension import extend
    step=status.roadmap.begin
    public=out/'public';public.mkdir(exist_ok=True)
    parent_run=(recovery.get('prior_v15') or {}).get('run_id')
    parent_scope=cache/'owner-returns'/parent_run if parent_run else None
    trace={};source_issues=[]; native_client,hc,wc,settle_client,wire=source_clients(cache,out.name,guard,offline)
    trace['owner_recovery']=receipt(reused=1,proof=dep(recovery),details={'previous_owner':recovery.get('pointer'),'v15':recovery.get('prior_v15')})
    # Selector cache remains valid when only the retry transport and execution scheduler change.
    step("archive")
    targets,seed,pilot=handle.candidate_state(args,bundle,cache,out,budget,resources,status)
    seed_counts=dict(new=status.get('new',0),reused=status.get('reused',0))
    trace['archived_selection']=receipt(**seed_counts,proof=digest((out/'sealed-seed-targets.json').read_bytes()),details={'rows':len(seed),'detroit':pilot['selected']['ticker']})
    step("inputs")
    for r in bundle.data('in-progress.json'):
        d=handle.decide(r);handle.regression(r,d);targets[r['fixture']['game_id'],r['market']]=d;seed.append(r)
    w=bundle.data('in-progress-winner.json');targets[w['game_id'],'winner']=handle.metadata(w)
    for gid,val in bundle.data('winners.json').items():targets[gid,'winner']=handle.metadata(val)
    fixtures=handle.schedule_seed(bundle,old)
    if old and (old/'WINNER_TARGET_MANIFEST.json').is_file():
        for w in handle.load(old/'WINNER_TARGET_MANIFEST.json')['targets']:
            if w.get('status')=='VERIFIED_SELECTED_TARGET':
                prior=targets.get((w['game_id'],'winner'))
                if prior and prior.get('selected') and prior['selected']['ticker']!=w['selected']['ticker']:raise ValueError('winner source lineage differs')
                targets[w['game_id'],'winner']=handle.metadata(w)
    probe={}
    try:
        body,r=native_client.get('/historical/cutoff')
        if not isinstance(body,dict) or not body:raise ValueError('invalid native historical cutoff')
        probe=dict(raw_sha256=r['raw_sha256'],response_fields=sorted(body))
    except (native.SourceError,native.BackoffActive) as e:probe=dict(status='availability blocker',reason=str(e)[:320])
    probe['stats']=dict(native_client.stats);write(out/'source-probe.json',probe)
    known_science(bundle,cache)
    import final_source
    settlement_index=final_source.settlement_index(bundle,cache,out)
    from odds_native_terms import Metadata
    odds_client=odds_owner.provider(bundle,cache,out,guard,offline,min(12,args.max_workers),qualified_capture=qualification)
    status.odds_telemetry = odds_client.telemetry
    odds_client.allowance=lambda:budget.snapshot()['remaining_seconds']>(75 if qualification else 300)
    meta=Metadata(bundle,cache,seed,settlement_index)
    meta.finalized.allowed=not (qualification or offline)
    meta.finalized.output=out/'checkpoints/settled-contracts'
    for name in ('weekly-picks.csv','weekly-picks.md','season-fixtures.csv','missing-games.csv'):
        atomic(public/('basis-'+name),bundle.read('board/'+name))
    for name in ('history.md','historical-evidence.json','historical-fixtures.csv'):
        atomic(public/name,bundle.read('historical/'+name))
    atomic(out/'in-progress-original-issue.json',bundle.read('in-progress-issued.json'))
    val=handle.validated_out(bundle,cache,public)
    # Each workflow registers its complete list before looking at validation labels.
    # Slots bound estimator workers; the native channels are I/O-bound and share the exchange's lock.
    cap=max(1,min(args.max_workers,int(args.cores) if args.cores!='auto' else args.max_workers))
    fit_limit=max(1,cap-2)
    fit_status={};status['scientific']=fit_status
    worker_monitor=ResourceController(args.cores,max_workers=fit_limit,workdir=out,memory_per_worker_bytes=192*2**20)
    capsule=bundle.read('validation-input.json.gz'); team_input=package_input(bundle,cache,'team-input.json')
    def saved_laws(schedule):
        source=handle.load_laws(bundle,old)
        result={}
        for f in schedule:
            if not f.get('scheduled_start_utc'):continue
            cut=native.timestamp(f['scheduled_start_utc'])-900
            for kind in ('margin','total'):
                k=f['game_id'],kind
                choices=[r for r in source.get(k,[]) if native.timestamp(r['forecast_issued_utc'])<=cut]
                if choices:result[k]=max(choices,key=lambda z:native.timestamp(z['forecast_issued_utc']))
        return result
    def capture_previews(fixtures,laws):
        try:entry=odds_owner.live(fixtures,laws,odds_client,meta,None if offline else wc,progress=status.roadmap.count)
        except Exception as exc:
            if isinstance(exc,TimeoutError) or 'BUDGET_GUARD' in str(exc):raise
            # Fall back to the last published snapshot with original issue and quote times only.
            at=handle.utc();blockers={m:type(exc).__name__+': '+str(exc)[:260] for m in ('winner','spread','total')}
            placeholders=render_previews(fixtures,laws,{'catalogs':{},'blockers':blockers},at)
            entry=dict(issued_utc=at,attempted_utc=at,rows=placeholders,source_blockers=blockers,http_requests=wc.stats['http_requests'])
        private_slate=entry.pop('_private_forward_slate',None)
        previous=current_board_rows(bundle.read('board/weekly-picks.csv'))
        previous+=bundle.data('latest-verified-previews.json')['rows']
        previous+=bundle.data('asof-pregame-entry.json')['rows']
        if parent_scope:
            older=parent_scope/'public/fresh-future-previews.json'
            if older.is_file():previous+=json.loads(older.read_bytes()).get('rows',[])
            prior_board=parent_scope/'public/weekly-picks.csv'
            if prior_board.is_file():previous+=current_board_rows(prior_board.read_bytes())
        original_file=cache/'previous-public-previews.json'
        if original_file.is_file():previous+=json.loads(original_file.read_bytes()).get('rows',[])
        entry=preserve_prior_previews(entry,previous)
        import odds_board_carry
        odds_board_carry.enrich(entry,fixtures,entry.pop('_private_odds_observations',{}),bundle.data('odds-board-carry.json'))
        odds_owner.forward(bundle,entry,public)
        # Invalid, inaccessible or unsupported new quotes cannot redate an earlier issue.
        for row in entry['rows']:
            if row.get('issue_class')=='PRIOR_PREVIEW_REFRESH_BLOCKED':
                row['quote_source']='Retained earlier verified source; see original response digest'
                row['fresh_odds_api_quote']=False
        version=out/'issued-previews'/(dep(entry)+'.json')
        version.parent.mkdir(exist_ok=True)
        write(version,entry)
        write(public/'fresh-future-previews.json',entry)
        atomic(public/'fresh-future-previews.csv',handle.rows_csv(entry['rows']))
        if entry['rows']:write(original_file,entry)
        status.roadmap.count("Dated picks",sum(bool(row.get("pick")) for row in entry["rows"]),len(entry["rows"]))
        if private_slate and private_slate.get("rows"):
            from forward_slate import retain,packed
            retain(cache,[packed(private_slate)])
        return entry,private_slate
    def fit_all(extra=None,team_paths=None):
        results={}
        try:
            results['frontier']=run_frontier(public,cache,capsule=capsule,extension_rows=extra,
                qualification=qualification,resources=worker_monitor,guard=guard,status=fit_status,max_workers=fit_limit)
        except (RuntimeError,ValueError,KeyError,OSError) as exc:
            if 'BUDGET_GUARD' in str(exc):raise
            results['frontier']={'status':'failed','registered_jobs':1,'failed_jobs':1,'reason':type(exc).__name__+': '+str(exc)[:450]}
        try:
            params=dict(season_targets_path=team_paths[0],graded_rows_path=team_paths[1]) if team_paths else {}
            def team_progress(done,total,new,reused):
                fit_status.update(stage='NFL team-effects validation',substage='chronological ridge team effects',done=done,total=total,new=new,reused=reused,
                                  fit_task_queue=max(0,total-done-1),queue=max(0,total-done-1),
                                  active=int(done<total),running=int(done<total),admitted=int(done<total),
                                  admitted_workers=int(done<total),fit_pids=[],remaining=max(0,total-done),
                                  fit_processes=[],new_fits=new,reused_fits=reused)
            results['team_effects']=run_team_effects(team_input,cache,public,guard=guard,qualification=False,
                                                    progress=team_progress,**params)
        except (RuntimeError,ValueError,KeyError,OSError) as exc:
            if 'BUDGET_GUARD' in str(exc):raise
            results['team_effects']={'status':'failed','registered_jobs':1,'failed_jobs':1,'reason':type(exc).__name__+': '+str(exc)[:450]}
        fit_status.update(active=0,admitted=0,admitted_workers=0,running=0,queue=0,remaining=0,fit_task_queue=0,fit_pids=[],fit_processes=[])
        return results
    # Leave time and requests for final census, settlement, current quotes and verified return.
    def history_allowance():
        return (max(0,budget.snapshot()["remaining_seconds"]-300), max(0,4000-wire["calls"]-100))
    historical_limits={} if qualification else {"source_allowance":history_allowance}
    def past():
        try:
            historical=run_history(bundle.read,None,out,cache,guard,qualification=qualification,progress=lambda v:status.update(historical=v),**historical_limits)
            import historical_expanded
            try:
                historical['full_2025_discovery']=historical_expanded.run(bundle.read,None,out,cache,guard,qualification,
                    lambda v:status.update(historical=dict(v,stage='2025 full-season native validation, additional 262 fixtures')),**historical_limits)
            except (ValueError,KeyError,OSError,RuntimeError) as exc:
                if isinstance(exc,TimeoutError) or 'BUDGET_GUARD' in str(exc):raise
                historical['full_2025_discovery']={'registered_market_rows':855,'additional_queue':{'registered_jobs':786,'failed_jobs':1},
                    'failure':type(exc).__name__+': '+str(exc)[:450]}
                write(Path(out)/'public'/'historical-2025-full-validation.json',historical['full_2025_discovery'])
            try:
                historical['odds_api_observed']=odds_owner.panel(bundle,fixtures,laws,odds_client,meta,None if offline else hc,
                    None if offline else settle_client,cache,out,guard,qualification,status.roadmap.count)
            except (KeyError,ValueError,RuntimeError,OSError) as exc:
                if isinstance(exc,TimeoutError) or 'BUDGET_GUARD' in str(exc):raise
                historical['odds_api_observed']=dict(status='provider panel failed',reason=type(exc).__name__+': '+str(exc)[:300])
                write(public/'odds-api-historical-summary.json',historical['odds_api_observed'])
            return historical
        except Exception as exc:
            if 'BUDGET_GUARD' in str(exc) or isinstance(exc,TimeoutError):raise
            return dict(registered_jobs=1,failed_jobs=1,new_fits=0,status='historical stage failed',reason=type(exc).__name__+': '+str(exc)[:420])
    class Deferred:
        def __init__(self, fn, *args):self.fn=fn;self.args=args
        def result(self):return self.fn(*self.args)
    with cf.ThreadPoolExecutor(max_workers=min(2,cap),thread_name_prefix='independent-nfl-work') as pool:
        import gzip
        verified_ext=json.loads(gzip.decompress(bundle.read('verified-frontier-source.json.gz')))
        step("schedule")
        status.update(stage='schedule',done=0,total=len(fixtures),source_wait='NFL')
        counts={};schedule=calendar.refresh_schedule(fixtures,cache/'official-schedule',guard,counts,allow_http=not offline)
        if not schedule['audit'].get('fixture_rows'):
            parent_audit=parent_scope/'schedule-refresh.json' if parent_scope else None
            saved=json.loads(parent_audit.read_bytes() if parent_audit and parent_audit.is_file() else bundle.read('verified-schedule.json'))
            if saved.get('fixture_rows'):
                preserved,current_changes,issues=calendar.merge_schedule(schedule['fixtures'],saved['fixture_rows'],saved['observed_utc'])
                schedule.update(fixtures=preserved,audit=dict(saved,refresh_status='verified earlier fixture census retained',
                    refresh_attempt=schedule['audit'],merge_changes=current_changes,merge_blockers=issues))
        fixtures=schedule['fixtures'];write(out/'schedule-refresh.json',schedule['audit'])
        status.roadmap.count('Fixture census',len(fixtures),len(fixtures))
        trace['schedule']=receipt(new=int(not schedule['cache_reused']),reused=int(bool(schedule['cache_reused'])),proof=dep(schedule['audit']),
            details={'fixtures':len(fixtures),'status':schedule['audit'].get('status'),'wire':schedule['new_http_requests'],'cached':schedule['cache_reused']})
        # Freeze and price saved distributions before independent fitting or fresh quote retries.
        # This replay never queries an outcome endpoint. New or changed settlements are checked
        # on the sealed final manifest after native recovery.
        status.update(stage='saved forecast repricing',done=0,total=1,active=1,admitted=1,source_wait=None)
        basis=out/'prior-reprice';basis.mkdir(exist_ok=True)
        seed_inputs={(r['fixture']['game_id'],r['market']):r for r in seed}
        laws=saved_laws(fixtures)
        step("reprice")
        from checkpoint_lineage import reprice_saved
        reprice_saved(public,parent_scope,bundle,status.roadmap.count)
        handle.prepare_boards(fixtures,targets,seed_inputs,bundle,basis,laws)
        prior=extend(fixtures,targets,seed_inputs,laws,None,basis,guard,capsule=capsule,verified_settlements=settlement_index)
        sealed_prior=dep(prior)
        import qb_v15,run_scorecard
        guard()
        try:
            early_qb=qb_v15.run(basis,bundle,fixtures,targets,basis/'extension-fixtures.csv',cache=cache)
        except (ValueError,KeyError,OSError,RuntimeError) as exc:
            if isinstance(exc,TimeoutError) or 'BUDGET_GUARD' in str(exc):raise
            early_qb=dict(status='failed',registered_jobs=1,failed_jobs=1,reason=type(exc).__name__+': '+str(exc)[:450])
        write(basis/'qb-study-receipt.json',early_qb)
        last=run_scorecard.collect(basis,qualification=qualification,same_prior=run_scorecard.carry_registered(basis,bundle))
        import validation_custody
        last=validation_custody.recover(basis,bundle,parent_scope)
        status.update(latest_heldout_snapshot=run_scorecard.brief(last),heldout_ranking_basis=last['startup_comparison'])
        write(out/'previous-heldout-snapshot.json',status['latest_heldout_snapshot'])
        if not (basis/'extension-decisions-before-settlement.json').is_file():
            raise ValueError('earlier forecast custody missing before fit')
        status.update(done=1,active=0,admitted=0)
        step("previews")
        import time
        preview_started=time.monotonic()
        entry,private_slate=capture_previews(fixtures,laws)
        step("native")
        fit=(pool.submit(fit_all,verified_ext) if cap>=2 else Deferred(fit_all,verified_ext))
        historical=(pool.submit(past) if cap>=3 else Deferred(past))
        source_deps=dep([bundle.manifest[k] for k in ('selector.py','native_v15.py','t15_source.py','t15_three_market_source.py','t15_season_sources.py','native_queue.py','source_v16.py')])
        inputs,errs,q=odds_owner.restore(targets=targets,seed=seed,fixtures=fixtures,client=native_client,status=status,guard=guard,
            cache=cache,out=out,recipe=source_deps,winner=handle.new_winner,qualification=qualification,
            parent_recipes=('ffd8a4069c00b18afe5d9923d0af2924aee175132543fafe78027978367bd199',
                            '4429ccf5154638b118ab889a73e2d47d071f45f895ce0b12c5b55be04e00ba51',
                            'ef42fbace063339d9081668ae4ddbab083d5fd7bfd07263ad5da4b0654f75396'))
        source_issues.extend(errs);trace['native_source']=native_status(q)
        source_trace=trace['native_source']
        status.roadmap.count('Native recovery',source_trace['new']+source_trace['reused'],source_trace['tasks'])
        status.update(stage='historical validation closure',total=1,done=0,admitted=0,active=0)
        step("history")
        his=historical.result()
        history_totals=normalize_history(his)
        extra_queue=his.get('full_2025_discovery',{}).get('additional_queue')
        if extra_queue:history_totals=combined([history_totals,normalize_history(extra_queue)])
        status.roadmap.count('Historical jobs reviewed',history_totals['tasks']-history_totals['deferred'],history_totals['tasks'])
        step("close")
        from t15_common_final_refresh import refresh_at_close
        if not offline:
            fixtures,inputs=refresh_at_close(fixtures,inputs,targets,calendar,schedule,counts,cache,out,status,guard,
                native_client,source_deps,source_issues,trace,qualification,handle)
            laws=saved_laws(fixtures)
        write(out/'target-manifest.json',[targets[k] for k in sorted(targets)])
        write(out/'source-issues.json',source_issues)
        status.update(stage='validate',done=0,total=1,active=1,source_wait=None)
        step("grade")
        rows=handle.prepare_boards(fixtures,targets,inputs,bundle,public,laws)
        extension=extend(fixtures,targets,inputs,laws,settle_client,public,guard,capsule=capsule,verified_settlements=settlement_index,settlement_cache=cache)
        trace['validate']=receipt(new=1,proof=dep(extension),details={'graded':extension['graded_statuses'],'fixed_seed':val.get('input_sha256'),'pre_fit_reprice_digest':sealed_prior,'new_or_repaired_rows':extension.get('new_or_repaired_rows')})
        if qualification and extension['graded_statuses'].get('graded',0)<923:raise ValueError('validation population regression')
        step("epa")
        import epa_v15
        status.update(stage='preseason EPA validation',total=1,done=0,active=1,admitted=1)
        guard()
        epa=epa_v15.run(public,bundle.read('epa-input.json'),fixtures,targets,public/'extension-fixtures.csv',cache=cache)
        step("boards")
        status.update(stage='board')
        # Consume the same guarded paid catalog as the near-term issue. An updated
        # official schedule may change fixture joins without buying the same quotes again.
        if not qualification and time.monotonic()-preview_started >= 300:
            entry,private_slate=capture_previews(fixtures,laws)
        import owner_board
        board_counts=owner_board.write_week(fixtures,targets,inputs,laws,entry,public,handle.now(),handle.rows_csv,cache=cache,bootstrap=bundle.read('forward-picks.json'),private_slate=private_slate)
        status.roadmap.count('Board fixtures',board_counts['fixtures'],board_counts['fixtures'])
        trace['board']=receipt(new=1,proof=dep(entry),details={'weekly_board':board_counts,'preview_rows':len(entry['rows']),'preserved':entry.get('carried_prior_rows'),'blockers':entry.get('source_blockers')})
        status.update(stage='historical_and_challengers',source_wait=None)
        step("season_catalog")
        from owner_catalog import write_census
        published_census=write_census(odds_client,fixtures,laws,bundle,public,parent_scope,entry['rows'],status.roadmap.count)
        from score_continuation import apply as issue_scores
        published_census['score_projections']=issue_scores(bundle,public,parent_scope,handle.utc())
        status.roadmap.count('Named upcoming scoring forecasts',published_census['score_projections']['full_future_fixtures'],published_census['score_projections']['full_future_fixtures'])
        write(out/'season-census-receipt.json',published_census)
        step("fits")
        scientific=fit.result()
        # Changed settlements/prices require a fresh out-of-sample forecast-panel fingerprint.
        with (public/'extension-fixtures.csv').open() as ef:
            present=list(csv.DictReader(ef))
        fields=sorted(verified_ext[0])
        def ext_id(values):
            return dep(sorted(tuple(str(r.get(k) or '') for k in fields) for r in values))
        source_delta=ext_id(verified_ext)!=ext_id(present)
        if source_delta:
            archived=out/'fixed-basis';archived.mkdir(exist_ok=True)
            for p in sorted(public.iterdir()):
                if p.is_file() and p.name.startswith(('frontier-','team-')):atomic(archived/p.name,p.read_bytes(),immutable=True)
            import frontier_reuse
            carry=frontier_reuse.materialize(capsule,verified_ext,present,cache,public,guard,qualification=qualification)
            scientific['inference_only']=carry
            scientific['fixed_basis_receipts']={k:v for k,v in scientific.items() if k!='inference_only'}
            scientific.update(fit_all(public/'extension-fixtures.csv',(public/'season-targets.csv',public/'extension-fixtures.csv')))
        step("compact")
        import compact_replay
        scientific['compact']=compact_replay.run(public,cache,capsule,public/'extension-fixtures.csv')
        # The two independent programs below see the identical just-sealed target ledger.
        import cross_sport_v15,season_score_source
        held_path=public/'extension-fixtures.csv';terms_path=public/'season-targets.csv'

        status.update(stage='registered transfer and multiyear validations',total=2,done=0,admitted=1,active=1)
        for name,run in (
            ('cross_sport', lambda:cross_sport_v15.run(bundle=bundle,cache=cache,out=public,capsule=capsule,
                    extension_rows=held_path,qualification=qualification,guard=guard,fixtures=fixtures,season_terms=terms_path)),
            ('season_score', lambda:season_score_source.evaluate(bundle,package_input(bundle,cache,'prior-nfl-scores.json.gz'),
                    public,fixtures,cache,guard))):
            step("transfer" if name=="cross_sport" else "multiyear")
            guard()
            try:
                scientific[name]=run()
                if name == 'season_score':
                    scientific[name] = record_season_census(public, scientific[name], fixtures)
            except (ValueError,KeyError,RuntimeError,OSError) as exc:
                if 'BUDGET_GUARD' in str(exc):raise
                scientific[name]={'status':'failed','registered_jobs':1,'failed_jobs':1,
                                  'reason':type(exc).__name__+': '+str(exc)[:450]}
            status.update(done=status['done']+1)
    import fbs_pool_v15,native_curve_v15,ncaaw_close_gate
    def run_native_curve():
        if digest(bundle.read('native-curve-registration.json'))!=native_curve_v15.REG_SHA:
            raise ValueError('native curve registration differs')
        return native_curve_v15.run(public,bundle.read('cross-history.json.gz'),inputs,targets,public/'extension-fixtures.csv',cache)
    def run_fbs_pool():
        pooled=fbs_pool_v15.run(public,bundle.read('transfer-pool-registration.json'),guard=guard)
        return dict(pooled,registered_jobs=1,new_jobs=1,status='completed registered FBS pool validation')
    def grade_forward_leaders():
        import leader_inputs_v15
        panel=bundle.data('frozen-leader-panel.json')
        frozen=leader_inputs_v15.evaluate(panel,public/'extension-fixtures.csv',public/'season-targets.csv',public)
        atomic(public/'leader-previews.csv',bundle.read('leader-previews.csv'))
        return dict(status='independent forward rule checked against native settlements',
            registered_jobs=1,new_jobs=1,new_fits=0,forward_results=frozen['market_results'],
            outputs={k:digest((public/k).read_bytes()) for k in ('leader-previews.csv','leader-forward-ledger.csv','leader-forward-validation.json')})
    import qb_error_v15, saved_weekly_live,policy_audit
    programs=(
        ('leaders_forward',grade_forward_leaders),
        ('saved_weekly',lambda:saved_weekly_live.run(bundle,public,fixtures,cache,guard)),
        ('policy_audit',lambda:policy_audit.run(bundle,public,fixtures,cache,guard,progress=status.roadmap.count)),
        ('qb_error',lambda:qb_error_v15.run(bundle,public,targets,guard,cache)),
        ('qb',lambda:qb_v15.run(public,bundle,fixtures,targets,public/'extension-fixtures.csv',cache=cache)),
        ('native_curve',run_native_curve),
        ('fbs_pool',run_fbs_pool),
        ('close_gate',lambda:ncaaw_close_gate.run(bundle=bundle,cache=cache,out=public,fixtures=fixtures,guard=guard)),
    )
    status.update(stage='registered NFL and cross-sport validation',total=len(programs),done=0,active=1,admitted=1)
    for index,(name,work) in enumerate(programs,1):
        step(name)
        guard()
        status.update(substage=name)
        try:
            scientific[name]=work()
        except (ValueError,KeyError,OSError,RuntimeError) as exc:
            if isinstance(exc,TimeoutError) or 'BUDGET_GUARD' in str(exc):raise
            scientific[name]=dict(status='failed',registered_jobs=1,failed_jobs=1,reason=type(exc).__name__+': '+str(exc)[:450])
        status.update(done=index)
    status.update(active=0,admitted=0)
    step("checkpoint")
    scientific['epa']=epa
    scientific['early_current_qb']=early_qb
    write(out/'scientific-receipts.json',scientific);write(out/'historical-receipt.json',his)
    write(out/'odds-api-request-index.json',odds_client.summary())
    write(out/'finalized-metadata-recovery.json',dict(counts=dict(meta.finalized.stats),source_wait=meta.finalized.source_wait))
    checkpoint_science(cache,out)
    for c in (native_client,hc,wc,settle_client):copy_native_objects(c,out)
    write(out/'native-receipts.json',native_client.receipts+hc.receipts+wc.receipts+settle_client.receipts)
    passes=[('current-final',scientific)]
    if scientific.get('fixed_basis_receipts'):passes.insert(0,('fixed-basis',scientific['fixed_basis_receipts']))
    names=('frontier','team_effects','cross_sport','season_score','epa','compact','native_curve','fbs_pool','close_gate','qb','early_current_qb','leaders_forward','saved_weekly','policy_audit','qb_error')
    science=combined([science_summary(pass_receipt[k],label+' '+k) for label,pass_receipt in passes for k in names if k in pass_receipt])
    for label,pair in passes:
        for k in names:
            if k in pair and pair[k].get('status')=='failed':
                source_issues.append({'program':k,'cohort':label,'status':'FAILED','reason':pair[k].get('reason')})
    write(out/'source-issues.json',source_issues)
    history=normalize_history(his)
    full=his.get('full_2025_discovery',{})
    if full.get('additional_queue'):
        history=combined([history,normalize_history(full['additional_queue'])])
    trace['historical_and_challengers']=combined([science,history])
    import run_scorecard
    step("scorecard")
    short=run_scorecard.collect(public,qualification=qualification,same_prior=run_scorecard.carry_registered(public,bundle))
    import asof_t15, nba_ensemble_audit
    short['primary_timing_basis']='latest verified eligible observation at or before official T-15'
    short['primary_validation']=asof_t15.finish(public,bundle,parent_scope)
    total_reviewed=short['primary_validation']['assessed_fixture_markets']
    status.roadmap.count('Fixture markets reviewed',total_reviewed,total_reviewed)
    step('subscription_ensembles')
    transfer=nba_ensemble_audit.run(bundle,public,cache,guard,status.roadmap.count)
    saved_transfer=cache/'asof-transfers'/(transfer['fingerprint']+'.json.gz')
    atomic(out/'checkpoints/asof-transfers'/saved_transfer.name,saved_transfer.read_bytes(),immutable=True)
    import asof_publication, asof_forward
    short['additional_registered_transfer']=transfer
    short['strict_independent_forward']=asof_forward.reconcile(bundle,public,fixtures,settlement_index,targets,inputs)
    import issued_team_challenger
    short['independent_team_challenger']=issued_team_challenger.run(public,bundle)
    step('archive_representatives')
    import nfl_archive_pool
    archive=nfl_archive_pool.run(bundle,public,cache,guard,status.roadmap.count)
    archive_checkpoint=cache/'archive-representatives'/(archive['fingerprint']+'.json.gz')
    atomic(out/'checkpoints/archive-representatives'/archive_checkpoint.name,archive_checkpoint.read_bytes(),immutable=True)
    short['archive_representatives']=archive
    scientific['archive_representatives']=archive
    import receiving_validation
    import expert_validation
    import current_studies
    import registered_followup
    receiving_work=[]
    for stage_key, study_name in [('opponent_scores','opponent-scores'),('menu_consensus','menu-consensus'),('quote_timing','quote-timing'),('weekly_experts','weekly-experts'),('probability_stack','probability-stack'),('schedule_heads','schedule-heads'),('source_confidence', 'source-confidence'),('team_residual', 'team-residual'),('airport_taf', 'airport-taf'),('points_prior', 'point-residual'),('late_receivers', 'late-receivers'),('joint_scores', 'joint-score'),('drive_profile', 'drive-profile')]:
        step(stage_key)
        study=current_studies if study_name in current_studies.SPEC else registered_followup if study_name in registered_followup.FILES else expert_validation if study_name in expert_validation.FILES else receiving_validation
        report=study.run(study_name,bundle,public,fixtures,inputs,cache,guard,status.roadmap.count)
        scientific[study_name]=report
        short[study_name]=report
        work=report['policies']+report['fits']
        receiving_work.append(receipt(new=0 if report['reused'] else work,reused=work if report['reused'] else 0,
            fits=0 if report['reused'] else report['fits'],proof=report['fingerprint'],
            details={'program':study_name,'scorecards':report['scorecards'],'validated_policies':report['policies'],
                     'receipt':'public/'+study_name+'/owner-receipt.json'}))
    step('registered_receivers')
    from owner_extension import run as replay_receivers
    extension_receipt=replay_receivers(bundle,public,cache,budget,guard,status.roadmap.count)
    scientific['registered_continuation']=extension_receipt
    short['registered_continuation']=extension_receipt
    completed_studies=extension_receipt['studies']
    reuse_count=sum(bool(r['cached_results_reused']) for r in completed_studies)
    receiving_work.append(receipt(new=len(completed_studies)-reuse_count,reused=reuse_count,proof=dep(extension_receipt),
        details={'programs':[r['study'] for r in completed_studies],'validated_scorecards':extension_receipt['verified_candidate_scorecards']}))
    short['best_observed_families']=asof_publication.leaders(public,short)
    scientific['asof_registered_transfers']=transfer
    write(out/'scientific-receipts.json',scientific)
    tasks=1+transfer['weekly_fits']
    newly=tasks if transfer['new_jobs'] else 0
    science=combined([science,*receiving_work,receipt(new=newly,reused=tasks-newly,fits=transfer['new_fits'],proof=transfer['fingerprint'],
        details={'validated_policies':10,'weekly_fits':transfer['weekly_fits'],'receipt':'public/asof-transfer-receipt.json'}),
        receipt(new=archive['new_jobs'],reused=archive['reused_jobs'],fits=archive['new_fits'],proof=archive['fingerprint'],
                details={'validated_policies':archive['registered_policies'],'weekly_folds':archive['weekly_folds'],
                         'score_rows':archive['score_rows'],'receipt':'public/archive-pool-receipt.json'})])
    trace['historical_and_challengers']=combined([science,history])
    short['exact_native_auxiliary']='extension-fixtures.csv'
    short['odds_api_provider_validation']=his.get('odds_api_observed',{})
    write_validation_summary(public, short, his)
    status['latest_heldout_snapshot']=run_scorecard.brief(short)
    status.update(held_out_validation=short,stage='verified_return',substage='verify public artifacts',done=0,total=1,source_wait=None)
    step("project")
    from task_closure import source_ledger
    source_ledger(out)
    import github_publication
    pub=github_publication.write_projection(out,out.name,qualification)
    import asof_publication
    supplement=asof_publication.project(out,qualification)
    import owner_projection
    owner_projection.write(out,qualification)
    public_files={**pub['files'],**{'github-asof-public/'+k:v for k,v in supplement['files'].items()}}
    status.roadmap.count('Public artifacts',len(public_files),len(public_files))
    trace['verified_return']=receipt(new=1,proof=dep(public_files),details={'public_artifacts':len(public_files),'closure':'local hash verification before immutable S3 readback'})
    evidence=verify_execution(stage_receipts=trace,scientific=science,historical=history,scope='offline' if offline else 'qualification' if qualification else 'main')
    evidence['stage_evidence']=trace
    evidence['scientific_program_evidence']=science
    evidence['historical_program_evidence']=history
    write(out/'execution-evidence.json',evidence)
    return dict(evidence=evidence,pilot=pilot,seed_counts=seed_counts,fixtures=fixtures,source_issues=source_issues,native=native_client.stats,
                global_native_calls=wire['calls'],current_rows=board_counts['fixtures']*3,target_count=len(targets),fixed_validation=val,held_out_validation=short,board_games=board_counts['fixtures'])
def normalize_history(h):
    if 'total' in h and 'done' in h:
        n=int(h['done']);new=min(n,int(h.get('new',0)));failed=int(h.get('failed',0))
        return receipt(new=new,reused=n-new,blocked=int(h['blocked']),deferred=int(h['deferred']),failed=failed,
            proof=dep(h),details={'source':'2025 authentic exchange, prior-trained sport forecasts','registered':h['total'],
              'http':h.get('new_http_requests'),'source_fingerprint':h.get('recipe_sha256')})
    if 'registered_jobs' in h:return science_summary(h,'prior-season native and model comparison')
    raise ValueError('historical module did not report its actual registered task counts')
