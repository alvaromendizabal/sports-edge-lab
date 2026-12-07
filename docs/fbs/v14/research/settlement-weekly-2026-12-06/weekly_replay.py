"""Reprice two saved forecasts on sealed native targets, with settlement-timed policy selection."""
import argparse
import csv
import hashlib
import io
import json
import math
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile


def iso(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.utcoffset() != timedelta(0):
        raise ValueError("Expected UTC decision or observation")
    return stamp


def week(stamp):
    return (stamp - timedelta(days=(stamp.weekday() - 3) % 7)).replace(hour=0, minute=0, second=0, microsecond=0)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def interval(c, n):
    if not n:
        return None
    z = 1.959963984540054
    p = c / n
    den = 1 + z*z/n
    center = (p + z*z/(2*n))/den
    radius = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return [center-radius, center+radius]


@dataclass
class Target:
    game: str
    season: str
    kind: str
    target_id: str
    target_hash: str
    ticker: str
    cutoff: datetime
    settlement: datetime
    result: str
    market: Fraction
    home: str
    away: str
    yes_label: str
    no_label: str
    scores: dict = field(default_factory=dict)
    inputs: dict = field(default_factory=dict)
    predictions: dict = field(default_factory=dict)


def side(probability):
    return "YES" if probability > Fraction(1, 2) else "NO"


def build_targets(files, models, kinds):
    pending = Counter()
    targets = {}
    settlements = json.loads(files["SETTLEMENTS.json"])
    def insert(row, quote, result, settled, kind, ticker, quote_time, yeslabel, nolabel):
        ay, an = Fraction(quote["yes_ask"]), Fraction(quote["no_ask"])
        cutoff = iso(row["cutoff_utc"])
        if (not 0 < ay <= 1 or not 0 < an <= 1 or cutoff != iso(quote_time)
            or iso(row["scheduled_start_utc"])-cutoff != timedelta(seconds=900)
            or iso(settled) <= cutoff or result not in {"YES","NO"}):
            raise ValueError(f"Quote, timing, or outcome mismatch at {ticker}")
        if kind != "winner_unrestricted" and min(1/ay,1/an) < Fraction(93, 50):
            raise ValueError(f"Ineligible quote in sealed target {ticker}")
        prob = ay/(ay+an)
        if side(prob) != quote["control_side"]:
            raise ValueError(f"Control orientation differs on {ticker}")
        key = kind, row["game_id"]
        if key in targets:
            raise ValueError(f"Duplicate sealed market {key}")
        targets[key] = Target(row["game_id"], row["season"], kind, row["target_id"], row["target_sha256"], ticker, cutoff, iso(settled),result,prob,row["home"], row["away"],yeslabel,nolabel)
    for r in json.loads(files["TARGET_MANIFEST.json"])["rows"]:
        if r["status"] != "VERIFIED_SELECTED_TARGET":
            continue
        if r["game_id"] not in settlements or not settlements[r["game_id"]].get("settled_utc") or settlements[r["game_id"]].get("result") not in {"YES","NO"}:
            pending[(str(r["season"]),"spread")]+=1
            continue
        sel, sett = r["selected"], settlements[r["game_id"]]
        if sett["ticker"] != sel["ticker"]:
            raise ValueError("Spread settlement ticker mismatch")
        named = [f'{sel[s+"_team"]} {float(Fraction(sel[s+"_handicap"])):+g}' for s in ("yes","no")]
        insert(r, sel, sett["result"], sett["settled_utc"], "spread", sel["ticker"], sel["quote_proof"]["at_utc"], *named)
    for r in json.loads(files["FBS_AUXILIARY_TARGETS.json"])["rows"]:
        if r["kind"] in kinds and r["status"] == "selected":
            if r.get("settlement_status") != "verified" or not r.get("settlement_ts") or r.get("result") not in {"YES","NO"}:
                pending[(str(r["season"]),r["kind"])]+=1
                continue
            insert(r, r, r["result"], r["settlement_ts"], r["kind"], r["ticker"],r["quote_utc"],r["yes_label"],r["no_label"])
    for r in csv.DictReader(io.TextIOWrapper(io.BytesIO(files["FBS_THREE_MARKET_PICKS.csv"]))):
        model = r["policy_id"]
        if r["kind"] not in kinds or model not in models:
            continue
        t = targets.get((r["kind"], r["game_id"]))
        if not t:
            continue  # A policy row cannot establish settlement or eligibility.
        if (r["ticker"], r["target_sha256"], r["target_id"], r["result"], iso(r["cutoff_utc"])) != (t.ticker, t.target_hash, t.target_id,t.result,t.cutoff):
            raise ValueError(f"Saved forecast joined to wrong contract: {t.ticker}")
        if r["method"] == "direct" and r["probability_yes"] and r["input_cutoff_utc"] and iso(r["input_cutoff_utc"]) <= t.cutoff:
            if model in t.scores:
                raise ValueError(f"Duplicate model probability: {t.ticker}")
            t.scores[model] = Fraction(r["probability_yes"])
            t.inputs[model] = r["input_cutoff_utc"]
            if not 0 <= t.scores[model] <= 1:
                raise ValueError("Invalid score probability")
    return list(targets.values()), {f"{season}/{kind}":n for (season,kind),n in sorted(pending.items())}


def recipes(reg):
    specs = {"gross_ask": None}
    for model in reg["base_models"]:
        for w in map(Fraction, reg["score_weights"]):
            for d in map(Fraction, reg["score_probability_offsets"]):
                specs[f"{model}/weight={w}/offset={d}"] = (model,w,d)
    assert len(specs) == reg["count_per_market"]
    return specs


def evaluate(t, spec):
    if not spec:
        return t.market, "direct"
    model,w,d = spec
    if model not in t.scores:
        return t.market, "fallback"
    return w*max(0,min(1,t.scores[model]+d))+(1-w)*t.market, "direct"


def ranking(ts, recipes):
    def key(r):
        preds = [t.predictions[r] for t in ts]
        correct = sum(x[0]==t.result for t,x in zip(ts,preds))
        err = math.fsum(x[2] for x in preds)/len(ts)
        return -correct, err, r
    return min(recipes,key=key)


def all_metrics(rows):
    n=len(rows)
    c=sum(r['correct'] for r in rows)
    return dict(graded=n,correct=c,wrong=n-c,accuracy=c/n if n else None,wilson95=interval(c,n),
        brier=math.fsum(r["squared_error"] for r in rows)/n if n else None,
        matched_control_correct=sum(r["control_correct"] for r in rows), model_only=sum(r['correct'] and not r['control_correct'] for r in rows),
        control_only=sum(r['control_correct'] and not r['correct'] for r in rows),
        direct=sum(r['method']=='direct' for r in rows),fallback=sum(r['method']=='fallback' for r in rows),missing=0,
        additional_correct_for_70=max(0,(7*n+9)//10-c) if n else None)


def panel(t, scheme, picked, n, boundary=None, latest_label=None, method_override=None):
    vote,p,error,method=t.predictions[picked]
    return dict(kind=t.kind,game_id=t.game,home=t.home,away=t.away,target_id=t.target_id,target_sha256=t.target_hash,ticker=t.ticker,
        cutoff_utc=t.cutoff.isoformat(),actual_settlement_utc=t.settlement.isoformat(),decision_basis="retrospective_replay",
        scheme=scheme,recipe=picked,training_games=n,week_freeze_utc=boundary.isoformat() if boundary else '',
        latest_training_settlement_utc=latest_label.isoformat() if latest_label else '',
        probability_yes=p,side=vote,pick=t.yes_label if vote=='YES' else t.no_label,result=t.result,
        correct=vote==t.result,squared_error=error,method=method_override or method,
        control_side=side(t.market),control_correct=side(t.market)==t.result)


INPUTS=("SETTLEMENTS.json", "TARGET_MANIFEST.json", "FBS_AUXILIARY_TARGETS.json", "FBS_THREE_MARKET_PICKS.csv")
SCHEMES=("native_control","2025_only","2026_hindsight","earlier_settled_weeks")
FIELDS=("kind game_id home away target_id target_sha256 ticker cutoff_utc actual_settlement_utc decision_basis "
        "scheme recipe training_games week_freeze_utc latest_training_settlement_utc probability_yes side pick result "
        "correct squared_error method control_side control_correct").split()


def owner_products(files, registration):
    """Compute shareable output bytes from four immutable owner-return members and the registry bytes."""
    reg=json.loads(registration)
    specs=recipes(reg["recipes"])
    ts,pending=build_targets(files,reg["recipes"]["base_models"],reg["target_kinds"])
    supply={name:sha(files[name]) for name in INPUTS}
    panels=[]
    fold_log=[]
    reliability=defaultdict(list)
    for t in ts:
        for ident,spec in specs.items():
            p,method=evaluate(t,spec)
            t.predictions[ident]=(side(p),float(p),(float(p)-int(t.result=="YES"))**2,method)
    for kind in reg["target_kinds"]:
        group=[t for t in ts if t.kind==kind]
        season=[t for t in group if t.season=="2026"]
        if not season:
            continue
        first=min(t.cutoff for t in season)
        hist=[t for t in group if t.season=="2025" and t.settlement < first]
        frozen=ranking(hist,specs) if len(hist)>=35 else 'gross_ask'
        hindsight=ranking(season,specs)
        weeks=defaultdict(list)
        for t in season:
            weeks[week(t.cutoff)].append(t)
            panels.append(panel(t,"native_control","gross_ask",0))
            panels.append(panel(t,"2025_only",frozen,len(hist),first,max((x.settlement for x in hist),default=None),"fallback" if len(hist)<35 else None))
            panels.append(panel(t,"2026_hindsight",hindsight,len(season)))
            if "ridge2020_local160" in t.scores:
                p=t.scores["ridge2020_local160"]
                confidence=max(p,1-p)
                bucket=next((b for b in (60,70,80) if 100*confidence<b),100)
                reliability[kind,bucket].append((float(confidence),side(p)==t.result, float(p)))
        for freeze,current in sorted(weeks.items()):
            past=[t for t in group if t.season in {"2025","2026"} and t.cutoff<freeze and t.settlement<freeze]
            chosen=ranking(past,specs) if len(past)>=35 else 'gross_ask'
            latest=max((t.settlement for t in past),default=None)
            fold_log.append(dict(kind=kind,week_utc=freeze.isoformat(),label_count=len(past),latest_label=latest.isoformat() if latest else None,recipe=chosen,games=len(current)))
            for t in current:
                panels.append(panel(t,"earlier_settled_weeks",chosen,len(past),freeze,latest,"fallback" if len(past)<35 else None))
    metrics={kind:{scheme:[] for scheme in SCHEMES} for kind in reg["target_kinds"]}
    for r in panels:
        metrics[r['kind']][r['scheme']].append(r)
    summary={k:{s:all_metrics(v) for s,v in groups.items()} for k,groups in metrics.items()}
    calib=[]
    for (k,b),r in sorted(reliability.items()):
        n=len(r); c=sum(x[1] for x in r)
        calib.append(dict(kind=k,confidence_band={60:"[0.50,0.60)",70:"[0.60,0.70)",80:"[0.70,0.80)",100:"[0.80,1.00]"}[b],correct=c,graded=n,
            mean_confidence=math.fsum(x[0] for x in r)/n,accuracy=c/n,wilson95=interval(c,n),
            brier=math.fsum((x[0]-int(x[1]))**2 for x in r)/n))
    receipt={"study":reg["study"],"registration_sha256":sha(registration),"code_sha256":sha(__loader__.get_data(__file__)) if hasattr(__loader__, "get_data") else sha(Path(__file__).read_bytes()),
        "selected_awaiting_certified_settlement":pending,"input_sha256":supply,"recipes_per_market":len(specs),"years":dict(Counter(t.season for t in ts)),
        "class":"exploratory retrospective replay","metrics":summary,"confidence":calib,"folds":fold_log}
    csv_buffer=io.StringIO(newline="")
    writer=csv.DictWriter(csv_buffer,fieldnames=FIELDS,lineterminator="\n")
    writer.writeheader()
    writer.writerows(sorted(panels,key=lambda r:(r['cutoff_utc'],r['kind'],r['game_id'],r['scheme'])))
    return {"FBS_SETTLEMENT_WEEKLY_METRICS.json":(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode(),
            "FBS_SETTLEMENT_WEEKLY_PICKS.csv":csv_buffer.getvalue().encode(),
            "FBS_SETTLEMENT_WEEKLY_REGISTRATION.json":registration}


def main(bundle,config,out):
    with ZipFile(bundle) as archive:
        if "owner/qualified.zip" in archive.namelist():
            raw=archive.read("owner/qualified.zip")
            expected=json.loads(archive.read("CONTENTS.json"))["files"]["owner/qualified.zip"]["sha256"]
            if sha(raw)!=expected:
                raise ValueError("Owner archive digest mismatch")
            with ZipFile(io.BytesIO(raw)) as inner:
                files={name:inner.read(name) for name in INPUTS}
        else:
            files={name:archive.read(name) for name in INPUTS}
    results=owner_products(files,config.read_bytes())
    out.mkdir(parents=True,exist_ok=True)
    for name,data in results.items():
        (out/name).write_bytes(data)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("owner_bundle",type=Path)
    parser.add_argument("registration",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    main(args.owner_bundle,args.registration,args.output)
