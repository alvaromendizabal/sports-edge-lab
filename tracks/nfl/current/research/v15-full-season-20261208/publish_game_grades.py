"""Check each 2026 graded decision against the verified owner return and export its public clocks."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))

def main(checkpoint, decisions, destination):
    held = {(r["game_id"],r["market"]):r for r in read(decisions)}
    ledger = [r for r in read(checkpoint) if r["season"] == "2026"]
    if len(set((r["game_id"],r["market"]) for r in ledger)) != len(ledger):
        raise ValueError("Repeated source contract")
    rows = []
    counts = Counter()
    published_source = ("game_id","week","market","ticker","yes_label","no_label","yes_gross","no_gross",
                        "cutoff_utc","provider_snapshot_utc","market_update_utc","receipt_received_utc",
                        "original_model_issue_utc","original_side_issue_utc","settlement_utc","status","reason",
                        "provider_raw_sha256","settlement_sha256")
    for target in ledger:
        row = {k:target[k] for k in published_source}
        game = (target["game_id"],target["market"])
        decision = held.get(game, {})
        row.update(policy=decision.get("policy",""), freeze_utc=decision.get("freeze_utc",""),
                   historical_replay_side=decision.get("weekly_side",""), shorter_payout_side=target["control_side"],
                   settled_native_side=target["settled_native_side"], exact=target["native_exact_eligible"],
                   certified=target["native_marketwide_certified"], model_correct="", kalshi_correct="")
        if decision:
            for key, ref in (("ticker","ticker"),("settled_side","settled_native_side"),("shorter_payout","control_side")):
                if decision[key] != target[ref]:
                    raise ValueError(f"Contract mismatch {game} {key}")
            if decision['native_exact'] != row['exact'] or decision['certified'] != row['certified']:
                raise ValueError(f"Population mismatch {game}")
            row["model_correct"] = decision["weekly_side"]==decision["settled_side"]
            row["kalshi_correct"] = decision["shorter_payout"]==decision["settled_side"]
            for population, condition in (("observed",True),("exact",row["exact"]=="True"),("certified",row["certified"]=="True")):
                if condition:
                    for k,v in (("graded",1),("model",row["model_correct"]),("kalshi",row["kalshi_correct"])):
                        counts[(game[1],population,k)]+=v
        elif target["settled_native_side"] in ("YES","NO") and 'tie' not in target['status'].lower():
            raise ValueError(f"A signed grade has no earlier decision {game}")
        rows.append(row)
    expected={('winner','observed'):(138,130,192),('spread','observed'):(104,100,193),('total','observed'):(112,101,193),
              ('winner','exact'):(137,129,191),('spread','exact'):(103,99,192),('total','exact'):(111,101,192),
              ('winner','certified'):(137,129,191),('spread','certified'):(96,91,178),('total','certified'):(101,89,175)}
    for pair, values in expected.items():
        actual=tuple(counts[(*pair,k)] for k in ('model','kalshi','graded'))
        if actual!=values:raise ValueError(f"Target receipt mismatch {pair} {actual} {values}")
    destination.mkdir(parents=True,exist_ok=True)
    with (destination/'graded-2026-game-markets.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    with (destination/'matched-accuracy.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(('policy','population','market','correct','kalshi_correct','graded','accuracy','kalshi_accuracy','extra_correct_for_70'))
        for (market,pop),(correct,kalshi,graded) in expected.items():
            w.writerow(('Earlier-settled weekly incumbent',pop,market,correct,kalshi,graded,round(correct/graded,6),round(kalshi/graded,6),max(0,((graded*7+9)//10)-correct)))
    print(f"{len(ledger)} rows, {len(held)} binary decisions, all nine matched scorecards verified")

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('checkpoint','decisions','destination'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();main(a.checkpoint,a.decisions,a.destination)
