"""Build the public FBS landing pages from the verified public board."""
import csv
import hashlib
import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[3]
BOARD = ROOT / "docs/fbs/v15"
CURRENT = BOARD / "current"
PACIFIC = ZoneInfo("America/Los_Angeles")
HOST = "https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site"
MARKETS = ("winner", "spread", "total")


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as src:
        return list(csv.DictReader(src))


def instant(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(PACIFIC)


def pct(value):
    return f"{100 * float(value):.1f}%" if value != "" else "—"


def count_pct(correct, count):
    return f"{correct}/{count} ({100*int(correct)/int(count):.1f}%)" if int(count) else "Unavailable"


def latest_issue(old, new):
    if not old:
        return dict(new)
    def priority(issue):
        final_at_cutoff = issue.get("issue_category") in {"as_issued","at_cutoff","t15_as_issued"}
        return final_at_cutoff, instant(issue.get("quote_utc") or issue["issued_utc"]), instant(issue["issued_utc"])
    if priority(new) < priority(old):
        return old
    same_issue = (instant(old["issued_utc"]) == instant(new["issued_utc"])
                  and old.get("ticker") == new.get("ticker") and old.get("pick") == new.get("pick"))
    return {**(old if same_issue else {}), **{k:v for k,v in new.items() if v}}


def production_source(board, current):
    snapshot = json.loads((current / "sync-receipt.json").read_bytes())
    index = board / "owner-runs/latest.json"
    if not index.is_file():
        return current, snapshot
    pointer = json.loads(index.read_bytes())
    manifest = pointer["manifest_sha256"]
    if manifest == snapshot["manifest_sha256"] or instant(pointer["as_of_utc"]) < instant(snapshot["source_as_of_utc"]):
        return current, snapshot
    if pointer["owner"] != "FBS" or not re.fullmatch(r"[a-f0-9]{64}", manifest):
        raise ValueError("Invalid FBS production owner identity")
    edition = index.parent / manifest
    if json.loads((edition / "receipt.json").read_bytes()) != pointer:
        raise ValueError("Owner pointer differs from its immutable receipt")
    for name in ("season.csv", "coverage.csv", "validation-headlines.csv", "season-leaders.json", "all-upcoming.csv", "next-seven-days.csv"):
        body = (edition / name).read_bytes()
        digest = {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
        if digest != pointer["files"][name]:
            raise ValueError(f"Owner export failed verification: {name}")
    return edition, {"manifest_sha256": manifest, "source_as_of_utc": pointer["as_of_utc"]}


def load_board():
    source_dir, receipt = production_source(BOARD, CURRENT)
    season = rows(source_dir / "season.csv")
    headlines = rows(source_dir / "validation-headlines.csv")
    coverage = rows(source_dir / "coverage.csv")
    verified = receipt["source_as_of_utc"]
    anchor = instant(verified).date()
    by_game = {}
    games = []
    for row in season:
        gid = row["game_id"]
        if gid in by_game:
            raise ValueError(f"Duplicate fixture {gid}")
        start = row["scheduled_start_utc"]
        date = instant(start).date().isoformat() if start else row["date_pt"]
        selections = []
        for prefix in ("winner", "spread_certified", "total_certified", "spread_observed", "total_observed"):
            status = row[prefix + "_status"]
            pick = row[prefix + "_fixed_pick"]
            correct = row[prefix + "_fixed_correct"]
            selections.append([status, pick, correct, row[prefix + "_control_correct"]])
        games.append([date, row["away"], row["home"], row["status"], row["round"], row["away_score"], row["home_score"], selections])
        by_game[gid] = (row, date)
    season_labels = {str(r["season"]) for r in season}
    if len(season_labels) != 1:
        raise ValueError("Mixed fixture seasons")
    year = season_labels.pop()
    metrics = []
    for r in coverage:
        matching = [h for h in headlines if (h["season"], h["kind"], h["evidence_level"]) == (year, r["kind"], r["evidence_level"])]
        fixed = next(h for h in matching if h["track"] == "fixed_incumbent")
        best = next((h for h in matching if h["track"] == "best_observed_validation" and h["family"] == "unrestricted"), {})
        weekly = next((h for h in matching if h["track"] == "earlier_settled_weekly"), {})
        if not (int(fixed["graded"]) == int(fixed["correct"])+int(fixed["wrong"]) and int(r["completed"])+int(r["pending"]) == len(season)):
            raise ValueError("Validation count does not reconcile")
        fields = "kind evidence_level correct wrong graded accuracy matched_n matched_model_correct matched_market_correct model_only market_only wilson_low wilson_high additional_correct_for_70 direct fallback missing as_issued late_issues replays".split()
        metrics.append({**{key:fixed[key] for key in fields}, **{key:r[key] for key in ("unresolved","proven_no_pair","selected","target_id")}, "best":best.get("correct",""),"best_n":best.get("graded",""),"trials":best.get("trials",""),"weekly":weekly.get("correct",""),"weekly_n":weekly.get("graded","")})
    leader_file = source_dir / "season-leaders.json"
    leaders = json.loads(leader_file.read_bytes()) if leader_file.exists() else []
    by_proof = {(r["kind"], r["proof"]): r for r in leaders}
    for m in metrics:
        leader = by_proof.get((m["kind"], m["evidence_level"]))
        if leader:
            if int(m["graded"]) != leader["graded"] or int(m["matched_n"]) != leader["matched_n"]:
                raise ValueError("Season leader population differs from the fixed scorecard")
            m.update(best=leader["correct"], best_n=leader["graded"], trials=leader["comparable_scorecards"],
                     best_matched_low=leader["matched_model_low"], best_matched_high=leader["matched_model_high"],
                     best_matched_kalshi=leader["matched_kalshi"])
    issues = {}
    for source in [source_dir / "all-upcoming.csv", source_dir / "next-seven-days.csv", BOARD / "forward/week.csv"]:
        if not source.is_file():
            continue
        for issue in rows(source):
            key = (issue["game_id"], issue["kind"])
            if key[0] not in by_game or not issue.get("issued_utc") or not issue.get("pick"):
                continue
            game = by_game[key[0]][0]
            if issue.get("kickoff_utc") and game["scheduled_start_utc"] and instant(issue["kickoff_utc"]) != instant(game["scheduled_start_utc"]):
                continue
            if issue.get("cutoff_utc") and game["cutoff_utc"] and instant(issue["cutoff_utc"]) != instant(game["cutoff_utc"]):
                continue
            if source.name == "all-upcoming.csv":
                issue = {**issue, "model_probability": issue["probability"], "issue_category": issue["status"]}
            issues[key] = latest_issue(issues.get(key), issue)
    if issues:
        anchor = max(anchor, max(instant(i["issued_utc"]).date() for i in issues.values()))
    anchor = max(anchor, datetime.now(PACIFIC).date())
    end = anchor + timedelta(days=7)
    week = []
    for gid,(g,date) in sorted(by_game.items(), key=lambda pair:pair[1][0]["scheduled_start_utc"]):
        if not date or not anchor.isoformat() <= date <= end.isoformat(): continue
        picks = []
        for market in MARKETS:
            issue = issues.get((gid,market),{})
            keys = "pick model_probability issue_category quote_utc issued_utc ticker challenger_pick challenger_probability".split()
            picks.append({k:issue.get(k,"") for k in keys})
        week.append({"id":gid,"date":date,"away":g["away"],"home":g["home"],"cutoff":g["cutoff_utc"],"kickoff":g["scheduled_start_utc"],"status":g["status"],"picks":picks})
    study_dir = BOARD / "research/v160"
    analysis = CURRENT / "v160-validation-scorecards.csv"
    analysis_label = "Six registered V160 challenger methods"
    if not analysis.exists():
        analysis = study_dir / "V160_VALIDATION_SCORECARDS.csv"
        analysis_label = "December 6 held-week study on the V159 production return"
    tests = []
    if analysis.is_file():
        candidates = [r for r in rows(analysis) if r["season"] == year and r["policy_id"].startswith("v160_") and r["graded"] != "0"]
        for m in metrics:
            cohort = [r for r in candidates if r["kind"] == m["kind"] and r["evidence_level"] == m["evidence_level"] and all(int(r[k]) == int(m[k]) for k in ("graded", "matched_n", "matched_market_correct"))]
            if not cohort:
                continue
            best = min(cohort,key=lambda r:(-float(r["accuracy"]),float(r["brier"] or "inf"),r["policy_id"]))
            keys = "kind evidence_level policy_id correct graded matched_model_correct matched_market_correct matched_n additional_correct_for_70".split()
            tests.append({k:best[k] for k in keys})
    freeze = CURRENT / "v160-forward-freeze.json"
    if not freeze.is_file():
        freeze = study_dir / "V160_FORWARD_FREEZE.json"
    if freeze.is_file():
        forecasts = json.loads(freeze.read_text())
        for g in week:
            f = next((f for f in forecasts.get("fixtures", forecasts.get("fixture_commitments", [])) if f["game_id"]==g["id"] and f["cutoff_utc"]==g["cutoff"]),{})
            g["transfer"] = {market:{k:call[k] for k in ("pick","pick_probability","issue_class") if k in call} for market,call in f.get("picks",{}).items()}
            g["transfer_issued"] = f.get("as_of_utc","")
            latest = [issues.get((g["id"],m), {}) for m in MARKETS]
            if all(i.get("team8_pick") and i.get("team8_issued_utc") and i.get("team8_probability") for i in latest):
                g["transfer"] = {m:{"pick":i["team8_pick"], "pick_probability":i["team8_probability"], "issue_class":i.get("team8_issue_category",""),"issued_utc":i["team8_issued_utc"]} for m,i in zip(MARKETS,latest)}
                g["transfer_issued"] = max((i["team8_issued_utc"] for i in latest), key=instant)

    qualification = None
    summaries = (path for path in (BOARD / "research").glob("v*/validation-summary.json")
                 if re.fullmatch(r"v[0-9]+-(qualification|validation)", path.parent.name))
    for path in sorted(summaries,
                       key=lambda p: (int(p.parent.name.split("-")[0][1:]), p.parent.name.endswith("-qualification")),
                       reverse=True):
        candidate = json.loads(path.read_bytes())
        if candidate["production_manifest"] == receipt["manifest_sha256"] and candidate["season"] == year:
            qualification = {**candidate, "owner_version":path.parent.name.split("-")[0].upper(),
                             "display_label": "expanded source validation" if path.parent.name.endswith("-validation") else "qualification validation",
                             "report":path.parent.relative_to(BOARD).as_posix()+"/README.md"}
            break

    return {"production_path":source_dir.relative_to(BOARD).as_posix(),"qualification":qualification,"tests":tests,"analysis_label":analysis_label,"version":1,"verified":verified,"manifest":receipt["manifest_sha256"],"year":year,"start":str(anchor),"end":str(end),"metrics":metrics,"games":games,"week":week,"complete":sum(g[3]=="completed" for g in games),"future":sum(g[3]=="upcoming" for g in games),"open":sum(g[3]=="pending_participants" for g in games)}


def block(data,prefix):
    lines=["<!-- FBS_V15_VALIDATION -->", f'## FBS football · {data["year"]} season validation', "",
           f'[Latest verified owner export]({prefix}owner-runs/README.md) · [Rolling pregame board]({prefix}forward/week.md)', "",
           f'As of {instant(data["verified"]):%B %d, %I:%M %p %Z}, the owner has {data["complete"]} completed games, {data["future"]} scheduled games with named teams and {data["open"]} open postseason slots.',"",
           "| Market | Fixed model | Model on matched games | Kalshi on matched games | Unresolved targets |",
           "|---|---:|---:|---:|---:|"]
    for m in data["metrics"]:
        if m["evidence_level"]=="observed":continue
        lines.append(f'| {m["kind"].title()} | {count_pct(m["correct"],m["graded"])} | {count_pct(m["matched_model_correct"],m["matched_n"])} | {count_pct(m["matched_market_correct"],m["matched_n"])} | {m["unresolved"]} |')
    lines+=["","Spreads and totals use the certified T−15 pair with the highest lower gross payout. Season records above use retrospective cutoff-valid predictions.", "",
            f'**Picks · {data["start"]} through {data["end"]}, Pacific**', ""]
    if all(g["date"]!=data["start"] for g in data["week"]):
        lines += [f'No FBS-involved game is scheduled for {data["start"]}.', ""]
    if data["week"]:
        lines+=["| Game | T−15 Pacific | Winner | Spread | Total | Issue |","|---|---|---|---|---|---|"]
    for g in data["week"]:
        picks=[p["pick"]+" "+pct(p["model_probability"]) if p["pick"] else "Pending" for p in g["picks"]]
        category=", ".join(dict.fromkeys(p["issue_category"].replace("_"," ") for p in g["picks"] if p["issue_category"]))
        deadline = instant(g["cutoff"]).strftime("%b %d, %I:%M %p %Z") if g["cutoff"] else "Time pending"
        lines.append(f'| {g["away"] or "TBD"} vs {g["home"] or "TBD"} | {deadline} | '+" | ".join(picks)+" | "+(category or "Pending")+" |")
    if any("best_matched_low" in m for m in data["metrics"]):
        lines += ["", "**Highest comparable 2026 validation scores**. Rankings used 2026 outcomes.", "",
                  "| Market | Correct / graded | Matched model / Kalshi | Matched games |",
                  "|---|---:|---:|---:|"]
        for m in data["metrics"]:
            if m["evidence_level"] == "observed" or "best_matched_low" not in m:
                continue
            low, high = m["best_matched_low"], m["best_matched_high"]
            value = str(low) if low == high else f"{low}–{high}"
            lines.append(f'| {m["kind"].title()} | {m["best"]}/{m["best_n"]} | {value} / {m["best_matched_kalshi"]} | {m["matched_n"]} |')
        lines += ["", f"[Production comparison and direct/fallback coverage]({prefix}{data['production_path']}/README.md) · [Full upcoming season]({prefix}forward/postseason-20261207/README.md)"]
    if data["tests"]:
        lines += ["", "**" + data["analysis_label"] + "** · Best of six registered challengers on held-out games. The choice among the six uses 2026 validation outcomes.", ""]
        for m in data["tests"]:
            if m["evidence_level"] == "observed": continue
            lines.append(f'- {m["kind"].title()} · {count_pct(m["correct"],m["graded"])}. Matched model {m["matched_model_correct"]}/{m["matched_n"]}, Kalshi {m["matched_market_correct"]}/{m["matched_n"]}.')
    qa = data.get("qualification")
    if qa:
        lines += ["", f"**{qa['owner_version']} {qa['display_label']}** · [Updated coverage, scorecards and native proof]({prefix}{qa['report']})", "",
                  "| Market | Fixed model | Matched model / Kalshi | Unresolved finals |", "|---|---:|---:|---:|"]
        for r in qa["metrics"]:
            if r["evidence_level"] == "observed":
                continue
            lines.append(f'| {r["kind"].title()} | {r["correct"]}/{r["graded"]} | '
                         f'{r["matched_model_correct"]} / {r["matched_market_correct"]} ({r["matched_n"]} games) | {r["unresolved"]} |')
    ablation_summary = CURRENT / "held-week-ablations.json"
    if ablation_summary.is_file():
        runs = json.loads(ablation_summary.read_bytes())
        lines += ["", f"[Production feature-removal comparisons]({prefix}current/held-week-ablations.json) · "
                  f"{runs['completed']} of {runs['registered']} completed on held weeks. "
                  f"The last recorded comparison computed {runs['new']} and reused {runs['reused']}."]
    panel = BOARD / "research/held-week-panel-20261207/scorecards.csv"
    if panel.is_file():
        sample = [r for r in rows(panel) if (r["season"], r["market"], r["population"], r["policy"]) ==
                  (data["year"], "total", "certified", "sport_calibration")]
        if sample and int(sample[0]["matched_n"]):
            r = sample[0]
            lines += ["", f"[December 7 held-week classifier study]({prefix}research/held-week-panel-20261207/README.md). "
                      f"On {r['season']} certified totals the score-distribution classifier got "
                      f"{r['matched_model_correct']}/{r['matched_n']} right. The matched Kalshi control got {r['kalshi_correct']}/{r['matched_n']} right. "
                      f"Independently issued grades for this classifier: {r['as_issued']}."]
    lines+=["",f"[Held-week tests, uncertainty and transfer results]({prefix}research/v160/README.md) · [Live dashboard]({HOST}) · [Latest verified owner export]({prefix}owner-runs/README.md) · [Season scorecards]({prefix}{data['production_path']}/README.md) · [Every fixture]({prefix}{data['production_path']}/season.csv) · [Forward issues]({prefix}forward/week.csv) · [Proof and coverage gaps]({prefix}{data['production_path']}/coverage-gaps.csv.gz)","<!-- /FBS_V15_VALIDATION -->"]
    return "\n".join(lines)


def main():
    data=load_board()
    (BOARD/"dashboard-data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",",":"))+"\n")
    for name,prefix in (("README.md","docs/fbs/v15/"),("tracks/ncaaf/README.md","../../docs/fbs/v15/"),("docs/fbs/README.md","v15/"),("docs/fbs/v15/README.md","")):
        path=ROOT/name
        src=path.read_text()
        updated,count=re.subn(r"<!-- FBS_V15_VALIDATION -->.*?<!-- /FBS_V15_VALIDATION -->",lambda _:block(data,prefix),src,flags=re.S)
        if count>1: raise ValueError(f"Duplicate board in {path}")
        path.write_text(updated if count else block(data,prefix)+"\n\n"+src)

if __name__=="__main__":
    main()
