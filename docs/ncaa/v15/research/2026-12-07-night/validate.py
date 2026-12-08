"""Recount the published receiver and archive comparisons and test the registered local blend."""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo


def rows(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(path, data):
    if path.suffix == ".gz":
        raw = path.open("wb")
        compressed = gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0)
        import io
        stream = io.TextIOWrapper(compressed, encoding="utf-8", newline="")
    else:
        raw = None
        stream = path.open("w", newline="")
    with stream:
        writer = csv.DictWriter(stream, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    if raw:
        raw.close()


def clock(value):
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def invariant(condition, error):
    if not condition:
        raise ValueError(error)


def interval(k, n):
    z = 1.959963984540054
    p = k/n
    d = 1 + z*z/n
    center = (p + z*z/(2*n))/d
    radius = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return [round(center-radius, 6), round(center+radius, 6)]


def performance(decisions):
    n = len(decisions)
    direct = [r for r in decisions if r["route"] == "direct"]
    cells = Counter((r["pick"] == r["actual"], r["control"] == r["actual"]) for r in decisions)
    correct = cells[True, True] + cells[True, False]
    return dict(
        graded=n, correct=correct, market_correct=cells[True, True]+cells[False, True],
        model_only=cells[True,False], market_only=cells[False,True], both_correct=cells[True,True],
        both_wrong=cells[False,False], direct=len(direct), fallback=n-len(direct),
        wilson95=interval(correct,n), additional_correct_for_70=max(0,(7*n+9)//10-correct))


def market_input(row, fixture, provider, winner_receipts):
    market = row["market"]
    name = row["game_id"]
    limit = clock(row["cutoff"])
    if row["evidence"] == "provider_observed":
        q = provider[name, market]
        contract = q["ticker"] or q["provider_contract_id"]
        expected = (contract, q["provider_control"], q["official_score_side"], q["cutoff_utc"])
        invariant(clock(q["provider_quote_utc"]) <= limit and clock(q["provider_snapshot_utc"]) <= limit, name)
        yes, no = Fraction(q["yes_gross"]), Fraction(q["no_gross"])
        probability = no/(yes+no)
        positive_price = probability
        if market == "winner":
            invariant({q["yes_label"],q["no_label"]} == {fixture["home"],fixture["away"]}, name)
            if q["yes_label"] != fixture["home"]:
                positive_price = 1-probability
        tie_side = {"no":"YES","yes":"NO"}.get(q["native_order_for_yes_label"].lower())
        if tie_side is None:
            tie_side = {"no":"NO","yes":"YES"}.get(q["native_order_for_no_label"].lower())
        quote_at = q["provider_quote_utc"]
    else:
        expected = (fixture[market+"_ticker"], fixture[market+"_control"], fixture[market+"_settlement"], fixture["cutoff_utc"])
        tie_side = "NO"
        if market == "winner":
            source = (winner_receipts.get(name) or {}).get("t15") or {}
            bound = (source.get("ticker","").rsplit("-",1)[0] == row["contract"]
                     and source.get("quote_sha256") and source.get("cutoff")
                     and clock(source["cutoff"]) == limit
                     and {source.get("yes_team"),source.get("no_team")} == {fixture["home"],fixture["away"]}
                     and source.get("market_pick") == row["control"] and source.get("yes_ask") and source.get("no_ask"))
            quote_at = source["cutoff"] if bound else ""
            positive_price = None
            if bound:
                yes,no = Fraction(source["yes_ask"]), Fraction(source["no_ask"])
                invariant(0<yes<1 and 0<no<1 and yes+no>=1, name)
                positive_price = (yes if source["yes_team"]==fixture["home"] else no)/(yes+no)
        else:
            yes,no=Fraction(fixture[market+"_yes_payout"]),Fraction(fixture[market+"_no_payout"])
            quote_at = fixture[market+"_quote_as_of"]
            invariant(clock(quote_at)==limit, name)
            positive_price=no/(yes+no)
            if row["evidence"]=="certified":
                invariant(fixture[market+"_is_certified"].lower()=="true", name)
    actual = (row["contract"], row["control"], row["actual"], row["cutoff"])
    invariant(expected==actual, f"Contract/settlement mismatch for {name}")
    return positive_price, tie_side, quote_at


def run(league, source, seeds, output):
    fixture_rows=rows(source/f"{league}-native.csv.gz")
    fixture={r["game_id"]:r for r in fixture_rows}
    provider={(r["game_id"],r["market"]):r for r in rows(source/f"{league}-provider.csv")}
    winner_receipts=json.loads((seeds/league/"validation_assets.json").read_text())["winners"]
    data=rows(source/f"{league}-rows.csv.gz")
    cards=rows(source/f"{league}-scorecards.csv")
    expected_counts={(r["market"],r["evidence"],r["policy"]):r for r in cards}
    previous=defaultdict(list)
    target_labels={}
    pacific=ZoneInfo("America/Los_Angeles")
    panel_keys=defaultdict(set)
    reference_sets={}
    evaluated=[]
    for row in data:
        market=row["market"]
        fx=fixture[row["game_id"]]
        spend_key=(market,row["evidence"],row["method"])
        key=(row["game_id"],row["contract"],row["cutoff"])
        invariant(key not in panel_keys[spend_key], f"Duplicate receiver unit {key}")
        label_key=(market,row["evidence"],*key)
        labels=(row["actual"],row["control"],row["week_freeze"])
        invariant(target_labels.setdefault(label_key,labels)==labels, f"Different target, control or weekly freeze: {key}")
        monday=clock(row["cutoff"]).astimezone(pacific).date()
        monday-=dt.timedelta(days=monday.weekday())
        invariant(clock(row["week_freeze"])==dt.datetime.combine(monday,dt.time(),pacific), key)
        panel_keys[spend_key].add(key)
        invariant(row["league"]==league and row["route"] in ("direct","fallback"), key)
        invariant(row["correct"]==str(row["pick"]==row["actual"]), key)
        if row["route"]=="fallback":
            invariant(row["pick"]==row["control"], key)
        else:
            invariant(row["direct_latest_input"] and clock(row["direct_latest_input"])<clock(row["week_freeze"])<=clock(row["cutoff"]), key)
        previous[spend_key].append(row)
        if row["method"]!="prior_four_paired":
            continue
        mark,tie_side,quote_at=market_input(row,fx,provider,winner_receipts)
        probability=None
        positive=fx["home"] if market=="winner" else "YES"
        negative=fx["away"] if market=="winner" else "NO"
        why=""
        if not row["p_positive"] or not row["direct_latest_input"]:
            why="earlier four-game paired score history unavailable"
        elif mark is None:
            why="bound pair of gross prices unavailable"
        else:
            invariant(clock(row["direct_latest_input"])<clock(row["week_freeze"])<=clock(row["cutoff"]), key)
            old=Fraction(row["p_positive"]).limit_denominator(16)
            invariant(float(old)==float(row["p_positive"]) and 0<=old<=1, key)
            probability=(old+mark)/2
        pick=row["control"]
        if probability is not None:
            if probability==Fraction(1,2):
                if market=="winner" or tie_side is None:
                    why="tied winner probability or unverified native NO orientation"
                else:
                    pick=tie_side
            else:
                pick=positive if probability>Fraction(1,2) else negative
        evaluated.append(dict(
            league=league,market=market,evidence=row["evidence"],game_id=row["game_id"],
            contract=row["contract"],cutoff=row["cutoff"],prior_score_clock=row["direct_latest_input"],
            week_freeze=row["week_freeze"],quote_at=quote_at,probability_positive=str(probability) if probability is not None else "",
            positive=positive,pick=pick,actual=row["actual"],control=row["control"],
            route="fallback" if why else "direct",reason=why))
    invariant(previous.keys()==expected_counts.keys(), league)
    for k,items in previous.items():
        scope=k[:2]
        old_set=reference_sets.setdefault(scope,panel_keys[k])
        invariant(old_set==panel_keys[k], f"Different target population: {k}")
        stats=performance(items)
        card=expected_counts[k]
        for own,theirs in [("graded","graded"),("correct","correct"),("market_correct","matched_control_correct"),("model_only","model_only_correct"),("market_only","control_only_correct"),("direct","direct"),("fallback","fallback"),("additional_correct_for_70","additional_correct_for_70_fixed_denominator")]:
            invariant(stats[own]==int(card[theirs]),(k,own))
    by_panel=defaultdict(list)
    for row in evaluated:
        by_panel[(row["market"],row["evidence"])].append(row)
    new=[]
    for (market,evidence),q in sorted(by_panel.items()):
        stats=performance(q)
        errors=[(float(Fraction(r["probability_positive"]))-int(r["actual"]==r["positive"]))**2 for r in q if r["route"]=="direct"]
        new.append(dict(league=league,market=market,evidence=evidence,**stats,
                        brier_direct=round(sum(errors)/len(errors),7) if errors else "",brier_n=len(errors)))
    write_csv(output/f"{league}-blend-scorecards.csv",new)
    write_csv(output/f"{league}-blend-decisions.csv.gz",evaluated)

    archive=rows(source/f"{league}-archive.csv.gz"); inventory=rows(source/f"{league}-inventory.csv.gz")
    direct_hashes=set()
    changed=0
    for row in archive:
        g,c,f,d=[int(row[k]) for k in ("graded","correct","fallback","direct")]
        invariant(g==f+d and 0<=c<=g and int(row["eligible"])==g+int(row["missing"]),row["object"])
        invariant(int(row["matched_correct"])-int(row["matched_control"])==int(row["model_only"])-int(row["control_only"]),row["object"])
        if d:
            direct_hashes.add(row["object"])
        if not int(row["direct_matched"]) and int(row["common_direct"]):
            for field in ("common_direct","common_correct","common_control"):
                row[field]="0"
            changed+=1
        invariant(0<=int(row["common_direct"])<=int(row["direct_matched"]),row["object"])
    write_csv(output/f"{league}-archive-scorecards-corrected.csv.gz",archive)
    metrics={}
    for family in sorted({r["family"] for r in inventory}):
        part=[r for r in inventory if r["family"]==family]
        metrics[family]=dict(objects=len(part),timely=sum(int(r["precommitted_rows"])>0 for r in part),
                             directly_scored=sum(r["prediction_sha256"] in direct_hashes for r in part))
    return dict(division=league,recounted_choices=len(data),recounted_scorecards=len(cards),
                transfer_direct=sum(r["route"]=="direct" for r in data),new_scorecards=len(new),new_choices=len(evaluated),
                new_direct=sum(r["route"]=="direct" for r in evaluated),new_fits=0,independently_issued_picks=0,
                source_archive_scorecards=len(archive),common_direct_scorecards_corrected=changed,families=metrics)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path);p.add_argument("seeds",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    a.output.mkdir(exist_ok=True,parents=True)
    receipt=dict(registration_sha256=digest(Path(__file__).with_name("registration.json")),leagues=[])
    for league in ("ncaam","ncaaw"):
        result=run(league,a.source,a.seeds,a.output)
        inputs=[a.source/f"{league}-{suffix}" for suffix in ["native.csv.gz","provider.csv","rows.csv.gz","scorecards.csv","archive.csv.gz","inventory.csv.gz"]]+[a.seeds/league/"validation_assets.json"]
        result["input_sha256"]={p.name:digest(p) for p in inputs}
        receipt["leagues"].append(result)
    (a.output/"audit.json").write_text(json.dumps(receipt,indent=2)+"\n")


if __name__=="__main__":
    main()
