"""Evaluate the reviewed winner on the latest pre-cutoff authorized ticket of either design."""
import argparse
import csv
from datetime import datetime
from fractions import Fraction
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

def clock(text):
    return datetime.fromisoformat(text.replace("Z","+00:00"))

def rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode())))

def main(args):
    sys.path.insert(0,str(args.owner))
    from reviewed_projections import winner_prob, winner_state, Data
    from menu_consensus import quote, GRADED
    from team_residual import oriented_terms
    from weekly_experts import week_clocks
    candidates = rows((args.out/"historical-paid-closer-tickets.csv").read_bytes())
    additional={r["game_id"]:r for r in candidates}
    signed=json.loads(args.signed.read_bytes())["dallas_seattle"][0]
    assert signed["native_terms_matched"] and not signed["exact"]
    with ZipFile(args.checkpoint) as production, ZipFile(args.owner) as owner:
        ledger=rows(production.read("public/asof-t15-ledger.csv"))
        archived=rows(gzip.decompress(production.read("public/team-residual/team-residual-held.csv.gz")))
        with TemporaryDirectory() as tmp:
            folder=Path(tmp)
            for name in ("asof-t15-ledger.csv", "season-targets.csv"):
                (folder/name).write_bytes(production.read("public/"+name))
            sides=oriented_terms(Data(owner),folder)
    training=[r for r in ledger if r["market"]=="winner" and r["status"] in GRADED and r["season"] in ("2025","2026")]
    locks=week_clocks(ledger)
    state={w:winner_state(training,sides,w,t) for w,t in locks.items()}
    held={r["game_id"]:r for r in archived if r["market"]=="winner" and r["setting"]=="1"}
    result=[]
    for r in sorted(ledger,key=lambda x:(x['cutoff_utc'],x['game_id'])):
        if r["market"]!="winner" or r["season"]!="2026" or r["game_id"].split("_")[1]=="PRE":
            continue
        g=r["game_id"]
        w=int(r["week"])
        tm=[*g.split("_")[-2:]]
        native=r["ticker"]
        ref=held.get(g)
        orientation=sides.get((g,"winner",native))
        p=quote(1/Fraction(r["yes_gross"]),1/Fraction(r["no_gross"]))
        x=winner_prob(state[w][0],*orientation,p) if orientation else float(p)
        if ref:
            assert abs(x-float(ref["p_yes"]))<1e-10
            assert ref["side"]==("YES" if x>.5 else r["control_side"] if x==.5 else "NO")
        dt=r["provider_snapshot_utc"]
        actual=[native,native]
        purchases=["YES","NO"]
        prices=[r["yes_gross"],r["no_gross"]]
        if orientation is None:
            assert ref is None or ref["signed_terms"]=="False"
            # The signed fixture-level native winner ticker identifies its named YES team.
            home_or_away=native.rsplit("-",1)[-1]
            assert home_or_away in tm
            orientation=home_or_away,next(team for team in tm if team!=home_or_away)
        extra=additional.get(g)
        choose_extra=bool(extra and clock(extra["additional_quote_utc"])>clock(dt))
        truth=r["settled_native_side"]
        
        observed_source=r["source_sha256"] if "source_sha256" in r else r["provider_raw_sha256"]
        model_src=r.get("original_model_issue_utc","")
        side_src=r.get("original_side_issue_utc","")
        receipt=r["receipt_received_utc"]
        if choose_extra:
            assert g=="2026_13_DAL_SEA" and signed["team_proof"]["source_sha256"]==extra["source_sha256"]
            dt=extra["additional_quote_utc"]
            actual=extra["ticker"].split(" & ")
            purchases=["YES","YES"]
            prices=[extra["first_gross"],extra["second_gross"]]
            orientation=tuple(tm)
            observed_source=extra["source_sha256"]
            p=quote(1/Fraction(prices[0]),1/Fraction(prices[1]))
            x=winner_prob(state[w][0],*orientation,p)
            truth="YES" if int(signed["away_score"])>int(signed["home_score"]) else "NO"
            model_src=side_src=""
            receipt=extra["source_received_utc"]
        control=0 if Fraction(prices[0])<Fraction(prices[1]) else 1
        decision=0 if x>.5 else 1 if x<.5 else control
        cutoff=r["cutoff_utc"]
        gap=(clock(cutoff)-clock(dt)).total_seconds()
        assert gap>=0 and all(clock(prior["settlement_utc"])<locks[w] for prior in state[w][1])
        result.append(dict(game_id=g,week=w,cutoff_utc=cutoff,kalshi_quote_utc=dt,quote_lag_seconds=int(gap),
                           exact=gap==0,policy="Team residual / Sensitivity / 0 / 2 / 1.0",
                           ticket_design="Two team YES offers" if choose_extra else "One native YES/NO ticket",
                           ticker=" & ".join(actual) if choose_extra else native,first_label=orientation[0],
                           second_label=orientation[1],first_gross=prices[0],second_gross=prices[1],
                           model_pick=orientation[decision],control_pick=orientation[control],model_p_first=x,
                           model_buy_ticker=actual[decision],model_buy_side=purchases[decision],
                           control_buy_ticker=actual[control],control_buy_side=purchases[control],
                           settlement=truth,model_correct=(decision==(0 if truth=="YES" else 1)) if truth!="TIE" else "",
                           control_correct=(control==(0 if truth=="YES" else 1)) if truth!="TIE" else "",
                           weekly_freeze_utc=locks[w].isoformat(),
                           latest_donor_settlement=max((prior["settlement_utc"] for prior in state[w][1]),key=clock,default=""),
                           source_received_utc=receipt,source_sha256=observed_source,
                           original_source_model_issue_utc=model_src,original_source_side_issue_utc=side_src,
                           reviewed_model_issue_utc="",
                           validation="Retrospective held-week"))
    assert len(result)==len({r['game_id'] for r in result})==193
    path=args.out/"latest-by-target-winners-193.csv"
    with path.open("w",newline="") as out:
        writer=csv.DictWriter(out,result[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    receipt=dict(registered_policy="Team residual / Sensitivity / 0 / 2 / 1.0",held_native_replays=len(held),
                 fixtures=len(result),binary_graded=sum(x['model_correct']!="" for x in result),
                 model_correct=sum(x['model_correct']==True for x in result),
                 control_correct=sum(x['control_correct']==True for x in result),
                 exact_market_snapshots=sum(x['exact'] for x in result),
                 replaced_native_with_closer_two_team=sum(x['ticket_design']=="Two team YES offers" for x in result),
                 independent_new_issues=0,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    (args.out/"latest-by-target-winners-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print(receipt)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for n in ("owner","checkpoint","out","signed"):
        p.add_argument("--"+n,type=Path,required=True)
    main(p.parse_args())
