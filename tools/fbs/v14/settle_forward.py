"""Reconcile public FBS first issues against native settlement and an independent final score."""
import argparse
import gzip
import json
import re
from datetime import timedelta
from fractions import Fraction
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote

from capture_board import API, PUBLIC_SCHEDULE, TARGETS, Source, atomic, encode, hash_bytes, now, record, team, terms, utc


def immutable(directory, digest, raw=False):
    if not isinstance(digest,str) or not re.fullmatch(r"[0-9a-f]{64}",digest):
        raise ValueError("Invalid receipt digest")
    p=directory / ("raw" if raw else "records") / (digest + (".json.gz" if raw else ".json"))
    body=gzip.decompress(p.read_bytes()) if raw else p.read_bytes()
    if hash_bytes(body)!=digest:
        raise ValueError(f"Receipt content mismatch {digest}")
    return json.loads(body)


def snapshot(path):
    doc=json.loads((path/"latest.json").read_bytes())
    saved=immutable(path,doc["report_sha256"])
    if saved!={k:v for k,v in doc.items() if k!="report_sha256"}:
        raise ValueError("Snapshot differs from its immutable report")
    return doc


def validate_capture(root, doc):
    cut,kick=utc(doc["cutoff_utc"]),utc(doc["scheduled_start_utc"])
    if kick-cut!=timedelta(seconds=900):
        raise ValueError("Capture cutoff changed")
    seen=set()
    for r in doc.get("schedule_receipts",[])+doc.get("quote_receipts",[]):
        if r["sha256"] not in seen:
            immutable(root,r["sha256"],True)
            seen.add(r["sha256"])
    for kind,t in doc["targets"].items():
        if t["status"]!="selected":
            continue
        if (TARGETS.get(kind)!=t["target_id"] or str(t["game_id"])!=str(doc["game_id"])
            or utc(t["cutoff_utc"])!=cut or hash_bytes(encode({k:v for k,v in t.items() if k!="target_sha256"}))!=t["target_sha256"]):
            raise ValueError("Selected target integrity failure")
        for role in ("picks","challenger_picks"):
            item=doc.get(role,{}).get(kind)
            if item is None:
                continue
            if immutable(root,hash_bytes(encode(item)))!=item:
                raise ValueError("Issued pick receipt changed")
            seal=immutable(root,item["target_seal"])
            if (seal["targets"].get(kind)!=t or item["side"] not in ("YES","NO") or item["ticker"]!=t["ticker"]
                or item["target_sha256"]!=t["target_sha256"] or str(item["game_id"])!=str(doc["game_id"])):
                raise ValueError("Issued pick and sealed selection disagree")
            stamp=utc(item["issued_utc"])
            if stamp<cut or stamp<utc(seal["observed_utc"]):
                raise ValueError("Issue precedes cutoff or target seal")
            if stamp<kick and item["issue_category"]!="late_pregame_issue":
                raise ValueError("Pregame issue category mismatch")
            if stamp>=kick and item["issue_category"]!="retrospective_replay":
                raise ValueError("Post-kickoff issue category mismatch")


def fetch_market(src,ticker):
    if not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)+",ticker):
        raise ValueError("Invalid market ticker")
    for segment in ("markets/","historical/markets/"):
        try:
            body,ref=src.get(API+"/"+segment+quote(ticker,safe=""))
        except HTTPError as err:
            if err.code==404:
                continue
            raise
        return body["market"],ref
    return None,None


def official_score(src,doc):
    content,ref=src.get(PUBLIC_SCHEDULE,event=doc["game_id"])
    comp=next(c for c in content["header"]["competitions"] if str(c["id"])==str(doc["game_id"]))
    if utc(comp["date"])!=utc(doc["scheduled_start_utc"]):
        raise ValueError("Official fixture clock differs from the captured schedule")
    sides={c["homeAway"]:c for c in comp["competitors"]}
    for s in ("home","away"):
        names={team(v) for k,v in sides[s]["team"].items() if k in ("location","displayName","name","shortDisplayName") and isinstance(v,str)}
        if team(doc[s]) not in names:
            raise ValueError("Official fixture participants differ")
    if comp["status"]["type"].get("completed") is not True:
        return None,ref
    scores={s:int(sides[s]["score"]) for s in ("home","away")}
    if min(scores.values())<0:
        raise ValueError("Invalid official scores")
    return scores,ref


