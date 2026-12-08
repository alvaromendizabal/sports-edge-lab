"""One-shot NFL V15 recovery, paid board and saved-forecast validation."""
import argparse
import concurrent.futures
import contextlib
import csv
import datetime as dt
import fcntl
import hashlib
import html
import resource
import io
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import uuid
import zipfile

UTC = dt.timezone.utc
OWNER = Path("/home/sagemaker-user")
NATIVE_ROOT = Path("sports-edge-lab-work/nfl/research/NFL_V15_T15_MAXIMIN/production/invocations")
BASELINE = "20261208T062122Z-629683e3b9"
PIN = "d20d52f9018a9b372ad57ce68ca6f57b855c4d34637c0a8db4bac33b2e6b6e1e"
PRIOR = "d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f"
NATIVE = "7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699"
ENGINE_HASHES = {NATIVE: 22651926, PRIOR: 14208780}
PREFIX = "projects/nfl/v15/three-market"
STAGES = ("Resolve the owner and installed sources", "Verify saved forecasts and policies",
          "Reprice and issue the weekly board", "Evaluate registered challengers",
          "Reconcile results and write the return")

def utc():
    return dt.datetime.now(UTC).isoformat()

def digest(b):
    return hashlib.sha256(b).hexdigest()

def file_hash(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest() if hasattr(hashlib,"file_digest") else digest(f.read())

def atomic(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)

def save(path, value):
    atomic(path, (json.dumps(value, indent=2, sort_keys=True)+"\n").encode())

def resource_cpus(cores, maximum):
    available = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else (os.cpu_count() or 1)
    picked = available if cores == "auto" else int(cores)
    if picked < 1 or maximum < 1 or maximum > 42:
        raise ValueError("Use a positive core count and a worker ceiling between 1 and 42")
    return min(42, available, maximum, picked)

def parser():
    p=argparse.ArgumentParser(description=__doc__)
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--run-owner", action="store_true", help="run the one-shot campaign with current paid menu acquisition")
    p.add_argument("--qualify", action="store_true", help="execute the campaign against recorded inputs in an isolated return")
    modes.add_argument("--validation-only", action="store_true", help="recount same-contract weekly policies and exit")
    modes.add_argument("--check", action="store_true", help="verify and stage the package without running studies")
    p.add_argument("--json",action="store_true",help="machine-readable validation-only results")
    p.add_argument("--history-credits",type=int,default=250,help="historical provider credit ceiling per invocation")
    p.add_argument("--output",type=Path,help="parent directory for durable separated returns and cache")
    p.add_argument("--file",type=Path,help="optional verified native owner PYZ or prior owner delivery ZIP")
    p.add_argument("--cores",default="auto")
    p.add_argument("--max-workers",type=int,default=42)
    p.add_argument("--max-compute-cost-usd",type=float,default=200)
    p.add_argument("--max-wall-minutes",type=float,default=1380)
    return p

def compatible_inputs(root, explicit, assets):
    locations=[explicit] if explicit else []
    for d in (root,Path(sys.argv[0]).resolve().parent,assets/"native"):
        locations += [d / f"NFL_V15_T15_THREE_MARKET_{sha[:12]}.pyz" for sha in ENGINE_HASHES]
    for p in dict.fromkeys(locations):
        if p is None or not p.is_file():
            continue
        size=p.stat().st_size
        if size in ENGINE_HASHES.values():
            sha=file_hash(p)
            if ENGINE_HASHES.get(sha)==size:
                return p.resolve(),sha
        if p==explicit:
            with zipfile.ZipFile(p) as z:
                for sha,size in ENGINE_HASHES.items():
                    name=f"NFL_V15_T15_THREE_MARKET_{sha[:12]}.pyz"
                    entries=[e for e in z.infolist() if Path(e.filename).name==name and e.file_size==size]
                    if len(entries)!=1:
                        continue
                    raw=z.read(entries[0])
                    if digest(raw)!=sha:
                        raise ValueError("Private executable failed its pinned SHA-256")
                    dest=assets/"restored"/name
                    atomic(dest,raw)
                    return dest,sha
            raise ValueError("Explicit archive did not contain a supported hash-pinned owner")
    if explicit:
        raise ValueError("The named owner data file is absent or failed integrity verification")
    return None,None

def stage_assets(archive,cache):
    with zipfile.ZipFile(archive) as z:
        manifest=json.loads(z.read("assets.sha256.json"))
        cache.mkdir(parents=True,exist_ok=True)
        reused=0
        for name,expected in manifest.items():
            p=Path(name)
            if p.is_absolute() or ".." in p.parts or "\\" in name or str(p)!=name:
                raise ValueError("Unsafe package member")
            dest=cache/p
            if dest.is_file() and file_hash(dest)==expected:
                reused+=1
                continue
            raw=z.read("assets/"+name)
            if digest(raw)!=expected:
                raise ValueError("Package input integrity failed for "+name)
            atomic(dest,raw)
    return {"verified":len(manifest),"reused":reused}

def run_script(script, args, cwd, log, deadline, workers):
    env=os.environ.copy()
    for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):
        env[k]="1"
    command=[sys.executable,"-u",str(script),*map(str,args)]
    with log.open("wb") as stream:
        result=subprocess.run(command,cwd=cwd,env=env,stdout=stream,stderr=subprocess.STDOUT,
                              timeout=max(1,deadline-time.monotonic()))
    if result.returncode:
        raise RuntimeError(f"{script.name} exited {result.returncode}; see {log.name}")

