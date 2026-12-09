"""V15 NFL owner continuation. Qualification and research have separate evidence roots."""
import argparse, concurrent.futures as futures, csv, datetime as dt, gzip, hashlib, io, json, os
from pathlib import Path
import re, signal, sys, threading, time, uuid, zipfile
from fractions import Fraction
from zoneinfo import ZoneInfo
from t15_support import atomic, digest, ACCOUNT, BUCKET, s3_client
from resume_v15 import restore_latest
from t15_runtime import OwnerLock, ResourceController, BudgetGuard, bound_native_threads
import t15_three_market_schedule as calendar
import t15_season_sources as season
import t15_source as native
import t15_three_market_source as multi
from t15_issued_reprice import load_bundle, price
from native_v15 import decide, regression, verify_pilot, recover_pairs, acquire_menu
import validation, durable
UTC=dt.timezone.utc; PT=ZoneInfo('America/Los_Angeles')
HOME=Path('/home/sagemaker-user'); ROOT=HOME/'sports-edge-lab-work/nfl/research'
OWNER=ROOT/'NFL_V15_T15_MAXIMIN'
OLD=ROOT/'NFL_V14_T15_THREE_MARKET_R8_RELEASE'
PREV_KEY='projects/nfl/v14/t15/V14_T15_MIN186_UNCAPPED_R1/LATEST_VERIFIED.json'
WIN_ID='V14_T15_WINNER_ALL_VERIFIED_R1'
ARCHIVED_PARENT_MODULE='af39fb538c5ee2aa6293bdf89e8d03440d908ab28d05cf6b6c095dc9a1765bc1'
ARCHIVED_DECISION_CODE='3cf0bb2df949d74a0a1d69cbd33243a3293f08cd1c337e924ffdb9563f059949'
def enc(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def now():return dt.datetime.now(UTC)
def utc():return now().isoformat()
def load(p):return json.loads(p.read_bytes())
def write(p,v):atomic(p,enc(v))
def rows_csv(rows):
    fields=list(dict.fromkeys(k for r in rows for k in r));s=io.StringIO(newline='')
    w=csv.DictWriter(s,fieldnames=fields);w.writeheader();w.writerows(rows);return s.getvalue().encode()
def active_predecessors():
    ids=[]
    for f in Path('/proc').glob('[0-9]*/cmdline'):
        try:
            if f.parent.name==str(os.getpid()):continue
            a=[Path(x.decode('utf-8','replace')).name for x in f.read_bytes().split(b'\0') if x]
            if any(re.fullmatch(r'NFL_V1[345].+\.pyz|t15_(?:three_market_)?runner.py',x,re.I) for x in a):
                ids.append(int(f.parent.name))
        except (FileNotFoundError,PermissionError,ProcessLookupError):pass
    return ids
class Payload:
    def __init__(self):
        self.zip=zipfile.ZipFile(sys.argv[0])
        self.manifest=json.loads(self.zip.read('PACKAGE_MANIFEST.json'))
        for k,h in self.manifest.items():
            if digest(self.zip.read(k))!=h:raise ValueError('embedded source or input digest differs '+k)
    def read(self,k):return self.zip.read('data/'+k)
    def data(self,k):return json.loads(self.read(k))
def owner_state(bundle,client):
    nav=load(HOME/'SPORTS_EDGE_LAB_STORAGE_START_HERE.json')
    if nav.get('bucket')!=BUCKET or not (HOME/'sports-edge-lab/projects/nfl').is_dir():raise ValueError('NFL owner storage root differs')
    raw,_=durable.get(client,PREV_KEY);pointer=json.loads(raw)
    body,_=durable.get(client,pointer['manifest_key'])
    if digest(body)!=pointer['manifest_sha256']:raise ValueError('latest prior owner manifest differs')
    old=OLD/'invocations'/pointer['run_id']
    if digest((old/'RETURN_PARTS.json').read_bytes())!=pointer['manifest_sha256']:raise ValueError('Space and S3 prior manifest differ')
    m=json.loads(body)
    if not (m.get('reconstruction_verified') and m.get('s3_readback_verified')):raise ValueError('prior return reconstruction unverified')
    for name in ('THREE_MARKET_SCHEDULE.json','WINNER_TARGET_MANIFEST.json','RETAINED_FORWARD_RESULT.json'):
        f=old/name
        if not f.is_file():continue
        pins={part.get('members',{}).get(name) for part in m['parts']}-{None}
        if pins!={digest(f.read_bytes())}:raise ValueError('owner member does not match verified return: '+name)
    return old,dict(pointer=pointer,scope=str(old),previously_verified_source=bundle.data('source.json'),actual_run_utc=utc(),storage_catalog=nav.get('catalog_pointer'))
def metadata(member):
    return {k:v for k,v in member.items() if k not in ('candidates','feature_values','inputs')}
def active_fixture(f,asof):
    return f.get('scheduled_start_utc') and dt.datetime.fromisoformat(f['scheduled_start_utc'])-dt.timedelta(seconds=900)<=asof
def schedule_seed(bundle,old):
    fixtures={f['game_id']:f for f in bundle.data('fixtures.json')}
    if old and (old/'THREE_MARKET_SCHEDULE.json').is_file():
        for f in load(old/'THREE_MARKET_SCHEDULE.json')['fixtures']:
            prior=fixtures.get(f['game_id'])
            if not prior or (not calendar.done(prior) and (calendar.done(f) or f.get('current_schedule_observed_utc','')>prior.get('current_schedule_observed_utc',''))):
                fixtures[f['game_id']]=f
    import final_source
    return final_source.official_latest(list(fixtures.values()),bundle)
def new_winner(ff,suffix,client):
    event=multi.SERIES['winner']+'-'+suffix;cut=int(native.timestamp(ff['scheduled_start_utc'])-900)
    reg=multi.register_source_scope([dict(game_id=ff['game_id'],event_ticker=event,cutoff_ts=cut,market='winner')],max_http_requests=3000)
    acq=multi.acquire_three_market_event(ff,'winner',event,client=client,registration=reg)
    if acq.get('source_deferred'):raise native.BackoffActive(acq.get('source_deferred_reason','source paused'))
    body,rec=client.get('/series/'+multi.SERIES['winner'])
    pinned=dict(multi.RULEBOOKS['winner'],series_body_sha256=rec['raw_sha256'])
    def strings(x):
        if isinstance(x,dict):return [s for v in x.values() for s in strings(v)]
        if isinstance(x,list):return [s for v in x for s in strings(v)]
        return [x]
    if pinned['url'] not in strings(body):raise ValueError('unverified winner series rulebook association')
    menu=multi.normalize_three_market_menu(ff,acq,'winner',rulebook=pinned)
    return multi.resolve_three_market_target(ff,menu,'winner')
def archive_decision_dependency():
    import inspect
    h=digest((inspect.getsource(decide)+inspect.getsource(regression)).encode())
    return ARCHIVED_PARENT_MODULE if h==ARCHIVED_DECISION_CODE else h

def candidate_state(args,bundle,cache,out,budget,resources,status):
    seed=bundle.data('markets.json'); anchor=bundle.data('source.json')
    pilot=verify_pilot(bundle.read,seed)
    pilot_start=dt.datetime.fromisoformat(next(r['fixture']['scheduled_start_utc'] for r in seed if r['fixture']['game_id']==pilot['fixture']))
    if (pilot_start-dt.datetime.fromisoformat(pilot['cutoff'])).total_seconds()!=900:raise ValueError('pilot clock differs from T-900')
    if pilot['settlement']!='no':raise ValueError('native pilot settlement differs')
    write(out/'native-pilot.json',pilot)
    targets={};new=reused=0;todo=list(seed)
    frozen_archive_code=archive_decision_dependency()
    status.update(stage='native selection',total=len(todo))
    def process(row):
        # These functions are the frozen no-floor decision/verification implementation.
        # Current-source admission and retries have no dependency on this archive result.
        key=digest(enc([row,bundle.manifest['selector.py'],frozen_archive_code]))
        p=cache/'targets'/key[:2]/(key+'.json')
        if p.is_file():
            meta=load(p)
            if meta.get('key')==key and digest(enc(meta['selection']))==meta['sha256']:
                return meta['selection'],True
        selected=decide(row);regression(row,selected)
        write(p,dict(key=key,selection=selected,sha256=digest(enc(selected))))
        return selected,False
    with futures.ThreadPoolExecutor(max_workers=args.max_workers) as pool:
        inflight={};i=0
        while i<len(todo) or inflight:
            budget.check()
            cap=resources.sample(ready_jobs=len(todo)-i,active_workers=len(inflight))['admitted_workers']
            for _ in range(min(len(todo)-i,max(0,cap-len(inflight)))):
                r=todo[i];i+=1;inflight[pool.submit(process,r)]=r
            if not inflight:time.sleep(1);continue
            completed,_=futures.wait(inflight,timeout=1,return_when=futures.FIRST_COMPLETED)
            for job in completed:
                r=inflight.pop(job);d,hit=job.result()
                targets[(d['game_id'],d['market'])]=d
                new+=int(not hit);reused+=int(hit)
            status.update(done=new+reused,new=new,reused=reused,active=len(inflight),admitted=cap)
            if hasattr(status,"roadmap"):
                status.roadmap.count("Archived targets",new+reused,len(todo))
    write(out/'sealed-seed-targets.json',[targets[k] for k in sorted(targets)])
    return targets,seed,pilot
def prepare_boards(fixtures,targets,inputs,bundle,out,laws):
    rows=[];today=now().astimezone(PT).date();scope={};validated_scope={}
    for f in fixtures:
        gid=f['game_id']; start=f.get('scheduled_start_utc')
        cut=(dt.datetime.fromisoformat(start)-dt.timedelta(seconds=900)) if start else None
        for market in ('winner','spread','total'):
            d=targets.get((gid,market),{});views=('winner',) if market=='winner' else ('certified','observed')
            for v in views:
                sub=d if v=='winner' else d.get(v,{})
                c=sub.get('selected') or {}
                r=dict(game_id=gid,away=f.get('away'),home=f.get('home'),market=market,view=v,season_week=int(f.get('week') or 0)+(18 if f.get('season_type')=='POST' else 0),
                    target_id=sub.get('target_id') or (WIN_ID if v=='winner' else f'V15_T15_{market.upper()}_MAXIMIN_{v.upper()}_R1'),
                    fixture_status=f.get('status'),scheduled_start_utc=start,cutoff_pt=cut.astimezone(PT).isoformat() if cut else '',
                    target_status=sub.get('status') or ('cutoff pending' if cut and cut>now() else 'source unresolved'),
                    ticker=c.get('ticker'),yes_label=c.get('yes_label') or c.get('yes_team'),no_label=c.get('no_label') or c.get('no_team'),
                    yes_ask=c.get('yes_ask'),no_ask=c.get('no_ask'),blockers='|'.join(sub.get('blockers',[]) or sub.get('reasons',[])),
                    chosen_side=None,probability=None,issue_class='target unavailable',issued_utc=None,forecast_issued_utc=None)
                law=laws.get((gid,'total' if market=='total' else 'margin'))
                if c and cut:
                    datum=c if market=='winner' else inputs.get((gid,market),{}).get('terms',{}).get(c['ticker'])
                    market_side=c.get('control') or c.get('market_control_side')
                    r.update(chosen_side=market_side,issue_class='registered market fallback replay',issued_utc=utc())
                    if law and datum and dt.datetime.fromisoformat(law['forecast_issued_utc'])<=cut:
                        try:
                            p=price(law,market,datum)
                            r.update(chosen_side=p['chosen_side'],probability=p['chosen_probability'],issue_class='previously issued score law repriced',forecast_issued_utc=law['forecast_issued_utc'])
                        except (KeyError,ValueError):pass
                rows.append(r)
    atomic(out/'season-targets.csv',rows_csv(rows))
    upcoming=[r for r in rows if r['scheduled_start_utc'] and today<=dt.datetime.fromisoformat(r['scheduled_start_utc']).astimezone(PT).date()<=today+dt.timedelta(days=7)]
    atomic(out/'current-cutoff-board.csv',rows_csv(upcoming))
    atomic(out/'all-missing.csv',rows_csv([r for r in rows if not r['ticker']]))
    return rows
def heartbeat(out,status,budget,res,stop,roadmap):
    start=time.monotonic()
    from progress_v15 import OccupancyGate
    occupancy=OccupancyGate()
    def pulse():
        active=status.get('active',0);done=status.get('done',0);total=status.get('total',1)
        is_source=status.get('stage')=='native_source'
        # Only one authenticated native request can progress on the shared connection.
        ready=status.get('source_ready',0) if is_source else max(0,total-done-active)
        capacity=res.sample(ready_jobs=min(1,ready) if is_source else ready,active_workers=active)
        raw=dict(capacity,ready_jobs=ready)
        if is_source:
            raw.update(admitted_workers=status.get('admitted',0),transport_capacity=1)
        budget_view=budget.snapshot()
        v=dict(status,at_utc=utc(),remaining=max(0,total-done),queue=ready,
               fit_pids=status.get('scientific',{}).get('fit_pids',[]),fit_cpu_seconds=status.get('scientific',{}).get('fit_cpu_seconds',0),process_cpu_seconds=time.process_time(),resource=raw,
               workers_active=active+len(status.get('scientific',{}).get('fit_pids',[])),worker_ceiling=res.max_workers,workers_admitted=status.get('admitted',raw['admitted_workers']),
               source_wait=status.get('source_wait'),s3_wait=status.get('s3_wait'),budget=budget_view,
               eta_seconds=None,eta_basis='task costs vary; no calibrated completion-time estimate')
        science=status.get('scientific',{})
        historical=status.get('historical',{})
        if v['stage']=='historical validation closure':
            from history_display import heartbeat_fields
            v.update(heartbeat_fields(historical, v.get('paid_history_queue') or {}))
        if historical.get('provider_active'):
            v['workers_active']+=1
        v['workers_admitted']=min(res.max_workers,v['workers_admitted']+min(science.get('admitted',0),science.get('active',0)+science.get('fit_task_queue',0))+int(bool(historical.get('provider_active'))))
        try:
            v['useful_occupancy']=occupancy.observe(ready=int(science.get('fit_task_queue',0)),admitted=int(science.get('admitted',0)),
                active=len(science.get('fit_pids',[])),eligible=bool(science.get('active',0) and not science.get('ram_limited')),
                now=time.monotonic(),total_cpu_seconds=science.get('fit_cpu_seconds'))
        except (TypeError,ValueError):v['useful_occupancy']={'status':'insufficient compatible CPU sample'}
        # A finished fitting stage admits zero workers.
        if science and not science.get('active') and not science.get('fit_task_queue'):
            v['scientific']=dict(science,admitted=0,admitted_workers=0)
        if hasattr(status, 'odds_telemetry'):
            v['odds_api']=status.odds_telemetry()
        v['roadmap']=roadmap.view()
        write(out/'HEARTBEAT.json',v)
        roadmap.pulse(v)
    pulse()
    while not stop.wait(12):pulse()
    pulse()

def validated_out(bundle,cache,out):
    capsule=bundle.read('validation-input.json.gz');h=validation.sha(capsule);p=cache/'inputs'/(h+'.json.gz')
    if not p.exists() or digest(p.read_bytes())!=h:atomic(p,capsule)
    return validation.run(out,inputs=p)

def load_laws(bundle,old):
    from t15_retained_reprice import load_issue
    laws=load_bundle(bundle.data('issued.json'))
    # Latest authenticated issuance <= each fixture cutoff is selected at query time.
    fg=old/'RETAINED_FORWARD_RESULT.json' if old else None
    bygame={}
    donor=load(fg) if fg and fg.is_file() else bundle.data('owner-saved-laws.json')
    for r in donor.get('results',[]):
        if r.get('status')!='ISSUED_RETAINED_INPUT_PREVIEWS' or r.get('qualification_only') is not False:continue
        verified,_,_=load_issue(r)
        for key,v in verified.items():
            bygame.setdefault(key,[]).append(v)
    for key,v in laws.items():bygame.setdefault(key,[]).append(v)
    return bygame

def run(args,roadmap):
    roadmap.begin("owner")
    invocation_started=time.monotonic()
    bound_native_threads(); bundle=Payload();self_test=args.self_check is not None;qual=args.qualify or self_test
    h=digest(Path(sys.argv[0]).read_bytes()); old=None; client=None;remote=None;baseline_etag=None
    ref=bundle.data('owner-discovery.json')['s3_pointer']
    runid=now().strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:10]
    if self_test:
        root=Path(args.self_check).expanduser().resolve();basis={'hourly_usd':1.0,'actual_bill_claimed':False,'mode':'local-cost-fixture'}
        recovery={'mode':'offline qualification fixture','expected_latest':ref}
    else:
        if Path.home().resolve()!=HOME or not ROOT.is_dir():raise ValueError('this continuation requires the verified NFL Space owner')
        from t15_cost import current_basis
        basis=current_basis();remote=s3_client()
        old,recovery=owner_state(bundle,remote)
        if not qual:
            active=active_predecessors()
            if active:raise RuntimeError('another NFL owner process is active; PIDs '+str(active))

        root=OWNER
    bench=root/('qualification' if qual else 'production')
    cache=bench/'cache'
    if qual:cache=cache/h
    cache.mkdir(parents=True,exist_ok=True)
    out=bench/'invocations'/runid;out.mkdir(parents=True)
    roadmap.attach(out)
    budget=BudgetGuard(basis['hourly_usd'],args.max_compute_cost_usd,args.max_wall_minutes)
    budget.started=invocation_started
    resources=ResourceController(args.cores,args.max_workers,workdir=out,memory_per_worker_bytes=96*2**20)
    from progress_v15 import StageProgress
    status=StageProgress(stage='owner recovery',done=0,total=1,new=0,reused=0,failed=0,blocked=0,deferred=0,active=0,admitted=0)
    status.roadmap=roadmap
    interrupted=threading.Event()
    def interrupt(sig,frame):
        # Executor shutdown waits for workers. Stop new paid and native admissions
        # before unwinding the main thread and publishing the verified partial.
        interrupted.set()
        raise KeyboardInterrupt
    def guard():
        if interrupted.is_set():
            raise InterruptedError('Owner interrupted; retaining verified work')
        if budget.should_stop(checkpoint_margin_seconds=25 if qual else 120):
            raise RuntimeError('CHECKPOINT_REQUIRED_BUDGET_GUARD')
    def final_guard():
        if budget.should_stop(checkpoint_margin_seconds=1):raise TimeoutError('hard remaining time insufficient')
    def timeout(sig,frame):
        interrupted.set()
        raise TimeoutError('invocation hard wall/cost guard')
    signal.signal(signal.SIGALRM,timeout)
    signal.setitimer(signal.ITIMER_REAL,max(.001,budget.snapshot()['remaining_seconds']))
    stop=threading.Event();hb=threading.Thread(target=heartbeat,args=(out,status,budget,resources,stop,roadmap),daemon=True)
    with OwnerLock(bench/'active.lock',metadata={'release':h,'qualification':qual}):
        hb.start()
        previous_interrupt=signal.signal(signal.SIGINT,interrupt)
        try:
            roadmap.begin("restore")
            if not self_test:
                replay=restore_latest(remote,cache,guard,roadmap.count);baseline_etag=replay.pop('prior_pointer_etag')
                recovery['prior_v15']=replay
            from verified_history_seed import restore as restore_historical_checkpoint
            recovery['verified_historical_snapshot']=restore_historical_checkpoint(bundle,cache,guard,roadmap.count)
            from verified_study_recovery import restore as restore_studies
            recovery['verified_scientific_checkpoints']=restore_studies(bundle,cache,guard,roadmap.count)
            write(out/'recovery.json',recovery);write(out/'cost-basis.json',basis)
            roadmap.begin("rules")
            for m in ('winner','total'):
                pin=multi.RULEBOOKS[m]['sha256']
                if digest(bundle.read(pin+'.pdf'))!=pin:raise ValueError('rulebook digest differs')
            import campaign
            result=campaign.execute(args,bundle,cache,out,budget,resources,status,guard,old,recovery,remote,
                         qualification=qual,offline=self_test,handle=sys.modules[__name__])
            proof=result['evidence']
            # Local verification, exchange recovery and model skill have independent dispositions.
            recap=dict(schema='nfl.v15.owner.repair/3',run_id=runid,package_sha256=h,qualification_only=qual,
                mode='isolated bounded production pipeline' if qual else 'owner run',
                status='BOUNDED_QUALIFICATION_PASSED' if qual else 'VERIFIED_PARTIAL_RESUMABLE',
                work_disposition=proof['status'],scientific_completion=False,registered_scientific_jobs_complete=proof['registered_scientific_jobs_complete'],new_fits=proof['new_fits'],
                run_execution='finished with recorded task failures' if proof['invocation_tasks']['failed'] else 'finished',
                unfinished_task_counts={k:proof['invocation_tasks'][k] for k in ('blocked','failed','deferred')},
                fixture_evidence='See github-asof-public/every-ungraded-fixture-market.csv for every missing observation and binary tie',
                source_recovery='remaining-work.json',
                pilot_ticker=result['pilot']['selected']['ticker'],pilot_cutoff=result['pilot']['cutoff'],
                pilot_native_settlement=result['pilot']['settlement'],fixture_count=len(result['fixtures']),
                final_games=sum(calendar.done(f) for f in result['fixtures']),regression_seed_final_games=191,
                archive_tasks=result['seed_counts'],source_requests=result['native'],all_channel_native_admissions=result['global_native_calls'],
                current_board_rows=result['current_rows'],current_board_games=result['board_games'],held_out_validation=result['held_out_validation'],target_row_count=result['target_count'],source_issue_count=len(result['source_issues']),
                scientific_receipt='scientific-receipts.json',full_task_accounting='execution-evidence.json',
                new_estimator_fits=proof['new_fits'],registered_scope='bounded isolated subset' if qual else 'full registered NFL frontier',
                validation_receipt=result['fixed_validation'],github_status='pending authorized GitHub publisher',s3_publication='pending')
            if qual and (proof['invocation_tasks']['failed']):
                raise RuntimeError('genuine production-path qualification encountered a failed scientific task; inspect scientific receipts')
            from owner_progress import remaining_work
            remaining=remaining_work(out)
            from task_closure import task_totals
            closure=task_totals(proof['invocation_tasks'])
            write(out/'terminal-task-closure.json',dict(run_id=runid,invocation=closure,science=task_totals(proof['scientific_tasks']),historical=task_totals(proof['historical_tasks']),source_dispositions=remaining['source_dispositions']))
            write(out/'remaining-work.json',remaining)
            roadmap.begin("return")
            write(out/'progress-before-publication.json',dict(roadmap=roadmap.view(),events=roadmap.events,
                invocation=proof['invocation_tasks'],science=proof['scientific_tasks'],history=proof['historical_tasks']))
            write(out/'TERMINAL_STATUS.json',recap)
            if qual and not self_test:
                real_prefix=durable.PREFIX
                try:
                    durable.PREFIX=real_prefix+'/qualifications/'+h
                    _,qual_etag=durable.pointer(remote,durable.PREFIX+'/LATEST_VERIFIED.json')
                    stamp=durable.publish(remote,out,runid,qual_etag,guard,roadmap.count)
                    recap['s3_publication']=dict(stamp,scope='qualification')
                    write(out/'PUBLICATION.json',recap['s3_publication'])
                finally:durable.PREFIX=real_prefix
            if not qual:
                status.update(s3_wait='immutable verified return and reconstruct')
                stamp=durable.publish(remote,out,runid,baseline_etag,final_guard,roadmap.count)
                write(out/'PUBLICATION.json',stamp);recap['s3_publication']=stamp;status.update(s3_wait=None)
            status.update(stage='verified_return',substage='completed qualified output' if qual else 'committed production return',
                done=1,total=1,active=0,source_wait=None,s3_wait=None,publication=recap['s3_publication'],new_fits=recap['new_fits'],
                invocation=proof['invocation_tasks'],scientific_summary=proof['scientific_tasks'],scientific_completion=False)
            roadmap.finish(proof,remaining)
            if not self_test:
                from final_progress import publish_final_progress
                publish_final_progress(remote, out, runid, h, recap, roadmap)
            if roadmap.mode == "pretty":
                print(f"  {recap['status']}  ·  {recap['current_board_games']} board fixtures  ·  {out}", flush=True)
        except BaseException as exc:
            roadmap.fail(exc)
            write(out/'FAILURE.json',dict(at=utc(),stage=status['stage'],reason=type(exc).__name__+': '+str(exc)[:600],resumable=True))
            if not qual and not (out/'PUBLICATION.json').is_file() and status.get('s3_wait') is None and out.joinpath('sealed-seed-targets.json').is_file() and budget.snapshot()['remaining_seconds']>=10:
                try:
                    write(out/'TERMINAL_STATUS.json',dict(status='VERIFIED_PARTIAL_RESUMABLE',scientific_completion=False,reason='interrupted after verified checkpoints',run_id=runid))
                    status.update(s3_wait='partial return')
                    pub=durable.publish(remote,out,runid,baseline_etag,final_guard)
                    write(out/'PUBLICATION.json',pub)
                except Exception as err:write(out/'PARTIAL_UPLOAD_BLOCKER.json',dict(reason=str(err)[:400]))
            raise
        finally:
            stop.set();hb.join(1);signal.setitimer(signal.ITIMER_REAL,0)
            signal.signal(signal.SIGINT,previous_interrupt)