def adjudicate(doc,t,market,scores,observed):
    if market is None:
        return {"status":"market_source_unavailable"}
    ticker=t["ticker"]
    if (market["ticker"]!=ticker or market["event_ticker"]!=t["event_ticker"]
        or not utc(market["open_time"])<=utc(doc["cutoff_utc"])<utc(market["close_time"])):
        raise ValueError("Settlement source does not match the contract at cutoff")
    kind=t["kind"]
    bound=terms(doc,"winner" if kind=="winner_unrestricted" else kind,market)
    if bound["terms_sha256"]!=t["terms_sha256"] or any(t.get(k)!=v for k,v in bound.items() if k!="terms_sha256"):
        raise ValueError("Native settlement terms differ from the selected target")
    status=str(market.get("status") or "").lower()
    res=str(market.get("result") or "").upper()
    if status not in ("settled","finalized","voided","canceled","cancelled"):
        return {"status":"awaiting_native_settlement","native_status":status}
    when=market.get("settlement_ts")
    if not when or utc(when)>utc(observed):
        return {"status":"awaiting_verified_settlement_clock","native_status":status}
    if status in ("voided","canceled","cancelled") or res in ("VOID","VOIDED","CANCELED","CANCELLED","SCALAR"):
        return {"status":"ungraded_nonbinary","native_status":status,"native_result":res,"settled_utc":when}
    val=market.get("settlement_value_dollars")
    if res not in ("YES","NO") or val is None:
        return {"status":"awaiting_binary_result","native_status":status}
    if Fraction(str(val))!=int(res=="YES") or utc(when)<=utc(doc["scheduled_start_utc"]):
        raise ValueError("Settlement amount or clock contradicts the binary result")
    if scores is None:
        return {"status":"awaiting_final_score","native_result":res,"settled_utc":when}
    h,a=scores["home"],scores["away"]
    if kind.startswith("winner"):
        if h==a:
            return {"status":"official_tie_ungraded","native_result":res,"settled_utc":when}
        truth=(doc["home"] if h>a else doc["away"])==t["yes_team"]
    else:
        amount=h+a if kind=="total" else (h-a if t["yes_team"]==doc["home"] else a-h)
        line=Fraction(t["threshold"]) if kind=="total" else -Fraction(t["yes_handicap"])
        pred=t["predicate"]
        if pred not in ("gt","ge","gte","greater_or_equal"):
            raise ValueError("Unsupported native comparison")
        truth=amount>line if pred=="gt" else amount>=line
    if ("YES" if truth else "NO")!=res:
        raise ValueError("Final score disagrees with native settlement")
    return {"status":"verified","native_result":res,"settled_utc":when,"final_score":scores}


def write_board(folder,doc):
    l=["# Army–Navy forward grades","",f'Updated {doc["assessed_utc"]}. All picks refer to the {doc["cutoff_utc"]} target. Per-game native and final-score receipts are recorded in [latest.json](latest.json).',"",
       "| Market | Settlement | Policy | Pick | Actual issue UTC | Timing | Correct |","|---|---|---|---|---|---|---|"]
    for k,a in sorted(doc["markets"].items()):
        grades=a.get("grades",[])
        if not grades:
            l.append(f'| {k} | {a["status"]} | — | — | — | — | — |')
        for g in grades:
            correct={True:"Yes",False:"No",None:"—"}[g.get("correct")]
            l.append(f'| {k} | {a["status"]} | {g["role"]} | {g["pick"]} | {g["issued_utc"]} | {g["issue_category"]} | {correct} |')
    for kind,g in sorted(doc["summary_by_market_role_timing"].items()):
        parts=[f'{key} {v["correct"]}/{v["graded"]}' if v["graded"] else f'{key} unavailable' for key,v in sorted(g.items())]
        l.extend(["",f'**{kind}**. '+', '.join(parts)+'.'])
    atomic(folder/"README.md",("\n".join(l)+"\n").encode())


