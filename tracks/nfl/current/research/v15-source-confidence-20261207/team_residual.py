"""Held-week team calibration of same-contract NFL market probabilities."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import csv
import gzip
import io
import json

import numpy as np
from menu_consensus import GRADED, interval, quote, read, sha, stamp, write
from weekly_experts import week_clocks

REGISTRATION = "2f46e8becfc8fe6de8b96c01831bdb07b01296c5"
GRID = tuple(product((0, 28, 84), (2, 8, 24), (.5, 1., 2.)))
PRIMARY = GRID.index((84, 8, 1.))
SELECTOR = len(GRID)


def oriented_terms(bundle, public):
    terms = {}
    def remember(game, market, ticker, yes, no):
        if not ticker or not yes or not no:
            return
        teams = game.split("_")[-2:]
        first, second = yes.split()[0].upper(), no.split()[0].upper()
        if market == "total" and (first, second) != ("OVER", "UNDER"):
            raise ValueError("Unsupported total settlement orientation")
        if market != "total" and {first, second} != set(teams):
            raise ValueError("Fixture teams differ from YES and NO labels")
        sides = tuple(teams) if market == "total" else (first, second)
        key = (game, market, ticker)
        if terms.setdefault(key, sides) != sides:
            raise ValueError("Conflicting signed model orientation")
    rows = csv.DictReader(io.StringIO(gzip.decompress(bundle.read("cross-terms.csv.gz")).decode()))
    for r in rows:
        remember(r["game_id"],r["market"],r["ticker"],r["yes_label"],r["no_label"])
    for r in json.loads(gzip.decompress(bundle.read("historical-native-recovered.json.gz")))["rows"]:
        if not r.get("terms"):
            continue
        term = json.loads(r["terms"])
        if term["ticker"] != r["ticker"]:
            raise ValueError("Archived native terms ticker differs")
        yes, no = (term.get(k) for k in (("yes_side","no_side") if r["market"] == "total" else ("yes_team","no_team")))
        remember(r["game_id"],r["market"],r["ticker"],yes,no)
    for r in read(public / "season-targets.csv") + read(public / "asof-t15-ledger.csv"):
        remember(r["game_id"],r["market"],r["ticker"],r["yes_label"],r["no_label"])
    return terms


def market_panel(rows, orientations, locks, market):
    p = np.array([float(quote(*(1/Fraction(r[k]) for k in ("yes_gross","no_gross")))) for r in rows])
    truth = np.array([r["settled_native_side"] == "YES" for r in rows])
    control = p > .5
    dates = [stamp(r["settlement_utc"]) for r in rows]
    teams = [orientations.get((r["game_id"],market,r["ticker"])) for r in rows]
    for i, r in enumerate(rows):
        if control[i] != (r["control_side"] == "YES") or r["settled_native_side"] not in ("YES", "NO") or not stamp(r["provider_snapshot_utc"]) <= stamp(r["cutoff_utc"]) < dates[i]:
            raise ValueError("Invalid same-contract market benchmark or quote clock")
    season = np.array([int(r["season"]) for r in rows])
    week = np.array([int(r["week"]) for r in rows])
    pred = np.tile(p,(len(GRID)+1,1))
    freezes = []
    choices = {}
    sign = 1 if market == "total" else -1
    for w, lock in sorted(locks.items()):
        held = np.flatnonzero((season == 2026) & (week == w))
        if not len(held):
            continue
        earlier = [i for i, date in enumerate(dates) if date < lock and (season[i] == 2025 or (season[i] == 2026 and week[i] < w))]
        recent = [i for i in earlier if season[i] == 2026]
        for half in (0,28,84):
            residual = defaultdict(float)
            weight = defaultdict(float)
            for i in earlier:
                if teams[i] is None:
                    continue
                a,b = teams[i]
                decay = 2**(-(lock-dates[i]).total_seconds()/(half*86400)) if half else 1.
                delta = (float(truth[i])-p[i])*decay
                residual[a] += delta
                residual[b] += sign*delta
                weight[a] += decay
                weight[b] += decay
            for j, (rate,shrink,mult) in enumerate(GRID):
                if rate != half:
                    continue
                for i in held:
                    if teams[i] is None or p[i] == .5:
                        continue
                    a,b = teams[i]
                    effect = (residual[a]/(weight[a]+shrink) + sign*residual[b]/(weight[b]+shrink))/2
                    pred[j,i] = min(1.,max(0.,p[i]+mult*effect))
        choice = PRIMARY
        if len(recent) >= 32:
            order = [PRIMARY] + [k for k in range(len(GRID)) if k != PRIMARY]
            prior = np.where(np.abs(pred[:len(GRID),recent]-.5) <= 1e-12,control[recent],pred[:len(GRID),recent]>.5)
            correct = (prior == truth[recent]).sum(axis=1)
            choice = max(order,key=correct.__getitem__)
        pred[SELECTOR,held] = pred[choice,held]
        choices[w] = choice
        freezes.append(dict(market=market,week=w,freeze_utc=lock.isoformat(),prior_settled_2025=len(earlier)-len(recent),
                            prior_settled_2026=len(recent),latest_settlement_utc=max((dates[i].isoformat() for i in earlier),default=""),
                            held=len(held),selected_half_life=GRID[choice][0],selected_prior_weight=GRID[choice][1],selected_multiplier=GRID[choice][2]))
    sides = np.where(np.abs(pred-.5)<=1e-12,control,pred>.5)
    return pred,sides,truth,control,season,week,teams,choices,freezes


def run(public,bundle,out=None):
    public=Path(public)
    out=Path(out) if out is not None else public
    out.mkdir(parents=True,exist_ok=True)
    ledger=read(public/"asof-t15-ledger.csv")
    terms=oriented_terms(bundle,public)
    clocks=week_clocks(ledger)
    scores,held,freezes=[],[],[]
    for market in ("winner","spread","total"):
        rows=sorted((r for r in ledger if r["status"] in GRADED and r["season"] in ("2025","2026") and r["market"]==market),
                    key=lambda r:(stamp(r["cutoff_utc"]),r["game_id"]))
        if len({r["game_id"] for r in rows}) != len(rows):
            raise ValueError("Duplicate eligible game")
        pred,sides,truth,ctl,season,week,teams,choices,locks=market_panel(rows,terms,clocks,market)
        freezes.extend(locks)
        for j in range(SELECTOR+1):
            name="Earlier-settled selector" if j==SELECTOR else ("Prespecified primary" if j==PRIMARY else "Sensitivity")
            for i in np.flatnonzero(season==2026):
                r=rows[i]
                half,prior,mult=GRID[choices[week[i]]] if j==SELECTOR else GRID[j]
                held.append(dict(game_id=r["game_id"],market=market,ticker=r["ticker"],week=int(week[i]),setting=j,role=name,half_life=half,prior_weight=prior,multiplier=mult,
                                 freeze_utc=clocks[week[i]].isoformat(),quote_utc=r["provider_snapshot_utc"],cutoff_utc=r["cutoff_utc"],settlement_utc=r["settlement_utc"],
                                 p_yes=round(pred[j,i],12),side="YES" if sides[j,i] else "NO",control=r["control_side"],result=r["settled_native_side"],
                                 signed_terms=teams[i] is not None,certified=r["native_marketwide_certified"]))
            for pop in ("observed","certified"):
                ids=[i for i,r in enumerate(rows) if season[i]==2026 and (pop=="observed" or r["native_marketwide_certified"]=="True")]
                pairs=[dict(week=int(week[i]),model_correct=int(sides[j,i]==truth[i]),control_correct=int(ctl[i]==truth[i])) for i in ids]
                if not pairs:
                    continue
                n=len(ids);a=sum(k["model_correct"] for k in pairs)
                lo,hi,dl,dh=interval(pairs)
                spec=GRID[j] if j<SELECTOR else ("","","")
                scores.append(dict(market=market,population=pop,setting=j,role=name,half_life=spec[0],prior_weight=spec[1],multiplier=spec[2],correct=a,
                                   graded=n,accuracy=round(a/n,8),matched_kalshi_correct=sum(k["control_correct"] for k in pairs),additional_correct_for_70=max(0,(7*n+9)//10-a),
                                   signed_terms=sum(teams[i] is not None for i in ids),wilson_low=lo,wilson_high=hi,paired_week_low=dl,paired_week_high=dh))
    write(out/"team-residual-scores.csv",scores)
    write(out/"team-residual-freezes.csv",freezes)
    from source_confidence import compressed_scores
    compressed_scores(out/"team-residual-held.csv.gz",held)
    receipt=dict(registration=REGISTRATION,scorecards=len(scores),held_rows=len(held),weekly_freezes=len(freezes),new_base_model_fits=0,
                 outputs={f:sha((out/f).read_bytes()) for f in ("team-residual-scores.csv","team-residual-held.csv.gz","team-residual-freezes.csv")})
    (out/"team-residual-receipt.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    return receipt
