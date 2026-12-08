"""Recount the signed 2026 NFL decisions and replay the registered Pacific Monday receiver."""
import argparse
import csv
import gzip
import hashlib
import itertools
import json
import math
import runpy
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, time, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from zoneinfo import ZoneInfo

def clock(value):
    return datetime.fromisoformat(value.replace("Z","+00:00"))

def read_rows(path):
    with (gzip.open(path,"rt") if path.suffix==".gz" else path.open()) as handle:
        return list(csv.DictReader(handle))

def write_rows(path, rows):
    with path.open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def row_key(row):
    return row["game_id"],row["market"],row["ticker"]

def monday(kickoff):
    local=clock(kickoff).astimezone(ZoneInfo("America/Los_Angeles"))
    return datetime.combine(local.date()-timedelta(days=local.weekday()),time.min,tzinfo=local.tzinfo).astimezone(timezone.utc)

def wilson(k,n):
    z=1.959963984540054
    p=k/n
    den=1+z*z/n
    mid=(p+z*z/(2*n))/den
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return round(mid-half,6),round(mid+half,6)

def run(inputs, out):
    out.mkdir(parents=True,exist_ok=True)
    source=inputs/"registered-validation.pyz"
    assert digest(source.read_bytes())=="0614f1c42d196dbed0addb0f7be13e426786bdd7c8894247bf3cd4699156974a"
    with zipfile.ZipFile(source) as archive:
        raw=archive.read("inputs.json")
        assert digest(raw)==archive.read("inputs.sha256").decode().strip()
        payload=json.loads(raw)
    original=runpy.run_path(str(source))["market_only"](SimpleNamespace(json=True),payload)
    ledger=read_rows(inputs/"ledger.csv.gz")
    refs={row_key(r):r for r in ledger}
    pairs=payload["pairs"]
    assert len(refs)==len(ledger)==2289 and len(pairs)==993
    by_key={row_key(r):r for r in pairs}
    assert len(by_key)==len(pairs)
    for r in pairs:
        ref=refs[row_key(r)]
        assert ref["settled_native_side"]==r["settled_native_side"] and ref["control_side"]==r["control_side"]
        assert clock(ref["provider_snapshot_utc"])==clock(r["provider_snapshot_utc"])<=clock(r["cutoff_utc"])<clock(r["settlement_utc"])
        if ref["market_update_utc"]:
            assert clock(ref["market_update_utc"])<=clock(r["provider_snapshot_utc"])
        assert Fraction(ref["yes_gross"])==1/Fraction(r["yes_ask"]) and Fraction(ref["no_gross"])==1/Fraction(r["no_ask"])
        if ref["native_exact_eligible"]=="True":
            assert clock(ref["provider_snapshot_utc"])==clock(ref["cutoff_utc"])
        if ref["native_marketwide_certified"]=="True":
            assert ref["native_exact_eligible"]=="True"
    result=[]
    holds=[]
    def add(r, policy, side, exposure):
        ref=refs[row_key(r)]
        assert side in ("YES","NO")
        holds.append(dict(game_id=r["game_id"],season=r["season"],market=r["market"],ticker=r["ticker"],
                          policy=policy,exposure=exposure,side=side,kalshi=r["control_side"],settled=r["settled_native_side"],
                          native_exact=ref["native_exact_eligible"],certified=ref["native_marketwide_certified"],
                          provider_snapshot_utc=ref["provider_snapshot_utc"],original_forecast_utc=ref["original_model_issue_utc"],
                          original_archive_side_issue_utc=ref["original_side_issue_utc"],policy_original_issue_utc="",
                          cutoff_utc=ref["cutoff_utc"],settlement_utc=ref["settlement_utc"]))
    winner_native=[]
    for r in pairs:
        ref=refs[row_key(r)]
        if r["market"]=="winner":
            assert ref["source_lane"].startswith("retained") and ref["ticker"].startswith("KXNFLGAME-")
            assert len(ref["settlement_sha256"])==64 and len(r["oriented_teams"])==2
            winner_native.append(r)
        if r["season"]=="2025":
            assert ref["policy"]=="2024-only frozen NFL model replay"
            add(r,"2024-only archived NFL score replay",ref["model_side"],"frozen earlier-season model")
            continue
        if r["market"]=="winner":
            add(r,"Team residual, fixed reviewed leader",r["grid"][1],"retrospective setting selection")
            add(r,"Team residual, earlier-week NFL selector",r["weekly_winner"],"earlier-settled weekly setting selection; reviewed season")
        elif r["market"]=="total":
            p=Fraction(r["weekly_total_yes_probability"])
            side=r["control_side"] if p==Fraction(1,2) else "YES" if p>Fraction(1,2) else "NO"
            add(r,"Weekly probability stack, primary penalty 16",side,"preregistered penalty; weekly fits; previously reviewed season")
        else:
            side=r["original"] if r["original"] and max(r["implied"],1-r["implied"])<=Fraction(525,1000) else r["fallback"]
            add(r,"Archived Huber/Ridge confidence, reviewed leader",side,"retrospective setting selection")
    for filename in ["confidence-held.csv.gz","diagnostic-held.csv.gz"]:
        for item in read_rows(inputs/filename):
            if item["population"]!="observed":
                continue
            if filename.startswith("confidence") and (item["market"]!="spread" or item["comparison"]!="Earlier-settled weekly selector"):
                continue
            r=by_key[row_key(item)]
            assert r["settled_native_side"]==item["result"] and r["control_side"]==item["control"]
            if item["comparison"]=="Earlier-settled weekly selector":
                add(r,"Archive confidence, earlier-week NFL selector",item["pick"],"earlier-settled weekly setting selection; reviewed season")
            else:
                add(r,"Inverted totals, "+item["comparison"].lower(),item["side"],"diagnostic direction proposed after 2026 review")
    grid=list(itertools.product((0,28,84),(2,8,24),(.5,1,2)))
    primary=grid.index((84,8,1))
    priority=[primary]+[j for j in range(len(grid)) if j!=primary]
    active=defaultdict(list)
    for r in winner_native:
        r["monday"]=monday(refs[row_key(r)]["official_kickoff_utc"])
        if r["season"]=="2026":
            active[r["monday"]].append(r)
    freezes=[]
    for freeze in sorted(active):
        earlier=[r for r in winner_native if r["monday"]<freeze and clock(r["settlement_utc"])<freeze]
        hist=[r for r in earlier if r["season"]=="2026"]
        chosen=primary if len(hist)<32 else max(priority,key=lambda g:sum(r["monday_grid"][g]==r["settled_native_side"] for r in hist))
        freezes.append(dict(freeze_utc=freeze.isoformat(),earlier_native_winners=len(earlier),earlier_2026_native_winners=len(hist),
                            last_eligible_settlement=max(clock(r["settlement_utc"]) for r in earlier).isoformat(),
                            chosen_setting=chosen,held=len(active[freeze])))
        for row in active[freeze]:
            row["monday_grid"]=[]
            assert freeze<=clock(row["provider_snapshot_utc"])
        for h,shrink,mult in grid:
            mass=defaultdict(float)
            residual=defaultdict(float)
            for row in earlier:
                w=2**(-(freeze-clock(row["settlement_utc"])).total_seconds()/86400/h) if h else 1.
                err=int(row["settled_native_side"]=="YES")-float(row["implied"])
                for team,sign in zip(row["oriented_teams"],(1,-1)):
                    mass[team]+=w
                    residual[team]+=w*err*sign
            for row in active[freeze]:
                yes,no=row["oriented_teams"]
                p=float(row["implied"])
                if p!=.5:
                    p+=(residual[yes]/(mass[yes]+shrink)-residual[no]/(mass[no]+shrink))*mult/2
                side=row["control_side"] if abs(p-.5)<=1e-12 else "YES" if p>.5 else "NO"
                row["monday_grid"].append(side)
        for row in active[freeze]:
            for i,side in enumerate(row["monday_grid"]):
                add(row,"Pacific Monday native winner preset "+str(i),side,"registered sensitivity; previously reviewed season")
            add(row,"Pacific Monday native winner selector",row["monday_grid"][chosen],"prior-settled weeks only; new NFL receiving replay; zero independent issues")
    write_rows(out/"pacific-monday-freezes.csv",freezes)
    bins=defaultdict(list)
    for r in holds:
        subsets=["observed"]
        if r["native_exact"]=="True":subsets.append("exact_native")
        if r["certified"]=="True":subsets.append("marketwide_certified")
        for pop in subsets:bins[(r["season"],r["market"],r["policy"],r["exposure"],pop)].append(r)
    for (season,market,policy,exposure,pop),sub in sorted(bins.items()):
        n=len(sub)
        assert len({row_key(r) for r in sub})==n
        k=sum(r["side"]==r["settled"] for r in sub)
        c=sum(r["kalshi"]==r["settled"] for r in sub)
        a=sum(r["side"]==r["settled"]!=r["kalshi"] for r in sub)
        b=sum(r["kalshi"]==r["settled"]!=r["side"] for r in sub)
        assert a-b==k-c
        lo,hi=wilson(k,n)
        result.append(dict(season=season,market=market,policy=policy,population=pop,exposure=exposure,correct=k,graded=n,
                           kalshi_correct=c,accuracy=round(k/n,6),kalshi_accuracy=round(c/n,6),wilson95_low=lo,wilson95_high=hi,
                           model_only=a,kalshi_only=b,both_correct=k-a,both_wrong=n-(c+a),additional_correct_for_70=max(0,(7*n+9)//10-k)))
    write_rows(out/"scorecards.csv",result)
    write_rows(out/"held-decisions.csv",holds)
    census=read_rows(inputs/"fixtures.csv")
    assert len({r["game_id"] for r in census})==272
    assert {r["game_id"] for r in census if r["fixture_status"]=="COMPLETED"}=={r["game_id"] for r in ledger if r["season"]=="2026"}
    gaps=[]
    for ref in ledger:
        reason=ref["status"]
        if ref["native_marketwide_certified"]=="True" and ref["settled_native_side"] in ("YES","NO"):
            continue
        if reason=="verified native exact grade":
            reason="Exact native pair graded; market-wide maximum unresolved"
        gaps.append({k:ref[k] for k in ("game_id","season","week","market","ticker","provider_snapshot_utc","market_update_utc","cutoff_utc","settlement_utc","provider_raw_sha256","settlement_sha256","provider_search_sha256","native_exact_eligible","native_marketwide_certified")}|{"case":reason,"source_note":ref["reason"]})
    write_rows(out/"coverage-exceptions.csv",gaps)
    late_rows=read_rows(inputs/"late-decisions.csv.gz")
    late_cards=read_rows(inputs/"late-scorecards.csv")
    counts=defaultdict(Counter)
    seen=set()
    for row in late_rows:
        key=row_key(row);r=by_key[key];ref=refs[key]
        assert (row["policy"],key) not in seen
        seen.add((row["policy"],key))
        settled=int(r["settled_native_side"]=="YES");control=int(r["control_side"]=="YES");pick=int(row["prediction"])
        assert settled==int(row["settled_yes"]) and control==int(row["control_yes"])
        assert clock(row["quote_utc"])==clock(ref["provider_snapshot_utc"])
        for pop,on in (("observed",True),("verified exact",ref["native_exact_eligible"]=="True"),("market-wide certified",ref["native_marketwide_certified"]=="True")):
            if on:
                counts[(row["market"],row["policy"],pop)].update(graded=1,correct=int(pick==settled),control_correct=int(control==settled),model_only=int(pick==settled!=control),control_only=int(control==settled!=pick),direct=int(row["direct"]))
    for r in late_cards:
        g=counts[(r["market"],r["policy"],r["population"])]
        for field in ("graded","correct","control_correct","direct","model_only","control_only"):assert g[field]==int(r[field]),r
    late_freezes=read_rows(inputs/"late-freezes.csv")
    for r in late_freezes:assert clock(r["latest_prior_settlement"])<clock(r["freeze_utc"])
    forward=read_rows(inputs/"settled-forward.csv")
    assert len({(r["game_id"],r["market"],r["prior_contract"]) for r in forward})==3 and len(forward)==6
    for r in forward:assert clock(r["original_side_issue_utc"])<clock(r["settlement_utc"])
    receipt=dict(replayed_original=original,paired_inputs=len(pairs),game_markets=len(ledger),completed_fixtures=len({r["game_id"] for r in ledger}),season_2026_fixtures=len(census),
                 season_2026_completed=sum(r["fixture_status"]=="COMPLETED" for r in census),
                 public_inputs={f.name:digest(f.read_bytes()) for f in sorted(inputs.iterdir()) if f.is_file()},
                 monday_native_priors_2025=sum(r["season"]=="2025" for r in winner_native),
                 monday_frozen_windows=len(freezes),monday_presets=len(grid),registered_receiver_results=len(late_cards),
                 registered_receiver_signed_decisions=len(late_rows),registered_receiver_prior_freezes=len(late_freezes),
                 independent_settled_policy_calls=len(forward),independent_distinct_contracts=3,independent_distinct_games=1,
                 independent_exact_native_graded=0,proven_best=None)
    (out/"verification.json").write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,default=Path(__file__).resolve().parent/"audit-inputs")
    p.add_argument("--output",type=Path,default=Path("verified"))
    a=p.parse_args()
    run(a.inputs,a.output)
    print("Signed pairs, cohort counts, weekly locks, and matched controls verified.")
