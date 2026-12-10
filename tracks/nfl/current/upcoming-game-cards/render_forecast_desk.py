"""Render the NFL desk from verified, issued records and matched validation outputs.

This is a publication step. It does not fit a model, acquire a quote, issue a pick,
or launch an owner. An optional verified owner return updates the public inputs
only after the game, contract and observation clocks have been matched.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
from collections import defaultdict
from fractions import Fraction
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
MARKETS = ("winner", "spread", "total")
TITLES = {"winner": "Winners", "spread": "Spreads", "total": "Totals"}
CURRENT_FIELDS = ["game_id", "away", "home", "kickoff_utc", "market", "model_name", "pick", "purchased_side", "gross", "fixed_control", "quote_utc", "receipt_utc", "issue_utc", "source_status", "decision_score", "probability_basis", "contract_design"]
PROVENANCE_FIELDS = ["model_id", "model_artifact_sha256", "availability_lane", "direct_forecast", "decision_source", "feature_cutoff_utc", "feature_available_utc", "original_forecast_issue_utc", "original_forecast_availability_utc", "model_selection_utc", "last_training_settlement_utc", "week_lock_utc", "selection_utc", "input_identity", "provenance_note"]
PROVENANCE_FIELDS += ["model_validation_identity", "projection_input_provenance_sha256", "fitted_state_sha256", "feature_artifact_sha256", "feature_artifact_content_sha256", "feature_schema_sha256", "feature_policy_id", "feature_max_dependency_available_utc", "original_forecast_available_utc", "training_label_seasons", "direct_head_used", "feature_entry_sha256", "model_validation_recipe", "history_artifact_sha256"]
CURRENT_FIELDS += PROVENANCE_FIELDS
PREVIEW_FIELDS = ["game_id", "week", "away", "home", "kickoff_utc", "market", "model_id", "model_name", "validation_horizon", "validation_correct", "validation_graded", "matched_control_correct", "pick", "side", "ticker", "pick_gross", "fixed_control", "model_probability", "probability_basis", "quote_utc", "quote_available_utc", "quote_status", "selection_utc", "issue_utc", "target_utc", "status", "feature_freeze_utc", "nominal_week_lock_utc", "prior_settled", "independent_graded", "identity", "component_evidence_sha256"]


def read_csv(path):
    with (gzip.open(path, "rt", newline="") if path.suffix == ".gz" else path.open(newline="")) as stream:
        return list(csv.DictReader(stream))


def csv_text(rows, fields=None):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fields or list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def read_json(path, default=None):
    return json.loads(path.read_text()) if path.is_file() else default


def read_js(path):
    text = path.read_text()
    return json.loads(text[text.index("=") + 1:].strip().rstrip(";"))


def write_js(path, name, payload):
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    path.write_text(f"window.{name}={text};\n")


def instant(value):
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def clock(value):
    return instant(value).astimezone(PT).strftime("%b %-d, %-I:%M:%S %p PT") if value else "Unavailable"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def truth(value):
    return str(value).lower() in {"true", "1"}


def retained_issue(row):
    """Source disposition, rather than relative quote age, establishes retention."""
    return any(word in row.get("source_status", "").lower() for word in ("retained", "last known"))


def board_window(publication_utc, fixtures):
    start = instant(publication_utc).astimezone(PT).date()
    end = start + dt.timedelta(days=7)
    schedule = []
    for row in fixtures:
        kickoff = row.get("scheduled_start_utc")
        if not kickoff or not start <= instant(kickoff).astimezone(PT).date() <= end:
            continue
        schedule.append({"game_id": row["game_id"], "away": row["away"], "home": row["home"], "kickoff_utc": kickoff, "status": row["status"], "week": row["week"]})
    schedule.sort(key=lambda r: (instant(r["kickoff_utc"]), r["game_id"]))
    if start.month == end.month and start.year == end.year:
        label = f'{start.strftime("%B %-d")}–{end.strftime("%-d, %Y")}'
    else:
        label = f'{start.strftime("%B %-d, %Y")} – {end.strftime("%B %-d, %Y")}'
    return start, end, label, schedule


def public_stage_progress(owner_return):
    """Publish stage names and counters without private paths or event details."""
    source = owner_return / "progress-before-publication.json"
    final_source = owner_return.parent / "FINAL_PROGRESS.json"
    if not final_source.is_file():
        final_source = owner_return.parent / "progress-live.json"
    if not source.is_file() or not final_source.is_file():
        return None
    history, final = read_json(source), read_json(final_source)
    if "progress" not in final:
        independent = read_json(owner_return.parent / "independent_verification.json")
        terminal = read_json(owner_return / "TERMINAL_STATUS.json")
        assert independent["all_member_hashes_and_sizes_verified"]
        assert independent["run_id"] == terminal["run_id"]
        assert independent["package_sha256"] == terminal["package_sha256"]
        assert final["complete"] and not final["failed"]
        final = dict(final, progress=dict(final), run_id=independent["run_id"], manifest_sha256=independent["manifest_sha256"], package_sha256=independent["package_sha256"], total_stages=final["stage_total"])
    assert final["run_id"] == read_json(owner_return / "TERMINAL_STATUS.json")["run_id"]
    assert final["completed_steps"] == final["total_steps"]
    plan = final["stage_plan"]
    offsets, subtotal = {}, 0
    for index, stage in enumerate(plan, 1):
        offsets[index] = subtotal
        subtotal += stage["total_substages"]
    latest = {}
    for event in history["events"] + [final["progress"]]:
        if event.get("step_id"):
            latest[event["step_id"]] = event
    steps = []
    for event in latest.values():
        index = offsets[event["stage_index"]] + event["step_index"]
        assert event["completed_steps"] >= index
        steps.append(dict(index=index, stage_index=event["stage_index"], stage=event["stage"], substage_index=event["step_index"], substage=event["step"], status="Completed", completed_utc=event["utc"]))
    steps.sort(key=lambda row: row["index"])
    assert [row["index"] for row in steps] == list(range(1, final["total_steps"] + 1))
    return dict(schema="NFL_V15_PUBLIC_COMPLETED_PROGRESS_V1", run_id=final["run_id"], manifest_sha256=final["manifest_sha256"], package_sha256=final["package_sha256"], state="Completed production snapshot; no live run implied", completed_utc=final["progress"]["utc"], completed_stages=final["completed_stages"], total_stages=final["total_stages"], completed_substages=final["completed_steps"], total_substages=final["total_steps"], stages=plan, steps=steps, invocation=history["invocation"], science=history["science"], historical_sources=history["history"], source_sha256={"progress_history": digest(source), "final_progress": digest(final_source)})


def public_model_label(value):
    """Keep family names public while preserving exact recipes in owner evidence."""
    if " / " not in value and " | " not in value:
        return value
    if value.startswith("Team residual"):
        return "Team-residual winner model"
    if value.startswith("Joint score"):
        return "Joint score distribution"
    if value.startswith("N202"):
        return "N202 · archived NFL score distribution"
    if value.startswith("N231issued"):
        return "N231 · issued NFL score distribution"
    if value.startswith("Xraw"):
        return "Archived XGBoost margin model"
    if value.startswith("Native residual"):
        return "Market-residual model"
    if "analogues" in value:
        return "Historical score analogues"
    raise ValueError("A private policy label needs an explicit public family alias")


def wilson(correct, count):
    if not count:
        return None
    z = 1.959963984540054
    p = correct / count
    scale = 1 + z * z / count
    center = (p + z * z / (2 * count)) / scale
    half = z * math.sqrt(p * (1 - p) / count + z * z / (4 * count * count)) / scale
    return [100 * (center - half), 100 * (center + half)]


def bind_model_provenance(rows, receipt):
    """Attach clock meanings only to the exact issued model/input/price identity."""
    evidence = {(r["game_id"], r["market"]): r for r in receipt.get("rows", [])}
    for row in rows:
        proof = evidence.get((row["game_id"], row["market"]))
        if not proof:
            continue
        for field in ("quote_utc", "issue_utc", "pick"):
            assert proof[field] == row[field], (row["game_id"], row["market"], field)
        for field in ("model_id", "input_identity"):
            if row.get(field):
                assert proof[field] == row[field], (row["game_id"], row["market"], field)
        for field in PROVENANCE_FIELDS:
            if field in proof:
                row[field] = proof[field] if proof[field] is not None else ""
        # A provider refresh cannot supply a missing original forecast clock.
        for field in ("feature_cutoff_utc", "feature_available_utc", "last_training_settlement_utc", "week_lock_utc", "selection_utc"):
            if row.get(field):
                assert instant(row[field]) <= instant(row["issue_utc"]), (row["game_id"], field)
    return rows


def weekly_issue(row):
    return dict(game=row["game_id"], market=row["market"], view="latest", pick=row["pick"], quote=row["quote_utc"], issue=row["issue_utc"], received=row.get("receipt_utc", ""), model=row["model_name"], gross=row["gross"], target="", status=row.get("source_status", ""), contract_design=row.get("contract_design", ""), **{field: row.get(field, "") for field in PROVENANCE_FIELDS})


def owner_issues(public, provenance=None):
    """Export already issued directions; never turn a refreshed check into an issue."""
    issued = public / "reviewed-primary"
    if (issued / "all-upcoming/champion-picks.csv").is_file():
        issued = issued / "all-upcoming"
    champions = read_csv(issued / "champion-picks.csv")
    winners = {r["game_id"]: r for r in read_csv(issued / "current-team-winner-picks.csv")}
    result = []
    for original in champions:
        r = dict(original)
        team = winners.get(r["game_id"]) if r["market"] == "winner" else None
        newer = team and team.get("pick") and (not r.get("quote_utc") or instant(team["quote_utc"]) >= instant(r["quote_utc"]))
        if not newer and not r.get("pick"):
            continue
        if newer:
            p = float(team["away_model_probability"])
            result.append(dict(game_id=team["game_id"], away=team["away"], home=team["home"], kickoff_utc=team["kickoff_utc"], market="winner", model_name=team["model_name"], pick=team["pick"], purchased_side="YES", gross=f'{float(Fraction(team["pick_gross"])):.2f}', fixed_control=team["control"], quote_utc=team["quote_utc"], receipt_utc=team["quote_available_utc"], issue_utc=team["issue_utc"], source_status=team["status"], decision_score=f'{p if team["pick"] == team["away"] else 1-p:.6f}', probability_basis="Market-adjusted model estimate", contract_design=team["contract_design"]))
        else:
            result.append(dict(game_id=r["game_id"], away=r["away"], home=r["home"], kickoff_utc=r["kickoff_utc"], market=r["market"], model_name=r["model_name"], pick=r["pick"], purchased_side=r["side"], gross=f'{float(Fraction(r["pick_gross"])):.2f}', fixed_control=r["fixed_control"], quote_utc=r["quote_utc"], receipt_utc=r["quote_available_utc"], issue_utc=r["issue_utc"], source_status=r["status"], decision_score=f'{float(r["side_probability"]):.6f}', probability_basis=r["probability_basis"], contract_design=r.get("contract_design") or "same_native_ticker_yes_no_pair"))
        chosen = team if newer else r
        result[-1].update({field: chosen.get(field, "") for field in PROVENANCE_FIELDS})
        if newer and not result[-1]["availability_lane"]:
            result[-1]["availability_lane"] = "earlier_settled_residual_two_team_yes"
        if chosen.get("direct_head_used") not in (None, ""):
            result[-1]["direct_forecast"] = chosen["direct_head_used"]
        if chosen.get("original_forecast_available_utc"):
            result[-1]["original_forecast_availability_utc"] = chosen["original_forecast_available_utc"]
        if not result[-1]["model_artifact_sha256"] and chosen.get("history_artifact_sha256"):
            result[-1]["model_artifact_sha256"] = chosen["history_artifact_sha256"]
    for r in result:
        assert instant(r["quote_utc"]) <= instant(r["receipt_utc"]) <= instant(r["issue_utc"]) < instant(r["kickoff_utc"]), r["game_id"]
    expected = {(r["game_id"], r["market"]) for r in champions if r.get("pick")} | {(r["game_id"], "winner") for r in winners.values() if r.get("pick")}
    assert len(result) == len({(r["game_id"], r["market"]) for r in result}) == len(expected)
    return bind_model_provenance(result, provenance or {})


def update_preview_sources(data, source):
    """Publish already issued one-day previews as a separate, rounded record."""
    original = source / "upcoming-one-day-public.csv"
    owner_refresh = original.exists()
    if owner_refresh:
        receipt_source = source / "owner-receipt.json"
        owner_receipt = read_json(receipt_source)
        assert digest(original) == owner_receipt["files"][original.name]
        receipt = dict(read_json(data / "one-day-preview-receipt.json"))
        receipt.update(source_production_run=read_json(data / "current-production-receipt.json")["run_id"],
                       source_manifest_sha256=read_json(data / "current-production-receipt.json")["manifest_sha256"],
                       source_issued_rows_sha256=digest(original),
                       refresh_preserves_original_selection_and_training=True)
    else:
        original = source / "first-issues-public.csv"
        receipt_source = source / "first-issues-public-receipt.json"
        receipt = read_json(receipt_source)
        assert digest(original) == receipt["first_issues_public_sha256"]
    assert receipt["source_production_run"] == read_json(data / "current-production-receipt.json")["run_id"]
    rows = read_csv(original)
    assert len(rows) == receipt["issues"] == len({(r["game_id"], r["market"]) for r in rows})
    previous = {r["game_id"]: r for r in read_csv(data / "one-day-preview-picks.csv")} if (data / "one-day-preview-picks.csv").exists() else {}
    for row in rows:
        assert row["market"] == "spread" and row["validation_horizon"] == "T-1d"
        assert instant(row["quote_utc"]) <= instant(row["quote_available_utc"]) <= instant(row["issue_utc"]) < instant(row["target_utc"]) < instant(row["kickoff_utc"])
        assert instant(row["selection_utc"]) <= instant(row["issue_utc"])
        assert instant(row["kickoff_utc"]) - instant(row["target_utc"]) == dt.timedelta(days=1)
        assert instant(row["feature_freeze_utc"]) <= instant(row["issue_utc"])
        assert row["status"] == "Early preview; one-day target still ahead"
        prior = previous.get(row["game_id"])
        if owner_refresh and prior:
            for field in ("selection_utc", "feature_freeze_utc", "nominal_week_lock_utc", "prior_settled", "model_id"):
                assert row[field] == prior[field], (row["game_id"], field)
            assert instant(row["issue_utc"]) >= instant(prior["issue_utc"])
        row.setdefault("quote_status", "Retained earlier authenticated quote" if prior and row["identity"] == prior["identity"] else "Authenticated current provider capture")
        row["model_name"] = "One-day disagreement-calibrated policy"
        row["model_probability"] = f'{float(row["model_probability"]):.3f}'
        row["pick_gross"] = f'{float(Fraction(row["pick_gross"])):.2f}'
    rows.sort(key=lambda r: (instant(r["kickoff_utc"]), r["game_id"]))
    output = data / "one-day-preview-picks.csv"
    encoded = csv_text([{field: row[field] for field in PREVIEW_FIELDS} for row in rows], PREVIEW_FIELDS)
    if output.exists() and output.read_text() != encoded:
        prior = read_csv(output)
        archive_clock = max(instant(r["issue_utc"]) for r in prior).strftime("%Y%m%dT%H%M%SZ")
        archive = data / "prior-issues" / archive_clock / output.name
        archive.parent.mkdir(parents=True, exist_ok=True)
        if archive.exists():
            assert archive.read_bytes() == output.read_bytes(), "A prior preview issue is immutable"
        else:
            archive.write_bytes(output.read_bytes())
    output.write_text(encoded)
    if "first_issues_public_sha256" in receipt:
        receipt["source_first_issues_public_sha256"] = receipt.pop("first_issues_public_sha256")
    retained = [r for r in rows if "Retained" in r["quote_status"]]
    receipt.update(model="One-day disagreement-calibrated policy", source_receipt_sha256=digest(receipt_source), published_issues_sha256=digest(output), display_rounding="Probability to three decimals; payout multiple to two decimals. Original issue and quote clocks remain exact.", all_issue_clocks_verified=True, exact_one_day_issues=0, primary_issues_unchanged=True,
                   issue_utc=max((r["issue_utc"] for r in rows), key=instant), fresh_current_quotes=len(rows)-len(retained),
                   retained_quotes=[{k:r[k] for k in ("game_id","quote_utc","quote_available_utc","issue_utc")} for r in retained],
                   new_issue_rows=sum(not previous.get(r["game_id"]) or previous[r["game_id"]]["identity"] != r["identity"] for r in rows),
                   original_issues_archived=True)
    (data / "one-day-preview-receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")


def synchronize_rank_descriptions(data, ranks):
    """Refresh descriptive metadata while preserving every ballot and grade."""
    season = read_js(data / "season-data.js")
    for row in ranks:
        panel = season["ranks"]["|".join((row["population"], row["deadline"], row["market"]))]
        entry = next(r for r in panel if r[0] == int(row["rank"]))
        assert entry[2:5] == [int(row[k]) for k in ("correct", "graded", "control_correct")]
        entry[1], entry[5] = row["model"], row["inputs"]
    write_js(data / "season-data.js", "NFL_SEASON", season)
    names = {(r["population"], r["deadline"], r["market"], r["rank"]): r["model"] for r in ranks}
    weekly = read_csv(data / "top-five-by-week.csv")
    for row in weekly:
        row["candidate"] = names[row["population"], row["deadline"], row["market"], row["rank"]]
    (data / "top-five-by-week.csv").write_text(csv_text(weekly))
    book = read_js(data / "week-data.js")
    book["weeklyRanks"] = weekly
    write_js(data / "week-data.js", "NFL_WEEKS", book)


def update_sources(data, research, owner_return, issued_source=None, ranking_source=None):
    """Bind newer owner ballots to the already published contracts and source clocks."""
    public = owner_return / "public"
    issued_public = (issued_source / "public" if (issued_source / "public").is_dir() else issued_source) if issued_source else public
    rankings = ranking_source or public / "weekly-committee"
    issued_primary = issued_public / "reviewed-primary"
    if (issued_primary / "all-upcoming/champion-picks.csv").is_file():
        issued_primary = issued_primary / "all-upcoming"
    sources = {"champion": issued_primary / "champion-picks.csv", "winner": issued_primary / "current-team-winner-picks.csv", "ranks": rankings / "top-five.csv", "ballots": rankings / "top-five-game-ballots.csv.gz"}
    received = owner_issues(issued_public, read_json(data / "current-model-provenance.json", {}))
    prior = read_csv(data / "current-issued-picks.csv")
    # Preserve a later concurrent publication, if one exists, rather than overwriting it.
    combined = {(r["game_id"], r["market"]): {f: r.get(f, "") for f in CURRENT_FIELDS} for r in prior}
    for row in received:
        key = row["game_id"], row["market"]
        if key not in combined or instant(row["issue_utc"]) >= instant(combined[key]["issue_utc"]):
            combined[key] = row
    current = sorted(combined.values(), key=lambda r: (r["kickoff_utc"], r["game_id"], MARKETS.index(r["market"])))
    encoded = csv_text(current, CURRENT_FIELDS)
    old_path = data / "current-issued-picks.csv"
    if old_path.read_text() != encoded:
        old_time = max(instant(r["issue_utc"]) for r in prior).strftime("%Y%m%dT%H%M%SZ")
        archive = data / "prior-issues" / old_time / "current-issued-picks.csv"
        archive.parent.mkdir(parents=True, exist_ok=True)
        if archive.exists():
            assert archive.read_bytes() == old_path.read_bytes(), "An issue archive must be immutable"
        else:
            archive.write_bytes(old_path.read_bytes())
        old_path.write_text(encoded)

    season = read_js(data / "season-data.js")
    string_fields = set(season["stringFields"])
    rows = [{field: season["strings"][a[i]] if i in string_fields else a[i] for i, field in enumerate(season["fields"])} for a in season["rows"]]
    index = {(r["view"], r["deadline"], r["market"], r["game"]): r for r in rows}
    ranks = read_csv(research / "top-five.csv")
    rank_map = {(r["population"], r["deadline"], r["market"], r["rank"]): r for r in ranks}
    native_ranks = read_csv(sources["ranks"])
    assert len(ranks) == len(native_ranks) == 210
    for r in native_ranks:
        safe = rank_map[r["population"], r["deadline"], r["market"], r["rank"]]
        assert r["distinct_native_vote_sha256"].startswith(safe["vote_record"])
        assert (r["correct"], r["graded"], r["control_correct"]) == (safe["correct"], safe["graded"], safe["control_correct"])

    ballots = read_csv(sources["ballots"])
    weekly = defaultdict(lambda: [0, 0, 0])
    checked = 0
    for r in ballots:
        key = r["population"], r["deadline"], r["market"], r["game_id"]
        old = index[key]
        assert old["ticker"] == r["ticker"] and instant(old["quote"]) == instant(r["quote_utc"]), key
        group = r["population"], r["deadline"], r["market"], r["rank"], r["week"]
        weekly[group][0] += int(truth(r["correct"]))
        weekly[group][1] += 1
        weekly[group][2] += int(truth(r["control_correct"]))
        if r["rank"] == "1":
            label = old["offer_a" if r["model_side"] == "YES" else "offer_b"].split(" · ", 1)[0]
            control = old["offer_a" if r["control_side"] == "YES" else "offer_b"].split(" · ", 1)[0]
            assert label and control, key
            old.update(pick=label, control=control, correct=int(truth(r["correct"])), control_correct=int(truth(r["control_correct"])))
            checked += 1
    assert checked == 7989
    # Keep every missing row; changing a leader must not change its target or denominator.
    for key, safe in rank_map.items():
        if key[-1] != "1":
            continue
        panel = [r for r in rows if (r["view"], r["deadline"], r["market"]) == key[:3] and r["correct"] is not None]
        assert (sum(r["correct"] for r in panel), len(panel), sum(r["control_correct"] for r in panel)) == (int(safe["correct"]), int(safe["graded"]), int(safe["control_correct"])), key
    season["ranks"] = {}
    for r in ranks:
        key = "|".join((r["population"], r["deadline"], r["market"]))
        season["ranks"].setdefault(key, []).append([int(r["rank"]), r["model"], int(r["correct"]), int(r["graded"]), int(r["control_correct"]), r["inputs"]])
    for group in season["ranks"].values():
        group.sort(key=lambda r: r[0])
    strings, lookup = [], {}
    packed = []
    for row in rows:
        values = []
        for i, field in enumerate(season["fields"]):
            value = row[field]
            if i in string_fields:
                if value not in lookup:
                    lookup[value] = len(strings)
                    strings.append(value)
                value = lookup[value]
            values.append(value)
        packed.append(values)
    season.update(strings=strings, rows=packed)
    write_js(data / "season-data.js", "NFL_SEASON", season)
    safe_weekly = []
    for (population, deadline, market, rank, week), (correct, graded, control) in sorted(weekly.items()):
        safe_weekly.append(dict(population=population, deadline=deadline, market=market, week=week, rank=rank, candidate=rank_map[population, deadline, market, rank]["model"], correct=correct, graded=graded, control_correct=control))
    (data / "top-five-by-week.csv").write_text(csv_text(safe_weekly))
    book = read_js(data / "week-data.js")
    book["weeklyRanks"] = safe_weekly
    # Historical and horizon-specific issues retain their original identities.
    book["issues"] = [r for r in book["issues"] if r["view"] != "latest"] + [weekly_issue(r) for r in current]
    for issue in book["issues"]:
        issue["model"] = public_model_label(issue.get("model", ""))
    write_js(data / "week-data.js", "NFL_WEEKS", book)
    runtime = read_csv(public / "asof-t15-registered-validation.csv")
    (data / "current-weekly-frozen-validation.csv").write_text(csv_text(runtime))
    progress = public_stage_progress(owner_return)
    if progress:
        (data / "current-stage-progress.json").write_text(json.dumps(progress, indent=2, sort_keys=True) + "\n")
    verification = dict(source_run=read_json(owner_return / "TERMINAL_STATUS.json")["run_id"], checked_leader_ballots=checked, checked_ranked_ballots=len(ballots), panels=len(season["ranks"]), source_sha256={k: digest(v) for k, v in sources.items()}, original_contract_and_quote_clocks_preserved=True, current_issued_rows=len(current), original_issues_preserved=True)
    ranking_receipt = read_json(rankings / "verification.json", {}) if ranking_source else {}
    capture_receipt = read_json(issued_public / "current-refresh-publication-receipt.json", {})
    if not capture_receipt and issued_source:
        capture_receipt = read_json(issued_source / "RETURN.json", {})
    if not capture_receipt and issued_source:
        published_capture = read_json(data / "current-quote-refresh.json", {})
        published_hashes = published_capture.get("source_sha256", {})
        if published_hashes.get("champion_picks") == digest(sources["champion"]) and published_hashes.get("current_team_winner_picks") == digest(sources["winner"]):
            capture_receipt = published_capture
    verification.update(ranking_class="Separate registered comparison on the verified production targets" if ranking_source else "Recovered production rankings", ranking_registration_sha256=ranking_receipt.get("registration_sha256"), ranking_source_manifest_sha256=ranking_receipt.get("source_manifest_sha256"), quote_capture_run_id=capture_receipt.get("run_id"), quote_capture_completed_utc=capture_receipt.get("completed_utc") or capture_receipt.get("generated_utc"))
    (data / "forecast-desk-source-verification.json").write_text(json.dumps(verification, indent=2, sort_keys=True) + "\n")


def shell(title, active, body, scripts=""):
    nav = [("index.html", "Forecast desk", "desk"), ("all-deadlines.html", "All deadlines", "deadlines"), ("weekly-matchups.html", "All 18 weeks", "weeks"), ("season-review.html", "193-game ledger", "season")]
    links = "".join('<a href="' + url + '"' + (' aria-current="page"' if key == active else '') + '>' + name + '</a>' for url, name, key in nav)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="NFL forecasts and matched Kalshi validation, with every game, cutoff and original issue clock."><title>{escape(title)} · Sports Edge Lab NFL</title><link rel="stylesheet" href="forecast-desk.css"></head>
<body data-page="{active}"><a class="skip" href="#main">Skip to content</a><header class="masthead"><div class="frame"><a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">SE</span><span>SPORTS EDGE LAB<small>NFL RESEARCH · 2026</small></span></a><nav aria-label="Main navigation">{links}</nav></div></header><main id="main">{body}</main><footer class="footer frame"><div><b>Sports Edge Lab · NFL</b><p>Published evidence snapshot. Quote, forecast and issue times remain distinct.<br>Historical results include season selection exposure. Future performance is unproven.</p></div><div class="footer-links"><a href="current-issued-picks.csv">Issued picks CSV</a><a href="current-model-provenance.json">Model clocks and recipe identities</a><a href="reviewed-top-five.csv">Top five CSV</a><a href="coverage.html">Complete fixture inventory</a><a href="postseason-slots.csv">Postseason slots</a><a href="forecast-desk-source-verification.json">Source verification</a><a href="publication-history.html">Earlier published pages</a><a href="https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v15/nfl/owner.md">V15 research protocol</a></div></footer><script src="forecast-desk-data.js"></script><script src="forecast-provenance.js" defer></script>{scripts}<script src="forecast-desk.js" defer></script></body></html>'''


def scorecards(coverage):
    blocks = []
    for market in MARKETS:
        row = next(r for r in coverage if r["price_rule"] == "strict" and r["deadline"] == "T-15m exact" and r["market"] == market)
        c, n, control = int(row["correct"]), int(row["graded"]), int(row["matched_control_correct"])
        pct = 100 * c / n
        lower, upper = wilson(c, n)
        gap = max(0, math.ceil(.7 * n) - c)
        blocks.append(f'<article class="scorecard"><div class="scorecard-top"><span>{TITLES[market]}</span><span class="pill {"green" if not gap else ""}">{"70% on this panel" if not gap else str(gap)+" more for 70%"}</span></div><div class="metric-main">{pct:.2f}<span>%</span></div><p><b>{c}/{n}</b> correct · Kalshi <b>{control}/{n}</b></p><div class="performance-bar" aria-hidden="true"><i style="width:{pct:.3f}%"></i><b style="left:70%"></b><span style="left:{100*control/n:.3f}%"></span></div><div class="bar-key"><span>Model</span><span>70% reference</span></div><p class="small">95% Wilson interval {lower:.1f}–{upper:.1f}%</p><p class="model-name">{escape(row["leader"])}</p></article>')
    return '<div class="scorecards">'+''.join(blocks)+'</div>'


def latest_changes(payload):
    production, refresh, cycle = payload["production"], payload["quote_refresh"], payload["cycle"]
    cards = []
    if production:
        cards.append('<article class="panel"><h3>Verified owner production</h3><p><b>' + escape(clock(production.get("completed_utc"))) + '</b></p><p>' + f'{production.get("stages_done", 0)}/{production.get("stages_total", 0)} stages · {production.get("substages_done", 0)}/{production.get("substages_total", 0)} substages · {production.get("execution_failures", 0)} execution failures.' + '</p><a class="text-link" href="#execution">Inspect completed stages</a></article>')
    if refresh:
        capture_summary = f'{refresh.get("new_current_rows", 0)} newly issued selections and {refresh.get("retained_prior_rows", 0)} retained original selections.'
        if "fresh_quote_rows" in refresh:
            capture_summary = f'{refresh["issued_rows"]} published selections: {refresh["fresh_quote_rows"]} use the new capture and {refresh["earlier_quote_rows"]} use earlier authenticated quotes.'
        cards.append('<article class="panel"><h3>Current quote capture</h3><p><b>' + escape(clock(refresh.get("capture_completed_utc") or refresh.get("completed_utc"))) + '</b></p><p>' + capture_summary + ' Quote, issue and completed production clocks stay separate.</p><a class="text-link" href="current-quote-refresh.json">Read the capture receipt</a></article>')
    research = cycle.get("research")
    if research:
        cards.append('<article class="panel"><h3>' + escape(research["title"]) + '</h3><p>' + escape(research["summary"]) + '</p><a class="text-link" href="' + escape(research["report_url"], quote=True) + '">Review the new comparison</a></article>')
    if not cards:
        return ""
    return '<section id="latest-cycle"><div class="section-heading"><div><span class="eyebrow">LATEST VERIFIED CHANGES</span><h2>This publication, with its clocks.</h2></div><a class="text-link" href="#execution">Owner delivery and progress</a></div><div class="explain-grid">' + ''.join(cards) + '</div></section>'


def common_cohort_card(payload):
    cohort = payload.get("common_cohort", {})
    if not cohort:
        return ""
    n = len(cohort["games"])
    cells = []
    for market in MARKETS:
        row = cohort["markets"][market]
        assert row["graded"] == n
        cells.append(f'<tr><td>{TITLES[market]}</td><td>{row["correct"]}/{n}</td><td>{row["control_correct"]}/{n}</td></tr>')
    return f'<details class="panel"><summary>Compare all three markets on the same {n} games</summary><p>This common exact-T−15 subset uses identical games across all markets, with each policy and its shorter-payout control on the same native contract. The headline panels above retain each market’s full graded denominator. These remain retrospective, selection-exposed validation results.</p><div class="table-wrap"><table><thead><tr><th>Market</th><th>Reviewed policy</th><th>Matched control</th></tr></thead><tbody>{"".join(cells)}</tbody></table></div><a href="matched-191-validation.json">Game identities and matched comparison proof</a></details>'


def live_recipe_card(payload):
    receipt = payload.get("live_recipe_validation", {})
    panels = receipt.get("scorecards", [])
    winner_audit = payload.get("winner_recipe_validation", {})
    winner_bridge = payload.get("winner_recipe_bridge", {})
    rows = []
    for market in MARKETS:
        current = [r for r in payload["issues"] if r["market"] == market]
        identities = {r.get("model_id", "") for r in current}
        lanes = {r.get("availability_lane", "") for r in current}
        artifacts = {r.get("model_artifact_sha256", "") for r in current}
        matched = next((r for r in panels if r["market"] == market and r["population"] == "exact" and identities == {r["model_id"]} and lanes == {r["availability_lane"]} and artifacts == {r.get("model_artifact_sha256", receipt.get("n202_artifact_sha256"))}), None)
        label = current[0]["model_name"] if current else "No issued recipe in this window"
        if matched:
            count, correct = matched["graded"], matched["correct"]
            record = f'<b>{correct}/{count}</b><small>{100*correct/count:.2f}% · exact T−15<br>{matched["direct"]} direct / {matched["fallback"]} fallback</small>'
            control = f'{matched["control_correct"]}/{count}'
            note = 'Restored original frozen forecasts, with the current fallback rule.'
        else:
            record, control = "No verified matched replay", "Unavailable for this exact recipe/design"
            note = receipt.get("winner", {}).get("reason", "The recipe, artifact, input-availability rule and contract design must all match the scored record.") if market == "winner" else "Current issued inputs do not match a verified recipe replay in this receipt."
        if market == "winner" and winner_audit.get("status") == "PASS" and winner_bridge.get("status") == "PASS":
            two_yes = [r for r in current if r.get("contract_design") == "two_independently_purchasable_team_yes_contracts"]
            identity_match = two_yes and {r.get("model_validation_identity") for r in two_yes} <= set(winner_bridge["current_model_validation_identities"])
            history_match = two_yes and {r.get("history_artifact_sha256") for r in two_yes} <= set(winner_bridge["current_eligible_history_sha256"])
            if identity_match and history_match:
                assert winner_audit["input_identity"] == winner_bridge["historical_audit_input_identity"]
                panel = next(r for r in winner_audit["panels"] if r["selection"] == "ontime-first" and r["horizon"] == "T-15m")
                assert panel["model_id"] == winner_audit["identity"]["model_id"]
                count, correct = panel["graded"], panel["correct"]
                record = f'<b>{correct}/{count}</b><small>{100*correct/count:.2f}% · at or before T−15<br>{panel["priced"]}/193 priced · 1 tie · {len(panel["no_verified_two_yes_prices"])} missing<br>Exact / certified grades: 0 / 0</small>'
                control = f'{panel["control_correct"]}/{count}'
                note = f'Two independently purchasable team YES offers. Same fixed learning rule; each historical week uses its own earlier-only training state. Applies to {len(two_yes)} of {len(current)} winner picks in this window; the retained native-pair pick has a separate design.'
        rows.append('<tr><td>' + TITLES[market] + '</td><td>' + escape(label) + '<small>' + escape(note) + '</small></td><td>' + record + '</td><td>' + control + '</td></tr>')
    winner_details = ""
    if winner_audit.get("status") == "PASS":
        horizon_rows = []
        for horizon in ("T-5d", "T-1d", "T-1h", "T-15m"):
            panel = next(r for r in winner_audit["panels"] if r["selection"] == "ontime-first" and r["horizon"] == horizon)
            horizon_rows.append(f'<tr><td>{escape(horizon.replace("-", "−"))}</td><td>{panel["on_time_correct"]}/{panel["on_time_graded"]}</td><td>{panel["on_time_control_correct"]}/{panel["on_time_graded"]}</td><td>{panel["on_time_priced"]}/193</td><td>{panel["later_than_nominal_target_priced"]}</td></tr>')
        winner_details = '<details class="panel"><summary>Winner contract design, cutoff coverage and every missing game</summary><p>The current two-team-YES rule has a separately audited observed population. At or before T−15 its median source quote is 19m 24s before kickoff; three quotes are older than one day and the oldest is 9d 17h 44m. All prices were recovered retrospectively. Original pregame forecast issues and independent forward grades remain zero.</p><div class="table-wrap"><table><thead><tr><th>Target</th><th>On-time model</th><th>Matched control</th><th>On-time prices</th><th>Later-price fallbacks excluded</th></tr></thead><tbody>' + ''.join(horizon_rows) + '</tbody></table></div><p>The one-day and five-day rows above exclude later-than-target fallback prices. The full audit retains those broader policy populations separately.</p><div class="delivery-links"><a href="current-winner-recipe-validation.json">Same-design replay and missing game IDs</a><a href="current-winner-recipe-bridge.json">Current issued identity bridge</a><a href="current-winner-missing-games.csv">Missing and tied games CSV</a></div></details>'
    return '<section id="live-models"><div class="section-heading"><div><span class="eyebrow">THE RECIPES MAKING THE CURRENT PICKS</span><h2>Current recipe validation</h2></div><a class="text-link" href="current-recipe-validation.json">Recipe and availability evidence</a></div><p class="section-intro">This table binds the issued recipe, frozen model artifact, available forecast set and contract design. The archived top-five comparison below retains its original missing-input and fallback decisions. Both are retrospective validation records; independent settled forward grades remain zero.</p><div class="table-wrap"><table class="recipe-table"><thead><tr><th>Market</th><th>Current recipe and input rule</th><th>Matched replay and population</th><th>Shorter-payout control</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div><p class="annotation recipe-note"><strong>Why the records differ.</strong> Restoring a previously unavailable forecast can replace a fallback and change the pick. The winner’s observed two-team-YES record is a separate contract population from the archived exact native YES/NO record. All comparisons show their own denominators and timing rules.</p>' + winner_details + '</section>'


def research_history(payload):
    cycle = payload.get("cycle", {})
    cards = []
    for key, label in (("research", "Latest registered comparison"), ("previous_research", "Earlier registered comparison")):
        item = cycle.get(key)
        if not item:
            continue
        cards.append('<article><span class="eyebrow">' + label + '</span><h3>' + escape(item["title"]) + '</h3><p>' + escape(item["summary"]) + '</p><a href="' + escape(item["report_url"], quote=True) + '">Dated study, counters and evidence</a></article>')
    return '<section id="research"><div class="section-heading"><div><span class="eyebrow">REUSED WORK + REGISTERED CHALLENGERS</span><h2>Research, by verified comparison</h2></div></div><div class="study-list">' + ''.join(cards) + '</div><p class="small">Each study retains its own searched, reused and newly fitted counts. A useful no-gain result remains part of the record. <a href="all-deadlines.html#coverage">Inspect the remaining source-evidence gaps</a>.</p></section>'


def preserve_current_entrypoints(data):
    """Keep exact earlier HTML bytes while sending current bookmarks to live views."""
    aliases = {"dashboard.html": "index.html", "validation-and-progress.html": "index.html#execution", "current-owner-progress/index.html": "../index.html#execution", "weeks.html": "weekly-matchups.html", "model-review.html": "all-deadlines.html"}
    history_path = data / "entry-archive-receipt.json"
    history = read_json(history_path, {"schema": "NFL_CURRENT_ENTRY_ARCHIVES_V1", "entries": []})
    for name, target in aliases.items():
        source = data / name
        if not source.exists():
            continue
        original = source.read_bytes()
        if b'data-current-entry-redirect="true"' in original:
            continue
        sha = hashlib.sha256(original).hexdigest()
        archived = source.with_name(source.stem + "-archived-" + sha[:12] + ".html")
        if archived.exists():
            assert archived.read_bytes() == original
        else:
            archived.write_bytes(original)
        record = dict(entry=name, archived=str(archived.relative_to(data)), bytes=len(original), sha256=sha, current_target=target)
        if record not in history["entries"]:
            history["entries"].append(record)
        source.write_text('<!doctype html><html lang="en" data-current-entry-redirect="true"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=' + escape(target, quote=True) + '"><title>Current NFL forecast desk</title></head><body><main><h1>The current NFL forecast desk</h1><p><a href="' + escape(target, quote=True) + '">Open the current board and owner status</a>.</p><p>This earlier entry is preserved as a dated archive: <a href="' + escape(archived.name, quote=True) + '">earlier published page</a>. Its old counts do not identify the current owner run.</p></main></body></html>\n')
    history_path.write_text(json.dumps(history, indent=2, sort_keys=True) + "\n")
    links = ''.join('<li><a href="' + escape(r["archived"], quote=True) + '">' + escape(r["entry"]) + '</a><p>Preserved HTML · ' + str(r["bytes"]) + ' bytes · SHA-256 <code>' + r["sha256"] + '</code></p></li>' for r in history["entries"])
    (data / "publication-history.html").write_text(shell("Earlier published pages", "history", '<section class="entry-history"><span class="eyebrow">PRESERVED PUBLICATION HISTORY</span><h1>Earlier pages, clearly dated.</h1><p>These are exact copies of earlier entry-page HTML. Their historical run counts and issue clocks remain unchanged; linked datasets may have newer editions. <a href="index.html">Open the current forecast desk</a> for the verified current publication.</p><ul>' + links + '</ul><a href="entry-archive-receipt.json">Archive integrity receipt</a></section>'))


def desk(coverage, payload):
    snapshot = payload["snapshot"]
    previews = payload.get("previews", [])
    preview_receipt = payload.get("preview_receipt", {})
    five = payload.get("five_day_preview_receipt", {})
    five_note = f'<div class="annotation"><b>New five-day leader: {five.get("rows", 0)} spread previews.</b> Issued {escape(clock(five.get("issue_utc")))}. {five.get("issued_by_five_day_target", 0)} before the five-day target; {five.get("late_current_previews", 0)} later pregame previews. Original targets and clocks remain visible. <a href="five-day-preview-picks.csv">Download five-day-model picks</a> · <a href="five-day-preview-receipt.json">Issue receipt</a>.</div>' if five else ""
    preview_hero = f'<p>{len(previews)} one-day spread previews · {escape(clock(preview_receipt.get("issue_utc")))}</p>' if previews else ""
    if five:
        preview_hero += f'<p>{five.get("rows", 0)} five-day-model spread previews · {escape(clock(five.get("issue_utc")))}</p>'
    preview_note = f'<div class="annotation"><b>One-day policy: {len(previews)} early spread previews.</b> Latest issue {escape(clock(preview_receipt.get("issue_utc")))}; {preview_receipt.get("fresh_current_quotes", 0)} current quotes and {len(preview_receipt.get("retained_quotes", []))} earlier authenticated quote. Each preview retains its own selection, training freeze, target, quote and issue clock. <a href="one-day-preview-picks.csv">Download the previews</a> · <a href="one-day-preview-receipt.json">Source receipt</a>.</div>' if previews else ""
    return f'''<section class="hero"><div class="frame hero-grid"><div><span class="eyebrow">THE NFL FORECAST DESK</span><h1>2026 NFL.<br><em>The forecast desk.</em></h1><p>The complete season record, current winner, spread and total picks, and the five strongest reviewed policies at every deadline. Each decision carries its quote, issue time and evidence.</p><div class="hero-actions"><a class="button mint" href="#picks">Open the latest picks</a><a class="button outline" href="all-deadlines.html">Compare all deadlines</a><a class="button outline" href="#execution">Owner delivery</a></div></div><aside class="hero-aside"><span class="eyebrow">CURRENT PUBLISHED SNAPSHOT</span><strong>{snapshot['fixtures']} games<span> / {snapshot['picks']} current picks</span></strong><p>{escape(snapshot['window_label'])} · Pacific time</p><dl><div><dt>Newest quote</dt><dd>{escape(clock(snapshot['latest_quote']))}</dd></div><div><dt>Current primary issue</dt><dd>{escape(clock(snapshot['latest_issue']))}</dd></div><div><dt>Earlier valid prices retained</dt><dd>{snapshot['retained']} market decisions</dd></div></dl><a href="current-issued-picks.csv">Download current picks and clocks</a>{preview_hero}</aside></div></section>
<div class="frame page-body">{latest_changes(payload)}{live_recipe_card(payload)}<section id="validation"><div class="section-heading"><div><span class="eyebrow">ARCHIVED 2026 DECISION RECORDS</span><h2>Archived best observed at exact T−15</h2></div><a class="text-link" href="all-deadlines.html">All populations and top five</a></div><p class="section-intro">All 193 completed fixtures stay in the audit. Each model faces the shorter-payout control on the same games and contracts. The original forecast-availability and fallback decisions are retained. These archived policies were selected after reviewing 2026 results; their independent forward record remains unavailable. Wilson intervals describe these fixed panels and do not adjust for the model search.</p>{scorecards(coverage)}<div class="annotation"><b>193 fixtures, explained.</b> Exact quotes cover 192 games. Dallas–Seattle has an eligible quote 4m 24s before T−15. The Giants–Washington tie removes one binary winner grade. At or before T−15, coverage reaches all 193 prices: winners 139/192, spreads 116/193 and totals 122/193.</div>{common_cohort_card(payload)}</section>
<section id="picks"><div class="section-heading"><div><span class="eyebrow">LATEST AVAILABLE PREGAME</span><h2>Today and the next seven days</h2></div><a class="text-link" href="weekly-matchups.html">Browse every week</a></div><div class="filterbar"><label>Game day<select id="desk-day"><option value="all">All dates</option></select></label><label class="grow">Find a team<input id="desk-search" type="search" placeholder="Team or matchup" autocomplete="off"></label><span id="pick-count" role="status"></span></div><p id="today-status" class="section-intro"></p>{preview_note}{five_note}<div id="desk-picks" class="game-grid"></div><noscript><p>Open <a href="current-issued-picks.csv">the issued picks CSV</a> for every selection and clock.</p></noscript><p class="small">Spreads and totals use the native pair with the highest lower payout across both sides, with no floor or cap. A price check does not rewrite an earlier issue time. Point estimates come from their dated archived score model.</p></section>
<section id="other-future"><div class="section-heading"><div><span class="eyebrow">ADDITIONAL AVAILABLE KALSHI MARKETS</span><h2>Other quoted upcoming games</h2></div><a class="text-link" href="weekly-matchups.html">All scheduled weeks</a></div><p class="section-intro">These fixtures fall outside the primary eight-date window. Every already-issued selection keeps its own quote, issue and model-input clocks. A quoted market without an issued model decision carries its specific source disposition.</p><div class="filterbar"><label class="grow">Find an additional team<input id="future-search" type="search" placeholder="Team or matchup" autocomplete="off"></label><span id="future-count" role="status"></span></div><div id="future-picks" class="game-grid"></div><p class="small"><a href="future-market-dispositions.csv">Future market coverage and reasons</a> · <a href="current-issued-picks.csv">All issued selections</a></p></section>
<section id="models"><div class="section-heading"><div><span class="eyebrow">MODEL SELECTION, MADE CLEAR</span><h2>What makes the picks?</h2></div></div><div class="explain-grid"><article class="panel"><span class="card-number">01</span><h3>Recipe, inputs and fallback are one policy</h3><p>Team residuals, calibrated Huber/Ridge and reversed Extra Trees provide the current market decisions. Each issued card now identifies its exact recipe, model artifact, direct or fallback branch, and separate input clocks.</p><p>The archived totals record <b>122/192</b> includes 180 direct decisions and 12 fallbacks. A replay that restores every original forecast is a different availability rule. Its verified record appears in the current-recipe table.</p></article><article class="panel"><span class="card-number">02</span><h3>What “6 / 6 / 11” meant</h3><p>Those were Week 1 totals records, all out of 16: <b>6</b> for the weekly selector, <b>6</b> for the fixed control, and <b>11</b> for the ordinary T−120 model with 2025 calibration.</p><p>The ordinary model finished <b>118/192</b> on the archived exact season panel. Compare it with the exact current recipe and availability rule above, as well as the preserved top-five records.</p></article><article class="panel"><span class="card-number">03</span><h3>Best observed and proven best</h3><p>Season leaders maximize the accuracy seen in this completed sample. Weekly policies freeze from earlier settled games. Independent forward evaluation uses untouched, genuinely issued future decisions.</p><p><b>0 independent settled exact grades</b> are established for these promoted settings. “Certified” establishes the market-menu choice; it does not certify model skill.</p></article></div></section>
<section id="weekly-policy"><div class="section-heading"><div><span class="eyebrow">A SEPARATE, FIXED COMPARISON</span><h2>Runtime weekly policy validation</h2></div></div><p class="section-intro">The registered runtime policy is distinct from the season-selected leaders above. Its weekly selections use only earlier settled games. The table retains that policy’s own results and same-contract benchmark.</p><div class="table-wrap"><table><thead><tr><th>Market</th><th>Correct / graded</th><th>Accuracy</th><th>Matched Kalshi</th><th>95% Wilson interval</th></tr></thead><tbody id="runtime-policy"></tbody></table></div></section>
{research_history(payload)}
<section id="execution"><div class="section-heading"><div><span class="eyebrow">OWNER EXECUTION</span><h2>Completed run and next launch</h2></div></div><div id="execution-summary" class="panel"></div><div id="release-summary" class="release-panel"></div><p class="small">The completed production record and the qualified package for your next invocation are shown separately. File names, byte counts, hashes and the guarded command identify the delivered execution code.</p><p class="small">Run the guarded command in your SageMaker Space terminal to start the next main run. The executable completes available work, saves its return and exits; future games and settlements do not hold it open.</p></section></div>'''


def deadlines():
    return '''<section class="page-hero frame"><span class="eyebrow">MATCHED KALSHI VALIDATION</span><h1>Every deadline. Same rules.</h1><p>Compare all 42 market and evidence populations, with five distinct ranked ballots in each. Every percentage retains its graded denominator and matched control.</p></section><div class="frame page-body"><section><div class="filterbar"><label>Price population<select id="deadline-rule"><option value="strict">Strict · at or before the deadline</option><option value="ontime-first">On time first · later pregame fallback</option><option value="nearest">Closest pregame · either side</option></select></label><label>Before kickoff<select id="deadline-time"></select></label><label>Market<select id="deadline-market"><option value="winner">Winner</option><option value="spread">Spread</option><option value="total">Total</option></select></label></div><p id="deadline-note" class="annotation"></p><div id="deadline-metrics" class="scorecards"></div><div class="section-heading"><h2>Top five reviewed policies</h2><a class="text-link" href="reviewed-top-five.csv">Download all 210 rankings</a></div><p class="section-intro">Ranked by observed current-season accuracy. Separate vote records identify distinct policies even when they share a model family or score. Inputs are summarized; original forecasts and target clocks stay attached to the ledger.</p><div class="table-wrap"><table><thead><tr><th>Rank</th><th>Model and inputs</th><th>Correct / graded</th><th>Accuracy</th><th>Matched Kalshi</th><th>Independent grades</th></tr></thead><tbody id="deadline-ranks"></tbody></table></div><a id="deadline-ledger" class="button dark" href="season-review.html">Inspect all 193 game rows</a><details class="panel model-catalog"><summary>What differs among the reviewed reliability models?</summary><p>The earlier 24-variant study compared family contexts, smoothing and earlier-week weighting. The new 24-variant continuation compares flat, hierarchical and market-price-conditioned reliability on two family contexts, with two smoothing and two history choices. Every fit and election uses only earlier settled games. The new leading five-day policy uses flat smoothing; hierarchy alone did not beat the previous leader. The top five show their actual inputs and training method.</p><div class="table-wrap"><table><thead><tr><th>Variant</th><th>Input families</th><th>Probability smoothing</th><th>Earlier-week weighting</th></tr></thead><tbody id="variant-catalog"></tbody></table></div><a href="reviewed-model-details.json">Download model descriptions and provenance</a></details></section><section id="coverage"><div class="section-heading"><div><span class="eyebrow">FULL DENOMINATOR ACCOUNTING</span><h2>Coverage across the season</h2></div></div><div class="table-wrap"><table><thead><tr><th>Strict deadline</th><th>Winner</th><th>Spread</th><th>Total</th></tr></thead><tbody id="coverage-summary"></tbody></table></div><div class="explain-grid"><article class="panel"><h3>Observed at or before</h3><p>The latest usable paired price must be no later than the deadline. A missing cutoff book can use an earlier authenticated observation. Its true age remains visible.</p></article><article class="panel"><h3>Exact T−15</h3><p>The source establishes the native price exactly 15 minutes before kickoff. An earlier or later snapshot is not upgraded to this class.</p></article><article class="panel"><h3>Certified exact menu</h3><p>The exact pair is best across the competing menu, with other candidates observed or ruled out by sufficient evidence. This is contract coverage, not independent model validation.</p></article></div><p class="annotation">The Giants–Washington tie is ungraded for binary team-winner accuracy. Dallas–Seattle has a verified quote 4m 24s before T−15; the next observed provider clock is 36 seconds late. All 193 fixtures stay visible under every selection.</p><details class="panel"><summary>Every missing strict early-price cell · 66 records</summary><div class="table-wrap"><table><thead><tr><th>Game</th><th>Market</th><th>Deadline</th><th>Evidence disposition</th></tr></thead><tbody id="early-gaps"></tbody></table></div></details></section></div>'''


def weeks():
    return '''<section class="page-hero frame"><span class="eyebrow">THE COMPLETE REGULAR-SEASON SCHEDULE</span><h1>All 18 weeks.</h1><p>Every fixture, its market decisions, and the source clocks behind them. Upcoming games show the current three-market board plus separately issued one-day and five-day model previews; completed games use the selected historical population.</p></section><div class="frame page-body"><section><div class="filterbar"><label>Week<select id="weekno"></select></label><label>Historical price selection<select id="basis"><option value="strict">Strict deadline</option><option value="ontime-first">On time first, later fallback</option><option value="nearest">Closest pregame</option></select></label><label>Historical deadline<select id="horizon"></select></label><label>Upcoming picks<select id="future"><option value="latest">Current picks + reviewed previews</option><option value="five-day-preview">New five-day model previews</option><option value="one-day-preview">New one-day spread previews</option><option value="five">Strict five-day issues</option><option value="one-strict">Earlier strict one-day spread issues</option><option value="one">One-day issues</option><option value="hour">One-hour issues</option></select></label></div><div class="section-heading"><div><h2 id="title">Weekly matchups</h2><p id="caption"></p></div></div><p class="annotation">Historical side policies are retrospective season selections. Each week’s displayed result grades that same policy; it does not imply the policy was selected before that week. The separately frozen runtime policy is reported on the forecast desk.</p><div id="metrics" class="scorecards"></div><div id="cards" class="game-grid"></div></section><section id="ranks"><div class="section-heading"><h2>Weekly results for the season’s top five</h2><label>Market<select id="rank-market"><option value="winner">Winner</option><option value="spread">Spread</option><option value="total">Total</option></select></label></div><div class="table-wrap"><table><thead><tr><th>Season rank</th><th>Model and inputs</th><th>This week</th><th>Matched Kalshi</th><th>Season record</th></tr></thead><tbody id="weekly-rank"></tbody></table></div></section><section><div class="section-heading"><h2>Matched timing comparison</h2></div><div class="filterbar"><label>Deadlines<select id="pair"><option value="T-5d,T-1d">Five days / one day</option><option value="T-1d,T-1h">One day / one hour</option><option value="T-1h,T-15m">One hour / fifteen minutes</option></select></label><label>Required match<select id="contracts"><option value="all">Same games</option><option value="same">Same games and contracts</option></select></label></div><p class="small">This preserved comparison retains its own dated horizon policies. The updated top-five election above is a separate review.</p><div class="table-wrap"><table><thead><tr><th>Market</th><th>Paired</th><th>Earlier correct</th><th>Later correct</th><th>Control earlier / later</th><th>Gains / losses</th></tr></thead><tbody id="comparison"></tbody></table></div></section></div>'''


def season_page():
    return '''<section class="page-hero frame"><span class="eyebrow">ALL 193 COMPLETED FIXTURES</span><h1>Every game stays in view.</h1><p>Inspect the selected policy, fixed control, contract, quote distance and original source clocks. Missing evidence and ties remain explicit.</p></section><div class="frame page-body"><section><div class="filterbar"><label>Price population<select id="basis"><option value="strict">Strict deadline</option><option value="ontime-first">On time first, later fallback</option><option value="nearest">Closest pregame</option></select></label><label>Deadline<select id="deadline"></select></label><label>Market<select id="market"><option value="winner">Winner</option><option value="spread">Spread</option><option value="total">Total</option></select></label></div><p id="explain" class="annotation"></p><div class="scorecards"><article class="scorecard"><span>Season-selected model</span><div class="metric-main" id="record"></div><p id="count"></p></article><article class="scorecard"><span>Same-contract Kalshi control</span><div class="metric-main" id="market-rate"></div><p id="market-count"></p></article><article class="scorecard"><span>Distance from 70%</span><div class="metric-main smaller" id="target"></div><p id="target-detail"></p></article></div><p class="small">These are validation-game forecasts reviewed after the season outcomes. Best-observed selection exposure remains attached; no training accuracy is shown. The original source issue time does not become the issue time of a later policy replay.</p></section><section><h2>Five reviewed policies</h2><div class="table-wrap"><table><thead><tr><th>Rank</th><th>Model and inputs</th><th>Correct / graded</th><th>Accuracy</th><th>Matched control</th></tr></thead><tbody id="ranks"></tbody></table></div></section><section><div class="section-heading"><h2>Fixture ledger</h2><a class="text-link" href="all-deadlines.html">Compare every deadline</a></div><div class="filterbar"><label class="grow">Team or matchup<input id="team" type="search" placeholder="Find a team" autocomplete="off"></label><label>Week<select id="week"><option value="">All weeks</option></select></label><label>Outcome<select id="kind"><option value="">Every fixture</option><option value="absent">Ungraded</option><option value="late">Later pregame price</option><option value="won">Model gain over control</option><option value="lost">Model loss to control</option></select></label></div><p id="shown" role="status"></p><div class="table-wrap"><table><thead><tr><th>Fixture and evidence</th><th>Model pick</th><th>Control pick</th><th>Quote distance</th></tr></thead><tbody id="games"></tbody></table></div></section></div>'''


def render(data, research, owner_return=None, issued_source=None, ranking_source=None, publication_utc=None, early_preview_source=None):
    if owner_return:
        update_sources(data, research, owner_return, issued_source, ranking_source)
    elif issued_source or ranking_source:
        raise ValueError("Source updates require the separately verified --owner-return for historical binding")
    if early_preview_source:
        update_preview_sources(data, early_preview_source)
    ranks = read_csv(research / "top-five.csv")
    synchronize_rank_descriptions(data, ranks)
    coverage = read_csv(research / "deadline-coverage.csv")
    gaps = read_csv(research / "early-market-audit.csv")
    provenance = read_json(data / "current-model-provenance.json", {})
    current = bind_model_provenance(read_csv(data / "current-issued-picks.csv"), provenance)
    forecasts = {r["game_id"]: r for r in read_csv(data / "score-projections.csv")}
    source_verified = read_json(data / "forecast-desk-source-verification.json", {})
    runtime = read_csv(data / "current-weekly-frozen-validation.csv") if (data / "current-weekly-frozen-validation.csv").exists() else []
    quote_refresh = read_json(data / "current-quote-refresh.json", {})
    publication_utc = publication_utc or quote_refresh.get("completed_utc") or max((r["issue_utc"] for r in current), key=instant)
    all_fixtures = read_csv(data / "official-fixtures.csv")
    start, end, window_label, schedule = board_window(publication_utc, all_fixtures)
    fixture_ids = {r["game_id"] for r in schedule}
    visible = [r for r in current if r["game_id"] in fixture_ids]
    disposition_path = data / "future-market-dispositions.csv"
    future_dispositions = read_csv(disposition_path) if disposition_path.exists() else []
    issued_ids = {r["game_id"] for r in current if instant(r["kickoff_utc"]) > instant(publication_utc)}
    quoted_ids = {r["game_id"] for r in future_dispositions if r.get("quote_utc") or truth(r.get("quote_available", "")) or truth(r.get("provider_event_available", "")) or r.get("provider_event_id")}
    extra_ids = (issued_ids | quoted_ids) - fixture_ids
    future_schedule = [dict(game_id=r["game_id"], away=r["away"], home=r["home"], kickoff_utc=r["scheduled_start_utc"], status=r["status"], week=r["week"]) for r in all_fixtures if r["game_id"] in extra_ids and r.get("scheduled_start_utc") and instant(r["scheduled_start_utc"]) > instant(publication_utc)]
    future_schedule.sort(key=lambda r: (instant(r["kickoff_utc"]), r["game_id"]))
    future_issues = [r for r in current if r["game_id"] in extra_ids]
    preview_path = data / "one-day-preview-picks.csv"
    preview_receipt = read_json(data / "one-day-preview-receipt.json", {})
    previews = read_csv(preview_path) if preview_path.exists() else []
    if previews:
        assert digest(preview_path) == preview_receipt["published_issues_sha256"]
        leader = next(r for r in ranks if (r["population"], r["deadline"], r["market"], r["rank"]) == ("strict", "T-1d", "spread", "1"))
        for row in previews:
            assert [row[k] for k in ("validation_correct", "validation_graded", "matched_control_correct")] == [leader[k] for k in ("correct", "graded", "control_correct")]
    five_day_path = data / "five-day-preview-picks.csv"
    five_day_receipt = read_json(data / "five-day-preview-receipt.json", {})
    five_day_previews = read_csv(five_day_path) if five_day_path.exists() else []
    if five_day_previews:
        assert digest(five_day_path) == five_day_receipt["published_issues_sha256"]
        five_day_leader = next(r for r in ranks if (r["population"], r["deadline"], r["market"], r["rank"]) == ("strict", "T-5d", "spread", "1"))
        for row in five_day_previews:
            assert [row[k] for k in ("validation_correct", "validation_graded", "matched_control_correct")] == [five_day_leader[k] for k in ("correct", "graded", "control_correct")]
            assert instant(row["quote_utc"]) <= instant(row["quote_available_utc"]) <= instant(row["issue_utc"]) < instant(row["kickoff_utc"])
            assert instant(row["kickoff_utc"]) - instant(row["target_utc"]) == dt.timedelta(days=5)
            assert truth(row["issued_by_target"]) == (instant(row["issue_utc"]) <= instant(row["target_utc"]))
    book = read_js(data / "week-data.js")
    book["issues"] = [r for r in book["issues"] if r["view"] != "latest"] + [weekly_issue(r) for r in current]
    book["issues"] = [r for r in book["issues"] if r["view"] != "five-day-preview"] + [dict(game=r["game_id"], market=r["market"], view="five-day-preview", pick=r["pick"], quote=r["quote_utc"], issue=r["issue_utc"], model=r["model_name"], gross=r["pick_gross"], target=r["target_utc"], ticker=r["ticker"], status=r["status"], quote_status=r["quote_status"], received=r["quote_available_utc"], control=r["fixed_control"], probability=r["model_probability"], validation_correct=r["validation_correct"], validation_graded=r["validation_graded"], control_correct=r["matched_control_correct"], independent_graded=r["independent_graded"], issued_by_target=r["issued_by_target"]) for r in five_day_previews]
    book["issues"] = [r for r in book["issues"] if r["view"] != "one-day-preview"] + [dict(game=r["game_id"], market=r["market"], view="one-day-preview", pick=r["pick"], quote=r["quote_utc"], issue=r["issue_utc"], model=r["model_name"], gross=r["pick_gross"], target=r["target_utc"], ticker=r["ticker"], status=r["status"], quote_status=r["quote_status"], received=r["quote_available_utc"], control=r["fixed_control"], probability=r["model_probability"], validation_correct=r["validation_correct"], validation_graded=r["validation_graded"], control_correct=r["matched_control_correct"], independent_graded=r["independent_graded"]) for r in previews]
    write_js(data / "week-data.js", "NFL_WEEKS", book)
    previews = [r for r in previews if r["game_id"] in fixture_ids]
    if previews:
        source_verified.update(one_day_preview_rows=len(previews), one_day_preview_issue_utc=preview_receipt["issue_utc"], one_day_preview_sha256=digest(preview_path), one_day_preview_receipt_sha256=digest(data / "one-day-preview-receipt.json"), one_day_previews_are_separate_early_issues=True)
        (data / "forecast-desk-source-verification.json").write_text(json.dumps(source_verified, indent=2, sort_keys=True) + "\n")
    five_day_previews = [r for r in five_day_previews if r["game_id"] in fixture_ids]
    newest = max((r["quote_utc"] for r in visible if r["quote_utc"]), key=instant, default=None)
    latest_issue = max((r["issue_utc"] for r in visible if r["issue_utc"]), key=instant, default=None)
    snapshot = dict(fixtures=len(schedule), picks=len(visible), latest_quote=newest, latest_issue=latest_issue, retained=sum((r["game_id"], r["market"], r["issue_utc"]) in {(v["game_id"], v["market"], v["issue_utc"]) for v in quote_refresh["retained"]} for r in visible) if isinstance(quote_refresh.get("retained"), list) else sum(retained_issue(r) for r in visible), window_start=start.isoformat(), window_end=end.isoformat(), window_label=window_label, publication_as_of_utc=publication_utc, quote_capture_utc=quote_refresh.get("completed_utc"), today_fixtures=sum(instant(r["kickoff_utc"]).astimezone(PT).date()==start for r in schedule), missing_issue_rows=len(schedule)*3-len(visible), source_run=source_verified.get("source_run"))
    payload = dict(common_cohort=read_json(data / "matched-191-validation.json", {}), snapshot=snapshot, schedule=schedule, issues=visible, future_schedule=future_schedule, future_issues=future_issues, future_dispositions=future_dispositions, provenance=provenance, live_recipe_validation=read_json(data / "current-recipe-validation.json", {}), winner_recipe_validation=read_json(data / "current-winner-recipe-validation.json", {}), winner_recipe_bridge=read_json(data / "current-winner-recipe-bridge.json", {}), five_day_previews=five_day_previews, five_day_preview_receipt=five_day_receipt, previews=previews, preview_receipt=preview_receipt, model_details=read_json(data / "reviewed-model-details.json", {}), projections=forecasts, coverage=coverage, ranks=ranks, gaps=gaps, runtime=runtime, qualification=read_json(data / "qualified-owner.json", {}), delivery=read_json(data / "current-delivery.json", {}), production=read_json(data / "current-production-receipt.json", {}), progress=read_json(data / "current-stage-progress.json", {}), quote_refresh=quote_refresh, cycle=read_json(data / "current-cycle-summary.json", {}), evidence=read_json(research / "evidence.json", {}))
    write_js(data / "forecast-desk-data.js", "NFL_DESK", payload)
    (data / "reviewed-top-five.csv").write_text(csv_text(ranks))
    (data / "deadline-coverage-current.csv").write_text(csv_text(coverage))
    (data / "index.html").write_text(shell("Forecast desk", "desk", desk(coverage, payload)))
    (data / "all-deadlines.html").write_text(shell("All deadlines", "deadlines", deadlines()))
    (data / "weekly-matchups.html").write_text(shell("All 18 weeks", "weeks", weeks(), '<script src="season-data.js"></script><script src="week-data.js"></script><script src="week-board.js" defer></script>'))
    (data / "season-review.html").write_text(shell("193-game ledger", "season", season_page(), '<script src="season-data.js"></script><script src="season-review.js" defer></script>'))
    preserve_current_entrypoints(data)
    print(json.dumps(dict(pages=4, window_start=start.isoformat(), window_end=end.isoformat(), fixtures=len(schedule), issues=len(visible), separate_early_previews=len(previews), latest_quote=newest, latest_issue=latest_issue, coverage_rows=len(coverage), rankings=len(ranks), original_issues_preserved=True), sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--research", type=Path)
    parser.add_argument("--owner-return", type=Path, help="An already byte-verified owner return; no execution occurs")
    parser.add_argument("--issued-source", type=Path, help="An optional newer, byte-verified quote-refresh return; only existing issues are read")
    parser.add_argument("--ranking-source", type=Path, help="An optional verified merged top-five and ballot directory")
    parser.add_argument("--early-preview-source", type=Path, help="Already issued, receipt-verified one-day previews; never creates a model issue")
    parser.add_argument("--publication-utc", help="The actual publication or capture clock defining today's Pacific date window; never an issue clock rewrite")
    args = parser.parse_args()
    research_id = read_json(args.data / "current-cycle-summary.json", {}).get("research_id", "v15-owner-20261208-weekly-ensembles")
    assert Path(research_id).name == research_id
    render(args.data, args.research or args.data.parent / "research" / research_id, args.owner_return, args.issued_source, args.ranking_source, args.publication_utc, args.early_preview_source)

