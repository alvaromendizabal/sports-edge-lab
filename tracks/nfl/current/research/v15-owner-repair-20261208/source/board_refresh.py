"""Read NFL Kalshi offers from The Odds API and reprice the owner's issued forecasts."""
import argparse
import fcntl
import html
import csv
import gzip
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed, wait, FIRST_COMPLETED
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from threading import Lock
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, urlopen
from zipfile import ZipFile
from zoneinfo import ZoneInfo

PT=ZoneInfo("America/Los_Angeles")
ET=ZoneInfo("America/New_York")
MARKETS=("winner","spread","total")
KEY_MAP={"h2h":"winner","spreads":"spread","alternate_spreads":"spread","totals":"total","alternate_totals":"total"}
PREFIX={"winner":"KXNFLGAME","spread":"KXNFLSPREAD","total":"KXNFLTOTAL"}
SPORT="americanfootball_nfl"
PARAM="/sports-edge-lab/shared/the-odds-api/key"
PRIVATE_DIGESTS={"d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f","7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699"}
NAMES=dict(x.split("|") for x in """Arizona Cardinals|ARI
Atlanta Falcons|ATL
Baltimore Ravens|BAL
Buffalo Bills|BUF
Carolina Panthers|CAR
Chicago Bears|CHI
Cincinnati Bengals|CIN
Cleveland Browns|CLE
Dallas Cowboys|DAL
Denver Broncos|DEN
Detroit Lions|DET
Green Bay Packers|GB
Houston Texans|HOU
Indianapolis Colts|IND
Jacksonville Jaguars|JAX
Kansas City Chiefs|KC
Los Angeles Chargers|LAC
Los Angeles Rams|LA
Las Vegas Raiders|LV
Miami Dolphins|MIA
Minnesota Vikings|MIN
New England Patriots|NE
New Orleans Saints|NO
New York Giants|NYG
New York Jets|NYJ
Philadelphia Eagles|PHI
Pittsburgh Steelers|PIT
San Francisco 49ers|SF
Seattle Seahawks|SEA
Tampa Bay Buccaneers|TB
Tennessee Titans|TEN
Washington Commanders|WAS""".splitlines())
ALIASES={"LA":{"LA","LAR"},"JAX":{"JAC","JAX"},"WAS":{"WAS","WSH"}}
UTC=timezone.utc