class Progress:
    def __init__(self,out,workers):
        self.out=out
        self.workers=workers
        self.start=time.monotonic()
        self.done=0
        self.total=0
        self.science=0
        self.reused=0
        self.stage=0
        self.name=""
        self.lock=threading.RLock()
        self.stop=threading.Event()
        self.events={}
        self.plan={}
        self.history=[]
        self.queue=0
        self.active=0
    def emit(self,text_only=False):
        with self.lock:
            usage=resource.getrusage(resource.RUSAGE_SELF)
            children=resource.getrusage(resource.RUSAGE_CHILDREN)
            cpu=usage.ru_utime+usage.ru_stime+children.ru_utime+children.ru_stime
            metrics={}
            for kind in ("io","memory","cpu"):
                pressure=Path("/proc/pressure")/kind
                if pressure.is_file():metrics[kind+"_pressure"]=pressure.read_text().strip()
            data={"cpu_seconds":round(cpu,2),"peak_rss_kib":usage.ru_maxrss,"queue":self.queue,"running":self.active,"metrics":metrics,"stage":self.stage,"stages":len(STAGES),"substage":self.name,"done":self.done,
                  "total":self.total,"remaining":self.total-self.done,"worker_ceiling":self.workers,
                  "elapsed_seconds":round(time.monotonic()-self.start,1),"at":utc()}
            print(f"  {self.stage}/{len(STAGES)}  {self.name}  ·  {self.done}/{self.total}  ·  {self.total-self.done} left",flush=True)
            self.events[self.stage]=dict(data)
            data["substage_counts"]={str(k):{"done":sum(v["status"] not in ("pending","running") for v in g.values()),"total":len(g)} for k,g in self.plan.items()}
            data["plan"]=self.plan
            data["completed_substages"]=sum(x["done"] for x in data["substage_counts"].values())
            data["total_substages"]=sum(x["total"] for x in data["substage_counts"].values())
            save(self.out/"progress.json",data)
            cards="".join(f"<section><small>STAGE {i} / {len(STAGES)}</small><h2>{html.escape(title)}</h2><p>{html.escape(item.get('substage','Upcoming'))}</p><progress max='{max(item.get('total',1),1)}' value='{item.get('done',0)}'></progress><b>{item.get('done',0)} / {item.get('total','…')}</b></section>" for i,title in enumerate(STAGES,1) for item in [self.events.get(i,{})])
            if self.plan:
                cards=""
                for i,title in enumerate(STAGES,1):
                    group=self.plan[i]; done=sum(v["status"] not in ("pending","running") for v in group.values())
                    details="".join(f"<li>{html.escape(label)} · {v['done']}/{v['total']} · {html.escape(v['status'])}</li>" for label,v in group.items())
                    cards+=f"<section><small>STAGE {i} / {len(STAGES)}</small><h2>{html.escape(title)}</h2><progress max='{len(group)}' value='{done}'></progress><b>{done} / {len(group)}</b><ul>{details}</ul></section>"
            page=f"<!doctype html><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>NFL owner progress</title><style>html{{font-family:system-ui;color:#f4f4f5;background:#121921}}body{{max-width:850px;margin:2rem auto;padding:0 1rem}}section{{background:#202d38;padding:1rem;margin:.7rem 0;border-radius:.6rem}}small{{color:#86ded3}}h2,p{{margin:.4rem 0}}progress{{width:70%;accent-color:#56bca8;margin-right:1rem}}</style><h1>NFL owner progress</h1><p>{html.escape(data['at'])} · worker ceiling {self.workers} · {cpu:.1f} CPU seconds</p>{cards}"
            atomic(self.out/"progress.html",page.encode())
    def step(self,stage,name,done,total):
        with self.lock:
            self.stage,self.name,self.done,self.total=stage,name,done,total
            self.emit()
    def named(self,n,label,done,total,status):
        with self.lock:
            self.plan[n][label]={"done":done,"total":total,"remaining":max(0,total-done),"status":status}
            e={"stage":n,"substage":label,**self.plan[n][label],"at":utc()}
            self.history.append(e)
            with (self.out/"progress-events.jsonl").open("a") as f:f.write(json.dumps(e,sort_keys=True)+"\n")
            self.step(n,label,done,total)
    def tick(self):
        while not self.stop.wait(12):self.emit()

