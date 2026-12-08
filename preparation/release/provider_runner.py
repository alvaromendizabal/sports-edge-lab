"""Run isolated league pipelines with one shared concurrency ceiling."""
import concurrent.futures as cf
import datetime as dt
import json
import zipfile
from pathlib import Path
from storage import save,file_sha,now
from runtime import Progress
from owner_run import Owner,UTC
import schedule
from intake import projections
from provider_pipeline import collect
from provider_transport import Allowance,credential,import_prior

def league_run(lg,slots,archive,digest,args,client,allowance,key,guard,run_dir,rate,price_pool):
    progress=Progress(run_dir/lg,lg,slots);progress.rate=rate;stop=guard.stop
    try:
        with zipfile.ZipFile(archive) as z:
            progress.stage(2,1,'restore immutable data, private owner checkpoints and source packs',1,2)
            o=Owner(z,lg,digest,args,client);o.provider_client=client;progress.s3=o.cloud;import_prior(o);progress.item(1)
            progress.stage(2,2,'read recovered completed tasks',len(o.tasks),2)
            progress.item(len(o.tasks),reused=len(o.tasks))
            progress.stage(3,1,'recover signed fitted models and original score issues',1)
            if not args.qualify:
                from saved_receipts import recover
                recover(o,guard.check)
            progress.item(1)
            try:
                days=schedule.days(o.fixtures.values(),dt.datetime.now(UTC))
                if args.qualify:days=days[:1]
                jobs=[(o,d) for d in days]
                progress.stage(4,1,'refresh official schedules and score clocks by day',len(jobs),2)
                price_pool(jobs,lambda j:j[0].refresh_day(j[1]),slots,progress,guard)
                progress.stage(4,2,'save official census and genuinely new score issues',2,2)
                save(o.state/'fixtures.json',list(o.fixtures.values()));progress.item(1)
                if not args.qualify:projections(o)
                progress.item(2)
                collect(o,min(4,slots),guard,progress,allowance,key)
                if args.probe_interrupt:
                    import os,signal
                    os.kill(os.getpid(),signal.SIGTERM)
            except InterruptedError:pass
            o.as_of=now()
            progress.stage(6,1,'reprice independent score laws and held-out registered decisions',1)
            o.grade();progress.item(1)
            progress.stage(7,1,'commit native and provider scorecards, boards, clocks and source receipts',1)
            o.partial='INTERRUPTED_RESUMABLE' if stop.is_set() or args.probe_interrupt else 'VERIFIED_SCIENTIFIC_PARTIAL'
            receipt=o.publish(pregraded=True);progress.item(1)
            progress.stage(8,1,'validate immutable return pointer and constituent parts',2)
            prior,_=o.cloud.latest()
            if not prior or prior['archive_sha256']!=receipt['archive_sha256']:raise ValueError('wrong reconstructed return pointer')
            progress.item(1)
            if args.qualify and not args.probe_interrupt:
                import tempfile,cache_store
                from qualification import verify_grading
                with tempfile.TemporaryDirectory(dir=o.root) as temp:
                    dest=Path(temp);o.cloud.restore(receipt,dest)
                    restored=cache_store.restore(o.cloud,dest/'state')
                    if not list((dest/'state/provider_quotes/objects').glob('*.json')):raise ValueError('no reconstituted Kalshi provider response')
                o.test_status['verified_source_restore_count']=restored
                o.test_status['native_cache_grade']=verify_grading(o)
            progress.item(2)
            r=dict(league=lg,qualification=args.qualify,status=o.partial,reference=receipt['run_id'],archive_sha256=receipt['archive_sha256'],parts=receipt['parts'],
                   cache_restored=o.cache_restored,native_queries=0,provider_requests=o.lookup_count,checks=o.test_status,
                   fixtures=len(o.fixtures),scorecard_sha256=file_sha(o.out/'validation.json'),weekly_sha256=file_sha(o.out/'week.csv'),release=digest)
            save(o.root/'invocation_result.json',r)
            return r
    finally:progress.close()

def execute(leagues,cap,archive,digest,args,client,guard,parent,price_pool):
    allowance=Allowance(args.provider_credit_limit);key=credential();tasks={};results=[];failures={}
    parallel=min(cap,len(leagues))
    with cf.ThreadPoolExecutor(max_workers=parallel) as workers:
        for i,lg in enumerate(leagues):
            slots=max(1,cap//parallel+int(i<cap%parallel))
            f=workers.submit(league_run,lg,slots,archive,digest,args,client,allowance,key,guard,parent.path,parent.rate,price_pool)
            tasks[f]=lg
        parent.close()
        for f in cf.as_completed(tasks):
            try:results.append(f.result())
            except Exception as exc:failures[tasks[f]]=type(exc).__name__+': '+str(exc)[:200]
    if failures:raise RuntimeError('Independent return summary '+json.dumps({'verified':[r['league'] for r in results],'errors':failures}))
    return sorted(results,key=lambda r:r['league'])