def digest(b):return hashlib.sha256(b).hexdigest()
def encoded(j):return json.dumps(j,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def now():return datetime.now(UTC)
def moment(s):
    d=datetime.fromisoformat(s.replace("Z","+00:00"))
    if d.tzinfo is None:raise ValueError("Timestamp requires timezone")
    return d.astimezone(UTC)
def atomic(path,b,mode=0o600):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    fd,temp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as f:f.write(b);f.flush();os.fsync(f.fileno())
        os.chmod(temp,mode);os.replace(temp,path)
    finally:
        if os.path.exists(temp):os.unlink(temp)
def read_csv(p):
    with Path(p).open(newline="",encoding="utf-8-sig") as f:return list(csv.DictReader(f))
def output_csv(rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    s=io.StringIO(newline="");w=csv.DictWriter(s,fieldnames=keys);w.writeheader();w.writerows(rows)
    return s.getvalue().encode()

def read_key():
    value=os.environ.get("THE_ODDS_API_KEY") or os.environ.get("ODDS_API_KEY")
    if not value:
        import boto3
        value=boto3.client("ssm",region_name="us-west-2").get_parameter(Name=PARAM,WithDecryption=True)["Parameter"]["Value"]
    v=value.strip()
    if v.startswith("{"):
        d=json.loads(v);v=next((d[k].strip() for k in ("api_key","apiKey","key") if isinstance(d.get(k),str)),"")
    if not re.fullmatch(r"[A-Za-z0-9_-]{12,160}",v):raise ValueError("No supported provider credential")
    return v

class SourceGap(Exception):pass

def unpack(payload):
    a=json.loads(gzip.decompress(payload));r=a["receipt"];body=a["body"].encode()
    if not (r["method"]=="GET" and r["provider"]=="The Odds API" and r["bookmaker"]=="kalshi" and r["status"]==200 and digest(body)==r["raw_sha256"] and moment(r["request_started_utc"])<=moment(r["received_utc"])):raise ValueError("Provider receipt/body mismatch")
    return json.loads(body,parse_float=Decimal),r

class PaidSource:
    def __init__(self,folder,period,archived=None,loader=read_key,credit_cap=250):
        self.folder=folder;self.period=period;self.archived=archived
        self.credential=None;self.loader=loader;self.lock=Lock();self.fail=None;self.credits=0;self.wire=0;self.reused=0;self.reserved=0;self.credit_cap=credit_cap;self.remaining=None
    def get(self,route,params):
        request_id=digest(encoded([route,{k:str(v) for k,v in sorted(params.items())},self.period]))
        path=self.folder/(request_id+".json.gz")
        if self.archived is not None or path.is_file():
            if self.archived is not None and request_id not in self.archived:raise SourceGap("Historical capture does not contain this request")
            body,r=unpack(self.archived[request_id] if self.archived is not None else path.read_bytes())
            if r["route"]!=route or r["params"]!=params or r["request_id"]!=request_id:raise SourceGap("Cached receipt does not match request")
            with self.lock:self.reused+=1
            return body,r
        estimate=len(params["markets"].split(",")) if "markets" in params else 0
        with self.lock:
            if self.fail:raise SourceGap(self.fail)
            if self.credits+self.reserved+estimate>self.credit_cap or self.remaining is not None and self.remaining<self.reserved+estimate:raise SourceGap("Provider credit limit reached")
            if self.credential is None:
                try:self.credential=self.loader()
                except Exception:
                    self.fail="Subscribed provider credential unavailable in this runtime"
                    raise SourceGap(self.fail) from None
            credential=self.credential;self.reserved+=estimate;self.wire+=1
        try:
            start=now().isoformat();endpoint="https://api.the-odds-api.com/v4/"+route+"?"+urlencode(dict(params,apiKey=credential))
            try:
                with urlopen(Request(endpoint,headers={"Accept":"application/json","User-Agent":"SportsEdgeLab NFL owner"}),timeout=12) as response:
                    body=response.read(12_000_001);hdr=response.headers
                    if len(body)>12_000_000 or credential.encode() in body:raise SourceGap("Invalid provider response")
            except HTTPError as e:
                status=e.code;retry=e.headers.get("Retry-After","")
                with self.lock:
                    if status in (401,403,429):self.fail=f"Provider HTTP {status}"+(f"; retry after {retry}" if retry.isdigit() else "")
                raise SourceGap(f"Provider HTTP {status}") from None
            except (OSError,URLError,TimeoutError):raise SourceGap("Provider transport unavailable") from None
            end=now().isoformat();json.loads(body)
            record=dict(provider="The Odds API",bookmaker="kalshi",method="GET",route=route,params=params,request_id=request_id,status=200,request_started_utc=start,received_utc=end,raw_sha256=digest(body),headers={k:hdr[k] for k in ("Date","x-requests-remaining","x-requests-used","x-requests-last") if k in hdr})
            atomic(path,gzip.compress(encoded(dict(receipt=record,body=body.decode())),mtime=0))
            with self.lock:
                self.credits+=int(hdr.get("x-requests-last",estimate))
                if str(hdr.get("x-requests-remaining","")).isdigit():
                    left=int(hdr["x-requests-remaining"]);self.remaining=left if self.remaining is None else min(left,self.remaining)
            return json.loads(body,parse_float=Decimal),record
        finally:
            with self.lock:self.reserved-=estimate

def request_params():
    return dict(bookmakers="kalshi",oddsFormat="decimal",dateFormat="iso",includeLinks="true",includeSids="true",markets="h2h,spreads,totals,alternate_spreads,alternate_totals")

def opened_book(f,market,event,receipt):
    """Use captured outcome links as identity evidence without visited Kalshi URLs."""
    result=dict(pairs={},single={},listed=0,rejected=0,reason=None)
    start=moment(f["start"]);day=start.astimezone(ET).strftime("%y%b%d").upper()
    events={PREFIX[market]+"-"+day+a+h for a in ALIASES.get(f["away"],{f["away"]}) for h in ALIASES.get(f["home"],{f["home"]})}
    books=[b for b in event.get("bookmakers",[]) if b["key"]=="kalshi"]
    if len(books)!=1:
        result["reason"]="Kalshi absent from this paid event response" if not books else "Ambiguous Kalshi bookmaker"
        return result
    book=books[0];blocks=[b for b in book.get("markets",[]) if KEY_MAP.get(b.get("key"))==market]
    if not blocks:
        result["reason"]="Market absent from this paid Kalshi response"
        return result
    variants=defaultdict(list)
    for block in blocks:
        update=block.get("last_update") or book.get("last_update")
        try:
            if not update or moment(update)>moment(receipt["received_utc"]) or moment(update)>=start:raise ValueError
        except (ValueError,TypeError):
            result["rejected"]+=len(block.get("outcomes",[]));continue
        by_tick=defaultdict(dict);bad=set()
        for outcome in block.get("outcomes",[]):
            ticker=outcome.get("sid","")
            if not isinstance(ticker,str) or not ticker:result["rejected"]+=1;continue
            by_tick[ticker]
            try:
                ev,suffix=ticker.rsplit("-",1)
                u=urlsplit(outcome["link"]);q=parse_qs(u.query,strict_parsing=True)
                side=q["orderSide"][0]
                if not (ev in events and block.get("sid")==ev and u.scheme=="https" and u.hostname in {"kalshi.com","www.kalshi.com"} and u.path.rstrip("/").split("/")[-1].upper()==ev and q.get("marketTicker")==[ticker] and q.get("orderSide")==[side] and side in ("yes","no")):raise ValueError
                gross=Fraction(str(outcome["price"]))
                if gross<1:raise ValueError
                if market=="total":
                    point=Fraction(str(outcome["point"]));name=outcome["name"].lower()
                    if point.denominator!=2 or point<0 or not suffix.isdigit() or point!=Fraction(int(suffix))-Fraction(1,2) or name!=("over" if side=="yes" else "under"):raise ValueError
                    label=f"{name.title()} {float(point):g}"
                else:
                    team=NAMES.get(outcome["name"]);point=None
                    if team not in (f["away"],f["home"]):raise ValueError
                    if market=="spread":
                        point=Fraction(str(outcome["point"]))
                        if point.denominator!=2:raise ValueError
                        mm=re.fullmatch(r"([A-Z]+)([0-9]+)",suffix)
                        favorite=team if side=="yes" else (f["home"] if team==f["away"] else f["away"])
                        if not mm or mm[1] not in ALIASES.get(favorite,{favorite}) or (point if side=="yes" else -point)!=Fraction(1,2)-int(mm[2]):raise ValueError
                    else:
                        promoted=team if side=="yes" else (f["home"] if team==f["away"] else f["away"])
                        if suffix not in ALIASES.get(promoted,{promoted}):raise ValueError
                    label=team if point is None else f"{team} {float(point):+g}"
                leg=(label,gross,point)
                if side in by_tick[ticker] and by_tick[ticker][side]!=leg:raise ValueError
                by_tick[ticker][side]=leg
            except (KeyError,ValueError,ZeroDivisionError,TypeError,IndexError):
                bad.add(ticker);result["rejected"]+=1
        for t,legs in by_tick.items():
            variants[t].append((moment(update),update,None if t in bad else legs))
    result["listed"]=len(variants)
    for ticker,obs in variants.items():
        stamp=max(o[0] for o in obs);latest=[v for v in obs if v[0]==stamp]
        if any(v[2] is None for v in latest):continue
        complete=[(u,legs) for _,u,legs in latest if set(legs)=={"yes","no"}]
        offered={}
        for _,_,legs in latest:
            for side,leg in legs.items():offered.setdefault(side,set()).add(leg)
        if any(len(x)!=1 for x in offered.values()):continue
        for side,legs in offered.items():
            label,gross,_=next(iter(legs));result["single"][ticker,side]=[label,gross,latest[0][1]]
        if not complete:continue
        update,legs=complete[0];y,n=legs["yes"],legs["no"]
        if y[0]==n[0] or 1/y[1]+1/n[1]<1:continue
        if market=="spread" and (y[2]!=-n[2] or y[0].split()[0]==n[0].split()[0]):continue
        if market=="total" and y[2]!=n[2]:continue
        result["pairs"][ticker]=dict(ticker=ticker,yes_label=y[0],no_label=n[0],yes_gross=y[1],no_gross=n[1],clock=update)
    if not result["pairs"]:result["reason"]="No attributable simultaneous opposing pair on one ticker"
    return result

def selected_pair(pairs,market):
    if not pairs:return None
    if market=="winner":return pairs[min(pairs)]
    return min(pairs.values(),key=lambda p:(-min(p["yes_gross"],p["no_gross"]),-max(p["yes_gross"],p["no_gross"]),p["ticker"]))

def scoped_fixtures(seed,at):
    by_id={}
    for r in read_csv(seed/"season-fixtures-2026.csv"):
        if r["market"]!="winner" or not r["scheduled_start_utc"] or r["fixture_status"].upper() not in {"SCHEDULED","UPCOMING","PRE","NOT_STARTED"}:continue
        t=moment(r["scheduled_start_utc"]);day=at.astimezone(PT).date()
        if t<=at or not day<=t.astimezone(PT).date()<=day+timedelta(days=7):continue
        gid=r["game_id"]
        if gid.split("_")[-2:]!=[r["away"],r["home"]] or gid in by_id:raise ValueError("Fixture manifest identity mismatch")
        by_id[gid]=dict(game_id=gid,start=r["scheduled_start_utc"],away=r["away"],home=r["home"])
    return dict(sorted(by_id.items(),key=lambda e:(e[1]["start"],e[0])))

def event_ok(e,f):
    try:return e["sport_key"]==SPORT and moment(e["commence_time"])==moment(f["start"]) and [NAMES[e[k]] for k in ("away_team","home_team")]==[f["away"],f["home"]]
    except (ValueError,KeyError,TypeError):return False

def trace(engine):
    payload=Path(engine).read_bytes()
    if digest(payload) not in PRIVATE_DIGESTS:raise ValueError("Private engine SHA-256 is outside the approved set")
    return ZipFile(io.BytesIO(payload))

def load_private(engine):
    if engine is None:return {},None,None
    with trace(engine) as bundle:
        # A verified owner validates each original forecast document, feature clock and PMF.
        sys.path.insert(0,str(Path(engine).resolve()))
        try:
            from t15_retained_reprice import load_issue
            from t15_issued_reprice import load_bundle,price
            candidates=defaultdict(list)
            for key,law in load_bundle(json.loads(bundle.read("data/issued.json"))).items():candidates[key].append(law)
            for entry in json.loads(bundle.read("data/owner-saved-laws.json"))["results"]:
                if entry.get("status")=="ISSUED_RETAINED_INPUT_PREVIEWS" and entry.get("qualification_only") is False:
                    for key,law in load_issue(entry)[0].items():candidates[key].append(law)
            archive=bundle.read("data/qualified-paid-capture.zip")
        finally:sys.path.pop(0)
        return candidates,price,archive

def laws_at(candidates,f,at):
    valid=[l for l in candidates if [l["away"],l["home"]]==[f["away"],f["home"]] and moment(l["kickoff_utc"])==moment(f["start"]) and moment(l["forecast_issued_utc"])<=at]
    return max(valid,key=lambda l:moment(l["forecast_issued_utc"])) if valid else None

def terms(pair,market):
    yes,no=pair["yes_label"].split(),pair["no_label"].split()
    if market=="total":return dict(yes_side="OVER",no_side="UNDER",total_threshold=yes[1])
    t=dict(yes_team=yes[0],no_team=no[0])
    if market=="spread":t.update(yes_handicap=yes[1],no_handicap=no[1])
    else:t.update(winner_tie_resolution="HALF_SETTLEMENT")
    return t

def original_capture(archive):
    if archive is None:raise ValueError("Private capture requires the authenticated NFL owner archive")
    with ZipFile(io.BytesIO(archive)) as z:
        info=json.loads(z.read("capture.json"));docs={}
        for n in z.namelist():
            if not n.endswith(".json.gz"):continue
            payload=z.read(n);_,r=unpack(payload)
            if n!=r["request_id"]+".json.gz":raise ValueError("Capture member identity mismatch")
            docs[r["request_id"]]=payload
    return info,docs

def read_saved(seed):
    return {(r["game_id"],r["market"]):r for r in read_csv(seed/"picks.csv")}

def prior_file(cache,game,market):
    if not re.fullmatch(r"[A-Za-z0-9_]+",game) or market not in MARKETS:raise ValueError("Invalid game market")
    return cache/"issued"/game/(market+".json")

def previous(cache,fixture,market,baseline):
    path=prior_file(cache,fixture["game_id"],market)
    if not path.is_file():return baseline
    try:
        wrapper=json.loads(path.read_bytes());record=wrapper["row"]
        if digest(encoded(record))!=wrapper["sha256"] or (record["game_id"],record["market"])!=(fixture["game_id"],market):return baseline
        if [record["away"],record["home"],moment(record["start"])]!=[fixture["away"],fixture["home"],moment(fixture["start"])]:return baseline
        return record if not baseline.get("saved_issue_utc") or moment(record["saved_issue_utc"])>moment(baseline["saved_issue_utc"]) else baseline
    except (KeyError,ValueError,TypeError):return baseline

def preserve(cache,row):
    path=prior_file(cache,row["game_id"],row["market"]);path.parent.mkdir(parents=True,exist_ok=True)
    record={k:row[k] for k in ("game_id","market","away","home","start")}
    record.update(saved_pick=row["model_pick"],saved_probability=f'{100*row["model_probability"]:.10f}%',price=str(float(Fraction(row["model_gross"]))),ticker=row["selected_ticker"],saved_quote_utc=row["quote_utc"],saved_issue_utc=row["new_issue_utc"],original_forecast_utc=row["forecast_utc"])
    with path.with_suffix(".lock").open("a+") as lock:
        fcntl.flock(lock.fileno(),fcntl.LOCK_EX)
        if previous(cache,record,row["market"],record)==record:
            atomic(path,encoded(dict(row=record,sha256=digest(encoded(record)))))

def render_latest(rows,summary):
    esc=lambda x:html.escape(str(x))
    out=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NFL pregame cards</title><style>body{font:16px/1.5 system-ui;margin:auto;padding:clamp(14px,3vw,34px);max-width:1100px;background:#f4f8f5;color:#132d29}h1,h2{line-height:1.12}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,370px),1fr));gap:14px}article{border:1px solid #bfd1c8;border-radius:10px;background:white;padding:0 16px 12px}h3{font-size:.85rem;color:#365c50;margin-bottom:4px}p{margin:0 0 6px}small{color:#48645b}a{color:#146655}hr{border:0;border-top:1px solid #dbe5dd}</style><h1>NFL pregame cards</h1>']
    out.append(f'<p>{esc(summary["start_pacific"])} through {esc(summary["end_pacific"])} · Pacific time · {len(rows)} fixture markets</p><p>{esc(summary["mode"])} · {summary["verified_event_responses"]} verified event responses · {summary["new_pregame_issues"]} new picks · {summary["verified_prior_issues"]} retained issues</p><p><a href="quote-refresh.csv">Quote and model ledger</a> · <a href="quote-refresh-receipt.json">Source receipt</a></p><div class="cards">')
    for i,r in enumerate(rows):
        if i%3==0:
            ko=moment(r["start"]).astimezone(PT).strftime("%a %b %-d, %-I:%M %p PT")
            out.append(f'<article><h2>{esc(r["away"])} at {esc(r["home"])}</h2><p>{esc(ko)}</p>')
        if r["offer_status"] in ("Paired provider preview","Existing issue confirmed") and r["model_pick"]:
            pick=r["model_pick"];quote=r["quote_utc"];issue=r["new_issue_utc"] or r["last_issue_utc"]
            pct=f'{100*r["model_probability"]:.1f}%';gross=f'{float(Fraction(r["model_gross"])):.2f}×';scope="Model pick"
        else:
            pick=r["last_issued_pick"];quote=r["last_issue_quote_utc"];issue=r["last_issue_utc"];pct=r["last_issued_probability"];gross=r["last_issued_gross"]+"×" if r["last_issued_gross"] else "";scope="Last issued model pick"
        out.append(f'<h3>{esc(r["market"].title())} · {esc(r["offer_status"])}</h3><p>{esc(scope)} <b>{esc(pick or "Awaiting verified model issue")}</b> {esc(pct)} {esc(gross)}</p>')
        if quote and issue:out.append(f'<small>Quote {esc(quote)} · Issued {esc(issue)}</small>')
        if r["reason"]:out.append(f'<p><small>{esc(r["reason"])}</small></p>')
        if r["latest_single_team_offer"]:out.append(f'<small>Separate team quote {esc(r["latest_single_team_offer"])} · {float(Fraction(r["latest_single_team_gross"])):.2f}× · {esc(r["latest_single_team_quote_utc"])}</small>')
        out.append('</article>' if i%3==2 else '<hr>')
    out.append('</div></html>');return ''.join(out).encode()

def print_progress(label,done,total):
    print(f"{label:<34} {done:>3}/{total:<3}   remaining {total-done}",flush=True)

def refresh(*,engine_path=None,seed_dir,cache_dir,output_dir,workers=8,offline=False,credit_cap=250,progress=None,as_of=None):
    """Acquire or replay the paid slate. Private raw responses are never copied to output_dir."""
    seed=Path(seed_dir);cache=Path(cache_dir).resolve();out=Path(output_dir).resolve()
    if cache==out or out in cache.parents or cache in out.parents:raise ValueError("Use separate directories for private source and public output")
    cache.mkdir(parents=True,exist_ok=True,mode=0o700);out.mkdir(parents=True,exist_ok=True)
    if workers<1 or workers>42 or credit_cap<0:raise ValueError("Invalid resource allowance")
    emit=progress or print_progress
    at=now();lookup_time=as_of or at
    if isinstance(lookup_time,str):lookup_time=moment(lookup_time)
    if as_of is not None and not offline:raise ValueError("A historical clock requires replay")
    originals,price,archive=load_private(engine_path)
    saved=read_saved(seed);score_rows=read_csv(seed/"score-projections.csv") if (seed/"score-projections.csv").exists() else []
    scores={r["game_id"]:r for r in score_rows}
    prior_paid=json.loads((seed/"receipt.json").read_text()) if (seed/"receipt.json").exists() else {}
    if prior_paid.get("csv_sha256") and prior_paid["csv_sha256"]!=digest((seed/"picks.csv").read_bytes()):raise ValueError("Published issue SHA differs from source receipt")
    replay_info={};docs=None
    if offline and archive is not None:replay_info,docs=original_capture(archive)
    # The warm interval is part of the cache key. Each response retains its own source clock.
    period=replay_info.get("original_request_utc") or lookup_time.replace(second=0,microsecond=0).isoformat()
    source=PaidSource(cache/"responses",period,docs,credit_cap=credit_cap)
    fixtures=scoped_fixtures(seed,lookup_time);observed={};errors={}
    emit("Verify saved inputs",len(fixtures),len(fixtures))
    catalog=[];catalog_r={};root=f"sports/{SPORT}"
    if not fixtures:pass
    elif not offline or docs is not None:
        try:catalog,catalog_r=source.get(root+"/events",dict(dateFormat="iso"))
        except (SourceGap,ValueError,OSError) as e:
            if isinstance(e,SourceGap):errors.update(dict.fromkeys(fixtures,str(e)))
            else:errors.update(dict.fromkeys(fixtures,"Provider event inventory could not be verified"))
    else:errors.update(dict.fromkeys(fixtures,"Offline public replay uses prior issued rows"))
    def one(gid,f):
        selected=[e for e in catalog if event_ok(e,f)]
        if len(selected)!=1:raise SourceGap("No unique provider event matching both clubs and official kickoff")
        eid=str(selected[0].get("id",""))
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,100}",eid):raise SourceGap("Provider event ID invalid")
        body,rec=source.get(root+"/events/"+eid+"/odds",request_params())
        if body.get("id")!=eid or not event_ok(body,f):raise SourceGap("Returned provider event identity mismatch")
        return body,rec
    if catalog_r:
        with ThreadPoolExecutor(max_workers=min(workers,12)) as pool:
            jobs={pool.submit(one,g,f):g for g,f in fixtures.items()};done_count=0
            while jobs:
                done,_=wait(jobs,timeout=10,return_when=FIRST_COMPLETED)
                for job in done:
                    g=jobs.pop(job)
                    try:observed[g]=job.result()
                    except SourceGap as e:errors[g]=str(e)
                    except (ValueError,KeyError,TypeError,OSError):errors[g]="Event response or cache integrity could not be verified"
                    done_count+=1
                emit("Paid event menus",done_count,len(fixtures))
    decision_now=now();rows=[];replay_rows=[]
    for g,f in fixtures.items():
        for market in MARKETS:
            prev=saved.get((g,market)) or {}
            if not offline:prev=previous(cache,f,market,prev)
            if prev and ([prev["away"],prev["home"]]!=[f["away"],f["home"]] or moment(prev["start"])!=moment(f["start"])):prev={}
            issue=prev.get("saved_issue_utc")
            if issue and moment(issue)>lookup_time:prev={}
            r=dict(**f,market=market,cutoff_utc=(moment(f["start"])-timedelta(minutes=15)).isoformat(),last_issued_pick=prev.get("saved_pick",""),last_issued_probability=prev.get("saved_probability",""),last_issued_gross=prev.get("price",""),last_issued_ticker=prev.get("ticker",""),last_issue_utc=prev.get("saved_issue_utc",""),last_issue_quote_utc=prev.get("saved_quote_utc",""),last_forecast_utc=prev.get("original_forecast_utc",""),offer_status="Refresh unavailable",reason=errors.get(g,""),new_issue_utc="",model_pick="",model_probability="",model_gross="",forecast_utc="",quote_utc="",selected_ticker="",yes_label="",no_label="",yes_gross="",no_gross="",fixed_control="",provider_received_utc="",response_sha256="",listed_tickers=0,paired_tickers=0,latest_single_team_offer="",latest_single_team_gross="",latest_single_team_quote_utc="",point_diagnostic="",method="",exact_T15=False,graded=False)
            rows.append(r)
            if g not in observed:continue
            event,receipt=observed[g];book=opened_book(f,market,event,receipt)
            pair=selected_pair(book["pairs"],market)
            r.update(provider_received_utc=receipt["received_utc"],response_sha256=receipt["raw_sha256"],listed_tickers=book["listed"],paired_tickers=len(book["pairs"]),reason=book["reason"] or "")
            if market=="winner" and r["last_issued_pick"]:
                singles=[(moment(u),t,side,l,p,u) for (t,side),(l,p,u) in book["single"].items() if l==r["last_issued_pick"]]
                if singles:
                    _,tt,ss,label,gross,u=max(singles)
                    r.update(latest_single_team_offer=tt+" "+ss.upper(),latest_single_team_gross=str(gross),latest_single_team_quote_utc=u)
            if pair:
                ctrl=pair["yes_label"] if pair["yes_gross"]<pair["no_gross"] else pair["no_label"]
                r.update(selected_ticker=pair["ticker"],yes_gross=str(pair["yes_gross"]),no_gross=str(pair["no_gross"]),yes_label=pair["yes_label"],no_label=pair["no_label"],quote_utc=pair["clock"],fixed_control=ctrl)
                law=laws_at(originals.get((g,"total" if market=="total" else "margin"),[]),f,decision_now if not offline else moment(receipt["received_utc"]))
                prob=None;pick=None;method=None;forecast=None
                if law:
                    p=price(law,market,terms(pair,market));side=p["chosen_side"].lower();pick=pair[side+"_label"];prob=p["chosen_probability"];forecast=law["forecast_issued_utc"];method="Saved NFL probability distribution"
                elif prev and pair["ticker"]==prev["ticker"] and prev["saved_pick"] in (pair["yes_label"],pair["no_label"]) and prev.get("original_forecast_utc") and moment(prev["original_forecast_utc"])<=(decision_now if not offline else moment(receipt["received_utc"])):
                    pick=prev["saved_pick"];prob=float(prev["saved_probability"].rstrip("%"))/100;forecast=prev["original_forecast_utc"];method="Same contract and previously published rounded model probability"
                proj=scores.get(g)
                if proj and moment(proj["forecast_issued_utc"])<=(decision_now if not offline else moment(receipt["received_utc"])):
                    margin=float(proj["away_minus_home"]);total=float(proj["projected_total"])
                    if market=="total":edge=total-float(pair["yes_label"].split()[1])
                    else:
                        edge=margin if pair["yes_label"].split()[0]==f["away"] else -margin
                        if market=="spread":edge+=float(pair["yes_label"].split()[1])
                    r["point_diagnostic"]=pair["yes_label"] if edge>0 else pair["no_label"]
                if pick:
                    side="yes" if pick==pair["yes_label"] else "no"
                    r.update(model_pick=pick,model_probability=round(prob,12),model_gross=str(pair[side+"_gross"]),forecast_utc=forecast,method=method)
                else:r["reason"]="No saved probability distribution or same-contract forecast for the selected line"
            if offline:
                r["offer_status"]="Archived provider replay";replay_rows.append({k:r[k] for k in ("game_id","market","offer_status","selected_ticker","model_pick","model_probability","quote_utc","provider_received_utc","response_sha256","paired_tickers","reason")})
            elif moment(receipt["received_utc"])>=moment(f["start"]) or decision_now>=moment(f["start"]):
                r["offer_status"]="Kickoff passed during refresh; historical record retained";r["model_pick"]="";r["model_probability"]="";r["model_gross"]=""
            elif not pair:r["offer_status"]="Current provider menu has no usable pair"
            elif not r["model_pick"]:r["offer_status"]="New paired offer; model probability unavailable"
            elif prev.get("saved_quote_utc") and moment(pair["clock"])<moment(prev["saved_quote_utc"]):
                r["offer_status"]="Earlier provider update; later verified issue retained"
            elif prev.get("saved_quote_utc") and moment(pair["clock"])==moment(prev["saved_quote_utc"]) and prev.get("ticker")==r["selected_ticker"] and prev.get("saved_pick")==r["model_pick"] and Fraction(prev["price"])==Fraction(r["model_gross"]) and prev.get("original_forecast_utc")==r["forecast_utc"]:
                r["offer_status"]="Existing issue confirmed"
            else:
                r["offer_status"]="Paired provider preview";r["new_issue_utc"]=decision_now.isoformat();preserve(cache,r)
    for r in rows:
        if offline:r["new_issue_utc"]=""
    emit("Score all fixture markets",len(rows),len(rows))
    summary=dict(provider="The Odds API",bookmaker="kalshi",mode="archived-replay" if offline else "live-attempt",start_pacific=lookup_time.astimezone(PT).date().isoformat(),end_pacific=(lookup_time.astimezone(PT).date()+timedelta(days=7)).isoformat(),fixtures=len(fixtures),fixture_markets=len(rows),verified_event_responses=len(observed),wire_requests=source.wire,cache_hits=source.reused,credits_charged=source.credits,new_pregame_issues=sum(bool(r["new_issue_utc"]) for r in rows),verified_prior_issues=sum(bool(r["last_issue_utc"]) for r in rows),replayed_model_sides=sum(bool(r["model_pick"]) for r in replay_rows),source_fingerprints=sorted({r["response_sha256"] for r in rows if r["response_sha256"]}),status_counts=dict(Counter(r["offer_status"] for r in rows)),latest_response_utc=max((r["provider_received_utc"] for r in rows if r["provider_received_utc"]),default=None),source_errors=dict(sorted(Counter(errors.values()).items())),original_capture=replay_info)
    body=output_csv(rows);summary["rows_sha256"]=digest(body)
    atomic(out/"quote-refresh.csv",body,0o644)
    atomic(out/"quote-refresh.html",render_latest(rows,summary),0o644)
    if replay_rows:atomic(out/"archived-provider-reprice.csv",output_csv(replay_rows),0o644)
    atomic(out/"quote-refresh-receipt.json",json.dumps(summary,indent=2).encode()+b"\n",0o644)
    # Saved dated issues and failing-refresh clocks remain independently addressable.
    immutable=out/"issues"/digest(body)
    atomic(immutable/"quote-refresh.csv",body,0o644)
    atomic(immutable/"receipt.json",json.dumps(summary,indent=2).encode()+b"\n",0o644)
    return summary

def self_test():
    fixture={"start":"2026-12-11T01:15:00Z","away":"MIN","home":"NE"}
    event="KXNFLSPREAD-26DEC10MINNE"; ticker=event+"-MIN5"
    def outcome(side,point,price):
        return {"name":"Minnesota Vikings" if side=="yes" else "New England Patriots","point":point,"price":price,"sid":ticker,"link":f"https://kalshi.com/markets/KXNFLSPREAD/game/{event}?marketTicker={ticker}&orderSide={side}"}
    def block(clock,legs,key):
        return dict(key=key,sid=event,last_update=clock,outcomes=legs)
    m1=block("2026-12-08T10:00:00Z",[outcome("yes",-4.5,1.99),outcome("no",4.5,1.92)],"spreads")
    r={"received_utc":"2026-12-08T10:10:00Z"}
    def observe(blocks):
        return opened_book(fixture,"spread",{"bookmakers":[{"key":"kalshi","markets":blocks}]},r)
    assert selected_pair(observe([m1])["pairs"],"spread")["yes_label"]=="MIN -4.5"
    assert not observe([m1,block("2026-12-08T10:05:00Z",[outcome("yes",-4.5,1.91)],"alternate_spreads")])["pairs"]
    assert not observe([block("2026-12-08T10:05:00Z",[outcome("yes",-4.5,1.92)],"spreads"),block("2026-12-08T10:05:00Z",[outcome("no",4.5,1.91)],"alternate_spreads")])["pairs"]
    assert not observe([block("2026-12-08T10:00:00Z",[outcome("yes",-4.5,1.99),outcome("no",5.5,1.92)],"spreads")])["pairs"]
    assert not observe([block("2026-12-08T10:11:00Z",[outcome("yes",-4.5,1.99),outcome("no",4.5,1.92)],"spreads")])["pairs"]
    offers={k:dict(ticker=k,yes_gross=Fraction(y),no_gross=Fraction(n)) for k,y,n in [("C","1.91","2.00"),("A","1.91","2.00"),("B","1.90","9.00")]}
    assert selected_pair(offers,"spread")["ticker"]=="A"
    assert len(scoped_fixtures(Path(__file__).with_name("seed"),moment("2026-12-08T16:00:00Z")))==15 if Path(__file__).with_name("seed").exists() else True
    print("Passed paired-contract, menu withdrawal, simultaneous block, clock, signed-line and maximin checks.",flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--engine",type=Path)
    parser.add_argument("--seed",type=Path,default=Path(__file__).with_name("seed"))
    parser.add_argument("--cache",type=Path,default=Path.home()/".cache"/"sports-edge-lab"/"nfl-paid")
    parser.add_argument("--output",type=Path,default=Path.cwd()/"nfl-quote-refresh")
    parser.add_argument("--workers",type=int,default=8)
    parser.add_argument("--credit-cap",type=int,default=250)
    parser.add_argument("--offline",action="store_true")
    opt=parser.parse_args()
    if opt.self_test:self_test()
    else:print(json.dumps(refresh(engine_path=opt.engine,seed_dir=opt.seed,cache_dir=opt.cache,output_dir=opt.output,workers=opt.workers,offline=opt.offline,credit_cap=opt.credit_cap),indent=2))