def main():
    p=parser();a=p.parse_args()
    archive=Path(sys.argv[0]).resolve()
    if not (a.run_owner or a.qualify or a.check):
        from validation import validate
        validate(a.json)
        return
    if a.json:p.error("--json applies to --validation-only")
    if a.history_credits<0:p.error("Historical credit limit must be nonnegative")
    workers=resource_cpus(a.cores,a.max_workers)
    if not 0<a.max_compute_cost_usd<=200 or not 0<=a.max_wall_minutes<=1440:
        p.error("Compute guard must be positive and at most $200; wall limit is 0 to 1440 minutes")
    home=OWNER if OWNER.is_dir() else Path.home()
    root=(a.output or (home/"sports-edge-lab-work/nfl/research/NFL_V15_CAMPAIGN" if OWNER.is_dir() else Path.cwd()/"nfl-v15-returns")).resolve()
    release=file_hash(archive)
    assets=root/"cache"/"assets"/release
    staging=stage_assets(archive,assets)
    engine,engine_hash=compatible_inputs(home,a.file.expanduser() if a.file else None,assets)
    if a.check:
        print(json.dumps({"package_sha256":release,"asset_checks":staging,"native_data":engine_hash,
                          "standalone":True},indent=2))
        return
    scope="qualification" if a.qualify else "production"
    run=dt.datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")+"-"+uuid.uuid4().hex[:10]
    out=root/scope/"runs"/run
    out.mkdir(parents=True)
    with (root/scope/"active.lock").open("a") as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise RuntimeError("Another NFL one-shot campaign is active in this scope")
        progress=Progress(out,workers)
        thread=threading.Thread(target=progress.tick,daemon=True)
        thread.start()
        try:
            run_campaign(a,archive,root,home,assets,out,release,engine,engine_hash,staging,progress)
        except BaseException as err:
            save(out/"FAILURE.json",{"error":type(err).__name__,"detail":str(err),"at":utc(),"stage":progress.stage})
            raise
        finally:
            progress.stop.set();thread.join(1)

