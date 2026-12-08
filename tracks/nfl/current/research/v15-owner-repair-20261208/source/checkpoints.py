"""Read the selected member from its immutable NFL owner return, verifying each layer."""
import contextlib
import csv
import datetime
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

PREFIX="projects/nfl/v15/three-market"
NATIVE_ROOT=Path("sports-edge-lab-work/nfl/research/NFL_V15_T15_MAXIMIN/production/invocations")
BASELINE="20261208T062122Z-629683e3b9"
PIN="d20d52f9018a9b372ad57ce68ca6f57b855c4d34637c0a8db4bac33b2e6b6e1e"
CARRY=("public/asof-t15-ledger.csv","public/fresh-future-previews.csv","schedule-refresh.json")
LIMIT=512*1024**2

def h(raw):return hashlib.sha256(raw).hexdigest()

def get(client,bucket,key,max_bytes):
    obj=client.get_object(Bucket=bucket,Key=key)
    with contextlib.closing(obj["Body"]) as body:
        b=body.read(max_bytes+1)
    if len(b)>max_bytes:raise ValueError("Return object exceeds its declared limit")
    return b

def verified_latest(home,cache,offline=False,client=None):
    cache.mkdir(parents=True, exist_ok=True)
    head={"run_id":BASELINE,"manifest_sha256":PIN}
    receipt={"source":"embedded, previously audited projection","baseline":BASELINE,"restored_members":[]}
    loc=home/"SPORTS_EDGE_LAB_STORAGE_START_HERE.json"
    raw=None
    bucket=None
    if not offline and loc.is_file():
        try:
            bucket=json.loads(loc.read_text())["bucket"]
            if client is None:
                import boto3
                from botocore.config import Config
                client=boto3.client("s3",region_name="us-west-2",config=Config(
                    connect_timeout=4,read_timeout=25,retries={"total_max_attempts":2}))
            live=json.loads(get(client,bucket,PREFIX+"/LATEST_VERIFIED.json",256*1024))
            rid=live["run_id"]
            if (live.get("owner")!="NFL" or not re.fullmatch(r"[A-Za-z0-9_-]+",rid)
                    or live["manifest_key"]!=f"{PREFIX}/returns/{rid}/RETURN_PARTS.json"):
                raise ValueError("Invalid latest pointer identity")
            cand=get(client,bucket,live["manifest_key"],64*1024**2)
            if h(cand)!=live["manifest_sha256"]:raise ValueError("Durable manifest SHA-256 differs")
            raw,head=cand,live
            receipt["source"]="durable owner pointer and manifest readback"
        except Exception as e:
            receipt["durable_readback"]=type(e).__name__+" while reading pointer or manifest"
    root=home/NATIVE_ROOT/head["run_id"]
    cache=cache/head["manifest_sha256"]
    local_path=root/"RETURN_PARTS.json"
    if raw is None and local_path.is_file():
        cand=local_path.read_bytes()
        if h(cand)==head["manifest_sha256"]:
            raw=cand
            receipt["source"]="local manifest matching recorded owner digest"
    receipt.update(run_id=head["run_id"],manifest_sha256=head["manifest_sha256"])
    if raw is None:
        return receipt,None
    m=json.loads(raw)
    if m["owner"]!="NFL" or m["run_id"]!=head["run_id"] or m.get("reconstruction_verified") is not True or m.get("qualification_only"):
        raise ValueError("Mismatched scope or unfinished native return")
    receipt["manifest_members"]=sum(len(part["members"]) for part in m["parts"])
    from runner import atomic
    found=set()
    for i,part in enumerate(m["parts"],1):
        needed=[n for n in CARRY if n in part["members"]]
        if not needed:continue
        if found.intersection(needed):raise ValueError("Duplicate projected member")
        found.update(needed)
        rawpart=None
        for name in needed:
            sha=part["members"][name]
            dest=cache/name
            if dest.is_file() and h(dest.read_bytes())==sha:
                receipt["restored_members"].append({"file":name,"sha256":sha,"source":"warm cache"})
                continue
            local=root/name
            data=None
            if local.is_file() and not local.is_symlink():
                cand=local.read_bytes()
                if h(cand)==sha:data=cand
            source="local native return"
            if data is None and client is not None and bucket:
                if (part["key"]!=f"{PREFIX}/returns/{head['run_id']}/NFL_V15_RETURN.part{i:03}.zip"
                        or not 0<part["bytes"]<=LIMIT):
                    raise ValueError("Unrecognized native return part")
                if rawpart is None:
                    rawpart=get(client,bucket,part["key"],part["bytes"])
                    if h(rawpart)!=part["sha256"] or len(rawpart)!=part["bytes"]:
                        raise ValueError("Native part failed readback")
                with zipfile.ZipFile(io.BytesIO(rawpart)) as z:
                    if z.namelist().count(name)!=1 or z.getinfo(name).file_size>LIMIT:raise ValueError("Invalid native archive member")
                    data=z.read(name)
                source="durable native return"
            if data is None:continue
            if h(data)!=sha:raise ValueError("Native member failed readback")
            atomic(dest,data)
            receipt["restored_members"].append({"file":name,"sha256":sha,"source":source})
    return receipt,cache

