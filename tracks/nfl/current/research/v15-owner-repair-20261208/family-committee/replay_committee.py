"""Replay registered family votes on signed held NFL contract decisions. Stdlib only."""
import argparse
import csv
import gzip
import hashlib
import json
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path

TAPE_HASH = "4032649a66afcbb90a24841218dec8ef80aa26be9eaeae38be083ccb25d7b078"
REGISTRATION_HASH = "c9c786f52e754f74e13d7f18d1cfcd612f9552f09d47288bd7d4a5faf28f7271"
RULES = ("family_majority", "family_top_three_each", "three_leading_families", "two_thirds_override")

def utc(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def vote(sides, control):
    total = sum(sides)
    return control if 2 * total == len(sides) else int(2 * total > len(sides))

def read_checked(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 mismatch at {path}")
    return data

def write_csv(path, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def wilson(k,n):
    z=1.959963984540054
    center=(k/n+z*z/(2*n))/(1+z*z/n)
    width=z*math.sqrt((k/n*(1-k/n)+z*z/(4*n))/n)/(1+z*z/n)
    return [round(100*x,2) for x in (center-width,center+width)]

def freeze(candidates, contracts, week, lock, outcomes):
    prior=[i for i,r in enumerate(contracts) if r["week"]<week and utc(r["settled"])<lock]
    if len(prior)<32:
        return prior,{},[]
    groups=defaultdict(list)
    for name,sides in candidates.items():
        family=name.split(":",1)[0]
        signature="".join(sides[i] for i in prior)
        correct=sum(int(sides[i])==outcomes[i] for i in prior)
        groups[family].append((-correct,name,signature))
    selected={}
    family_scores=[]
    for family,entries in sorted(groups.items()):
        unique=set()
        selected[family]=[]
        for neg_correct,name,signature in sorted(entries):
            if signature in unique:
                continue
            if not selected[family]:
                family_scores.append((neg_correct,family))
            selected[family].append(name)
            unique.add(signature)
            if len(unique)==3:
                break
    return prior,selected,[family for _,family in sorted(family_scores)[:3]]

def predict(i,row,candidates,selected,leading):
    control=row["control"]
    base=row["incumbent"]
    if not selected:
        return dict.fromkeys(RULES,base)
    reps={family:int(candidates[names[0]][i]) for family,names in selected.items()}
    within=[vote([int(candidates[name][i]) for name in names],control) for names in selected.values()]
    opposed=sum(v!=base for v in reps.values())
    values=(vote(list(reps.values()),control),vote(within,control),
            vote([reps[family] for family in leading],control),
            1-base if 3*opposed>=2*len(reps) else base)
    return dict(zip(RULES,values))

def replay(root,output):
    read_checked(root/"registration.json",REGISTRATION_HASH)
    tape=json.loads(gzip.decompress(read_checked(root/"family-tape.json.gz",TAPE_HASH)))
    locks={}
    for market in tape.values():
        for row in market["contracts"]:
            week=row["week"]
            locks[week]=min(locks.get(week,utc(row["cutoff"])),utc(row["cutoff"]))
    decisions=[]
    freezes=[]
    invariance_checks=0
    for market,bundle in sorted(tape.items()):
        contracts=bundle["contracts"]
        candidates=bundle["candidates"]
        if len(candidates)!=119 or any(len(sides)!=len(contracts) or set(sides)-set("01") for sides in candidates.values()):
            raise ValueError(f"Invalid candidate shapes in {market}")
        outcomes=[r["actual"] for r in contracts]
        for week,lock in sorted(locks.items()):
            args=(candidates,contracts,week,lock)
            prior,selected,leading=freeze(*args,outcomes)
            reversed_held=[1-r["actual"] if r["week"]==week else r["actual"] for r in contracts]
            if freeze(*args,reversed_held)!=(prior,selected,leading):
                raise ValueError("Held outcomes influenced weekly freeze")
            freezes.append(dict(market=market,week=week,freeze=lock.isoformat(),prior_settled=len(prior),
                                latest_prior_settlement=max((utc(contracts[i]["settled"]) for i in prior),default=None),
                                family_settings=json.dumps(selected,sort_keys=True),leading_families=json.dumps(leading)))
            for i,row in enumerate(contracts):
                if row["week"]!=week:
                    continue
                sides=predict(i,row,candidates,selected,leading)
                flipped=dict(row,actual=1-row["actual"])
                if predict(i,flipped,candidates,selected,leading)!=sides:
                    raise ValueError("Held outcome influenced decision")
                invariance_checks+=len(sides)
                for rule,side in sides.items():
                    decisions.append(dict(**row,rule=rule,pick=side,weekly_freeze=lock.isoformat()))
    scores=[]
    for rule in RULES:
        for market in sorted(tape):
            for population in ("observed","exact","certified"):
                rows=[r for r in decisions if r["rule"]==rule and r["market"]==market and
                      (population=="observed" or r[population])]
                correct=sum(r["pick"]==r["actual"] for r in rows)
                control=sum(r["control"]==r["actual"] for r in rows)
                incumbent=sum(r["incumbent"]==r["actual"] for r in rows)
                wins=sum(r["pick"]==r["actual"]!=r["control"] for r in rows)
                losses=sum(r["control"]==r["actual"]!=r["pick"] for r in rows)
                n=len(rows)
                lo,hi=wilson(correct,n)
                scores.append(dict(rule=rule,market=market,population=population,correct=correct,graded=n,
                                   accuracy_pct=round(100*correct/n,2),control_correct=control,
                                   incumbent_correct=incumbent,gains_vs_control=wins,losses_vs_control=losses,
                                   wilson_low_pct=lo,wilson_high_pct=hi,additional_correct_for_70=max(0,(7*n+9)//10-correct)))
    output.mkdir(parents=True,exist_ok=True)
    write_csv(output/"scores.csv",scores)
    write_csv(output/"weekly-freezes.csv",freezes)
    write_csv(output/"held-decisions.csv",decisions)
    report=dict(registration_sha256=REGISTRATION_HASH,tape_sha256=TAPE_HASH,weekly_freezes=len(freezes),
                decisions=len(decisions),outcome_reversal_checks=invariance_checks,
                earlier_week_minimum=32,independent_prospective_issues=0,proven_best=False)
    (output/"qualification.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,sort_keys=True))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--input",type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    replay(args.input,args.output)