def run_campaign(a,archive,root,home,assets,out,release,engine,engine_hash,staging,p):
    t0=time.monotonic()
    # A portable qualification uses no purchased compute. On the owner, use the verified
    # instance-specific rate when available and keep the short fallback bounded.
    basis={"usd_per_hour":1.0,"source":"offline cost fixture"}
    if not a.qualify:
        basis={"usd_per_hour":200.0,"source":"conservative time accounting; actual billed cost unverified"}
        if OWNER.is_dir() and engine:
            sys.path.append(str(engine))
            try:
                from t15_cost import current_basis
                verified=current_basis()
                basis={"usd_per_hour":float(verified["hourly_usd"]),"source":"verified owner instance price"}
            except Exception as e:
                basis["price_lookup"]=type(e).__name__
            finally:
                sys.path.pop()
    seconds=min((a.max_wall_minutes or 1440)*60,3600*a.max_compute_cost_usd/basis["usd_per_hour"])
    deadline=t0+seconds
    def timeout(sig,frame):raise TimeoutError("One-shot wall or compute guard reached")
    signal.signal(signal.SIGALRM,timeout)
    signal.setitimer(signal.ITIMER_REAL,max(.01,seconds))
    save(out/"resources.json",{"workers":p.workers,"max_compute_cost_usd":a.max_compute_cost_usd,"max_wall_minutes":a.max_wall_minutes or 1440,"accounting":basis,"started":utc()})
    rows=json.loads((assets/"studies.json").read_text())
    labels={1:["Verify release assets","Restore latest owner checkpoint"],
            2:["Check 39 weekly policy locks","Recount nine matched cohorts"],
            3:["Verify saved inputs","Paid event menus","Score all fixture markets","Recover historical snapshots"],
            4:[s["name"] for s in rows],5:["Prepare publication request","Verify return files","Save the isolated return"]}
    p.plan={i:{k:{"done":0,"total":0,"remaining":0,"status":"pending"} for k in group} for i,group in labels.items()}
    p.named(1,labels[1][0],staging["verified"],staging["verified"],"verified")
    p.named(1,labels[1][1],0,1,"running")
    from checkpoints import verified_latest, native_scorecard, durable_return
    restore,latest_path=verified_latest(home, root/"cache"/"native-returns", a.qualify)
    if latest_path:
        native=native_scorecard(latest_path)
        if native:save(out/"native-checkpoint-regrade.json",native)
    save(out/"recovery.json",{"baseline":BASELINE,"native_return":restore,"scientific_input_release":BASELINE,
          "prior_data_engine":engine_hash,"cache":staging,"app_sha256":release})
    p.named(1,labels[1][1],1,1,restore["source"])
    p.named(2,labels[2][0],0,39,"running")
    subprocess_result=subprocess.run([sys.executable,str(archive),"--validation-only","--json"],
             check=True,stdout=subprocess.PIPE,timeout=max(1,deadline-time.monotonic()))
    primary=json.loads(subprocess_result.stdout)
    if len(primary)!=9:raise ValueError("Incomplete three-market weekly policy replay")
    save(out/"weekly-scorecard.json",primary)
    p.named(2,labels[2][0],39,39,"verified")
    p.named(2,labels[2][1],9,9,"verified")
    def board_progress(label,done,total):
        p.named(3,label,done,total,"reviewed" if done==total else "running")
    import board_refresh
    try:
        result=board_refresh.refresh(engine_path=engine,seed_dir=assets/"board",cache_dir=root/"cache"/"quotes",
                                     output_dir=out/"board",workers=p.workers,offline=a.qualify,progress=board_progress)
    except Exception as exc:
        result={"status":"source refresh exception; preserving prior board","error":type(exc).__name__,
                "detail":str(exc)[:300],"attempted_utc":utc()}
        shutil.copytree(assets/"board",out/"board"/"previous-verified",dirs_exist_ok=True)
    save(out/"board-refresh.json",result)
    for label in labels[3][:3]:
        if p.plan[3][label]["status"] in ("pending","running"):
            slot=p.plan[3][label];p.named(3,label,slot["done"],slot["total"],"source exception or archived carry-forward")
    source_exceptions={}
    if result.get("source_errors"):source_exceptions["board"]=result["source_errors"]
    if result.get("error"):source_exceptions["board_exception"]=result["error"]
    if restore.get("durable_readback"):source_exceptions["native_pointer"]=restore["durable_readback"]
    from history import recheck
    p.named(3,labels[3][3],0,1,"running")
    try:
        old_markets=recheck(assets/"census",root/"cache"/"quotes",out/"historical",a.qualify,a.history_credits)
    except Exception as exc:
        source_exceptions["history"]=type(exc).__name__
        save(out/"historical-source-exception.json",{"error":type(exc).__name__,"detail":str(exc)[:300]})
    else:
        historical_gaps=[r["result"]["reason"] for r in old_markets["results"] if "reason" in r["result"]]
        if historical_gaps:source_exceptions["historical_gaps"]=dict.fromkeys(historical_gaps,True)
    p.named(3,labels[3][3],1,1,"source disposition recorded" if "history" in source_exceptions or "historical_gaps" in source_exceptions else "reviewed")
    for s in rows:p.named(4,s["name"],0,1,"running")
    output=out/"studies";output.mkdir()
    reuse=[]
    def study(study):
        d=assets/"studies"/study["name"]
        out_dir=output/study["name"];out_dir.mkdir()
        args=[s.replace("{output}",str(out_dir)).replace("{assets}",str(assets)) for s in study["args"]]
        core=[(f.relative_to(d).as_posix(),file_hash(f)) for f in sorted(d.rglob("*")) if f.is_file()]
        # Include the shared evidence and the package fingerprint to protect implicit dependencies.
        key=digest(json.dumps([release,study,core],sort_keys=True).encode())
        prior=root/"cache"/"studies"/key
        manifest_path=prior/"HASHES.json"
        if manifest_path.is_file():
            signed=json.loads(manifest_path.read_bytes())
            if signed and all((prior/n).is_file() and file_hash(prior/n)==v for n,v in signed.items()):
                for n in signed:
                    target=out_dir/n;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(prior/n,target)
                return "reused"
        run_script(d/study["script"],args,d,out_dir/"execution.log",deadline,p.workers)
        signed={f.relative_to(out_dir).as_posix():file_hash(f) for f in sorted(out_dir.rglob("*")) if f.is_file()}
        for n in signed:
            dest=prior/n;atomic(dest,(out_dir/n).read_bytes())
        save(manifest_path,signed)
        return "new"
    failures={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(p.workers,len(rows))) as pool:
        tasks={pool.submit(study,s):s["name"] for s in rows}
        p.queue=max(0,len(tasks)-p.workers);p.active=min(len(tasks),p.workers)
        for i,t in enumerate(concurrent.futures.as_completed(tasks),1):
            try:
                if t.result()=="reused":reuse.append(tasks[t])
            except Exception as e:failures[tasks[t]]=str(e)
            p.queue=max(0,len(tasks)-i-p.workers);p.active=min(len(tasks)-i,p.workers)
            p.named(4,tasks[t],1,1,"failed" if tasks[t] in failures else "reused" if tasks[t] in reuse else "completed")
    p.named(5,labels[5][0],0,1,"running")
    for name in ("all-2026-fixtures.csv","coverage-exceptions.csv","challenger-inventory.csv","independent-settled-calls.csv"):
        shutil.copyfile(assets/"census"/name,out/name)
    publish=out/"publish";publish.mkdir()
    share=["weekly-scorecard.json","all-2026-fixtures.csv","coverage-exceptions.csv","challenger-inventory.csv"]
    for path in [out/"board/quote-refresh.html",out/"board/quote-refresh.csv"]:
        if path.is_file():share.append(path.relative_to(out).as_posix())
    for n in share:
        dest=publish/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(out/n,dest)
    request={"competition":"NFL","scope":"qualification" if a.qualify else "production","requested_utc":utc(),
        "repository":"alvaromendizabal/sports-edge-lab","destination":"tracks/nfl/current/research/v15-owner-returns/"+out.name,
        "status":"QUALIFICATION_ONLY" if a.qualify else "READY_FOR_AUTHORIZED_GITHUB_PUBLISHER",
        "files":{n:file_hash(publish/n) for n in share}}
    save(out/"PUBLICATION_REQUEST.json",request)
    check=json.loads((out/"PUBLICATION_REQUEST.json").read_bytes())
    if check!=request or any(file_hash(publish/n)!=v for n,v in check["files"].items()):
        raise ValueError("Publication request readback failed")
    p.named(5,labels[5][0],len(share),len(share),"read back")
    p.named(5,labels[5][1],0,1,"running")
    shutil.copyfile(out/"progress.html",out/"progress-at-save.html")
    manifest={"release":release,"run_id":out.name,"scientific_baseline":BASELINE,"checkpoint":restore,
              "asset_checks":staging,"studies_succeeded":len(rows)-len(failures),"studies_failed":failures,
              "qualification":a.qualify,"studies_reused":sorted(reuse),"completed_utc":utc(),
              "files":{x.relative_to(out).as_posix():file_hash(x) for x in sorted(out.rglob("*")) if x.is_file() and x.name not in {"progress.json","progress.html","progress-events.jsonl"}}}
    for relative,sha in manifest["files"].items():
        if file_hash(out/relative)!=sha:raise ValueError("Return readback failed")
    manifest["source_exceptions"]=source_exceptions
    manifest["status"]=("partial_study_failures" if failures else "qualified_with_source_exceptions" if a.qualify and source_exceptions else "qualified" if a.qualify else "completed_with_source_exceptions" if source_exceptions else "completed")
    manifest["publication_request_sha256"]=file_hash(out/"PUBLICATION_REQUEST.json")
    p.named(5,labels[5][1],len(manifest["files"]),len(manifest["files"]),"verified")
    save(out/"RETURN.json",manifest)
    save(out.parent.parent/("LATEST_PARTIAL.json" if failures else "LATEST_VERIFIED.json"),{"run_id":out.name,"return_sha256":file_hash(out/"RETURN.json")})
    if not a.qualify:
        try:
            durable=durable_return(home,out)
        except Exception as exc:
            durable={"status":"verified local return; durable upload incomplete","error":type(exc).__name__}
        save(out/"DURABLE.json",durable)
    p.named(5,labels[5][2],1,1,manifest["status"])
    signal.setitimer(signal.ITIMER_REAL,0)
    print(f"Saved {len(manifest['files'])} verified files under {out}",flush=True)
    if failures:raise RuntimeError(f"{len(failures)} of {len(rows)} studies failed; independent results are saved")
