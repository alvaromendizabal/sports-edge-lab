"""Held-week probability calibration using archived expert, curve and market forecasts."""
import gzip
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from menu_consensus import GRADED, interval, read, sha, stamp, write
from saved_weekly_live import original_terms
from weekly_experts import CAPSULE, bound_panel, week_clocks

REGISTER = "290073a0123bbd1d5cc7cef2293c72025a158ed1"
PENALTIES = (1, 4, 16, 64)
CURVES = ("Preseason scale / Curve", "Preseason scale / Curve, market and saved model")


def logistic(z):
    return 1 / (1 + np.exp(-np.clip(z, -45, 45)))


def coefficients(x, offset, y, penalty):
    coefs = np.zeros(x.shape[1])
    for _ in range(60):
        pred = logistic(offset + x @ coefs)
        grad = x.T @ (pred - y) + penalty * coefs
        hessian = (x.T * (pred * (1-pred))) @ x + np.eye(x.shape[1]) * penalty
        delta = np.linalg.solve(hessian, grad)
        coefs -= delta
        if max(abs(delta)) < 1e-10:
            return coefs
    raise ValueError("Weekly penalized logistic calibration did not converge")


def inputs(rows, votes, log_prior, curves):
    # The explicit market expert supplies the offset. It is excluded from the archive vote feature.
    mass = np.exp(log_prior[1:])
    share = np.sum(votes[1:] * (mass/mass.sum())[:, None], axis=0)
    values, offsets = [], []
    for i,r in enumerate(rows):
        y, n = [1 / Fraction(r[k]) for k in ("yes_gross","no_gross")]
        market = float(y / (y+n))
        offset = float(np.log(float(y/n)))
        signals = []
        for field in CURVES:
            panel = curves.get((r["game_id"],r["market"],r["ticker"],field))
            if panel is None:
                raise ValueError("Verified curve export lacks eligible fixture")
            if stamp(panel["quote_utc"]) != stamp(r["provider_snapshot_utc"]) or stamp(panel["cutoff_utc"]) != stamp(r["cutoff_utc"]):
                raise ValueError("Curve refers to different market time")
            signals.append(float(panel["p_yes"]) - market if panel["direct"] == "True" else 0.0)
        vote = float(share[i] - 0.5)
        values.append([vote, *np.clip(signals,-.5,.5), vote*abs(offset)])
        offsets.append(offset)
    return np.array(values), np.array(offsets)


def run(public,bundle,out=None):
    public = Path(public)
    out = Path(out) if out is not None else public
    out.mkdir(parents=True,exist_ok=True)
    archive = bundle.read("validation-input.json.gz")
    if sha(archive) != CAPSULE:
        raise ValueError("Original forecast archive differs")
    raw = json.loads(gzip.decompress(archive))
    ledger = read(public/"asof-t15-ledger.csv")
    locks = week_clocks(ledger)
    terms = original_terms(bundle)
    curves = {(r["game_id"],r["market"],r["ticker"],r["policy"]):r for r in read(public/"menu-consensus/alternate-menu-held.csv")
              if r["season"] == "2026" and r["policy"] in CURVES}
    scores, held, freezes = [], [], []
    for market in ("winner","spread","total"):
        rows = sorted((r for r in ledger if r["season"]=="2026" and r["market"]==market and r["status"] in GRADED),
                      key=lambda r:(stamp(r["cutoff_utc"]),r["game_id"]))
        if not rows or len({r["game_id"] for r in rows}) != len(rows):
            raise ValueError("Missing or duplicate held fixture")
        policies = sorted((p for p in raw["policies"][market] if p["category"]!="negative_control" and p["id"].endswith("|ORIGINAL")),key=lambda p:p["id"])
        votes,controls,_,log_prior,_ = bound_panel(rows,raw["rows"][market],policies,terms)
        x, offset = inputs(rows,votes,log_prior,curves)
        truth = np.array([r["settled_native_side"]=="YES" for r in rows])
        weeks = np.array([int(r["week"]) for r in rows])
        times = [stamp(r["settlement_utc"]) for r in rows]
        for penalty in PENALTIES:
            prob = logistic(offset)
            for w in sorted(set(weeks.tolist())):
                lock = locks[w]
                prior = np.array([i for i,t in enumerate(times) if weeks[i]<w and t<lock],dtype=int)
                ii = np.flatnonzero(weeks==w)
                scale = np.maximum(.1,np.sqrt(np.mean(x[prior]**2,axis=0))) if len(prior)>=25 else np.ones(4)
                design = np.column_stack((np.ones(len(rows)),x/scale))
                coef = coefficients(design[prior],offset[prior],truth[prior],penalty) if len(prior)>=25 else np.zeros(5)
                prob[ii] = logistic(offset[ii]+design[ii]@coef)
                freezes.append(dict(market=market,week=w,penalty=penalty,freeze_utc=lock.isoformat(),
                                    latest_training_settlement_utc=max((times[i].isoformat() for i in prior),default=""),
                                    prior_graded=len(prior),held=len(ii),scale=json.dumps(scale.round(12).tolist()),
                                    coefficients=json.dumps(coef.round(12).tolist())))
            pick = np.where(np.abs(prob-.5)<=1e-12,controls,prob>.5)
            for i,r in enumerate(rows):
                held.append(dict(game_id=r["game_id"],market=market,week=int(weeks[i]),penalty=penalty,ticker=r["ticker"],
                                 quote_utc=r["provider_snapshot_utc"],cutoff_utc=r["cutoff_utc"],freeze_utc=locks[weeks[i]].isoformat(),
                                 certified=r["native_marketwide_certified"],p_yes=round(float(prob[i]),12),
                                 pick="YES" if pick[i] else "NO",control=r["control_side"],result=r["settled_native_side"],settlement_utc=r["settlement_utc"]))
            for population in ("observed","certified"):
                ii = [i for i,r in enumerate(rows) if population=="observed" or r["native_marketwide_certified"]=="True"]
                if not ii:
                    continue
                pairs = [dict(week=int(weeks[i]),model_correct=int(pick[i]==truth[i]),control_correct=int(controls[i]==truth[i])) for i in ii]
                a,b = sum(r["model_correct"] for r in pairs),sum(r["control_correct"] for r in pairs)
                n=len(ii)
                lo,hi,dlo,dhi=interval(pairs)
                scores.append(dict(season=2026,market=market,population=population,penalty=penalty,
                                   classification="primary" if penalty==16 else "sensitivity",correct=a,graded=n,matched_kalshi_correct=b,
                                   accuracy=round(a/n,7),brier=round(float(np.mean((prob[ii]-truth[ii])**2)),8),
                                   model_only=sum(r["model_correct"]>r["control_correct"] for r in pairs),
                                   control_only=sum(r["model_correct"]<r["control_correct"] for r in pairs),
                                   additional_correct_for_70=max(0,(7*n+9)//10-a),wilson_low=lo,wilson_high=hi,paired_week_low=dlo,paired_week_high=dhi))
    files={"weekly-stack-scores.csv":scores,"weekly-stack-held.csv":held,"weekly-stack-freezes.csv":freezes}
    for f,records in files.items():
        write(out/f,records)
    receipt=dict(registration=REGISTER,scorecards=len(scores),contract_calls=len(held),weekly_freezes=len(freezes),
                 outputs={f:sha((out/f).read_bytes()) for f in files},exposure="Weekly held validation; selection-exposed study with no forward issue")
    (out/"weekly-stack-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    return receipt
