"""Evaluate the previously registered NCAA earlier quote and four-tournament-game policies."""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from math import ceil,sqrt
from pathlib import Path

MARKETS=("winner","spread","total")
REG="ff66c3481faf191b54fdb635784260fde5a48ad8"
GRADED={"verified native exact grade","verified native earlier grade","provider-observed matched grade"}
def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))
def iso(s):
    return datetime.fromisoformat(s.replace("Z","+00:00"))
def frac_labels(r):
    labels=[]
    for field in ("yes_label","no_label"):
        parts=r[field].lower().split()
        labels.append((parts[0],Fraction(parts[1])) if len(parts)==2 else tuple(parts))
    return labels
def hsh(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def write(path,rows):
    with path.open("w",newline="") as f:
        writer=csv.DictWriter(f,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
def evaluate(root,out):
    base=root/"public";out.mkdir(parents=True,exist_ok=True)
    led=base/"asof-t15-ledger.csv";paid=base/"odds-api-historical-ledger.csv";termsfile=base/"season-targets.csv"
    all_grades=read(led)
    actual=[r for r in all_grades if r["season"]=="2026" and r["status"] in GRADED]
    historic=defaultdict(list)
    for r in read(paid):
        if str(r["season"])=="2026" and r["status"]=="provider-observed matched grade":
            historic[r["game_id"],r["market"],r["ticker"]].append(r)
    terms={(r["game_id"],r["market"],r["ticker"]):r for r in read(termsfile) if r["yes_label"] and r["no_label"]}
    fixtures={r["game_id"]:r for r in json.loads((root/"schedule-refresh.json").read_bytes())["fixture_rows"] if str(r["season"])=="2026"}
    playoff_prior={}
    playoff_count=defaultdict(int)
    for fixture in sorted((g for g in fixtures.values() if g["status"]=="COMPLETED" and g["scheduled_start_utc"]),key=lambda x:x["scheduled_start_utc"]):
        name=fixture["game_id"]
        if fixture["season_type"]=="REG":
            playoff_prior[name]=0
        else:
            playoff_prior[name]=min(playoff_count[fixture["home"]],playoff_count[fixture["away"]])
            if fixture["status"]=="COMPLETED":
                playoff_count[fixture["home"]]+=1
                playoff_count[fixture["away"]]+=1
    pools=defaultdict(list);local_rows=[]
    for r in actual:
        key=r["game_id"],r["market"],r["ticker"];target=r if r["yes_label"] and r["no_label"] else terms[key]
        control=r["control_side"]=="YES";actual_yes=r["settled_native_side"]=="YES"
        assert control==(Fraction(r["yes_gross"])<Fraction(r["no_gross"]))
        earlier=[]
        cut=iso(r["cutoff_utc"]);exact=r["native_exact_eligible"]=="True" and iso(r["provider_snapshot_utc"])==cut
        for cand in historic[key]:
            if not exact or not cand["provider_snapshot_utc"] or not cand["market_update_utc"]:continue
            quote,snapshot=iso(cand["market_update_utc"]),iso(cand["provider_snapshot_utc"])
            if not (quote<=snapshot<cut and (cut-quote).total_seconds()<=300):continue
            if frac_labels(cand)!=frac_labels(target):continue
            assert iso(cand["cutoff_utc"])==cut and iso(cand["official_kickoff_utc"])==iso(r["official_kickoff_utc"])
            assert cand["settlement_sha256"]==r["settlement_sha256"] and cand["settled_native_side"]==r["settled_native_side"] and iso(cand["settlement_utc"])==iso(r["settlement_utc"])
            assert len(cand["provider_raw_sha256"])==len(r["settlement_sha256"])==64 and cand["yes_gross"] and cand["no_gross"]
            side=Fraction(cand["yes_gross"])<Fraction(cand["no_gross"])
            earlier.append((snapshot,quote,side))
        earlier.sort(reverse=True)
        if len(earlier)>1 and earlier[0][:2]==earlier[1][:2]:
            assert earlier[0][2]==earlier[1][2]
        assert playoff_prior[r["game_id"]]<4, "The four-game requirement is met; a verified playoff score forecast is required."
        for rule,side,direct in (("Earlier five-minute quote",earlier[0][2] if earlier else control,bool(earlier)),("Four earlier playoff games",control,False)):
            item=dict(week=r["week"],fixture=r["game_id"],market=key[1],ticker=key[2],rule=rule,direct=int(direct),exact=int(exact),cert=int(r["native_marketwide_certified"]=="True"),side=int(side),control=int(control),truth=int(actual_yes),
                      earlier_quote_utc=earlier[0][1].isoformat() if direct else "",earlier_snapshot_utc=earlier[0][0].isoformat() if direct else "",cutoff_utc=r["cutoff_utc"])
            local_rows.append(item)
            for pop,keep in [("observed",True),("exact native",exact),("certified",r["native_marketwide_certified"]=="True")]:
                if keep:pools[rule,key[1],pop].append(item)
    scores=[]
    for (rule,market,pop),rows in sorted(pools.items()):
        n=len(rows);a=sum(r["side"]==r["truth"] for r in rows);b=sum(r["control"]==r["truth"] for r in rows);d=sum(r["direct"] for r in rows)
        p=a/n;z=1.95996398454;mid=(p+z*z/(2*n))/(1+z*z/n);half=z*sqrt((p*(1-p)+z*z/(4*n))/n)/(1+z*z/n)
        scores.append(dict(season=2026,rule=rule,market=market,population=pop,correct=a,graded=n,control_correct=b,direct=d,fallback=n-d,model_only=sum(r["side"]==r["truth"]!=r["control"] for r in rows),
                           control_only=sum(r["control"]==r["truth"]!=r["side"] for r in rows),wilson_low=round(mid-half,8),wilson_high=round(mid+half,8),more_correct_for_70=max(0,ceil(7*n/10)-a),independent_graded=0))
    write(out/"ncaa-return-scorecards.csv",scores);write(out/"ncaa-private-decisions.csv",local_rows)
    report=dict(registration=REG,scorecards=len(scores),audited_calls=len(local_rows),graded_contracts=len(actual),independent_graded=0,
                input_sha256={str(p.name):hsh(p) for p in (led,paid,termsfile,root/"schedule-refresh.json")},scorecards_sha256=hsh(out/"ncaa-return-scorecards.csv"),decisions_sha256=hsh(out/"ncaa-private-decisions.csv"))
    (out/"ncaa-return-receipt.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    return scores
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--return-root",type=Path,required=True);parser.add_argument("--output",type=Path,required=True);args=parser.parse_args()
    scores=evaluate(args.return_root,args.output)
    for r in scores:
        if r["population"]=="observed":print(r["rule"],r["market"],r["correct"],r["graded"],r["control_correct"],r["direct"],r["model_only"],r["control_only"])