def settle(capture,out,source=None):
    if not (capture/"latest.json").is_file():
        return {"status":"awaiting_first_capture"}
    original=snapshot(capture)
    validate_capture(capture,original)
    prev=snapshot(out) if (out/"latest.json").is_file() else {}
    if prev.get("game_id") and (prev["game_id"]!=original["game_id"] or prev["cutoff_utc"]!=original["cutoff_utc"]):
        raise ValueError("Settlement directory already belongs to another fixture or clock")
    for ref in prev.get("receipts",[]):
        immutable(out,ref["sha256"],True)
    if prev.get("complete") and prev["capture_report_sha256"]==original["report_sha256"]:
        write_board(out,prev)
        return prev
    out.mkdir(parents=True,exist_ok=True)
    src=source or Source(out)
    try:
        scores,score_receipt=official_score(src,original)
    except (URLError,TimeoutError) as err:
        scores,score_receipt=None,None
    lookups={}
    board={}
    summary={}
    for kind,t in original["targets"].items():
        if t["status"]!="selected":
            board[kind]={"status":t["status"],"grades":[]}
            continue
        ticker=t["ticker"]
        if ticker not in lookups:
            try:
                lookups[ticker]=fetch_market(src,ticker)
            except (URLError,TimeoutError):
                lookups[ticker]=(None,None)
        market,ref=lookups[ticker]
        assessment=adjudicate(original,t,market,scores,ref["observed_utc"] if ref else now().isoformat())
        assessment.update(ticker=ticker,target_sha256=t["target_sha256"],score_receipt_sha256=score_receipt["sha256"] if score_receipt else None,market_receipt_sha256=ref["sha256"] if ref else None)
        grades=[]
        for role,group in (("primary","picks"),("challenger","challenger_picks")):
            i=original.get(group,{}).get(kind)
            if not i:
                continue
            ok=(i["side"]==assessment["native_result"]) if assessment["status"]=="verified" else None
            mode=i["issue_category"]
            g=dict(role=role,pick=i["pick"],side=i["side"],issued_utc=i["issued_utc"],issue_category=mode,issue_sha256=hash_bytes(encode(i)),correct=ok)
            g["receipt_sha256"]=record(out,g)
            grades.append(g)
            summary.setdefault(kind,{})[f"{role} / {mode}"]={"correct":int(ok is True),"graded":int(ok is not None),"accuracy":int(ok) if ok is not None else None}
        if assessment["status"]=="verified":
            assessment["control_side"]=t["control_side"]
            assessment["control_correct"]=t["control_side"]==assessment["native_result"]
        assessment["grades"]=grades
        old=prev.get("markets",{}).get(kind,{})
        if old.get("status")=="verified" and (old.get("target_sha256"),old.get("native_result"))!=(t["target_sha256"],assessment.get("native_result")):
            raise ValueError("Published settlement conflicts with fresh evidence")
        board[kind]=assessment
    complete=len(board)==4 and all(a["status"] in ("verified","ungraded_nonbinary","official_tie_ungraded","proven_no_pair") for a in board.values())
    doc=dict(schema="fbs.public.forward.settlement.v1",game_id=original["game_id"],cutoff_utc=original["cutoff_utc"],
        capture_report_sha256=original["report_sha256"],assessed_utc=now().isoformat(),complete=complete,
        markets=board,receipts=src.receipts,summary_by_market_role_timing=summary)
    doc["report_sha256"]=record(out,doc)
    atomic(out/"latest.json",encode(doc))
    write_board(out,doc)
    return doc


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--capture",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    result=settle(args.capture,args.out)
    print(json.dumps({"status":result.get("status","graded" if result.get("complete") else "partial"),"markets":{k:v["status"] for k,v in result.get("markets",{}).items()}},sort_keys=True))
