"""Price NFL winner, spread and total contracts from a single discrete score distribution."""
import csv
import gzip
import io
import json
import math
from collections import Counter, defaultdict
from datetime import timedelta
from fractions import Fraction
from itertools import product
from pathlib import Path
from statistics import median

import numpy as np

from menu_consensus import GRADED, HISTORY_SHA, interval, proof, quote, read, sha, stamp, write
from weekly_experts import week_clocks

STUDY = "NFL_V15_JOINT_SCORE_MENU_ENTROPY_R1"
REGISTER = "8630125c86f79ca3c271249e48f0087791a9b3db96e358360a0609a0d0f7588c"
GRID = tuple(product(("league", "team"), ("own", "joint"), (.01, .10), ("pure", "half")))
RULES = tuple(f"{p} / {axes} / {ridge:.2f} / {mix}" for p, axes, ridge, mix in GRID) + ("league prior", "team prior")
PRIMARY = GRID.index(("team", "joint", .01, "half"))
SELECTOR = "Earlier-settled weekly choice"


def data(bundle, filename):
    return json.loads(bundle.read(filename))


def stable_hash(value):
    return sha(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode())


def native_menus(bundle):
    result = {}
    for filename in ("markets.json", "in-progress.json"):
        for r in data(bundle,filename):
            key = r["fixture"]["game_id"], r["market"]
            if key in result and stable_hash(r) != stable_hash(result[key]):
                raise ValueError("Source capsule has conflicting cutoff menus")
            result[key] = r
    return result


def paired_support(bundle):
    raw = bundle.read("prior-nfl-scores.json.gz")
    if sha(raw) != HISTORY_SHA:
        raise ValueError("Preseason NFL score archive digest differs")
    bank = json.loads(gzip.decompress(raw))
    origin = stamp(bank["origin"]["published_utc"])
    counts = Counter()
    ids = set()
    for g in bank["games"]:
        if g["game"] in ids or g["season"] > 2025 or g["kick"] >= origin.timestamp():
            raise ValueError("Ineligible game in preseason score archive")
        ids.add(g["game"])
        away, home = g["ys"]
        counts[home,away] += 1
    support = sorted(counts)
    base = np.array([counts[k] for k in support], dtype=float)
    margin = np.array([h-a for h,a in support], dtype=float)
    total = np.array([h+a for h,a in support], dtype=float)
    return margin,total,base / base.sum(),origin,len(ids)


def teams_tape(public):
    path = public/"schedule-heads/held-season-score-tape.csv.gz"
    values = {}
    with gzip.open(path,"rt",newline="") as handle:
        for r in csv.DictReader(handle):
            if r["season"] != "2026" or r["panel"] != "Full schedule and form":
                continue
            if int(r["training_through_season"]) >= 2026:
                raise ValueError("Score head used held-season labels to fit coefficients")
            gid=r["game_id"]
            a,h=gid.split("_")[-2:]
            if (a,h)!=(r["away"],r["home"]) or gid in values:
                raise ValueError("Score head references a different or duplicated team pair")
            away,home=(sum(float(r[m+"_"+side]) for m in ("ridge20","tree20","ridge16"))/3 for side in ("away","home"))
            values[gid] = (home-away,home+away)
    return values,sha(path.read_bytes())


def term_bindings(public,bundle):
    mapping={}
    def put(r):
        game,market,ticker = r["game_id"],r["market"],r["ticker"]
        yes,no=r["yes_label"],r["no_label"]
        if not ticker or not yes or not no or market not in ("winner","spread","total"):
            return
        away,home=game.split("_")[-2:]
        if market=="total":
            a,x=yes.split();b,y=no.split()
            if (a.upper(),b.upper())!=("OVER","UNDER") or Fraction(x)!=Fraction(y): raise ValueError("Conflicting total labels")
            val=(1,float(Fraction(x)))
        elif market=="winner":
            if {yes,no}!={away,home}: raise ValueError("Conflicting winner labels")
            val=(1 if yes==home else -1,0.)
        else:
            a,x=yes.split();b,y=no.split()
            if {a,b}!={away,home} or Fraction(x)!=-Fraction(y): raise ValueError("Conflicting handicap labels")
            sign=1 if a==home else -1
            val=(sign,sign*-float(Fraction(x)))
        key=(game,market,ticker)
        if mapping.setdefault(key,val)!=val:raise ValueError("Conflicting contract bindings")
    rows=csv.DictReader(io.StringIO(gzip.decompress(bundle.read("cross-terms.csv.gz")).decode()))
    for r in rows:put(r)
    for file in ("season-targets.csv","asof-t15-ledger.csv"):
        for r in read(public/file):put(r)
    return mapping


