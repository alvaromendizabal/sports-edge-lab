"""Search preceding paid provider snapshots for current-season exact-evidence exceptions."""
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path
from board_refresh import PaidSource, SourceGap, opened_book, request_params, selected_pair, moment, event_ok, SPORT
from runner import save

def recheck(census, cache, out, offline, credit_limit=250, source=None):
    out.mkdir(parents=True,exist_ok=True)
    with gzip.open(census/"all-historical-game-markets.csv.gz","rt") as f:
        census_rows=list(csv.DictReader(f))
    index=json.loads((census/"historical-identity.json").read_text())
    groups=defaultdict(list)
    for r in census_rows:
        if r["season"]=="2026" and r["native_exact_eligible"]!="True":
            groups[r["game_id"]].append(r)
    gap_count=sum(r["status"]=="provider evidence missing" for r in census_rows if r["season"]!="2026")
    summary={"older_missing_source_observations":gap_count,"current_exact_exceptions":sum(map(len,groups.values())),
             "retrieved_native_certifications":0,"scope":"new paid source observations only; no new native menu certification"}
    if source is None and not offline:
        source=PaidSource(cache/"historical-responses",None,credit_cap=credit_limit)
    records=[]
    nominal=0
    for gid,rows in groups.items():
        eid=index.get(gid)
        cutoff=rows[0]["cutoff_utc"]
        away,home=gid.split("_")[-2:]
        fixture={"game_id":gid,"away":away,"home":home,"start":rows[0]["official_kickoff_utc"]}
        base={r["market"]:r for r in rows}
        chosen={}
        requested=cutoff
        seen=set()
        why="offline qualification: retained preceding paid and native evidence"
        while source is not None and eid and requested and len(chosen)<len(rows):
            if nominal+50>credit_limit:
                why=f"persisted for a later invocation at the {credit_limit}-credit historical allowance"
                break
            nominal+=50
            route=f"historical/sports/{SPORT}/events/{eid}/odds"
            try:
                body,receipt=source.get(route,{**request_params(),"date":requested})
                stamp=body["timestamp"]
                if (moment(stamp)>moment(requested) or stamp in seen or moment(stamp)>moment(cutoff)
                    or body["data"]["id"]!=eid or not event_ok(body["data"],fixture)):
                    raise ValueError("Historical event or observation clock mismatch")
                seen.add(stamp)
                # Bind last_update <= archived provider snapshot. Keep the later retrieval clock separately.
                for market,prior in base.items():
                    if market in chosen:continue
                    if prior["provider_snapshot_utc"] and moment(stamp)<moment(prior["provider_snapshot_utc"]):
                        continue
                    parsed=opened_book(fixture,market,body["data"],{**receipt,"received_utc":stamp})
                    selected=selected_pair(parsed["pairs"],market)
                    if selected:
                        p=selected
                        chosen[market]={"ticker":p["ticker"],"yes_label":p["yes_label"],"no_label":p["no_label"],
                          "shorter_payout_control":"YES" if p["yes_gross"]<p["no_gross"] else "NO",
                          "provider_snapshot":stamp,"bookmaker_updated":p["clock"],"retrieved":receipt["received_utc"],
                          "response_sha256":receipt["raw_sha256"],"snapshot_equals_reference":moment(stamp)==moment(cutoff),
                          "native_exact_proven":False,"marketwide_certified":False,"new_grades":0,
                          "terms_changed":p["ticker"]!=prior["ticker"]}
                pending=[r for r in rows if r["market"] not in chosen]
                if pending and all(r["provider_snapshot_utc"] and moment(stamp)<=moment(r["provider_snapshot_utc"]) for r in pending):
                    why="search reached previously verified pre-cutoff observations";break
                nxt=body.get("previous_timestamp")
                if not nxt or moment(nxt)>=moment(stamp):
                    why="provider preceding snapshot unavailable";break
                requested=nxt
            except (SourceGap,ValueError,KeyError,OSError) as exc:
                why=f"{type(exc).__name__}: {exc}"
                break
        for r in rows:
            rec={"game_id":gid,"market":r["market"],"reference":cutoff,"previous_ticker":r["ticker"],
                 "previous_snapshot":r["provider_snapshot_utc"],"previous_status":r["status"]}
            rec["result"]=chosen.get(r["market"],{"reason":why if eid else "verified provider event identity missing","new_grades":0})
            records.append(rec)
    summary.update(eligible_event_ids=len(groups),paid_event_snapshots_attempted=0 if source is None else source.wire,
                   cache_hits=0 if source is None else source.reused,credits_used=0 if source is None else source.credits,
                   historical_credit_ceiling=credit_limit,results=records)
    save(out/"historical-rechecks.json",summary)
    return summary
