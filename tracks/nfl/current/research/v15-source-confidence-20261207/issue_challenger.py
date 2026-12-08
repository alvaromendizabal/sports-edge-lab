"""Issue the frozen team-residual challenger from already paired, saved pregame quotes."""
import argparse
import ast
import csv
import gzip
import json
import re
import sys
import zipfile
from collections import defaultdict
from datetime import datetime,timezone,timedelta
from fractions import Fraction
from pathlib import Path

def produce(args):
    sys.path[:0]=[str(Path(__file__).resolve().parent),str(args.owner.resolve())]
    from menu_consensus import GRADED, read, quote, stamp, sha, write
    from team_residual import GRID, PRIMARY, REGISTRATION, oriented_terms
    class Bundle:
        def read(self,name):return archive.read("data/"+name)
    with zipfile.ZipFile(args.owner) as archive:
        terms=oriented_terms(Bundle(),args.public)
    ledger=read(args.public/"asof-t15-ledger.csv")
    held=list(csv.DictReader(gzip.open(args.results/"team-residual-held.csv.gz","rt")))
    issue=datetime.now(timezone.utc)
    verified_at=stamp(args.freeze) if args.freeze else issue
    if verified_at>issue:
        raise ValueError("Freeze cannot be in the future")
    current=json.loads(args.offers.read_text())
    latest={(r["game_id"],r["market"]):r for r in json.loads(args.board.read_text())}
    old={(r["game_id"],r["market"]):r for r in read(args.public/"fresh-future-previews.csv")}
    all_opts={};saved={};records=[]
    for row in current:
        key=(row["game_id"],row["market"])
        if key in saved:raise ValueError("Duplicate board contract")
        board=latest[key]
        if not board["saved_pick"]:raise ValueError("Official card lacks a saved pick")
        selected=row if row.get("ticker") else old[key]
        if selected["ticker"]!=board["ticker"] or stamp(selected["quote_observed_utc"])!=stamp(board["saved_quote_utc"]):
            raise ValueError("Selected pair differs from published card "+str(key))
        saved[key]=(row,board,selected)
    for (game,market),(offer,board,row) in saved.items():
        year,week,away,home=game.split("_")
        week=int(week)
        if year!="2026" or stamp(board["start"])<=issue or stamp(row["quote_observed_utc"])>issue:raise ValueError("Fixture/time invalid")
        if (week,market) not in all_opts:
            prior=[r for r in ledger if r["status"] in GRADED and r["market"]==market and stamp(r["settlement_utc"])<verified_at and (r["season"]=="2025" or (r["season"]=="2026" and int(r["week"])<week))]
            counts=defaultdict(int)
            for h in held:
                j=int(h["setting"])
                if h["market"]==market and int(h["week"])<week and stamp(h["settlement_utc"])<verified_at and j<len(GRID):
                    counts[j]+=int(h["side"]==h["result"])
            n=sum(r["season"]=="2026" for r in prior)
            j=max([PRIMARY]+[k for k in range(len(GRID)) if k!=PRIMARY],key=counts.__getitem__) if n>=32 else PRIMARY
            half,shrink,mult=GRID[j];res=defaultdict(float);mass=defaultdict(float);sign=1 if market=="total" else -1
            for h in prior:
                teams=terms.get((h["game_id"],h["market"],h["ticker"]))
                if teams is None:continue
                p=float(quote(*(1/Fraction(h[k]) for k in ("yes_gross","no_gross"))))
                delta=(int(h["settled_native_side"]=="YES")-p)
                age=(verified_at-stamp(h["settlement_utc"])).total_seconds()/86400
                w=2**(-age/half) if half else 1.
                for team,sgn in zip(teams,(1,sign)):
                    res[team]+=w*sgn*delta
                    mass[team]+=w
            all_opts[week,market]=(j,{t:res[t]/(mass[t]+shrink) for t in mass},len(prior),n,max(r["settlement_utc"] for r in prior))
        j,adjust,past,n,last=all_opts[week,market]
        yes,no=row["yes_label"],row["no_label"]
        if market=="total":
            assert yes.startswith("Over ") and no.startswith("Under ")
            a,b,sign=away,home,1
        else:
            a,b,sign=yes.split()[0],no.split()[0],-1
            assert {a,b}=={away,home}
        p=float(quote(row["yes_ask_usd"],row["no_ask_usd"]))
        prob=p if p==.5 else min(1.,max(0.,p+GRID[j][2]*(adjust.get(a,0.)+sign*adjust.get(b,0.))/2))
        side=(prob>.5) if abs(prob-.5)>1e-12 else (p>.5)
        hashes=row.get("catalog_sha256")
        if isinstance(hashes,str):hashes=ast.literal_eval(hashes)
        if not hashes or any(not re.fullmatch("[0-9a-f]{64}",h) for h in hashes):raise ValueError("Invalid quote commitment")
        records.append(dict(game_id=game,week=week,market=market,ticker=row["ticker"],kickoff_utc=board["start"],quote_utc=row["quote_observed_utc"],
                            original_board_issue_utc=board["saved_issue_utc"],policy_freeze_utc=verified_at.isoformat(),challenger_issue_utc=issue.isoformat(),
                            pair_source=("Current paid Kalshi pair" if row is offer else "Retained verified pair"),pair_source_sha256="|".join(hashes),
                            yes_label=yes,no_label=no,yes_ask=row["yes_ask_usd"],no_ask=row["no_ask_usd"],selected_setting=j,prior_grades_2026=n,
                            prior_grades_all=past,latest_prior_settlement_utc=last,p_yes=round(prob,12),pick=(yes if side else no),side="YES" if side else "NO",
                            fixed_control=yes if p>.5 else no,grade_status="Pending settlement and historical contract match"))
    args.out.mkdir(exist_ok=True,parents=True)
    records.sort(key=lambda r:(r["kickoff_utc"],r["game_id"],("winner","spread","total").index(r["market"])))
    write(args.out/"week14-challenger-issues.csv",records)
    receipt=dict(registration=REGISTRATION,week14_original_issue_utc=issue.isoformat(),frozen_at=verified_at.isoformat(),pregame_issues=len(records),
                 distinct_games=len({r["game_id"] for r in records}),graded=0,pairs_current=sum(r["pair_source"].startswith("Current") for r in records),
                 sha256=sha((args.out/"week14-challenger-issues.csv").read_bytes()),training_end_by_market={m:{"chosen":j,"settings":GRID[j],"earlier_2026":n,"last_settlement_utc":last}
                   for (week,m),(j,_,past,n,last) in all_opts.items()})
    (args.out/"week14-issue-receipt.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    return receipt
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("owner","public","results","offers","board","out"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--freeze")
    print(json.dumps(produce(p.parse_args()),indent=2))
