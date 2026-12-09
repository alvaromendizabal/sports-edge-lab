"""Carry the first real issue time of each unchanged, horizon-specific NFL forecast."""
import csv
import io
import hashlib
import gzip
import json
from datetime import datetime
from pathlib import Path
from zipfile import ZipFile

from t15_support import atomic


def stamp(value):
    return datetime.fromisoformat(value.replace("Z","+00:00"))


def read(raw):
    return list(csv.DictReader(io.StringIO(raw.decode())))


def identity(r):
    return tuple(r.get(n,"") for n in (
        "horizon","lane","game_id","market","candidate","ticker","team_a_ticker","team_b_ticker",
        "target_utc","quote_utc","source_utc","side","pick","team_pick","p_yes","probability",
        "selected_team","selected_ticker","p_away","direct","source_mode","yes_label","no_label","team_a_yes_gross","team_b_yes_gross",
        "design","purchased_ticker","purchased_native_side","source_sha256","source_receipt_sha256","source_p_yes",
        "source","winner_pick","away_points","home_points","points_source","points_source_utc","latest_source_utc","original_forecast_issue_utc","yes_gross","no_gross"))


def preserve(path, seed, cache):
    compressed=path.suffix==".gz"
    prior=read(gzip.decompress(seed) if compressed else seed) if seed else []
    if cache.is_file():prior.extend(json.loads(cache.read_bytes()))
    first={}
    for r in prior:
        if not r.get("issue_utc"):continue
        key=identity(r)
        if key not in first or stamp(r["issue_utc"])<stamp(first[key]["issue_utc"]):
            first[key]=r
    with (gzip.open(path,"rt") if compressed else path.open()) as f:
        reader=csv.DictReader(f);columns=reader.fieldnames;rows=list(reader)
    restored=0
    for r in rows:
        if not r.get("issue_utc"):continue
        key=identity(r)
        if key in first and stamp(first[key]["issue_utc"])<stamp(r["issue_utc"]):
            r["issue_utc"]=first[key]["issue_utc"]
            restored+=1
        for field in ("quote_utc","source_utc","quote_available_utc","latest_source_utc","points_source_utc"):
            if r.get(field) and stamp(r[field])>stamp(r["issue_utc"]):
                raise ValueError("Issue clock precedes forecast evidence in "+field)
        first[key]=r
    if columns:
        output=io.StringIO(newline="")
        w=csv.DictWriter(output,columns,lineterminator="\n");w.writeheader();w.writerows(rows)
        raw=output.getvalue().encode()
        atomic(path,gzip.compress(raw,mtime=0) if compressed else raw)
    atomic(cache,json.dumps(list(first.values()),sort_keys=True,separators=(",",":")).encode())
    return restored


def keep_served_issue_clocks(directory, bundle, cache):
    reports={}
    for name in ("cutoffs-verification.json","frontier-verification.json","error-verification.json"):
        path=directory/name
        if path.is_file():
            reports[path]=json.loads(path.read_bytes())
    digest=lambda data:hashlib.sha256(data).hexdigest()
    with ZipFile(io.BytesIO(bundle.read("multi-cutoff/released-issues.zip"))) as z:
        issued=set(directory.glob("*future*.csv"))
        issued.update(p for p in (directory/"sports-all-games.csv",directory/"frontier-live-inference.csv.gz") if p.is_file())
        for p in sorted(issued):
            seed=z.read(p.name) if p.name in z.namelist() else None
            before=digest(p.read_bytes())
            owners=[(path,report) for path,report in reports.items() if p.name in report.get("outputs",{})]
            if any(report["outputs"][p.name]!=before for _,report in owners):
                raise ValueError("Forecast issuance input differs from scientific receipt for "+p.name)
            restored=preserve(p,seed,cache/"multi-cutoff"/"issue-history"/(p.name+".json"))
            after=digest(p.read_bytes())
            for _,report in owners:
                custody=report.setdefault("served_issue_custody",{})
                previous=custody.get(p.name)
                if not previous or restored or before!=after:
                    custody[p.name]=dict(original_computed_sha256=(previous or {}).get("original_computed_sha256",before),
                                         served_sha256=after,restored_original_issue_rows=restored+int((previous or {}).get("restored_original_issue_rows",0)))
                report["outputs"][p.name]=after
    for path,report in reports.items():
        atomic(path,(json.dumps(report,indent=2)+"\n").encode())
