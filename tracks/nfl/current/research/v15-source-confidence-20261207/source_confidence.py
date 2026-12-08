"""Reprice archived NFL sides according to confidence in the two-sided target market."""
import csv
import gzip
import io
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from menu_consensus import GRADED, interval, read, sha, stamp, write
from saved_weekly_live import original_terms
from weekly_experts import CAPSULE, bound_panel, week_clocks

REGISTRATION = "3200203490fa6f5100ab5b1e00133c54a3a64f3f"
LIMITS = tuple(Fraction(s) for s in ("0.505","0.515","0.525","0.55","0.60","0.65","0.70","0.80","1.00"))
FALLBACKS = ("Fixed Kalshi","Alternate-curve half-market","Weekly probability calibration")
FILES = ("confidence-scores.csv","confidence-settings.csv.gz","confidence-held.csv","confidence-freezes.csv","confidence-receipt.json")


def price_confidence(row):
    yes,no=(1/Fraction(row[k]) for k in ("yes_gross","no_gross"))
    if not (0 < yes <= 1 and 0 < no <= 1 and yes+no >= 1):
        raise ValueError("Invalid paired purchase prices")
    return max(yes,no)/(yes+no)


def panel_index(source, field, value):
    selected={}
    for row in source:
        if row[field] != value:
            continue
        key=(row["game_id"],row["market"],row["ticker"])
        if key in selected:
            raise ValueError("Duplicated fallback prediction")
        selected[key]=row
    return selected


def side_on_contract(row, index):
    item=index[row["game_id"],row["market"],row["ticker"]]
    if item["pick"] not in ("YES","NO") or item["control"]!=row["control_side"]:
        raise ValueError("Fallback side or control differs")
    if stamp(item["quote_utc"])!=stamp(row["provider_snapshot_utc"]) or stamp(item["cutoff_utc"])!=stamp(row["cutoff_utc"]):
        raise ValueError("Fallback references a different quote")
    return item["pick"]=="YES"


def compressed_scores(path, records):
    with path.open("wb") as raw, gzip.GzipFile(filename="",fileobj=raw,mode="wb",mtime=0) as archive:
        with io.TextIOWrapper(archive,encoding="utf-8",newline="") as stream:
            writer=csv.DictWriter(stream,records[0],lineterminator="\n")
            writer.writeheader()
            writer.writerows(records)


