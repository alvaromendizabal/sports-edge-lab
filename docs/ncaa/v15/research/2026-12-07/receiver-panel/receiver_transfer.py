"""Evaluate registered NCAA receivers on frozen native spread and total targets."""
import argparse
import collections
import csv
import datetime as dt
from fractions import Fraction
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
from zoneinfo import ZoneInfo

MARKET = "T15_shorter_native"
SAVED = "timely_saved_points"
SCORE = "earlier_date_score_shrink5"
RESIDUAL = "frozen_residual_distribution"
WEEK_POLICIES = (MARKET, SAVED, SCORE, RESIDUAL)
POOL = ("deployed_mix_calibrated", "equal_mix_calibrated", "component_1_calibrated", "component_2_calibrated")
US = ZoneInfo("America/Los_Angeles")
METHODS = ("weekly_four_choice", "earlier_disagreement_route", "four_family_majority", "brier_pool_expanding", "brier_pool_past42", "transport_all", "transport_nearest160")

def moment(s):
    return dt.datetime.fromisoformat(s.replace("Z","+00:00")) if s else None

def read_csv(path):
    with (gzip.open if path.suffix==".gz" else open)(path,"rt",newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows):
    buf=io.StringIO(newline="")
    cols=list(dict.fromkeys(k for row in rows for k in row))
    w=csv.DictWriter(buf,fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
    raw=buf.getvalue().encode()
    path.write_bytes(gzip.compress(raw,mtime=0) if path.suffix==".gz" else raw)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def monday(t):
    day=t.astimezone(US).date()
    return dt.datetime.combine(day-dt.timedelta(days=day.weekday()),dt.time(0),US)

def wilson(c,n):
    if not n:return [None,None]
    z=1.959963985;p=c/n;d=1+z*z/n
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    center=(p+z*z/(2*n))/d
    return [round(center-h,6),round(center+h,6)]

def target_key(r,level):
    return (r["market"],r[level],r["game_id"],r["ticker"],r["cutoff"])

def load_rows(a,lg):
    base=a.exact/lg/"exact-regrade"
    fixture={r["game_id"]:r for r in read_csv(base/"fixtures.csv.gz")}
    settle=collections.defaultdict(set)
    sp=a.settlements/(lg+"-settlements.csv.gz")
    for r in read_csv(sp):
        if len(r["response_sha256"])==64 and r["native_result"] in ("YES","NO"):
            settle[r["ticker"],r["native_result"]].add(moment(r["settled_at"]))
    mp=a.components/lg/"model_history_rows.csv.gz"
    probs=collections.defaultdict(dict)
    for r in read_csv(mp):
        if r["policy"] not in POOL or r["market"] not in ("spread","total") or r["route"]!="direct" or not r["p_home_or_native_yes"]:
            continue
        cut=moment(r["cutoff"])
        if all(r[c] and moment(r[c])<=cut for c in ("saved_points_at","distribution_available_at")):
            probs[target_key(r,"evidence")][r["policy"]]=float(r["p_home_or_native_yes"])
    policies=collections.defaultdict(dict)
    for r in read_csv(base/"validation_rows.csv.gz"):
        if r["market"] in ("spread","total") and r["policy"] in WEEK_POLICIES:
            k=target_key(r,"coverage")
            assert r["policy"] not in policies[k]
            policies[k][r["policy"]]=r
    groups=collections.defaultdict(list)
    for (market,level,gid,ticker,cut_s),pol in policies.items():
        raw=pol[MARKET]
        actual,ctl=raw["actual"],raw["pick"]
        if actual not in ("YES","NO") or ctl not in ("YES","NO"):
            continue
        cut=moment(cut_s); f=fixture[gid]
        assert all(x["actual"]==actual and x["control"]==ctl for x in pol.values())
        flags={};sides={}
        for name in WEEK_POLICIES:
            r=pol.get(name,{})
            side=r.get("pick")
            if name in (SAVED,RESIDUAL):
                good=bool(r.get("issue_at") and moment(r["issue_at"])<=cut)
                if name==RESIDUAL:good=good and bool(r.get("distribution_available_at") and moment(r["distribution_available_at"])<=cut)
                if not good:side=None
            sides[name]=side if side in ("YES","NO") else None
            flags[name]=bool(sides[name] and (name==MARKET or r.get("route")=="direct"))
        times=settle[ticker,actual]
        settled=next(iter(times)) if len(times)==1 else None
        if settled is not None and settled<=cut:settled=None
        piv=None;error=None;slope=None;k=None
        src=f.get("original_points_issue_at");feat=f.get("latest_issue_feature_at")
        if src and feat and moment(src)<=cut and moment(feat)<=cut and f.get("point_forecast_timing")=="original pregame" and f.get(market+"_ticker")==ticker and f.get(market+"_threshold") and f.get("predicted_home_margin") and f.get("predicted_total"):
            h,a_score=float(f["home_final"]),float(f["away_final"])
            piv=(float(f["predicted_home_margin"]),float(f["predicted_total"]))
            error=(h-a_score)-piv[0] if market=="spread" else h+a_score-piv[1]
            if market=="spread":
                which=f[market+"_yes_team"]
                slope=1 if which==f["home"] else -1 if which==f["away"] else None
                k=-float(Fraction(f["spread_yes_handicap"])) if slope and f.get("spread_yes_handicap") else None
            else:
                slope=1 if f[market+"_yes_team"].lower()=="over" else None
                k=float(Fraction(f["total_threshold"])) if slope else None
        p=probs.get((market,level,gid,ticker,cut_s),{})
        groups[market,level].append(dict(gid=gid,ticker=ticker,cut=cut,settled=settled,actual=actual,ctl=ctl,sides=sides,direct=flags,p=p,pivot=piv,error=error,slope=slope,line=k,issue=src if piv else None))
    return groups, dict(components=digest(mp),native_rows=digest(base/"validation_rows.csv.gz"),native_fixture_ledger=digest(base/"fixtures.csv.gz"),settlement_receipts=digest(sp))

def evaluate(a,lg):
    groups,source=load_rows(a,lg)
    decisions=[];cards=[];weeks=[]
    for (market,level),group in sorted(groups.items()):
        for freeze in sorted({monday(r["cut"]) for r in group}):
            hist=[r for r in group if r["settled"] and r["settled"]<freeze and r["cut"]<freeze]
            scores=[sum((r["sides"][s] or r["ctl"])==r["actual"] for r in hist) for s in WEEK_POLICIES]
            weekly=WEEK_POLICIES[scores.index(max(scores))] if len(hist)>=20 else MARKET
            dis=[r for r in hist if (r["sides"][SAVED] or r["ctl"])!=(r["sides"][SCORE] or r["ctl"])]
            dsave=sum((r["sides"][SAVED] or r["ctl"])==r["actual"] for r in dis)
            chosen=SAVED if dsave>len(dis)-dsave else SCORE if dsave<len(dis)-dsave else MARKET
            if len(dis)<5:chosen=MARKET
            residuals=[r for r in hist if r["error"] is not None]
            past42=[r for r in hist if r["settled"]>=freeze-dt.timedelta(days=42)]
            weeks.append(dict(league=lg,market=market,evidence=level,freeze=freeze.isoformat(),past_settled=len(hist),earlier_disagreements=len(dis),weekly_choice=weekly,disagreement_choice=chosen,earlier_transport_errors=len(residuals)))
            for r in group:
                if monday(r["cut"])!=freeze:continue
                ctl=r["ctl"];sides=r["sides"]
                opts={m:(ctl,False,"native fallback") for m in METHODS}
                s=sides[weekly]
                opts["weekly_four_choice"]=(s or ctl,weekly!=MARKET and r["direct"][weekly],weekly)
                s1=sides[SAVED] or ctl;s2=sides[SCORE] or ctl
                if s1==s2:opts["earlier_disagreement_route"]=(s1,bool(r["direct"][SAVED] or r["direct"][SCORE]),"agreement")
                elif chosen!=MARKET:opts["earlier_disagreement_route"]=(sides[chosen] or ctl,r["direct"][chosen],chosen)
                if all(sides.values()) and all(r["direct"].values()):
                    n=sum(x=="YES" for x in sides.values())
                    if n!=2:opts["four_family_majority"]=("YES" if n>2 else "NO",True,"four-family majority")
                for name,sample in (("brier_pool_expanding",hist),("brier_pool_past42",past42)):
                    available=tuple(c for c in POOL if c in r["p"])
                    common=[z for z in sample if available and all(c in z["p"] for c in available)]
                    if len(common)<5 or len(available)<2:continue
                    mixed=[];weights=[];seen=set()
                    for c in available:
                        v=tuple(z["p"][c] for z in common)
                        if v in seen:continue
                        seen.add(v)
                        loss=statistics.mean((z["p"][c]-(z["actual"]=="YES"))**2 for z in common)
                        w=1/(loss+.01);mixed.append(w*r["p"][c]);weights.append(w)
                    if len(mixed)>=2:
                        prob=sum(mixed)/sum(weights)
                        if prob!=.5:opts[name]=("YES" if prob>.5 else "NO",True,f"{len(common)} common Brier rows")
                if r["line"] is not None and r["pivot"] and len(residuals)>=20:
                    ordered=sorted(residuals,key=lambda h:(sum(abs(h["pivot"][j]-r["pivot"][j]) for j in (0,1)),h["cut"],h["gid"]))
                    for name,sample in (("transport_all",residuals),("transport_nearest160",ordered[:160])):
                        val=(r["pivot"][int(market=="total")]+statistics.median(z["error"] for z in sample))*r["slope"]-r["line"]
                        if val:opts[name]=("YES" if val>0 else "NO",True,f"{len(sample)} settled score errors")
                for method,(side,direct,route) in opts.items():
                    decisions.append(dict(league=lg,market=market,evidence=level,game_id=r["gid"],ticker=r["ticker"],cutoff=r["cut"].isoformat(),week_freeze=freeze.isoformat(),settled_at=r["settled"].isoformat() if r["settled"] else None,original_point_issue=r["issue"],method=method,pick=side,actual=r["actual"],control=ctl,direct=int(direct),route=route))
        for method in METHODS:
            rs=[r for r in decisions if (r["market"],r["evidence"],r["method"])==(market,level,method)]
            count=len(rs);correct=sum(r["pick"]==r["actual"] for r in rs)
            base=sum(r["control"]==r["actual"] for r in rs);direct=sum(r["direct"] for r in rs)
            only=sum(r["pick"]==r["actual"]!=r["control"] for r in rs)
            cards.append(dict(league=lg,market=market,evidence=level,method=method,correct=correct,graded=count,control_correct=base,direct=direct,fallback=count-direct,model_only=only,control_only=base-correct+only,settlement_clocks=sum(bool(r["settled_at"]) for r in rs),wilson95=wilson(correct,count),more_for_70=max(0,math.ceil(7*count/10)-correct)))
    return decisions,cards,weeks,source

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("exact","settlements","components","out"):p.add_argument("--"+k,required=True,type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    cards=[];weeks=[];src={}
    for lg in ("ncaam","ncaaw"):
        d,c,w,src[lg]=evaluate(a,lg)
        write_csv(a.out/(lg+"-choices.csv.gz"),d);cards+=c;weeks+=w
    write_csv(a.out/"receiver-scores.csv",cards);write_csv(a.out/"freezes.csv",weeks)
    (a.out/"source-inputs.json").write_text(json.dumps(src,indent=2)+"\n")
if __name__=="__main__":main()
