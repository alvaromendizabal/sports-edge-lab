"""Extract actual, independent team-to-win YES offers from a single paid historical block."""
import csv
import gzip
import hashlib
import json
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path

from season_paid_pairs import NAMES, ALIASES

HORIZONS=("T-5d","T-1d","T-1h")
FIELDS=("game_id","week","season_type","fixture_status","market","horizon","team_a","team_b",
        "team_a_ticker","team_b_ticker","team_a_yes_gross","team_b_yes_gross","shorter_payout_team",
        "quote_utc","bookmaker_update_utc","target_utc","kickoff_utc","result_winner","score_utc",
        "official_score_sha256","schedule_sha256","source_sha256","source_received_utc","terms_sha256",
        "provider_event_id","team_a_score","team_b_score","disposition")


def clock(v):
    at=datetime.fromisoformat(v.replace("Z","+00:00"))
    if at.tzinfo is None:
        raise ValueError("Missing timezone in team quote")
    return at


def two_offers(frame, row, catalog):
    event=frame.get("event") or {}
    receipt=frame.get("receipt") or {}
    stamp=frame.get("snapshot_utc")
    if not stamp or not event or not receipt.get("raw_sha256"):
        return
    if receipt.get("provider")!="The Odds API" or receipt.get("params",{}).get("bookmakers")!="kalshi":
        return
    target=row["target_utc"]
    kick=row["official_kickoff_utc"]
    away,home=row["away"],row["home"]
    if clock(stamp)>clock(target) or clock(target)>=clock(kick):
        return
    if not event.get("commence_time"):
        return
    scheduled=clock(event["commence_time"])
    if abs((scheduled-clock(kick)).total_seconds())>480 and clock(stamp)>scheduled-(clock(kick)-clock(target)):
        return
    if NAMES.get(event.get("away_team"))!=away or NAMES.get(event.get("home_team"))!=home:
        return
    if event.get("id")!=row["provider_event_id"] or not frame.get("target_utc"):
        return
    blocks=[b for b in event.get("bookmakers",[]) if b.get("key")=="kalshi"]
    if len(blocks)!=1:return
    variants=[]
    for block in blocks[0].get("markets",[]):
        if block.get("key")!="h2h":continue
        updated=block.get("last_update") or blocks[0].get("last_update")
        if not updated or clock(updated)>clock(stamp):continue
        found={};conflict=False
        for o in block.get("outcomes",[]):
            team=NAMES.get(o.get("name"));ticker=o.get("sid") or ""
            if team not in (away,home) or not ticker:continue
            native=catalog.get(ticker)
            if not native or native["market"]!="winner" or native["official_2026_game_id"]!=row["game_id"]:continue
            if not ticker.startswith(native["event_ticker"]+"-") or ticker.rsplit("-",1)[-1] not in ALIASES.get(team,{team}):continue
            if not native.get("yes_label") or not native["opened_utc"] or clock(native["opened_utc"])>clock(stamp):continue
            if native["closed_utc"] and clock(native["closed_utc"])<=clock(stamp):continue
            price=Fraction(str(o.get("price",0)))
            if price<=1:continue
            value=ticker,price
            if team in found and found[team]!=value:conflict=True
            found[team]=value
        if not conflict and set(found)=={away,home} and found[away][0]!=found[home][0]:
            variants.append((updated,found[away],found[home]))
    if not variants:return
    greatest=max(clock(u) for u,*_ in variants)
    latest=[x for x in variants if clock(x[0])==greatest]
    if len(set(latest))!=1:return
    updated,(ta,pa),(tb,pb)=latest[0]
    settle=[catalog[t].get("settled_utc") for t in (ta,tb)]
    evidence=[(t,catalog[t]["yes_label"],catalog[t]["event_ticker"]) for t in (ta,tb)]
    return dict(team_a_ticker=ta,team_b_ticker=tb,team_a_yes_gross=str(pa),team_b_yes_gross=str(pb),
                shorter_payout_team=away if pa<pb else home,quote_utc=stamp,bookmaker_update_utc=updated,
                score_utc=max(settle,key=clock) if all(settle) else "",
                source_sha256=receipt["raw_sha256"],source_received_utc=receipt.get("received_utc",""),
                terms_sha256=hashlib.sha256(json.dumps(evidence,separators=(",",":")).encode()).hexdigest(),
                disposition="Two verified team YES offers")


def write_team_offers(result_dir,frames,catalog_path,destination,schedule=None):
    groups=defaultdict(list);catalog={}
    with gzip.open(catalog_path,"rt") as stream:
        for r in csv.DictReader(stream):
            if r["market"]=="winner" and r.get("official_2026_game_id"):
                catalog[r["native_ticker"]]=r
    templates=defaultdict(list)
    for horizon in HORIZONS:
        with (Path(result_dir)/(horizon+".csv")).open() as handle:
            for record in csv.DictReader(handle):
                if record['market']=='winner' and record['target_utc'] and record['coverage_status'] not in ("Official kickoff pending","Cutoff pending"):
                    templates[record['game_id']].append((horizon,record))
    for f in frames:
        gid=f.get('game_id')
        if not gid or not f.get('event'):continue
        for horizon,r in templates.get(gid,()):
            proof=two_offers(f,r,catalog)
            if proof:
                key=gid,horizon
                instant=(clock(proof['quote_utc']),clock(proof['bookmaker_update_utc']))
                if not groups[key] or instant>groups[key][0][0]:
                    groups[key]=[(instant,proof)]
                elif instant==groups[key][0][0]:
                    groups[key].append((instant,proof))
    rows=[]
    for horizon in HORIZONS:
        file=Path(result_dir)/(horizon+".csv")
        for r in csv.DictReader(file.open()):
            if r["market"]!="winner":continue
            gid=r["game_id"];away=r["away"];home=r["home"]
            out=dict(game_id=gid,week=r["week"],season_type=r["season_type"],fixture_status=r["fixture_status"],
                     market="winner",horizon=horizon,team_a=away,team_b=home,
                     target_utc=r["target_utc"],kickoff_utc=r["official_kickoff_utc"],
                     official_score_sha256=r["official_score_sha256"],schedule_sha256=(schedule or {}).get(gid,""),
                     provider_event_id=r["provider_event_id"],team_a_score=r["away_score"],team_b_score=r["home_score"],
                     disposition="No simultaneous verified YES offer for both teams")
            if r["away_score"]!="" and r["home_score"]!="" and r["official_score_sha256"]:
                a,b=Fraction(r["away_score"]),Fraction(r["home_score"])
                out["result_winner"]=away if a>b else home if a<b else "TIE"
            if r["coverage_status"] in ("Official kickoff pending","Cutoff pending") or not r["target_utc"]:
                out["disposition"]=r["coverage_status"]
                rows.append(out)
                continue
            valid=[p for _,p in groups[gid,horizon]]
            if valid:
                last=max((clock(v["quote_utc"]),clock(v["bookmaker_update_utc"])) for v in valid)
                newest=[v for v in valid if (clock(v["quote_utc"]),clock(v["bookmaker_update_utc"]))==last]
                identities={tuple(v[k] for k in ("team_a_ticker","team_b_ticker","team_a_yes_gross","team_b_yes_gross")) for v in newest}
                if len(identities)==1:
                    out.update(max(newest,key=lambda v:(v["source_received_utc"],v["source_sha256"])))
                else:out["disposition"]="Conflicting simultaneous prices on the same team offers"
            rows.append(out)
    with Path(destination).open("w",newline="") as f:
        writer=csv.DictWriter(f,FIELDS,lineterminator="\n")
        writer.writeheader();writer.writerows(rows)
    return rows