def run(public,bundle,out=None):
    public=Path(public)
    out=Path(out) if out is not None else public
    out.mkdir(parents=True,exist_ok=True)
    data=bundle.read("validation-input.json.gz")
    if sha(data)!=CAPSULE:
        raise ValueError("Archived model settings failed their digest check")
    archive=json.loads(gzip.decompress(data))
    terms=original_terms(bundle)
    ledger=read(public/"asof-t15-ledger.csv")
    clocks=week_clocks(ledger)
    alternate=panel_index(read(public/"menu-consensus/alternate-menu-held.csv"),"policy","Preseason scale / Half market")
    stack=panel_index(read(public/"probability-stack/weekly-stack-held.csv"),"penalty","16")
    settings=[];scores=[];held=[];freezes=[];cohorts={}
    for market in ("winner","spread","total"):
        rows=sorted((r for r in ledger if r["season"]=="2026" and r["market"]==market and r["status"] in GRADED),
                    key=lambda r:(stamp(r["cutoff_utc"]),r["game_id"]))
        if len({r["game_id"] for r in rows})!=len(rows) or not rows:
            raise ValueError("Missing or duplicate graded contracts")
        policies=sorted((p for p in archive["policies"][market] if p["category"]!="negative_control" and p["id"].endswith("|ORIGINAL")),key=lambda p:p["id"])
        original=archive["rows"][market]
        votes,control,names,_,_=bound_panel(rows,original,policies,terms)
        look={r["game"]:i for i,r in enumerate(original)}
        bound=[look[r["game_id"]] if r["incumbent_input"]=="registered original votes matched" else -1 for r in rows]
        direct=np.array([[i>=0 and p["direct"][i]=="1" for i in bound] for p in policies],dtype=bool)
        fallback=np.array([control,[side_on_contract(r,alternate) for r in rows],[side_on_contract(r,stack) for r in rows]])
        conf=[price_confidence(r) for r in rows]
        grids=[]; specs=[]
        for method in range(len(FALLBACKS)):
            for limit in LIMITS:
                allowed=np.array([v<=limit for v in conf])
                grids.append(np.where(direct & allowed,votes[1:],fallback[method]))
                specs.extend((FALLBACKS[method],format(float(limit),".3f"),name) for name in names[1:])
        panel=np.concatenate(grids,axis=0)
        truth=np.array([r["settled_native_side"]=="YES" for r in rows])
        label=panel==truth; ctl_ok=control==truth
        disagreement=panel!=control
        weeks=np.array([int(r["week"]) for r in rows])
        matured=[stamp(r["settlement_utc"]) for r in rows]
        selected=control.copy();selected_name={}
        for week in sorted(set(weeks.tolist())):
            lock=clocks[week]
            past=np.array([i for i,t in enumerate(matured) if weeks[i]<week and t<lock],dtype=int)
            active=np.flatnonzero(weeks==week)
            pick=None
            if len(past)>=32:
                totals=np.sum(label[:,past],axis=1)
                tied=np.flatnonzero(totals==totals.max())
                risk=np.sum(disagreement[tied][:,past],axis=1)
                pick=int(tied[np.argmin(risk)])
                selected[active]=panel[pick,active]
            spec=specs[pick] if pick is not None else ("Fixed Kalshi","","Warmup")
            selected_name[week]=spec
            freezes.append(dict(market=market,week=week,freeze_utc=lock.isoformat(),earlier_graded=len(past),
                                latest_prior_settlement_utc=max((matured[i].isoformat() for i in past),default=""),held=len(active),
                                fallback=spec[0],maximum_confidence=spec[1],registered_model=spec[2]))
        for pop in ("observed","certified"):
            ii=np.array([i for i,r in enumerate(rows) if pop=="observed" or r["native_marketwide_certified"]=="True"],dtype=int)
            if not len(ii):
                continue
            eq=label[:,ii];cnt=np.sum(eq,axis=1);kc=int(sum(ctl_ok[ii]));n=len(ii)
            model_only=np.sum(eq & ~ctl_ok[ii],axis=1)
            control_only=np.sum(~eq & ctl_ok[ii],axis=1)
            for j,(base,limit,model) in enumerate(specs):
                settings.append(dict(market=market,population=pop,fallback=base,maximum_confidence=limit,registered_model=model,correct=int(cnt[j]),graded=n,
                                     matched_kalshi_correct=kc,model_only=int(model_only[j]),control_only=int(control_only[j])))
            def summary(j,title,pr):
                base,limit,model=specs[j] if j is not None else ("Selected on earlier weeks","","Weekly choice")
                pairs=[dict(week=int(weeks[k]),model_correct=int(pr[k]==truth[k]),control_correct=int(ctl_ok[k])) for k in ii]
                a=sum(v["model_correct"] for v in pairs)
                lo,hi,dl,dh=interval(pairs)
                scores.append(dict(season=2026,market=market,population=pop,comparison=title,fallback=base,maximum_confidence=limit,registered_model=model,
                                   correct=a,graded=n,matched_kalshi_correct=kc,accuracy=round(a/n,8),model_only=sum(v["model_correct"]>v["control_correct"] for v in pairs),
                                   control_only=sum(v["model_correct"]<v["control_correct"] for v in pairs),additional_correct_for_70=max(0,(7*n+9)//10-a),
                                   wilson_95_low=lo,wilson_95_high=hi,paired_week_95_low=dl,paired_week_95_high=dh,independent_issues=0))
                if title=="Best in fallback and threshold":
                    return
                for k in ii:
                    r=rows[k]
                    policy=selected_name[int(weeks[k])] if j is None else specs[j]
                    held.append(dict(game_id=r["game_id"],market=market,population=pop,comparison=title,week=int(weeks[k]),fallback=policy[0],
                                     maximum_confidence=policy[1],registered_model=policy[2],ticker=r["ticker"],market_confidence=str(conf[k]),quote_utc=r["provider_snapshot_utc"],
                                     cutoff_utc=r["cutoff_utc"],freeze_utc=clocks[int(weeks[k])].isoformat(),pick="YES" if pr[k] else "NO",
                                     control=r["control_side"],result=r["settled_native_side"],settlement_utc=r["settlement_utc"]))
            size=len(policies)
            for offset in range(0,len(specs),size):
                j=offset+int(np.argmax(cnt[offset:offset+size]))
                summary(j,"Best in fallback and threshold",panel[j])
            best=int(np.argmax(cnt));summary(best,"Best retrospective setting",panel[best]);summary(None,"Earlier-settled weekly selector",selected)
            patterns=np.packbits(panel[:,ii],axis=1)
            unique,idx=np.unique(patterns,axis=0,return_index=True)
            cohorts[market+"/"+pop]=dict(graded=n,settings=len(specs),unique_held_pick_vectors=len(unique),settings_meeting_70=int(sum(cnt*10>=7*n)),
                                         distinct_vectors_meeting_70=int(sum(cnt[idx]*10>=7*n)),best_correct=int(cnt[best]),weekly_correct=int(sum(selected[ii]==truth[ii])),control_correct=kc)
    write(out/FILES[0],scores);compressed_scores(out/FILES[1],settings);write(out/FILES[2],held);write(out/FILES[3],freezes)
    receipt=dict(registration=REGISTRATION,cohorts=cohorts,setting_scorecards=len(settings),summary_scorecards=len(scores),scorecards=len(settings)+len(scores),
                 weekly_freezes=len(freezes),held_rows=len(held),policies=sum(v["settings"] for k,v in cohorts.items() if k.endswith("/observed")),fits=0,
                 archive_sha256=CAPSULE,outputs={n:sha((out/n).read_bytes()) for n in FILES[:-1]},exposure="Fixed-policy comparison is selection-exposed. Weekly selector is held chronologically. No independent issue from this study.")
    (out/FILES[4]).write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    return receipt