def main():
    p=argparse.ArgumentParser(description='NFL V15 validation-only maximin three-market owner runner')
    g=p.add_mutually_exclusive_group();g.add_argument('--qualify',action='store_true',help='bounded qualification on the owner Space; isolated cache, no production pointer')
    g.add_argument('--self-check',metavar='LOCAL_TEMP',help='offline integration test with explicit local cost fixture')
    g.add_argument('--run-owner',action='store_true',help='run the complete registered NFL production queue; this is the default')
    p.add_argument('--max-odds-credits',type=int,default=None,help='combined acquisition ceiling for The Odds API; omitted uses the configured subscription allowance')
    p.add_argument('--cores',default='auto');p.add_argument('--max-workers',type=int,default=42)
    p.add_argument('--max-compute-cost-usd',type=float,default=200);p.add_argument('--max-wall-minutes',type=float,default=1380)
    p.add_argument("--log-format",choices=("pretty","json"),default="pretty",help="Terminal progress format; structured receipts are saved in both modes")
    a=p.parse_args()
    if a.max_odds_credits is not None:
        if a.max_odds_credits < 0:p.error('A credit ceiling cannot be negative')
        os.environ['NFL_OWNER_INVOCATION_ODDS_CAP']=str(a.max_odds_credits)
    if a.qualify:
        a.max_wall_minutes=min(12,a.max_wall_minutes or 12);a.max_compute_cost_usd=min(2,a.max_compute_cost_usd)
    from owner_progress import RunProgress
    roadmap=RunProgress(a.log_format)
    try:
        run(a,roadmap)
    except BaseException as exc:
        if not roadmap.aborted:
            roadmap.fail(exc)
        raise
