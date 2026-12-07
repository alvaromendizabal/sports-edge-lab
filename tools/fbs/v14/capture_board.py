"""One-fixture FBS public quote capture. All times and receipt identities are written to the output."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from fractions import Fraction
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from time import sleep, time
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://api.elections.kalshi.com/trade-api/v2"
SERIES = {"spread":"KXNCAAFSPREAD","winner":"KXNCAAFGAME","total":"KXNCAAFTOTAL"}
TARGETS = {"spread":"V14_T15_MIN186_UNCAPPED_R1","winner":"FBS_WINNER_T15_MIN186_UNCAPPED_R1",
           "winner_unrestricted":"FBS_WINNER_T15_HOME_CONTRACT_ALL_PRICES_R1","total":"FBS_TOTAL_T15_MIN186_UNCAPPED_R1"}
PUBLIC_SCHEDULE = "https://site.api.espn.com/apis/site/v2/sports/football/college-football/summary"
FLOOR = Fraction(93,50)
def now(): return datetime.now(timezone.utc)
def utc(s): return datetime.fromisoformat(str(s).replace("Z","+00:00")).astimezone(timezone.utc)
def encode(obj): return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def hash_bytes(body): return hashlib.sha256(body).hexdigest()
def atomic(path,body):
    path.parent.mkdir(parents=True,exist_ok=True)
    with NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(body); f.flush(); os.fsync(f.fileno()); name=f.name
    os.replace(name,path)
def record(root,doc):
    body=encode(doc); tag=hash_bytes(body)
    atomic(root/"records"/(tag+".json"),body)
    return tag

class Source:
    def __init__(self,root):
        self.root=root; self.receipts=[]
    def get(self,url,**params):
        if params: url+="?"+urlencode(sorted(params.items()))
        request=Request(url,headers={"User-Agent":"FBS-Public-Board/1.0","Accept":"application/json"})
        for attempt in range(4):
            try:
                response=urlopen(request,timeout=10)
                break
            except (HTTPError,URLError,TimeoutError) as err:
                if attempt==3 or isinstance(err,HTTPError) and err.code not in (408,425,429,500,502,503,504):raise
                retry=(err.headers or {}).get("Retry-After","") if isinstance(err,HTTPError) else ""
                sleep(min(24,max(2**attempt*2,int(retry) if retry.isdigit() else 0)))
        with response as r:
            raw=r.read(16*1024*1024+1)
            if len(raw)>16*1024*1024:raise ValueError("Oversized public source response")
            ref=dict(url=url,sha256=hash_bytes(raw),server_date=r.headers.get("Date"),bytes=len(raw),observed_utc=now().isoformat())
        path=self.root/"raw"/(ref["sha256"]+".json.gz")
        if not path.exists():atomic(path,gzip.compress(raw,mtime=0))
        self.receipts.append(ref)
        return json.loads(raw),ref

def team(name):
    s=re.sub("[^a-z0-9]","",name.lower())
    return {"armywestpoint":"army","armyblackknights":"army","navymidshipmen":"navy"}.get(s,s)
def schedule_check(src,g,prior=False):
    doc,ref=src.get(PUBLIC_SCHEDULE,event=g["game_id"])
    comp=doc["header"]["competitions"][0]
    sides = {t["homeAway"]: t["team"] for t in comp["competitors"]}
    if str(comp["id"])!=str(g["game_id"]) or utc(comp["date"])!=utc(g["scheduled_start_utc"]):
        raise ValueError("The scheduled kickoff changed or the fixture no longer matches")
    for k in ("home","away"):
        if team(g[k]) not in {team(sides[k].get(f) or "") for f in ("name","location","shortDisplayName","displayName")}:
            raise ValueError("The scheduled participants changed")
    if prior and comp.get("status",{}).get("type",{}).get("state")!="pre":raise ValueError("The contest is no longer on its pregame schedule")
    return ref

def catalog(src,g,kind,event):
    anchor,_=src.get(API+"/events/"+event);e=anchor["event"]
    if e.get("event_ticker")!=event or e.get("series_ticker")!=SERIES[kind] or e.get("product_metadata",{}).get("competition_scope")!={"spread":"Spread","winner":"Game","total":"Point Total"}[kind]:
        raise ValueError("Native fixture scope mismatch")
    if kind=="winner" and not e.get("mutually_exclusive"):raise ValueError("Native winner terms are not exclusive")
    markets={};hashes={}
    for path in ("/markets","/historical/markets"):
        cursor="";seen=set()
        while True:
            p={"limit":1000,"event_ticker":event}
            if cursor:p["cursor"]=cursor
            data,r=src.get(API+path,**p)
            for m in data["markets"]:
                k=m["ticker"]
                if m["event_ticker"]!=event or not k.startswith(event+"-"):raise ValueError("Foreign market member")
                if k in markets and any(markets[k].get(v)!=m.get(v) for v in ("rules_primary","rules_secondary","floor_strike","open_time","created_time","close_time")):raise ValueError("Conflicting native contract")
                markets[k]=m; hashes[k]=r["sha256"]
            cursor=data["cursor"]
            if not cursor:break
            if cursor in seen or len(seen)>=50:raise ValueError("Unresolved native pagination")
            seen.add(cursor)
    if not markets or not {m["ticker"] for m in anchor.get("markets",[])}<=set(markets):raise ValueError("Native event catalog incomplete")
    if kind=="winner" and (len(markets)!=2 or {team(m.get("yes_sub_title","")) for m in markets.values()}!={team(g["home"]),team(g["away"])}):raise ValueError("Incomplete native winner menu")
    return markets,hashes

def terms(g,kind,m):
    if m.get("market_type")!="binary" or Fraction(str(m["notional_value_dollars"]))!=1:raise ValueError("Unsupported settlement denomination or market type")
    rules=m["rules_primary"];day=r"([A-Za-z]{3} \d{1,2}, \d{4})"
    match=r"(.+?) (?:vs\.?|at) (.+?) college football game originally scheduled for "+day
    rules=rules.replace("University at Albany","UAlbany");v=a=b=date=None
    if kind=="spread":
        mt=re.fullmatch(r"If (.+?) wins by more than ([\d.]+) points? in the "+match+r", then the market resolves to Yes\.",rules,re.I)
        if mt:side,v,a,b,date=mt.groups()
        else:
            mt=re.fullmatch(r"If (.+?) wins the "+match+r" by more than ([\d.]+) points?, then the market resolves to Yes\.",rules,re.I)
            if mt:side,a,b,date,v=mt.groups()
    elif kind=="total":
        mt=re.fullmatch(r"If the teams collectively score more than ([\d.]+) points? in the "+match+r", then the market resolves to Yes\.",rules,re.I)
        if mt:v,a,b,date=mt.groups()
        else:
            mt=re.fullmatch(r"If the teams in the "+match+r" collectively score more than ([\d.]+) points?, then the market resolves to Yes\.",rules,re.I)
            if mt:a,b,date,v=mt.groups()
    else:
        mt=re.fullmatch(r"If (.+?) wins the "+match+r", then the market resolves to Yes\.",rules,re.I)
        if mt:side,a,b,date=mt.groups()
    sides={team(g[p]):g[p] for p in ("home","away")}
    if not mt or {team(a),team(b)}!=set(sides):raise ValueError("Native full-game rule could not be bound to the fixture")
    if (utc(g["scheduled_start_utc"]).date()-datetime.strptime(date,"%b %d, %Y").date()).days not in (0,1):raise ValueError("Native terms have a different original game date")
    o=dict(ticker=m["ticker"],terms_sha256=hash_bytes(encode({k:m.get(k) for k in ("ticker","event_ticker","rules_primary","rules_secondary","floor_strike","strike_type","market_type","notional_value_dollars")})),predicate="gt")
    if kind in ("spread","total"):
        if m.get("strike_type")!="greater" or Fraction(v)!=Fraction(str(m["floor_strike"])):raise ValueError("Native score threshold conflict")
        o["threshold"]=v
    if kind!="total":
        if team(side) not in sides:raise ValueError("Native team orientation conflict")
        if kind=="winner" and (m.get("strike_type") not in ("structured","custom") or team(m["yes_sub_title"])!=team(side)):raise ValueError("Unsupported native winner strike")
        o["yes_team"]=sides[team(side)]
        o["no_team"]=g["away"] if o["yes_team"]==g["home"] else g["home"]
        if kind=="spread":o.update(yes_handicap=str(-Decimal(v)),no_handicap=v)
    else:o.update(yes_label="Over "+v,no_label=("Under " if Fraction(v).denominator!=1 else "At most ")+v)
    return o

def exact(bars,t):
    rows=[r for r in bars if r.get("end_period_ts")==t]
    if len(rows)>1:raise ValueError("Conflicting candles at the exact cutoff")
    if not rows:return (None,None)
    r=rows[0]
    if r.get("synthetic") or r.get("is_synthetic"):raise ValueError("Synthetic candle")
    pair=[]
    for side in ("yes_ask","yes_bid"):
        d=r.get(side) or {};v=d.get("close_dollars",d.get("close"))
        if v is None:pair.append(None);continue
        if not isinstance(v,str) or not re.fullmatch(r"\d+(?:\.\d+)?",v):raise ValueError("Unverified dollar denomination")
        a=Decimal(v)
        if not 0<=a<=1:raise ValueError("Invalid native price")
        pair.append(None if a in (0,1) else a if side=="yes_ask" else 1-a)
    if None not in pair and sum(pair)<1:raise ValueError("Crossed native quotes")
    return tuple(pair)

def offers(src,kind,event,markets,t):
    params=dict(start_ts=t-60,end_ts=t,period_interval=1)
    data,ref=src.get(API+"/series/"+SERIES[kind]+"/events/"+event+"/candlesticks",**params)
    keys,groups=data["market_tickers"],data["market_candlesticks"]
    if len(keys)!=len(set(keys)) or len(keys)!=len(groups) or not set(keys)<=set(markets):raise ValueError("Unresolved native event candle bindings")
    pairs={k:(exact(b,t),ref["sha256"]) for k,b in zip(keys,groups)}
    ids=[k for k in markets if k not in pairs or None in pairs[k][0]]
    for i in range(0,len(ids),60):
        chunk=ids[i:i+60];page,receipt=src.get(API+"/markets/candlesticks",market_tickers=",".join(chunk),**params)
        for row in page["markets"]:
            k=row["market_ticker"]
            if k not in chunk:raise ValueError("Unrequested native ticker")
            q=exact(row["candlesticks"],t);prior=pairs.get(k,((None,None),None))[0]
            if any(x is not None and y is not None and x!=y for x,y in zip(q,prior)):raise ValueError("Native sources conflict")
            if sum(x is not None for x in q)>sum(x is not None for x in prior):pairs[k]=(q,receipt["sha256"])
    return pairs

def envelope(bar):
    result=[]
    for fld in ("yes_ask","yes_bid"):
        m=bar.get(fld) or {}
        def value(k):
            raw=m.get(k+"_dollars",m.get(k))
            return Fraction(raw) if isinstance(raw,str) and re.fullmatch(r"\d+(?:\.\d+)?",raw) else None
        a,l,h,b=[value(k) for k in ("open","low","high","close")]
        if None in (a,l,h,b):result.append([Fraction(0),Fraction(1)]);continue
        if not 0<=l<=a<=h<=1 or not l<=b<=h:raise ValueError("Inconsistent native price envelope")
        result.append([l,h] if fld=="yes_ask" else [1-h,1-l])
    return [[str(lo),str(hi)] for lo,hi in result]

def price_bounds(src,kind,event,markets,t,pairs):
    end=(t//3600+1)*3600
    if t%3600==0 or time()<=end or not any(None in pairs.get(k,((None,None),None))[0] for k in markets):return {}
    env={}
    params=dict(start_ts=end-3600,end_ts=end,period_interval=60)
    def absorb(k,bars,ref):
        matches=[b for b in bars if b.get("end_period_ts")==end and not b.get("synthetic") and not b.get("is_synthetic")]
        if len(matches)>1:raise ValueError("Conflicting interval receipts")
        if not matches:return
        b=envelope(matches[0])
        if k in env and env[k]["ask_ranges"]!=b:raise ValueError("Conflicting native price envelopes")
        env[k]=dict(ask_ranges=b,envelope_source_sha256=ref["sha256"],interval_end_utc=datetime.fromtimestamp(end,timezone.utc).isoformat())
    res,ref=src.get(API+"/series/"+SERIES[kind]+"/events/"+event+"/candlesticks",**params)
    ids,responses=res["market_tickers"],res["market_candlesticks"]
    if len(ids)!=len(set(ids)) or len(ids)!=len(responses) or not set(ids)<=set(markets):raise ValueError("Invalid event interval catalog")
    for k,b in zip(ids,responses):absorb(k,b,ref)
    absent=[k for k in markets if k not in env and None in pairs.get(k,((None,None),None))[0]]
    for i in range(0,len(absent),60):
        chunk=absent[i:i+60];res,ref=src.get(API+"/markets/candlesticks",market_tickers=",".join(chunk),**params)
        for b in res["markets"]:
            k=b["market_ticker"]
            if k not in chunk:raise ValueError("Foreign interval member")
            absorb(k,b["candlesticks"],ref)
    return env

def admissible(c,floor):
    spans=[list(map(Fraction,p)) for p in c.get("ask_ranges",(("0","1"),("0","1")))]
    for i,side in enumerate(("yes_ask","no_ask")):
        if c[side] is None:continue
        v=Fraction(c[side]);lo,hi=spans[i]
        if not lo<=v<=hi:raise ValueError("Native exact quote outside its native price envelope")
        spans[i]=[v,v]
    for v in spans:v[1]=min(v[1],1/floor) if floor else v[1]
    if any(hi<=0 or lo>hi for lo,hi in spans) or sum(x[1] for x in spans)<1:return None
    distances=[]
    for i,(lo,hi) in enumerate(spans):
        lo=max(lo,1-spans[1-i][1]);a=min(max(Fraction(1,2),lo),hi)
        distances.append(abs(1/a-2))
    return max(distances),sum(distances),c["ticker"]

def select(g,kind,event,original,cut):
    filtered=original if kind!="winner_unrestricted" else [c for c in original if c.get("yes_team")==g["home"]]
    all_evidence=[dict(m) for m in filtered];possible=[];unknown=[]
    for c in filtered:
        pair=[Fraction(c[s]) if c[s] is not None else None for s in ("yes_ask","no_ask")]
        bound=admissible(c,None if kind=="winner_unrestricted" else FLOOR)
        if bound is None:continue
        if None in pair:
            unknown.append(bound);continue
        dy,dn=(1/v for v in pair);rank=(max(abs(dy-2),abs(dn-2)),abs(dy-2)+abs(dn-2),c["ticker"])
        possible.append((rank,dict(c,d_yes=str(dy),d_no=str(dn),control_side="YES" if dy<dn else "NO",ranking_tuple=list(map(str,rank)))))
    possible.sort(key=lambda item:item[0])
    out={k:g[k] for k in ("game_id","away","home","scheduled_start_utc")}
    out.update(kind=kind,target_id=TARGETS[kind],cutoff_utc=cut.isoformat(),catalog_evidence=all_evidence,event_ticker=event,status="unresolved")
    if possible and all(u>=possible[0][0] for u in unknown):out.update(possible[0][1],status="selected")
    elif not possible and not unknown:out.update(status="proven_no_pair")
    out["target_sha256"]=hash_bytes(encode(out))
    return out

def capture(root,g,kind,event,cut):
    src=Source(root)
    try:
        markets,hashes=catalog(src,g,kind,event);t=int(cut.timestamp())
        book=offers(src,kind,event,markets,t)
        bounds=price_bounds(src,kind,event,markets,t,book)
        # Try a small number of individually addressed exact candles for remaining possible qualifiers.
        unresolved=[]
        for k,m in sorted(markets.items()):
            q,ref=book.get(k,((None,None),None))
            if None not in q or not max(utc(m["created_time"]),utc(m["open_time"]))<=cut<utc(m["close_time"]):continue
            base=dict(ticker=k,yes_ask=str(q[0]) if q[0] is not None else None,no_ask=str(q[1]) if q[1] is not None else None)
            if admissible(dict(base,**bounds.get(k,{})),None if kind=="winner" else FLOOR) is not None:unresolved.append(k)
        def direct(k):
            local=Source(root);old,h=book.get(k,((None,None),None))
            for p in ("/series/"+SERIES[kind]+"/markets/"+k,"/historical/markets/"+k):
                try:res,ref=local.get(API+p+"/candlesticks",start_ts=t-60,end_ts=t,period_interval=1)
                except HTTPError as err:
                    if err.code==404:continue
                    raise
                if res.get("ticker",res.get("market_ticker"))!=k:raise ValueError("Incorrect individual native ticker")
                q=exact(res["candlesticks"],t)
                if any(x is not None and y is not None and x!=y for x,y in zip(q,old)):raise ValueError("Conflicting individual native quote")
                if sum(x is not None for x in q)>sum(x is not None for x in old):old,h=q,ref["sha256"]
                if None not in old:break
            return k,(old,h),local.receipts
        with ThreadPoolExecutor(max_workers=2) as pool:
            for k,pair,refs in pool.map(direct,unresolved[:8]):book[k]=pair;src.receipts.extend(refs)
        rows=[]
        for k,m in sorted(markets.items()):
            if not max(utc(m["created_time"]),utc(m["open_time"]))<=cut<utc(m["close_time"]):continue
            c=terms(g,kind,m);q,source=book.get(k,((None,None),None))
            c.update(yes_ask=str(q[0]) if q[0] is not None else None,no_ask=str(q[1]) if q[1] is not None else None,
                     quote_utc=cut.isoformat(),source_sha256=source,catalog_sha256=hashes[k]);c.update(bounds.get(k,{}));rows.append(c)
        return [select(g,lane,event,rows,cut) for lane in ([kind,"winner_unrestricted"] if kind=="winner" else [kind])],src.receipts
    except (ValueError,KeyError,OSError,TypeError) as err:
        return [dict(kind=lane,target_id=TARGETS[lane],game_id=g["game_id"],cutoff_utc=cut.isoformat(),status="unresolved",reason=str(err)[:240]) for lane in ([kind,"winner_unrestricted"] if kind=="winner" else [kind])],src.receipts

def write_cutoff_board(root, doc):
    lines = ["# Army–Navy cutoff results", "",
             "Decision clock: December 12, 2026, 11:45 a.m. Pacific (19:45 UTC).",
             "", "| Market | Status | Pick | Gross payout | Issued (UTC) |",
             "|---|---|---|---:|---|"]
    for kind in ("winner", "spread", "total", "winner_unrestricted"):
        market = doc["targets"].get(kind, {})
        pick = doc["picks"].get(kind, {})
        payout = market.get("d_" + pick.get("side", "").lower(), "—")
        lines.append(f"| {kind.replace('_', ' ')} | {pick.get('issue_category', market.get('status', 'unresolved'))} | {pick.get('pick', '—')} | {payout} | {pick.get('issued_utc', '—')} |")
    if doc.get("challenger_picks"):
        lines.extend(["", "## Frozen challenger", "", "| Market | Pick | Model estimate | Issued (UTC) |", "|---|---|---:|---|"])
        for kind,pick in doc["challenger_picks"].items():
            lines.append(f"| {kind.replace('_',' ')} | {pick['pick']} | {pick['pick_probability']:.2%} | {pick['issued_utc']} |")
    lines.extend(["", "[Native menus, prices and immutable decision receipts](latest.json) · [Earlier picks](../preview/README.md)", ""])
    atomic(root / "README.md", "\n".join(lines).encode())


def main(argv=None):
    ap=argparse.ArgumentParser()
    ap.add_argument("--forecasts",type=Path,required=True)
    ap.add_argument("--game-id",required=True)
    ap.add_argument("--events",type=Path,default=Path(__file__).with_name("PUBLIC_NATIVE_EVENTS.json"))
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--probe",action="store_true",help="Check the real schedule and all three native contract catalogs immediately")
    ap.add_argument("--challenger",type=Path,help="Frozen challenger evaluated on the same sealed contracts")
    args=ap.parse_args(argv);root=args.out;root.mkdir(parents=True,exist_ok=True)
    rb=args.forecasts.read_bytes();g=json.loads(rb)
    challenger_raw=args.challenger.read_bytes() if args.challenger else None
    challenger=json.loads(challenger_raw) if challenger_raw else None
    challenger_sha=hash_bytes(challenger_raw) if challenger_raw else None
    if challenger and (str(challenger["first_game"])!=args.game_id or utc(challenger["frozen_utc"])>=utc(g["cutoff_utc"])):
        raise ValueError("Challenger freeze or fixture mismatch")
    if str(g["game_id"])!=args.game_id:raise ValueError("No published forecast for this game")
    events=json.loads(args.events.read_bytes())[args.game_id]
    if set(events)!=set(SERIES) or any(not re.fullmatch(SERIES[k]+r"-[A-Z0-9]+(?:-[A-Z0-9]+)*",e) for k,e in events.items()):raise ValueError("Invalid registered native event")
    cut=utc(g["cutoff_utc"]);kick=utc(g["scheduled_start_utc"])
    if kick-cut!=timedelta(seconds=900) or max(utc(g[f]) for f in ("published_lookup_created_utc","score_precommitted_utc","input_cutoff_utc"))>=cut:raise ValueError("Invalid forecast or schedule timing")
    src=Source(root)
    previous={}
    if (root/"latest.json").is_file() and not args.probe:
        previous=json.loads((root/"latest.json").read_bytes())
        report_hash=previous.pop("report_sha256")
        if (hash_bytes(encode(previous))!=report_hash or (root/"records"/(report_hash+".json")).read_bytes()!=encode(previous)
             or previous.get("game_id")!=args.game_id or previous.get("forecast_sha256")!=hash_bytes(rb)
             or utc(previous["cutoff_utc"])!=cut):raise ValueError("Prior capture identity or integrity failed")
        for receipt in previous["quote_receipts"]+previous["schedule_receipts"]:
            h=receipt["sha256"]
            if hash_bytes(gzip.decompress((root/"raw"/(h+".json.gz")).read_bytes()))!=h:raise ValueError("Prior exchange or schedule source receipt missing")
        if previous.get("challenger_sha256") and previous["challenger_sha256"]!=challenger_sha:
            raise ValueError("Registered challenger changed across capture attempts")
        for pick in list(previous["picks"].values())+list(previous.get("challenger_picks",{}).values()):
            if (root/"records"/(hash_bytes(encode(pick))+".json")).read_bytes()!=encode(pick):raise ValueError("Prior immutable issue receipt missing")
        if previous.get("complete") and (not challenger or previous.get("challenger_sha256")==challenger_sha):
            write_cutoff_board(root, previous)
            print("Four verified market results already published")
            return
    schedule_check(src,g,now()<kick)
    if args.probe:
        counts={}
        for kind,e in events.items():
            markets,_=catalog(src,g,kind,e)
            for m in markets.values():terms(g,kind,m)
            counts[kind]=len(markets)
        doc=dict(mode="bounded_preflight",observed=now().isoformat(),game_id=args.game_id,catalog_members=counts,receipts=src.receipts)
        record(root,doc);atomic(root/"probe.json",encode(doc));print(json.dumps(counts));return
    until=(cut-now()).total_seconds()
    if until>5400:
        doc=dict(game_id=args.game_id,status="awaiting_capture_window",cutoff_utc=cut.isoformat(),seconds_until_cutoff=round(until))
        atomic(root/"pending.json",encode(doc));return
    observed_at_start=now()
    while (cut-now()).total_seconds()>15:
        sleep(min(30,(cut-now()).total_seconds()-15))
    schedule_check(src,g,now()<kick)
    if (cut-now()).total_seconds()>-4:sleep(max(0,(cut-now()).total_seconds()+4))
    carried=previous.get("targets",{});proof=previous.get("quote_receipts",[]);attempts=previous.get("attempts",[]);issues=previous.get("picks",{})
    challenger_picks=previous.get("challenger_picks",{})
    source_history=previous.get("schedule_receipts",[])
    for i,delay in enumerate((0,15,30,45,60)):
        if i and now()>=kick:break
        if i:sleep(delay)
        recovered={};source_groups=[]
        with ThreadPoolExecutor(max_workers=3) as pool:
            jobs={k:pool.submit(capture,root,g,k,e,cut) for k,e in events.items() if k not in carried or carried[k].get("status") not in ("selected","proven_no_pair") or (k=="winner" and carried.get("winner_unrestricted",{}).get("status") not in ("selected","proven_no_pair"))}
            for k,f in jobs.items():
                records,receipts=f.result();source_groups.extend(receipts)
                for r in records:recovered[r["kind"]]=r
        for k,r in recovered.items():
            if k not in carried or carried[k].get("status")=="unresolved":carried[k]=r
            elif r.get("status")=="selected" and (carried[k].get("ticker"),carried[k].get("ranking_tuple"))!=(r.get("ticker"),r.get("ranking_tuple")):
                carried[k]=dict(kind=k,status="source_conflict",reason="Two exact venue receipts disagree");issues.pop(k,None);challenger_picks.pop(k,None)
        proof=list({(r["url"],r["observed_utc"],r["sha256"]):r for r in proof+source_groups}.values())
        seal=record(root,dict(game_id=args.game_id,cutoff_utc=cut.isoformat(),targets=carried,receipts=proof,observed_utc=now().isoformat()))
        # The immutable native target seal exists before importing or running the scoring model.
        from public_score_lookup import lookup_forecast
        for k,r in carried.items():
            if k in issues or r.get("status")!="selected":continue
            pred=lookup_forecast(g,r);stamp=now()
            category="late_pregame_issue" if stamp<kick else "retrospective_replay"
            item=dict(pred,kind=k,ticker=r["ticker"],issued_utc=stamp.isoformat(),issue_category=category,target_sha256=r["target_sha256"],target_seal=seal)
            issues[k]=item;record(root,item)
        if challenger:
            from forward_challenger_lookup import lookup_challenger
            for kind,target in carried.items():
                if target.get("status")!="selected" or kind in challenger_picks:
                    continue
                issued=lookup_challenger(challenger,target)
                stamp=now()
                issued.update(issued_utc=stamp.isoformat(), issue_category="late_pregame_issue" if stamp<kick else "retrospective_replay",
                              target_sha256=target["target_sha256"],target_seal=seal,challenger_sha256=challenger_sha)
                challenger_picks[kind]=issued
                record(root,issued)
        attempts.append(dict(at=now().isoformat(),seal=seal,statuses={k:r["status"] for k,r in carried.items()}))
        doc=dict(schema="fbs.public.native.capture.v1",game_id=args.game_id,home=g["home"],away=g["away"],cutoff_utc=cut.isoformat(),scheduled_start_utc=kick.isoformat(),complete=(len(carried)==4 and all(r["status"] in ("selected","proven_no_pair") for r in carried.values())),start_utc=previous.get("start_utc",observed_at_start.isoformat()),published_utc=now().isoformat(),forecast_sha256=hash_bytes(rb),precommitted_utc=g["score_precommitted_utc"],targets=carried,picks=issues,challenger_picks=challenger_picks,challenger_sha256=challenger_sha,attempts=attempts,schedule_receipts=source_history+src.receipts,quote_receipts=proof)
        doc["report_sha256"]=record(root,doc)
        atomic(root/"latest.json",encode(doc))
        write_cutoff_board(root, doc)
        if doc["complete"]:break
    print(json.dumps({k:r["status"] for k,r in carried.items()}))

if __name__=="__main__":main()