def menu_axis(book, row, dimension):
    if not book:
        return {}
    g=row["game_id"]; f=book["fixture"]; cut=stamp(row["cutoff_utc"])
    if (book["market"]!=dimension or f["game_id"]!=g or stamp(f["scheduled_start_utc"])-timedelta(minutes=15)!=cut
        or stamp(f["schedule_known_at_utc"])>cut or stamp(row["provider_snapshot_utc"])!=cut or row["native_exact_eligible"]!="True"):
        return {}
    a,h=g.split("_")[-2:]
    if set(f["teams"])!={a,h}:raise ValueError("Invalid native fixture identity")
    grid=defaultdict(list)
    for ticker,offer in book["pairs"].items():
        t=book["terms"].get(ticker)
        if not t or t["ticker"]!=ticker or not proof(t["terms_sha256"]) or not proof(offer["source"]):continue
        chance=quote(offer["yes"],offer["no"])
        if dimension=="total":
            if (t["yes_side"],t["no_side"])!=("OVER","UNDER"):continue
            x=Fraction(t["total_threshold"])
        else:
            if {t["yes_team"],t["no_team"]}!={h,a}:raise ValueError("Wrong native spread orientation")
            x=Fraction(t["yes_margin_threshold"])
            if t["yes_team"]==a:x,chance=-x,1-chance
        if x.denominator==2:
            grid[float(x)].append(float(chance))
    return {x:median(v) for x,v in grid.items()}


def neighbors(grid,anchor):
    left=sorted((x for x in grid if x<anchor),reverse=True)[:3]
    right=sorted(x for x in grid if x>anchor)[:3]
    return [(x,grid[x]) for x in sorted(left+right)]


def weights(prior,indicators,tgt,ridge):
    values=np.log(prior)
    params=np.zeros(len(tgt))
    def objective(beta):
        logs=values+indicators@beta
        high=logs.max();es=np.exp(logs-high)
        return math.log(es.sum())+high-beta@tgt+ridge*(beta@beta)/2,es/es.sum()
    for iteration in range(40):
        objective_now,prob=objective(params)
        moment=prob@indicators
        grad=moment-tgt+ridge*params
        if np.max(np.abs(grad))<1e-8:return prob
        hessian=(indicators.T*prob)@indicators-np.outer(moment,moment)+ridge*np.eye(len(tgt))
        step=np.linalg.solve(hessian,grad); rate=1.
        for _ in range(28):
            trial=params-rate*step
            if objective(trial)[0] <= objective_now-1e-4*rate*(grad@step)+1e-15:
                params=trial
                break
            rate*=.5
        else:raise ValueError("Entropy calibration line search failed")
    raise ValueError("Entropy moment calibration failed to converge")


def prepare_fixture(row, binding, menus, head, margin,total,base,origin,freeze):
    market=row["market"];game=row["game_id"];cut=stamp(row["cutoff_utc"]);quote_time=stamp(row["provider_snapshot_utc"])
    if cut!=stamp(row["official_kickoff_utc"])-timedelta(minutes=15) or quote_time>cut:
        raise ValueError("Cutoff clock differs from V15")
    if row["market_update_utc"] and stamp(row["market_update_utc"])>quote_time:
        raise ValueError("Provider update follows observation")
    ctl_p=quote(*(1/Fraction(row[k]) for k in ("yes_gross","no_gross")))
    ctl="YES" if ctl_p>Fraction(1,2) else "NO"
    if ctl!=row["control_side"]:raise ValueError("Shorter-payout control differs")
    ctl_p=float(ctl_p)
    probs=np.full(len(RULES),ctl_p);direct=np.zeros(len(RULES),dtype=bool)
    count=(0,0)
    if binding is None or origin>=freeze:return probs,direct,count
    sign,strike=binding
    score=total if market=="total" else margin
    indicator=sign*(score-strike)>0;eligible=(margin!=0) if market=="winner" else np.ones(len(base),dtype=bool)
    def value(prob):return float((prob@indicator)/(prob@eligible))
    priors={"league":base}
    if head is not None:
        mw,mt=head
        kernel=base*np.exp(-.5*(((margin-mw)/18)**2+((total-mt)/18)**2))
        priors["team"]=kernel/kernel.sum()
    for p,prior in priors.items():
        idx=len(GRID)+(p=="team");probs[idx]=value(prior);direct[idx]=True
    own="total" if market=="total" else "spread"
    other="spread" if own=="total" else "total"
    if market!="winner":
        book=menus.get((game,own))
        if not book:return probs,direct,count
        native=book["pairs"].get(row["ticker"]); t=book["terms"].get(row["ticker"])
        if row["native_exact_eligible"]!="True" or quote_time!=cut or native is None or t is None:return probs,direct,count
        if t['terms_sha256'] not in row['native_terms_sha256'].split('|') or tuple(Fraction(native[k]) for k in ("yes","no"))!=tuple(1/Fraction(row[k]) for k in ("yes_gross","no_gross")):
            raise ValueError("Selected target differs from exact verified menu")
    own_grid=menu_axis(menus.get((game,own)),row,own)
    other_grid=menu_axis(menus.get((game,other)),row,other)
    own_quotes=neighbors(own_grid,strike)
    other_quotes=neighbors(other_grid,min(other_grid,key=lambda x:(abs(other_grid[x]-.5),x))) if other_grid else []
    count=(len(own_quotes),len(other_quotes))
    if len(own_quotes)<2:return probs,direct,count
    axes={own:score,other:margin if own=="total" else total}
    for mode in ("own","joint"):
        if mode=="joint" and not other_quotes:continue
        observations=[(own,x,q) for x,q in own_quotes]
        if mode=="joint":observations += [(other,x,q) for x,q in other_quotes]
        a=np.column_stack([axes[d]>x for d,x,q in observations]).astype(float)
        targets=np.array([q for d,x,q in observations])
        for p,prior in priors.items():
            for ridge in (.01,.10):
                pr=value(weights(prior,a,targets,ridge))
                for mix,pred in (("pure",pr),("half",(pr+ctl_p)/2)):
                    j=GRID.index((p,mode,ridge,mix));probs[j]=pred;direct[j]=True
    return probs,direct,count

