"""Build a deterministic, SHA-guarded NFL owner with the five cutoff scorecards."""
import argparse
import gzip
import hashlib
import io
import json
import os
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ORIGINAL = "d0d91610cb9b17ed23a2e266445bd10fe526cb0b54f10888a1df85e90499443b"
WORK=Path(__file__).resolve().parents[2]
OWNER=WORK/"owner"
BASE=WORK/"base/release"
OUT=OWNER/"release"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(v):
    return json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False).encode()


def read_zip(raw):
    with ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError("Duplicate owner member")
        return {n:z.read(n) for n in names}


def pack(files):
    output=io.BytesIO()
    with ZipFile(output,"w") as z:
        for n,data in sorted(files.items()):
            info=ZipInfo(n,(2026,12,8,0,0,0));info.external_attr=0o600<<16
            z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=6)
    return output.getvalue()


def gather_paid(files):
    board=WORK/"boards"
    raw=(board/"live.zip").read_bytes()
    if sha(raw)!=json.loads((board/"status.json").read_bytes())["sha256"]:
        raise ValueError("Updated paid snapshot integrity failure")
    src=read_zip(raw)
    manifests=json.loads(src["evidence-manifest.json"])
    if any(sha(src[n])!=h for n,h in manifests.items()):raise ValueError("Paid source digest mismatch")
    token=json.loads(src["current-events.receipt.json"])["requested_utc"]
    normalized={}
    receipts={}
    for n in sorted(k for k in src if k.endswith(".receipt.json")):
        r=json.loads(src[n]);url=urlsplit(r["url"]);params=dict(parse_qsl(url.query));route=url.path.removeprefix("/v4/")
        data=src[n.replace(".receipt.json",".json")]
        if sha(data)!=r["body_sha256"] or url.hostname!="api.the-odds-api.com" or "apiKey" in params:
            raise ValueError("Invalid paid source")
        if n!="current-events.receipt.json":receipts[n[8:-13]]=r
        if r["status"]==404:continue
        if r["status"]!=200:raise ValueError("Unverified paid result code")
        if route.endswith("/odds") and (params["bookmakers"]!="kalshi" or set(params["markets"].split(","))!={"h2h","spreads","totals","alternate_spreads","alternate_totals"}):
            raise ValueError("Unexpected bookmaker or market")
        key=sha(encode([route,params,token]))
        rec=dict(provider="The Odds API",bookmaker="kalshi",method="GET",route=route,params=params,request_id=key,status=200,
                 request_started_utc=r["requested_utc"],received_utc=r["received_utc"],raw_sha256=sha(data),
                 headers={k:v for k,v in r["headers"].items() if k.lower() in ("date","x-requests-remaining","x-requests-used","x-requests-last")})
        normalized[key+".json.gz"]=gzip.compress(encode(dict(receipt=rec,body=data.decode())),mtime=0)
    if len(receipts)!=79 or len(normalized)!=32:raise ValueError("Unexpected paid asset coverage for this release")
    normalized["capture.json"]=encode(dict(original_request_utc=token,captured_responses=len(normalized),original_capture_sha256=sha(raw)))
    files["data/qualified-paid-capture.zip"]=pack(normalized)
    for n in ("week15-direct-event-check.json","week16-18-direct-event-check.json"):
        path="data/owner-census/"+n;d=json.loads(files[path])
        for r in d["checks"]:
            receipt=receipts[r["provider_event_id"]]
            r.update(status="Provider event recovered" if receipt["status"]==200 else "The Odds API returned HTTP 404 for this event identifier",
                     receipt=dict(http_status=receipt["status"],received_utc=receipt["received_utc"],sha256=receipt["body_sha256"]))
        d["capture_sha256"]=sha(raw);files[path]=encode(d)
    files["data/owner-census/issued-board.csv"]=(board/"public/picks.csv").read_bytes()
    p="data/reviewed-primary/"
    for n in ("champion-picks.csv","champion-receipt.json","current-team-winner-picks.csv","current-team-winner-receipt.json"):files[p+n]=(board/"issued"/n).read_bytes()
    issue=json.loads(files[p+"champion-receipt.json"]);sel=json.loads(files[p+"selection.json"])
    if issue["sha256"]!=sha(files[p+"champion-picks.csv"]):raise ValueError("Released issues differ from receipt")
    team_receipt=json.loads(files[p+"current-team-winner-receipt.json"])
    if sha(files[p+"current-team-winner-picks.csv"])!=team_receipt["sha256"] or team_receipt["fixtures"]!=issue["fixtures"]:
        raise ValueError("Current two-team YES winner issues differ from receipt or fixture census")
    sel["acceptance_as_of_utc"]=issue["as_of_utc"];files[p+"selection.json"]=encode(sel)
    return sha(raw)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True,help="Frozen, reviewed release inputs")
    parser.add_argument("--reference",type=Path,required=True,help="Expected replay output map")
    args=parser.parse_args()
    parent=(BASE/f"NFL_V15_FULL_OWNER_{ORIGINAL[:12]}.pyz").read_bytes()
    if sha(parent)!=ORIGINAL:raise ValueError("Qualified predecessor differs")
    files=read_zip(parent);manifest=json.loads(files.pop("PACKAGE_MANIFEST.json"))
    if manifest!={n:sha(data) for n,data in files.items()}:raise ValueError("Predecessor member mismatch")
    changed={}
    sources=[OWNER/"src"/(name+".py") for name in ("cutoff_runtime","owner","owner_progress","final_progress","history_display","cutoff_issue_history","current_team_winners","promoted_forward","owner_projection")]
    # Additional validated changes to provider capture can ship on the same native path.
    sources.extend(sorted((WORK/"quotes"/"owner-source").glob("*.py")))
    for p in sorted(sources):
        b=p.read_bytes();compile(b,p.name,"exec");files[p.name]=b;changed[p.name]=sha(b)
    fresh_digest=gather_paid(files)
    data={p.relative_to(args.inputs).as_posix():p.read_bytes() for p in args.inputs.rglob("*")
          if p.is_file() and p.name!="MANIFEST.json" and "__pycache__" not in p.parts and p.suffix!=".pyc"}
    for n in ("scripts/multicutoff.py","assets.json.gz","ranking-input.json.gz","ledger.csv","configuration.json"):
        if n not in data:raise ValueError("Missing scientific input "+n)
    data["MANIFEST.json"]=encode({n:sha(b) for n,b in data.items()})
    files["data/multi-cutoff/inputs.zip"]=pack(data)
    files["data/multi-cutoff/expected.json"]=args.reference.read_bytes()
    originals=Path(os.environ.get("NFL_RESEARCH_RESULTS",str(OWNER/"reference")))
    issued_files = set(originals.glob("*future*.csv"))
    issued_files.update(originals/name for name in ("sports-all-games.csv","frontier-live-inference.csv.gz"))
    files["data/multi-cutoff/released-issues.zip"]=pack({f.name:f.read_bytes() for f in issued_files})
    latest=json.loads((WORK/"quotes/production-pointer.json").read_bytes())
    ancestry=dict(parent_sha256=ORIGINAL,latest_owner_run=latest["run_id"],
                  latest_manifest_sha256=latest["manifest_sha256"],
                  latest_ledger_sha256=sha(data["ledger.csv"]),latest_paid_sha256=fresh_digest)
    files["data/multi-cutoff/lineage.json"]=encode(ancestry)
    prior_lineage=json.loads(files["data/owner-lineage.json"])
    prior_lineage.update(acquired_forecast_checkpoint=latest["run_id"], parent_sha256=ORIGINAL,
                         graded_checkpoint=latest["run_id"], graded_manifest_sha256=ancestry["latest_manifest_sha256"],
                         qualification_capture_sha256=fresh_digest, new_program="Deadline purchase comparison, same-ticket controls, walk-forward score errors, all-fixture horizon validation and immutable completion progress")
    files["data/owner-lineage.json"]=encode(prior_lineage)
    files["data/owner-census/signed-ledger-fallback.csv.gz"]=gzip.compress(data["ledger.csv"],mtime=0)
    files["PACKAGE_MANIFEST.json"]=encode({n:sha(b) for n,b in files.items()})
    raw=b"#!/usr/bin/env python3\n"+pack(files)
    h=sha(raw);name=f"NFL_V15_FULL_OWNER_{h[:12]}.pyz"
    launcher=f"launch-nfl-owner-{h[:12]}.sh"
    cmd=(BASE/f"launch-nfl-owner-{ORIGINAL[:12]}.sh").read_text().replace(ORIGINAL,h).replace(ORIGINAL[:12],h[:12])
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/name).write_bytes(raw);(OUT/name).chmod(0o700)
    (OUT/launcher).write_text(cmd);(OUT/launcher).chmod(0o700)
    result=dict(name=name,sha256=h,bytes=len(raw),launcher=launcher,launcher_sha256=sha(cmd.encode()),
        launcher_home="/home/sagemaker-user/"+launcher,s3_key=f"projects/nfl/v15/three-market/executables/{h}/{name}",
        changed_sources=changed,source=ancestry,package_members=len(files),cutoff_inputs_sha256=sha(files["data/multi-cutoff/inputs.zip"]))
    (OUT/"release-manifest.json").write_text(json.dumps(result,indent=2)+"\n")
    print(name,h,flush=True)


if __name__=="__main__":
    main()
