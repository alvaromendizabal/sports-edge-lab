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
    if not source.is_file() or not final_source.is_file():
        return None
    history, final = read_json(source), read_json(final_source)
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


def owner_issues(public):
    """Export already issued directions; never turn a refreshed check into an issue."""
    champions = read_csv(public / "reviewed-primary/champion-picks.csv")
    winners = {r["game_id"]: r for r in read_csv(public / "reviewed-primary/current-team-winner-picks.csv")}
    result = []
    for original in champions:
        r = dict(original)
        team = winners.get(r["game_id"]) if r["market"] == "winner" else None
        newer = team and team.get("pick") and instant(team["quote_utc"]) >= instant(r["quote_utc"])
        if newer:
            p = float(team["away_model_probability"])
            result.append(dict(game_id=team["game_id"], away=team["away"], home=team["home"], kickoff_utc=team["kickoff_utc"], market="winner", model_name=team["model_name"], pick=team["pick"], purchased_side="YES", gross=f'{float(Fraction(team["pick_gross"])):.2f}', fixed_control=team["control"], quote_utc=team["quote_utc"], receipt_utc=team["quote_available_utc"], issue_utc=team["issue_utc"], source_status=team["status"], decision_score=f'{p if team["pick"] == team["away"] else 1-p:.6f}', probability_basis="Market-adjusted model estimate", contract_design=team["contract_design"]))
        else:
            result.append(dict(game_id=r["game_id"], away=r["away"], home=r["home"], kickoff_utc=r["kickoff_utc"], market=r["market"], model_name=r["model_name"], pick=r["pick"], purchased_side=r["side"], gross=f'{float(Fraction(r["pick_gross"])):.2f}', fixed_control=r["fixed_control"], quote_utc=r["quote_utc"], receipt_utc=r["quote_available_utc"], issue_utc=r["issue_utc"], source_status=r["status"], decision_score=f'{float(r["side_probability"]):.6f}', probability_basis=r["probability_basis"], contract_design="Single native YES/NO contract"))
    for r in result:
        assert instant(r["quote_utc"]) <= instant(r["receipt_utc"]) <= instant(r["issue_utc"]) < instant(r["kickoff_utc"]), r["game_id"]
    assert len(result) == len({(r["game_id"], r["market"]) for r in result}) == len(champions)
    return result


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
    sources = {"champion": issued_public / "reviewed-primary/champion-picks.csv", "winner": issued_public / "reviewed-primary/current-team-winner-picks.csv", "ranks": rankings / "top-five.csv", "ballots": rankings / "top-five-game-ballots.csv.gz"}
    received = owner_issues(issued_public)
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
    book["issues"] = [r for r in book["issues"] if r["view"] != "latest"] + [dict(game=r["game_id"], market=r["market"], view="latest", pick=r["pick"], quote=r["quote_utc"], issue=r["issue_utc"], model=r["model_name"], gross=r["gross"], target="") for r in current]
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
<body data-page="{active}"><a class="skip" href="#main">Skip to content</a><header class="masthead"><div class="frame"><a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">SE</span><span>SPORTS EDGE LAB<small>NFL RESEARCH · 2026</small></span></a><nav aria-label="Main navigation">{links}</nav></div></header><main id="main">{body}</main><footer class="footer frame"><div><b>Sports Edge Lab · NFL</b><p>Published evidence snapshot. Quote, forecast and issue times remain distinct.<br>Historical results include season selection exposure. Future performance is unproven.</p></div><div class="footer-links"><a href="current-issued-picks.csv">Issued picks CSV</a><a href="reviewed-top-five.csv">Top five CSV</a><a href="coverage.html">Complete fixture inventory</a><a href="postseason-slots.csv">Postseason slots</a><a href="forecast-desk-source-verification.json">Source verification</a><a href="https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v15/nfl/owner.md">V15 research protocol</a></div></footer><script src="forecast-desk-data.js"></script>{scripts}<script src="forecast-desk.js" defer></script></body></html>'''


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
        cards.append('<article class="panel"><h3>Current quote capture</h3><p><b>' + escape(clock(refresh.get("completed_utc"))) + '</b></p><p>' + f'{refresh.get("new_current_rows", 0)} newly issued selections and {refresh.get("retained_prior_rows", 0)} retained original selections. Quote, issue and completed production clocks stay separate.' + '</p><a class="text-link" href="current-quote-refresh.json">Read the capture receipt</a></article>')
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
<div class="frame page-body">{latest_changes(payload)}<section id="validation"><div class="section-heading"><div><span class="eyebrow">2026 SEASON REVIEW</span><h2>Best observed at exact T−15</h2></div><a class="text-link" href="all-deadlines.html">All populations and top five</a></div><p class="section-intro">All 193 completed fixtures stay in the audit. Each model faces the shorter-payout control on the same games and contracts. These policies were selected after reviewing 2026 results; their independent forward record remains unavailable. Wilson intervals describe these fixed panels and do not adjust for the model search.</p>{scorecards(coverage)}<div class="annotation"><b>193 fixtures, explained.</b> Exact quotes cover 192 games. Dallas–Seattle has an eligible quote 4m 24s before T−15. The Giants–Washington tie removes one binary winner grade. At or before T−15, coverage reaches all 193 prices: winners 139/192, spreads 116/193 and totals 122/193.</div>{common_cohort_card(payload)}</section>
<section id="picks"><div class="section-heading"><div><span class="eyebrow">LATEST AVAILABLE PREGAME</span><h2>Today and the next seven days</h2></div><a class="text-link" href="weekly-matchups.html">Browse every week</a></div><div class="filterbar"><label>Game day<select id="desk-day"><option value="all">All dates</option></select></label><label class="grow">Find a team<input id="desk-search" type="search" placeholder="Team or matchup" autocomplete="off"></label><span id="pick-count" role="status"></span></div><p id="today-status" class="section-intro"></p>{preview_note}{five_note}<div id="desk-picks" class="game-grid"></div><noscript><p>Open <a href="current-issued-picks.csv">the issued picks CSV</a> for every selection and clock.</p></noscript><p class="small">Spreads and totals use the native pair with the highest lower payout across both sides, with no floor or cap. A price check does not rewrite an earlier issue time. Point estimates come from their dated archived score model.</p></section>
<section id="models"><div class="section-heading"><div><span class="eyebrow">MODEL SELECTION, MADE CLEAR</span><h2>What makes the picks?</h2></div></div><div class="explain-grid"><article class="panel"><span class="card-number">01</span><h3>The displayed season leaders</h3><p>Team residuals choose winners. Calibrated Huber/Ridge chooses spread sides. Reversed Extra Trees already chooses total sides. “Primary” identifies the three current market picks. The one-day and new five-day reliability policies appear separately with their actual issue horizons.</p><p>The total policy’s exact record is <b>122/192</b>: 114 correct from 180 direct decisions, plus 8 from 12 fallbacks. Restoring all archived direct calls instead gives 120/192.</p></article><article class="panel"><span class="card-number">02</span><h3>What “6 / 6 / 11” meant</h3><p>Those were Week 1 totals records, all out of 16: <b>6</b> for the weekly selector, <b>6</b> for the fixed control, and <b>11</b> for the ordinary T−120 model with 2025 calibration.</p><p>The ordinary model finished <b>118/192</b> on the exact season panel. It is available for comparison; the stronger observed total policy makes the current picks.</p></article><article class="panel"><span class="card-number">03</span><h3>Best observed and proven best</h3><p>Season leaders maximize the accuracy seen in this completed sample. Weekly policies freeze from earlier settled games. Independent forward evaluation uses untouched, genuinely issued future decisions.</p><p><b>0 independent settled exact grades</b> are established for these promoted settings. “Certified” establishes the market-menu choice; it does not certify model skill.</p></article></div></section>
<section id="weekly-policy"><div class="section-heading"><div><span class="eyebrow">A SEPARATE, FIXED COMPARISON</span><h2>Runtime weekly policy validation</h2></div></div><p class="section-intro">The registered runtime policy is distinct from the season-selected leaders above. Its weekly selections use only earlier settled games. The table retains that policy’s own results and same-contract benchmark.</p><div class="table-wrap"><table><thead><tr><th>Market</th><th>Correct / graded</th><th>Accuracy</th><th>Matched Kalshi</th><th>95% Wilson interval</th></tr></thead><tbody id="runtime-policy"></tbody></table></div></section>
<section id="research"><div class="section-heading"><div><span class="eyebrow">REUSED WORK + REGISTERED CHALLENGERS</span><h2>The research has been replayed</h2></div></div><div class="research-stats"><div><strong>36,228</strong><span>Archived settings repriced</span></div><div><strong>24</strong><span>New reliability variants</span></div><div><strong>1,050</strong><span>New matched scorecards</span></div><div><strong>1,176</strong><span>New ablation comparisons</span></div></div><div class="panel split"><div><h3>Earlier ensemble comparison</h3><p>The archived ensemble study checked 3,043,809 component decisions across 42 populations. No season leader was displaced. A five-day spread ensemble entered the top five at 99/181, against 100/181 for the incumbent and 81/181 for the control.</p></div><div><h3>Every gap remains visible</h3><p>Earlier strict deadlines have 66 missing price cells. Existing searches examined 4,311 receipts, 37,212 checkpoint frames and eight weekly archives. Sixty-four cells lack recovered paired prices; two markets opened after the five-day deadline.</p><a class="text-link" href="all-deadlines.html#coverage">Open coverage and missing games</a></div></div></section>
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
    current = read_csv(data / "current-issued-picks.csv")
    forecasts = {r["game_id"]: r for r in read_csv(data / "score-projections.csv")}
    source_verified = read_json(data / "forecast-desk-source-verification.json", {})
    runtime = read_csv(data / "current-weekly-frozen-validation.csv") if (data / "current-weekly-frozen-validation.csv").exists() else []
    quote_refresh = read_json(data / "current-quote-refresh.json", {})
    publication_utc = publication_utc or quote_refresh.get("completed_utc") or max((r["issue_utc"] for r in current), key=instant)
    start, end, window_label, schedule = board_window(publication_utc, read_csv(data / "official-fixtures.csv"))
    fixture_ids = {r["game_id"] for r in schedule}
    visible = [r for r in current if r["game_id"] in fixture_ids]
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
    payload = dict(common_cohort=read_json(data / "matched-191-validation.json", {}), snapshot=snapshot, schedule=schedule, issues=visible, five_day_previews=five_day_previews, five_day_preview_receipt=five_day_receipt, previews=previews, preview_receipt=preview_receipt, model_details=read_json(data / "reviewed-model-details.json", {}), projections=forecasts, coverage=coverage, ranks=ranks, gaps=gaps, runtime=runtime, qualification=read_json(data / "qualified-owner.json", {}), delivery=read_json(data / "current-delivery.json", {}), production=read_json(data / "current-production-receipt.json", {}), progress=read_json(data / "current-stage-progress.json", {}), quote_refresh=quote_refresh, cycle=read_json(data / "current-cycle-summary.json", {}), evidence=read_json(research / "evidence.json", {}))
    write_js(data / "forecast-desk-data.js", "NFL_DESK", payload)
    (data / "reviewed-top-five.csv").write_text(csv_text(ranks))
    (data / "deadline-coverage-current.csv").write_text(csv_text(coverage))
    (data / "index.html").write_text(shell("Forecast desk", "desk", desk(coverage, payload)))
    (data / "all-deadlines.html").write_text(shell("All deadlines", "deadlines", deadlines()))
    (data / "weekly-matchups.html").write_text(shell("All 18 weeks", "weeks", weeks(), '<script src="season-data.js"></script><script src="week-data.js"></script><script src="week-board.js" defer></script>'))
    (data / "season-review.html").write_text(shell("193-game ledger", "season", season_page(), '<script src="season-data.js"></script><script src="season-review.js" defer></script>'))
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

