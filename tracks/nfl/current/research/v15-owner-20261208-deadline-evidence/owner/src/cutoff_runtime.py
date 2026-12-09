"""Acquire and grade NFL contracts at each lead time on the native owner's normal path."""
import io
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

from t15_support import atomic, digest


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def content_hashes(root):
    return {p.relative_to(root).as_posix(): digest(p.read_bytes()) for p in sorted(root.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}


def materialize(bundle, cache):
    raw = bundle.read("multi-cutoff/inputs.zip")
    root = cache / "multi-cutoff" / "releases" / digest(raw)
    with ZipFile(io.BytesIO(raw)) as z:
        manifest = json.loads(z.read("MANIFEST.json"))
        if len(z.namelist()) != len(set(z.namelist())) or set(z.namelist()) != set(manifest) | {"MANIFEST.json"}:
            raise ValueError("Incomplete cutoff release archive")
        for name, reference in manifest.items():
            parts = PurePosixPath(name)
            if parts.is_absolute() or ".." in parts.parts or "\\" in name:
                raise ValueError("Unsafe release member")
            path = root / parts
            if path.is_file() and digest(path.read_bytes()) == reference:
                continue
            data = z.read(name)
            if digest(data) != reference:
                raise ValueError("Damaged cutoff release member")
            atomic(path, data)
    return root


def capture(bundle, client, fixtures, cache, out, progress, guard, offline):
    root = materialize(bundle, cache)
    retained = root / "quotes"
    if offline:
        count=len(content_hashes(retained))
        progress("Verified historical subscription files",count,count)
        return retained
    import owner_cutoff_capture
    target = out / "cutoff-source"
    target.mkdir(parents=True, exist_ok=True)
    owner_cutoff_capture.refresh(client, fixtures, retained, target, progress, guard)
    from cutoff_report import read_frames
    from team_yes_quotes import write_team_offers
    schedule={f['game_id']:f.get('schedule_sha256','') for f in fixtures}
    write_team_offers(target,read_frames(target/'frames'),retained/'native-contracts.csv.gz',
                      target/'team-yes.csv',schedule)
    return target


def supervised(cmd,root,env,log_file,budget,guard,progress):
    from threading import Thread
    errors = []
    with log_file.open("a") as log:
        with subprocess.Popen(cmd, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, errors="replace", bufsize=1) as child:
            def read_progress():
                for line in child.stdout:
                    log.write(line)
                    log.flush()
                    if line.startswith("NFL_PROGRESS "):
                        try:
                            p=json.loads(line.split(" ",1)[1])
                            progress(p["name"], int(p["done"]), int(p["total"]))
                        except Exception as exc:
                            errors.append(str(exc))
            thread = Thread(target=read_progress)
            thread.start()
            try:
                while child.poll() is None:
                    guard()
                    try:
                        child.wait(timeout=min(5,max(.2,budget.snapshot()["remaining_seconds"])))
                    except subprocess.TimeoutExpired:
                        pass
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait()
                thread.join()
    if child.returncode or errors:
        raise RuntimeError(f"Cutoff ranking exited {child.returncode}. " + log_file.read_text()[-750:] + str(errors[:1]))

def run_science(root, quotes, ledger, destination, budget, guard, progress, as_of):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    owner = str(Path(sys.argv[0]).resolve())
    env["PYTHONPATH"] = os.pathsep.join([str(root / "scripts"), owner, os.environ.get("PYTHONPATH","")])
    cmd = [sys.executable,"-u",str(root/"scripts/multicutoff.py"), "--assets",str(root/"assets.json.gz"),
           "--ranking",str(root/"ranking-input.json.gz"), "--ledger",str(ledger), "--quotes-dir",str(quotes),
           "--output",str(destination), "--as-of", as_of]
    supervised(cmd,root,env,destination/"cutoff-execution.log",budget,guard,progress)
    qualification=json.loads((destination/"cutoffs-verification.json").read_bytes())
    if qualification.get("t15_sealed_rows_verified"):
        progress("Rank models on complete native menus",0,3)
        guard()
        cmd=[sys.executable,str(root/"scripts/certified_cohort.py"),"--ranking",str(root/"ranking-input.json.gz"),
             "--ledger",str(ledger),"--output",str(destination)]
        result=subprocess.run(cmd,cwd=root,env=env,capture_output=True,text=True,
                              timeout=max(1,budget.snapshot()["remaining_seconds"]))
        if result.returncode:
            raise RuntimeError("Complete-menu ranking failed. " + result.stderr[-600:])
        progress("Rank models on complete native menus",3,3)


PHASES=("coverage_books","complete_models","frontier_trials","winner_tickets","empirical_errors")

def grade(bundle, quotes, ledger, cache, public, budget, guard, progress, phase=None):
    from lead_time_comparison import write_comparisons, write_quote_distances
    root = materialize(bundle,cache)
    rules = json.loads((root/"configuration.json").read_bytes())
    frozen=quotes.resolve()==(root/"quotes").resolve()
    as_of=rules["release_as_of_utc"] if frozen else datetime.now(timezone.utc).isoformat(timespec="seconds")
    def current(rel,fallback):
        path=public/rel
        return path.resolve() if path.is_file() and not frozen else root/fallback
    decisions=current("paired-review/paired-game-decisions.csv","paired-review/paired-game-decisions.csv")
    live=current("reviewed-primary/champion-picks.csv","live.csv")
    fixtures=current("season-census/season-fixture-census.csv","official-fixtures.csv")
    hashes = content_hashes(root/"scripts")
    identity = digest(encoded({"as_of":as_of,"scripts":hashes, "assets":digest((root/"assets.json.gz").read_bytes()),
        "earlier_ranking":digest((root/"ranking-input.json.gz").read_bytes()), "ledger":digest(ledger.read_bytes()),
        "quotes":content_hashes(quotes), "configuration":rules,"decisions":digest(decisions.read_bytes()),"live":digest(live.read_bytes()),"fixtures":digest(fixtures.read_bytes())}))
    work = cache/"multi-cutoff"/"graded"/identity
    work.mkdir(parents=True,exist_ok=True)
    marker=work/"verified-files.json"
    expected = json.loads(marker.read_bytes()) if marker.is_file() else {}
    reusable = bool(expected) and all((work/n).is_file() and digest((work/n).read_bytes())==h for n,h in expected.items())
    if not reusable:
        with tempfile.TemporaryDirectory(dir=work, prefix="grade-") as scratch:
            temp=Path(scratch)
            run_science(root,quotes.resolve(),ledger.resolve(),temp,budget,guard,progress,as_of)
            env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
            env["PYTHONPATH"]=os.pathsep.join([str(root/"scripts"),str(Path(sys.argv[0]).resolve()),os.environ.get("PYTHONPATH","")])
            for part in PHASES:
                if phase:phase(part)
                cmd=[sys.executable,"-u",str(root/"scripts/full_season_replay.py"),part,"--root",str(root),
                    "--quotes",str(quotes.resolve()),"--ledger",str(ledger.resolve()),"--decisions",str(decisions),
                    "--live",str(live),"--fixtures",str(fixtures),"--output",str(temp),"--as-of",as_of]
                if part == "winner_tickets":
                    cmd = [sys.executable, "-u", str(root/"scripts/winner_ticket_comparison.py"),
                           "--data",str(temp),"--root",str(root),"--ledger",str(ledger.resolve()),
                           "--quotes",str(quotes.resolve()),"--output",str(temp)]
                elif part == "empirical_errors":
                    issue = rules["release_issued_at_utc"] if frozen else datetime.now(timezone.utc).isoformat()
                    cmd = [sys.executable,"-u",str(root/"scripts/error_distribution.py"),
                           "--root",str(root),"--quotes",str(quotes.resolve()),"--ledger",str(ledger.resolve()),
                           "--fixtures",str(fixtures),"--live",str(live),"--reference",str(temp),
                           "--output",str(temp),"--as-of",as_of,"--issued-at",issue]
                supervised(cmd,root,env,temp/"cutoff-execution.log",budget,guard,progress)
            write_comparisons(temp/"cutoffs-game-picks.csv",temp/"cutoffs-matched-horizons.csv")
            write_quote_distances(temp/"cutoffs-game-picks.csv",temp/"cutoffs-quote-distances.csv")
            if not frozen:
                from cutoff_issue_history import keep_served_issue_clocks
                keep_served_issue_clocks(temp,bundle,cache)
            files = {p.name:p for p in temp.iterdir() if p.is_file() and
                     p.name not in ("cutoff-execution.log",) and p.suffix in (".csv",".gz",".json",".md")}
            for mandatory in rules["required_science_outputs"]:
                if mandatory not in files:raise ValueError("Missing cutoff output " + mandatory)
            expected={}
            for name,p in files.items():
                data=p.read_bytes()
                atomic(work/name,data)
                expected[name]=digest(data)
            atomic(marker,encoded(expected))
    if reusable:
        for part in PHASES:
            if phase:phase(part)
            progress("Reused verified "+part.replace("_"," "),1,1)
    destination=public/"forecast-cutoffs"
    for i,(name,reference) in enumerate(sorted(expected.items()),1):
        data=(work/name).read_bytes()
        if digest(data)!=reference:raise ValueError("Cutoff result digest changed")
        atomic(destination/name,data)
        progress("Publish cutoff scorecards and coverage",i,len(expected))
    receipt=dict(input_sha256=identity,source_ledger_sha256=digest(ledger.read_bytes()),files=expected,
                 cached_results_reused=reusable, registered_horizons=rules["horizons"])
    atomic(destination/"owner-receipt.json",encoded(receipt))
    return receipt
