"""Reconcile actual original pre-cutoff sides against each selected season market."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen

REPO = "https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab"
PINS = {"ncaam":"3962133634720f0e4fb6fea140b94434959bebf7","ncaaw":"0ddf1911157b278281cd7cf84b4174b90c76b92a"}
MARKETS=("winner","spread","total")


def time(value):
    return datetime.fromisoformat(value.replace("Z","+00:00")) if value else None


def csvrows(data):
    return list(csv.DictReader(io.StringIO(gzip.decompress(data).decode())))


def save(path, rows):
    data=io.StringIO(newline="")
    writer=csv.DictWriter(data,fieldnames=list(rows[0]),lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    raw=data.getvalue().encode()
    path.write_bytes(gzip.compress(raw,mtime=0) if path.suffix==".gz" else raw)


def normalized(s):
    return " ".join(s.lower().strip().split())


def find_side(label,selected):
    original=normalized(label)
    if selected["market"]=="winner":
        for x in (selected["away"],selected["home"]):
            if original==normalized(x):return x
        return ""
    yes,no=(normalized(selected[x]) for x in ("yes_label","no_label"))
    if selected["market"]=="total" and original.startswith("at or under "):
        if original[12:].endswith(".5"):original="under "+original[12:]
    if original==yes:return "YES"
    if original==no:return "NO"
    return ""


def run(league,out,source):
    pin=PINS[league]
    base=f"{REPO}/{pin}/docs/ncaa/v15/owner-runs/{league}/latest"
    def get(name):
        if source:
            local=source/league / ("public" if name!="publication.json" else "") / name
            if local.is_file():return local.read_bytes()
        with urlopen(f"{base}/{name}",timeout=40) as r:return r.read()
    manifest=json.loads(get("publication.json"))
    def verified(name):
        data=get(name)
        assert len(data)==manifest["files"][name]["bytes"] and hashlib.sha256(data).hexdigest()==manifest["files"][name]["sha256"], name
        return data
    fixtures={f["game_id"]:f for f in csvrows(verified("fixtures.csv.gz")) if f["status"]=="completed"}
    selected=csvrows(verified("season-game-comparisons.csv.gz"))
    captures={(r["game_id"],r["market"]):r for r in json.loads(verified("saved-live-cutoff.json"))["rows"]}
    rows=[]
    for r in selected:
        gid=r["game_id"];m=r["market"];f=fixtures[gid];p="pregame_"+m+"_"
        pair=r["native_pair_ticker"] or r["native_ticker"]
        cutoff=time(r["cutoff_utc"])
        graded=r["status"]=="graded" and r["kalshi"] and r["actual"]
        direct_ticker=f[m+"_original_native_ticker"];direct_issue=f[m+"_original_native_issued_at"]
        ticket=f[p+"ticker"];original=f[p+"side_issued_at"];oq=f[p+"quote_observed_at"];orcv=f[p+"quote_received_at"]
        pick=f[p+"model_pick"];book_id=f[p+"provider_contract_id"];gross=f[p+"provider_gross"]
        opts=[];gaps=[]
        if not graded:gaps.append(r["audited_primary_missing_input"] or r["missing_input"] or "No eligible selected price, control and official outcome.")
        if direct_issue and direct_ticker:
            if not cutoff or time(direct_issue)>cutoff:gaps.append("Native side was issued after the cutoff or cutoff is missing.")
            elif not pair or direct_ticker!=pair:gaps.append("Original native ticker differs from the selected instrument, or the selected native instrument is unproved.")
            elif graded:
                side=f[m+"_original_native_side"]
                model={"YES":r["yes_label"],"NO":r["no_label"]}.get(side,"") if m=="winner" else side
                allowed=(f["home"],f["away"]) if m=="winner" else ("YES","NO")
                assert model in allowed
                assert (direct_ticker,direct_issue,model)==(r["original_same_contract_native_ticker"],r["original_same_contract_native_issued_at"],r["original_same_contract_native_pick"])
                opts.append((time(direct_issue),dict(source="signed native side",identity="same native instrument",signed_ticket=direct_ticker,issue=direct_issue,pick=model,original_quote="",original_received="",original_gross="",receipt_sha="")))
        if original:
            if not cutoff or time(original)>cutoff:gaps.append("Published side was issued after the selected cutoff or cutoff is missing.")
            elif not gross or not oq or not pick:gaps.append("Originally priced side, source quote clock or payout is missing.")
            elif time(oq)>time(original) or (orcv and not time(oq)<=time(orcv)<=time(original)):gaps.append("Original quote, receipt and side chronology is unproved.")
            elif graded:
                capture=captures.get((gid,m))
                pair_ok=bool(pair and ticket==pair)
                named=bool(m=="winner" and capture and r["contract"]==book_id==capture["contract"] and capture["original_side_issued_utc"]==original
                           and capture["original_pick"]==pick and capture["original_side_ticker"]==ticket and capture["received_utc"]==orcv)
                if pair_ok or named:
                    side=find_side(pick,r)
                    if side:
                        opts.append((time(original),dict(source=f[p+"source_kind"],identity="same native instrument" if pair_ok else "same named two-team provider market",signed_ticket=ticket,issue=original,pick=side,original_quote=oq,original_received=orcv,original_gross=gross,receipt_sha=(capture or {}).get("source_sha256",""))))
                    else:gaps.append("Original selection did not map uniquely to either selected contract label.")
                else:gaps.append("Published native ticker or provider contract identity cannot be matched to the selected instrument.")
        if not direct_issue and not original:gaps.append("No original pre-cutoff market side appears in either signed issue register.")
        if opts:
            assert time(r["quote_utc"])<=cutoff and time(r["snapshot_utc"])<=cutoff
            opts.sort(key=lambda x:x[0],reverse=True)
            assert not any(u[0]==opts[0][0] and u[1]["pick"]!=opts[0][1]["pick"] for u in opts)
        opt=opts[0][1] if opts else {}
        rows.append(dict(league=league,game_id=gid,market=m,date_pacific=r["date_pacific"],away=r["away"],home=r["home"],away_final=r["away_final"],home_final=r["home_final"],status="graded" if opts else "missing",selected_contract=r["contract"],selected_native_pair=pair,selected_evidence=r["evidence"],selected_quote_utc=r["quote_utc"],selected_snapshot_utc=r["snapshot_utc"],cutoff_utc=r["cutoff_utc"],selected_source_sha256=r["source_sha256"],native_exact=r["native_exact"],proven_highest_smaller_payout=r["proven_optimal_menu"],saved_native_ticker=direct_ticker,saved_native_issue=direct_issue,published_ticker=ticket,published_issue=original,published_label=pick,source=opt.get("source",""),identity=opt.get("identity",""),original_ticket=opt.get("signed_ticket",""),original_quote_utc=opt.get("original_quote",""),original_received_utc=opt.get("original_received",""),original_gross=opt.get("original_gross",""),original_side_issued_utc=opt.get("issue",""),original_receipt_sha256=opt.get("receipt_sha",""),original_pick=opt.get("pick",""),actual=r["actual"],kalshi_at_selected_quote=r["kalshi"],model_correct=(int(opt["pick"]==r["actual"]) if opt else ""),kalshi_correct=(int(r["kalshi"]==r["actual"]) if opt else ""),missing_input="" if opts else " | ".join(dict.fromkeys(gaps))))
    assert len({(r["game_id"],r["market"]) for r in rows})==len(rows)==len(fixtures)*3
    assert all(r["status"]=="graded" or r["missing_input"] for r in rows)
    save(out/f"{league}-all-finals.csv.gz",rows)
    summaries=[]
    for m in MARKETS:
        slots=[r for r in rows if r["market"]==m]
        for scope in ("All identical selected markets","Same native instrument","Exact native T-15","Verified winning or proven highest smaller payout","Earlier observed provider snapshot"):
            group=[r for r in slots if r["status"]=="graded" and (scope=="All identical selected markets" or scope=="Same native instrument" and r["identity"]=="same native instrument" or scope=="Exact native T-15" and r["native_exact"]=="True" or scope=="Verified winning or proven highest smaller payout" and (r["proven_highest_smaller_payout"]=="True" or m=="winner" and r["native_exact"]=="True") or scope=="Earlier observed provider snapshot" and r["native_exact"]=="False")]
            summaries.append(dict(league=league,market=m,scope=scope,finals=len(slots),correct=sum(x["model_correct"] for x in group),kalshi_correct=sum(x["kalshi_correct"] for x in group),graded=len(group),missing=len(slots)-len(group),model_only=sum(x["model_correct"] and not x["kalshi_correct"] for x in group),kalshi_only=sum(x["kalshi_correct"] and not x["model_correct"] for x in group)))
    return summaries


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);p.add_argument("--source",type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    study=[r for l in PINS for r in run(l,a.out,a.source)]
    save(a.out/"scorecards.csv",study)
    for x in study:
        if x["scope"]=="All identical selected markets":print(x)