def score_folds(rows, forecast, direct, neighbors_used, clocks, market):
    controls=np.array([r['control_side']=='YES' for r in rows])
    truth=np.array([r['settled_native_side']=='YES' for r in rows])
    weeks=np.array([int(r['week']) for r in rows])
    side=np.where(np.abs(forecast-.5)<1e-14,controls[:,None],forecast>.5)
    selected=side[:,PRIMARY].copy()
    chosen=np.full(len(rows),PRIMARY)
    freezes=[]
    priority=[PRIMARY]+[j for j in range(len(RULES)) if j!=PRIMARY]
    for week,lock in sorted(clocks.items()):
        prior=[i for i,r in enumerate(rows) if weeks[i]<week and stamp(r['settlement_utc'])<lock]
        test=np.flatnonzero(weeks==week)
        if not len(test):continue
        if len(prior)>=32:
            counts=(side[prior,:]==truth[prior,None]).sum(axis=0)
            setting=max(priority,key=counts.__getitem__)
        else:setting=PRIMARY
        selected[test]=side[test,setting];chosen[test]=setting
        freezes.append(dict(market=market,week=week,freeze_utc=lock.isoformat(),prior_settled=len(prior),held=len(test),
                            latest_available_settlement=max((stamp(rows[i]['settlement_utc']).isoformat() for i in prior),default=''),rule=RULES[setting]))
    held=[];cards=[]
    for j,name in enumerate(RULES+(SELECTOR,)):
        is_selector=(j==len(RULES))
        test=selected if is_selector else side[:,j]
        used=chosen if is_selector else np.full(len(rows),j)
        for i,r in enumerate(rows):
            k=used[i]
            held.append(dict(game_id=r["game_id"],market=market,week=int(weeks[i]),ticker=r["ticker"],rule=name,applied=RULES[k],
                cutoff_utc=r["cutoff_utc"],quote_utc=r["provider_snapshot_utc"],original_forecast_issue_utc=r["original_model_issue_utc"],
                original_side_issue_utc=r["original_side_issue_utc"],weekly_decision_freeze_utc=clocks[int(weeks[i])].isoformat(),
                p_yes=round(float(forecast[i,k]),11),pick="YES" if test[i] else "NO",control=r["control_side"],result=r["settled_native_side"],
                settlement_utc=r["settlement_utc"],own_constraints=neighbors_used[i][0],opposite_constraints=neighbors_used[i][1],direct=bool(direct[i,k]),
                certified=r["native_marketwide_certified"]=="True",exact=r["native_exact_eligible"]=="True"))
        for view in ("observed","exact","certified"):
            ids=[i for i,r in enumerate(rows) if view=="observed" or r["native_exact_eligible"]=="True" and view=="exact" or r["native_marketwide_certified"]=="True" and view=="certified"]
            if not ids:continue
            pairs=[dict(week=int(weeks[i]),model_correct=int(test[i]==truth[i]),control_correct=int(controls[i]==truth[i])) for i in ids]
            lo,hi,dl,dh=interval(pairs);n=len(pairs);a=sum(r["model_correct"] for r in pairs)
            cards.append(dict(market=market,population=view,rule=name,role="Earlier-settled chooser" if is_selector else "Primary" if j==PRIMARY else "Sensitivity",
                         correct=a,graded=n,accuracy=a/n,matched_kalshi_correct=sum(r["control_correct"] for r in pairs),direct=sum(int(direct[i,used[i]]) for i in ids),
                         more_correct_for_70=max(0,(7*n+9)//10-a),model_only=sum(r["model_correct"]>r["control_correct"] for r in pairs),
                         control_only=sum(r["model_correct"]<r["control_correct"] for r in pairs),wilson95_low=lo,wilson95_high=hi,paired_week95_low=dl,paired_week95_high=dh,
                         new_independent_issues=0))
    return cards,held,freezes


def run(public,bundle,out=None,menus=None):
    public=Path(public);out=Path(out) if out is not None else public
    out.mkdir(exist_ok=True,parents=True)
    if menus is None:menus=native_menus(bundle)
    elif not isinstance(menus,dict):menus={(r['fixture']['game_id'],r['market']):r for r in menus}
    ledger=read(public/'asof-t15-ledger.csv');locks=week_clocks(ledger)
    margin,total,base,origin,bank=paired_support(bundle)
    tape,tape_sha=teams_tape(public);terms=term_bindings(public,bundle)
    all_cards=[];all_held=[];all_freezes=[];blind=[];checks=[]
    for market in ("winner","spread","total"):
        rows=sorted([r for r in ledger if r['season']=='2026' and r['market']==market and r['status'] in GRADED],
                    key=lambda r:(stamp(r['cutoff_utc']),r['game_id']))
        if len({r['game_id'] for r in rows})!=len(rows):raise ValueError("Duplicated held fixture")
        values=[];direct=[];counts=[]
        for r in rows:
            if r['settled_native_side'] not in ("YES","NO") or stamp(r['settlement_utc'])<=stamp(r['cutoff_utc']): raise ValueError("Invalid native settlement")
            key=(r['game_id'],market,r['ticker'])
            p,active,ct=prepare_fixture(r,terms.get(key),menus,tape.get(r['game_id']),margin,total,base,origin,locks[int(r['week'])])
            values.append(p);direct.append(active);counts.append(ct)
            blind.append((key,[round(float(v),11) for v in p]))
        forecasts=np.array(values);flags=np.array(direct)
        cards,held,freezes=score_folds(rows,forecasts,flags,counts,locks,market)
        all_cards.extend(cards);all_held.extend(held);all_freezes.extend(freezes)
        # Independently invert all final-week results and check the full set of registered actions.
        last=max(int(r['week']) for r in rows)
        swapped=[dict(r,settled_native_side=('NO' if r['settled_native_side']=='YES' else 'YES')) if int(r['week'])==last else r for r in rows]
        _,other,other_freezes=score_folds(swapped,forecasts,flags,counts,locks,market)
        if freezes!=other_freezes or any((a['pick'],a['applied'])!=(b['pick'],b['applied']) for a,b in zip(held,other)):
            raise ValueError("Held outcomes changed an earlier forecast")
        checks.append(dict(market=market,reversed_last_week=last,reversed_rows=sum(int(r['week'])==last for r in rows),unchanged_decisions=len(held)))
    write(out/'joint-score-scores.csv',all_cards);write(out/'joint-score-freezes.csv',all_freezes)
    from source_confidence import compressed_scores
    compressed_scores(out/'joint-score-held.csv.gz',all_held)
    report=dict(study=STUDY,registration=REGISTER,earlier_score_pairs=bank,distinct_final_scores=len(base),weeks=len(locks),role="retrospective held-week",
                historical_score_publication_utc=origin.isoformat(),preseason_score_archive_sha256=HISTORY_SHA,score_tape_sha256=tape_sha,
                policies=3*(len(RULES)+1),fixed_configurations=3*len(RULES),fits=0,scorecards=len(all_cards),held=len(all_held),freezes=len(all_freezes),
                original_forecast_estimators_retrained=0,held_label_inversion_tests=checks,held_forecasts_before_outcome_join_sha256=stable_hash(blind),
                outputs={n:sha((out/n).read_bytes()) for n in ('joint-score-scores.csv','joint-score-held.csv.gz','joint-score-freezes.csv')})
    (out/'joint-score-receipt.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    return report
