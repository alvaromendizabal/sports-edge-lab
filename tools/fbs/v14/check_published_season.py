"""Check the public FBS dashboard against its fixture, quote, pick and policy records."""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path

PRICED = {"spread","total","winner","winner_unrestricted"}
TARGET = "V14_T15_MIN186_UNCAPPED_R1"
STATES = {"TARGET_SELECTION_UNRESOLVED":"unresolved","PROVEN_NO_ELIGIBLE_PAIR":"proven_no_pair",
          "VERIFIED_SELECTED_TARGET":"selected"}


def clock(value):
    if not value:
        raise ValueError("Expected a published clock")
    t = datetime.fromisoformat(value.replace("Z","+00:00"))
    if t.tzinfo is None:
        raise ValueError("Expected a zoned clock")
    return t


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(directory):
    def rows(name):
        with (directory/name).open(encoding="utf-8-sig",newline="") as f:
            return list(csv.DictReader(f))

    meta = json.loads((directory/"publication.json").read_bytes())
    require(meta["target"]==TARGET, "Wrong primary target revision")
    season = rows("season.csv")
    fixtures = {r["game_id"]:r for r in season}
    require(len(fixtures)==len(season)==meta["completed_games"], "Repeated or missing completed fixture")
    target_rows = rows("target-status.csv")
    targets = {(r["game_id"],r["kind"]):r for r in target_rows}
    require(len(targets)==len(target_rows) and set(targets)=={(g,k) for g in fixtures for k in PRICED},
            "Each completed fixture requires a public status for each priced target")
    counts = defaultdict(Counter)
    for (gid,kind),t in targets.items():
        state = STATES.get(t["status"],t["status"])
        counts[kind][state] += 1
        if state!="selected":
            continue
        require(t["ticker"] and clock(fixtures[gid]["kickoff_utc"])-clock(t["cutoff_utc"])==timedelta(minutes=15)
                and clock(t["quote_at_utc"])==clock(t["cutoff_utc"]), "Selected target missing its native ticker or exact clock")
        a,b = (Fraction(t[k]) for k in ("yes_ask","no_ask"))
        dy,dn = 1/a,1/b
        require(0<a<1 and 0<b<1 and a+b>=1 and (dy,dn)==(Fraction(t["d_yes"]),Fraction(t["d_no"])),
                "Bad native reciprocal asks for "+t["ticker"])
        require(kind=="winner_unrestricted" or min(dy,dn)>=Fraction(93,50), "Payout floor violation")
        ranks = t["ranking_tuple"].split()
        distances = abs(dy-2),abs(dn-2)
        require(rank_matches(ranks,distances,t["ticker"]), "Quoted payout and selected rank disagree")
        if kind=="spread":
            require(t["target_id"]==TARGET and Fraction(t["yes_handicap"])==-Fraction(t["no_handicap"])
                    and {t["yes_team"],t["no_team"]}=={t["home"],t["away"]},"Unbound spread terms")
    for kind,states in counts.items():
        for state in ("selected","unresolved","proven_no_pair"):
            require(states[state]==meta["coverage"][kind][state], "Incorrect target coverage for "+kind)
    ledgers = defaultdict(Counter)
    seen = set()
    for r in rows("markets.csv"):
        gid,k = r["game_id"],r["kind"]
        require(gid in fixtures and (gid,k) not in seen,"Repeated public pick or unknown fixture")
        seen.add((gid,k))
        if r["correct"] not in ("True","False"):
            require(r["correct"] in ("", "None"), "Invalid published grade")
            continue
        settlement = r["result"]
        require(settlement in ("YES","NO") and r["side"] in ("YES","NO"),"Unbound grade")
        right = r["side"]==settlement
        require(str(right)==r["correct"]==fixtures[gid][k+"_correct"], "Fixture and contract grade disagree")
        tally = ledgers[k,r["policy_id"]]
        tally["graded"]+=1
        tally["correct"]+=right
        if k in PRICED:
            t=targets[gid,k]
            require((t["ticker"],t["result"],t["target_id"])==(r["ticker"],settlement,r["target_id"]),
                    "Scored contract differs from the selected target")
            control="YES" if Fraction(t["yes_ask"])>Fraction(t["no_ask"]) else "NO"
            require(r["control_side"]==control and r["control_correct"]==str(control==settlement),
                    "Gross-ask control mismatch")
    leaderboard = rows("leaderboard.csv")
    for (kind,policy),actual in ledgers.items():
        matches = [r for r in leaderboard if r["market"]==kind and r["policy_id"]==policy]
        require(any((int(r["correct"]),int(r["graded"]),int(r["wrong"]))==
                    (actual["correct"],actual["graded"],actual["graded"]-actual["correct"]) for r in matches),
                "Leaderboard and game grades disagree for "+policy)
    for k,group in meta["coverage"].items():
        policy = group.get("trained_leader")
        if policy and group["settled"]:
            require((k,policy) in ledgers,"Missing retained-policy ledger for "+k)
    upcoming = rows("next-seven-days.csv")
    require(len({r["game_id"] for r in upcoming})==meta["upcoming_games"],"Upcoming fixture count disagrees")
    for r in upcoming:
        if r.get("scheduled_start_utc"):
            require(clock(r["scheduled_start_utc"])-clock(r["cutoff_utc"])==timedelta(minutes=15),
                    "Incorrect forward deadline")
        if r.get("quote_asof_utc") and r.get("reported_at_utc"):
            require(clock(r["reported_at_utc"])>=clock(r["quote_asof_utc"]),"Pick predates its quote")
    audit=directory/"coverage-audit.json"
    if audit.is_file():
        a=json.loads(audit.read_bytes())
        require(a["completed_fixtures"]==len(fixtures) and a["audited_fixture_targets"]==len(targets)
                and a["spread_target_manifest_sha256"]==meta["spread_target_sha256"],"Wrong audit vintage")
        require(hashlib.sha256((directory/"quote-recovery-queue.csv").read_bytes()).hexdigest()
                ==a["quote_recovery_queue_sha256"],"Changed native recovery queue")
    return {"completed_fixtures":len(fixtures),"fixture_target_statuses":len(targets),
            "graded_policy_rows":sum(m["graded"] for m in ledgers.values()),"upcoming_games":meta["upcoming_games"]}


def rank_matches(values, distances, ticker):
    return (len(values)==3 and values[2]==ticker and
            (Fraction(values[0]),Fraction(values[1]))==(max(distances),sum(distances)))


if __name__=="__main__":
    print(json.dumps(check(Path(sys.argv[1] if len(sys.argv)>1 else "docs/fbs/v14/current")),sort_keys=True))