def native_scorecard(directory):
    """Grade saved incumbent weekly decisions only where their actual contract and clocks are supplied."""
    ledger=directory/"public/asof-t15-ledger.csv"
    def instant(value):return datetime.datetime.fromisoformat(value.replace("Z","+00:00"))
    if not ledger.is_file():return None
    counts={}
    skipped={}
    seen=set()
    with ledger.open(newline="") as f:
        for r in csv.DictReader(f):
            if r["season"]!="2026":continue
            key=(r["game_id"],r["market"])
            if key in seen:raise ValueError("Duplicate game-market in checkpoint ledger")
            seen.add(key)
            sides=[r.get(n) for n in ("weekly_policy_side","control_side","settled_native_side")]
            if not all(s in ("YES","NO") for s in sides) or not r.get("ticker") or not r.get("weekly_freeze_utc"):
                reason=r.get("reason") or "saved policy, binary settlement or verified contract unavailable"
                skipped[reason]=skipped.get(reason,0)+1
                continue
            lock,quote,cutoff,end=map(instant,[r[n] for n in ("weekly_freeze_utc","provider_snapshot_utc","cutoff_utc","settlement_utc")])
            if not lock<=quote<=cutoff<end:
                skipped["week lock or source clocks incompatible"]=skipped.get("week lock or source clocks incompatible",0)+1
                continue
            for pop,eligible in [("observed",True),("exact",r.get("native_exact_eligible")=="True" and quote==cutoff),("certified",r.get("native_marketwide_certified")=="True" and quote==cutoff)]:
                if not eligible:continue
                slot=counts.setdefault(r["market"]+"/"+pop,{"graded":0,"correct":0,"matched_kalshi":0})
                slot["graded"]+=1;slot["correct"]+=sides[0]==sides[2];slot["matched_kalshi"]+=sides[1]==sides[2]
    return {"scope":"native checkpoint's own saved weekly policy; historical replay","game_markets":len(seen),"coverage_exceptions":skipped,"scores":counts}

def durable_return(home,out):
    loc=home/"SPORTS_EDGE_LAB_STORAGE_START_HERE.json"
    if not loc.is_file():return {"status":"local return verified; owner storage navigator absent"}
    import boto3
    from botocore.config import Config
    client=boto3.client("s3",region_name="us-west-2",config=Config(connect_timeout=4,read_timeout=60,retries={"total_max_attempts":2}))
    bucket=json.loads(loc.read_text())["bucket"]
    key=f"{PREFIX}/owner-continuation/returns/{out.name}/"
    files=[p for p in sorted(out.rglob("*")) if p.is_file() and p.name not in ("progress.json","DURABLE.json")]
    chunks=[];batch=[];size=0
    for p in files:
        n=p.stat().st_size
        if n>LIMIT-1024**2:raise ValueError("Oversize individual return member")
        if batch and n+size>LIMIT-1024**2:chunks.append(batch);batch=[];size=0
        batch.append(p);size+=n
    if batch:chunks.append(batch)
    parts=[]
    for i,batch in enumerate(chunks,1):
        b=io.BytesIO()
        with zipfile.ZipFile(b,"w",zipfile.ZIP_DEFLATED) as z:
            for p in batch:z.write(p,p.relative_to(out).as_posix())
        data=b.getvalue()
        if len(data)>LIMIT:raise ValueError("Oversize compressed return part")
        sha=h(data); path=key+f"{i:03}-{sha}.zip"
        client.put_object(Bucket=bucket,Key=path,Body=data,IfNoneMatch="*")
        if h(get(client,bucket,path,LIMIT))!=sha:raise ValueError("S3 return readback differs")
        parts.append({"key":path,"sha256":sha,"bytes":len(data),"members":len(batch)})
    return {"status":"verified immutable S3 return","parts":parts}
