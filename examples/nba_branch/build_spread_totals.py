"""Render the NBA board from an already sanitized public projection.

This module does not read private owner archives, fit models, collect prices, or
change source/issue clocks. Public role aliases are the only model identifiers.
"""
from __future__ import annotations

import argparse
import base64
from collections import Counter
import gzip
import hashlib
import json
import math
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "tracks/nba/current/board.json"
TEMPLATE = Path(__file__).with_name("spread_totals_template.html")
OUTPUT = ROOT / "docs/nba/spread-totals"


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def validate_week_calendar(data):
    """Keep a later weekly status check separate from saved research evidence."""
    calendar = data.get("latest_week_calendar")
    observed = [game for game in data["games"] if "calendar_observation" in game]
    if calendar is None:
        if observed:
            raise ValueError("weekly calendar summary required")
        return
    if calendar.get("schema") != "public.nba.week_calendar.v1" or calendar.get("observation_scope") != "WEEK_ONLY":
        raise ValueError("weekly calendar scope required")
    for key in ("forecast_inputs_refreshed", "forecasts_reissued", "full_season_census_refreshed"):
        if calendar.get(key) is not False:
            raise ValueError("weekly calendar cannot claim forecast or season research refresh")
    if calendar.get("new_fits") != 0 or calendar.get("model_inference_calls") != 0:
        raise ValueError("weekly calendar contains no fitting or model inference")
    if calendar.get("date_coverage_complete") is not True or calendar.get("game_team_and_tip_identity_unchanged") is not True:
        raise ValueError("weekly calendar exact date and game identity required")
    week = [game for game in data["games"] if game["in_week"]]
    expected_ids = {game["game_id"] for game in week}
    if len(observed) != len(week) or {game["game_id"] for game in observed} != expected_ids:
        raise ValueError("weekly calendar must cover exactly the full saved week")
    if calendar.get("game_ids") != sorted(expected_ids) or calendar.get("observed_games") != len(week):
        raise ValueError("weekly calendar denominator differs")
    if any(calendar.get(key) != data[key] for key in ("week_start_pacific", "week_end_pacific")):
        raise ValueError("weekly calendar date window differs")
    start, end = (datetime.fromisoformat(data[key]).date() for key in ("week_start_pacific", "week_end_pacific"))
    dates = [(start + timedelta(days=i)).isoformat() for i in range((end - start).days + 1)]
    counts = {date: sum(game["pacific_date"] == date for game in week) for date in dates}
    requested_dates = calendar.get("requested_date_count", calendar.get("official_requests"))
    if calendar.get("date_game_counts") != counts or requested_dates != len(dates):
        raise ValueError("weekly calendar includes every date, including empty dates")
    if type(calendar.get("official_requests")) is not int or calendar["official_requests"] < 0:
        raise ValueError("weekly calendar request accounting required")
    if calendar.get("source_urls") != ["https://www.nba.com/games?date=" + date for date in dates]:
        raise ValueError("official weekly date sources required")
    checked = parse_time(calendar["checked_at_utc"])
    saved = parse_time(data["source_observed_at_utc"])
    if checked.tzinfo is None or checked < saved:
        raise ValueError("weekly calendar observation clock is older than saved census")
    final = updated = 0
    statuses = Counter()
    for game in observed:
        row = game["calendar_observation"]
        if row.get("observation_scope") != "WEEK_ONLY" or any(row.get(key) != game[key] for key in ("game_id", "home_abbr", "away_abbr")):
            raise ValueError("weekly calendar game identity differs")
        if parse_time(row["tip_at_utc"]) != parse_time(game["tip_at_utc"]):
            raise ValueError("weekly calendar cannot rebind a saved forecast tip time")
        source_clock = parse_time(row["source_checked_at_utc"])
        if source_clock.tzinfo is None or not saved <= source_clock <= checked:
            raise ValueError("weekly calendar per-game clock is outside its observed interval")
        if row.get("source_url") != "https://www.nba.com/games?date=" + game["pacific_date"]:
            raise ValueError("weekly calendar source date differs")
        if row.get("status") not in {"FINAL", "SCHEDULED", "LIVE", "POSTPONED", "CANCELED", "SUSPENDED", "UNAVAILABLE"} or row.get("completed") is not (row["status"] == "FINAL"):
            raise ValueError("weekly calendar status is inconsistent")
        statuses[row["status"]] += 1
        scores = (row.get("away_score"), row.get("home_score"))
        if row["completed"]:
            if parse_time(game["tip_at_utc"]) >= source_clock or any(type(score) is not int or score < 0 for score in scores):
                raise ValueError("final weekly calendar requires observed final scores")
            final += 1
        elif any(score is not None for score in scores):
            raise ValueError("nonfinal weekly calendar cannot invent final scores")
        saved_status = "FINAL" if game["completed"] else "SCHEDULED"
        updated += (saved_status, game["away_score"], game["home_score"]) != (row["status"], *scores)
    if calendar.get("final_games") != final or calendar.get("scheduled_games") != statuses["SCHEDULED"]:
        raise ValueError("weekly calendar final/scheduled counts differ")
    if calendar.get("status_counts", dict(statuses)) != dict(statuses):
        raise ValueError("weekly calendar status ledger differs")
    if calendar.get("status_or_score_updated_games") != updated:
        raise ValueError("weekly calendar update count differs")


def validate_observed_contracts(data):
    """Source observations carry no inferred probability or executable claim."""
    snapshot = data.get("observed_contract_snapshot")
    rows = data.get("observed_contracts", [])
    if snapshot is None:
        if rows:
            raise ValueError("observed contract snapshot receipt required")
        return
    if snapshot.get("schema") != "public.nba.observed_contract_snapshot.v1":
        raise ValueError("observed contract snapshot schema required")
    if (snapshot.get("fixed_model_horizon_join_qualified") is not False
            or snapshot.get("source_observations_are_model_inputs") is not False
            or any(snapshot.get(key) != 0 for key in ("qualified_side_probabilities", "qualified_fees", "new_fits", "new_model_inference_calls"))):
        raise ValueError("source-only capture cannot qualify model probabilities or fees")
    if len(rows) != snapshot.get("observed_contract_count") or len({r["contract_id"] for r in rows}) != len(rows):
        raise ValueError("observed contract denominator or unique identity differs")
    games = {g["game_id"]: g for g in data["games"]}
    capture = parse_time(snapshot["captured_at_utc"])
    targets = Counter()
    for row in rows:
        game = games.get(row["game_id"])
        if not game or not game["in_week"]:
            raise ValueError("observed contract outside full week manifest")
        if (row.get("operator") != "gt" or row.get("period") != "FULL_GAME"
                or row.get("overtime_included") is not True
                or row.get("variable") not in {"away_margin", "home_margin", "total"}
                or not isinstance(row.get("proposition"), str) or not row["proposition"]):
            raise ValueError("exact supported contract proposition required")
        expected_kind = "total" if row["variable"] == "total" else "spread"
        if row.get("market_kind") != expected_kind or not isinstance(row.get("strike"), (int, float)):
            raise ValueError("contract target and strike orientation differ")
        targets[expected_kind] += 1
        if not parse_time(row["observed_at_utc"]) <= parse_time(row["retrieved_at_utc"]) <= capture:
            raise ValueError("observed quote clock outside capture")
        if parse_time(row["retrieved_at_utc"]) >= parse_time(game["tip_at_utc"]):
            raise ValueError("captured pregame quote is after game start")
        if (row.get("quote_status") != "CAPTURED_ASK_NOT_LIVE_EXECUTION_QUOTE"
                or row.get("quote_timestamp_utc") is not None
                or row.get("market_metadata_timestamp_is_quote_timestamp") is not False):
            raise ValueError("source capture cannot invent an exchange quote timestamp")
        if any(row.get(key) is not None for key in ("chosen_side", "chosen_side_probability", "p_yes", "p_no", "rank", "net_return_after_fees")):
            raise ValueError("observed source row cannot infer a model probability, side or return")
        for side in ("yes", "no"):
            price, quantity = row.get(side + "_ask"), row.get(side + "_ask_quantity")
            if price is not None and (not isinstance(price, (int, float)) or not 0 <= price <= 1):
                raise ValueError("captured ask must preserve a valid dollar price")
            if quantity is not None and (not isinstance(quantity, (int, float)) or quantity < 0):
                raise ValueError("captured ask quantity must remain unavailable or nonnegative")
    if targets != {"spread": snapshot["spread_count"], "total": snapshot["total_count"]}:
        raise ValueError("observed target denominators differ")
    if len({r["game_id"] for r in rows}) != snapshot["games_with_observed_contracts"]:
        raise ValueError("observed contract game coverage differs")
    for side in ("yes", "no"):
        if sum(r.get(side + "_ask_quantity") is not None for r in rows) != snapshot[side + "_ask_quantity_available"]:
            raise ValueError("observed ask quantity availability differs")


def validate_owner_execution(data):
    """A partial owner result cannot be presented as newly issued forecasts."""
    run = data.get("r4_owner_execution")
    if run is None:
        return
    if (run.get("schema") != "public.nba.verified_partial_execution.v1"
            or run.get("status") != "PARTIAL_RESUMABLE"
            or run.get("production_model_promotion") != "NOT_PERFORMED"
            or run.get("main_owner_run_launched_by_observer") is not False):
        raise ValueError("verified partial execution scope required")
    count_keys = ("new_estimator_fits", "new_calibration_fits", "new_residual_distribution_fits",
                  "reused_estimator_fits", "reused_calibration_fits", "reused_residual_distribution_fits",
                  "failed_current_feature_bank_tasks", "v10_current_manifest_games",
                  "v10_full_manifest_game_horizon_rows", "v10_available_validation_game_horizon_rows",
                  "v10_current_required_game_horizon_rows", "v10_current_available_game_horizon_rows",
                  "v10_current_unavailable_game_horizon_rows", "new_current_v10_forecasts_published")
    if any(type(run.get(key)) is not int or run[key] < 0 for key in count_keys):
        raise ValueError("owner fit and coverage counts must be explicit nonnegative integers")
    if (run["v10_current_available_game_horizon_rows"] != 0
            or run["new_current_v10_forecasts_published"] != 0
            or run.get("available_validation_rows_are_current_forecasts") is not False):
        raise ValueError("failed current banks cannot establish new current forecasts")
    horizons = run.get("v10_current_horizons_minutes")
    if (horizons != [60, 120, 1440, 4320]
            or run["v10_current_required_game_horizon_rows"] != run["v10_current_manifest_games"] * len(horizons)
            or run["v10_current_available_game_horizon_rows"] + run["v10_current_unavailable_game_horizon_rows"] != run["v10_current_required_game_horizon_rows"]
            or run["v10_full_manifest_game_horizon_rows"] != run["v10_available_validation_game_horizon_rows"] + run["v10_current_required_game_horizon_rows"]):
        raise ValueError("owner full-manifest denominator and missing rows must remain complete")
    if run["failed_current_feature_bank_tasks"] != len(horizons):
        raise ValueError("nested current bank failures must remain visible")
    observation = data.get("owner_control_observation", {})
    if (observation.get("latest_verified_owner_run") != "B120 R4"
            or observation.get("latest_verified_owner_status") != "PARTIAL_RESUMABLE"
            or any(observation.get(key) != run[key] for key in count_keys[:3])):
        raise ValueError("owner observation must retain separate actual fit categories")
    clocks = [parse_time(run[key]) for key in
              ("science_started_at_utc", "science_finished_at_utc", "verified_return_published_at_utc")]
    clocks.append(parse_time(observation["observed_at_utc"]))
    if any(clock.tzinfo is None for clock in clocks) or clocks != sorted(clocks):
        raise ValueError("science, return publication and observation clocks must remain separate and ordered")
    if parse_time(data["owner_execution_status_asof_utc"]) != clocks[2]:
        raise ValueError("owner result as-of must retain the verified return publication clock")


def validate_failed_launch(data):
    """A failed launch stays historical; readiness needs separate completed gates."""
    incident = data.get("r5_operational_execution")
    if incident is None:
        return
    if (incident.get("schema") != "public.nba.failed_launch.v1"
            or incident.get("release") != "B120 R5"
            or incident.get("status") != "FAILED_AT_RUNTIME_COST_IDENTITY_CHECK"
            or incident.get("child_exit_code") != 2
            or incident.get("event_clock_scope") != "SUPERVISOR_START_NOT_EXACT_EXCEPTION_TIME"
            or incident.get("latest_verified_scientific_result_superseded") is not False
            or incident.get("main_owner_run_launched_by_observer") is not False):
        raise ValueError("failed launch must retain its actual scope and separate verified result")
    started = parse_time(incident["supervisor_started_at_utc"])
    delivered = parse_time(data["r5_preparation"]["canonical_delivery"]["verified_at_utc"])
    if started.tzinfo is None or started <= delivered:
        raise ValueError("failed user launch must retain its clock after prior preparation")
    if (incident.get("new_scientific_fit_count") is not None
            or incident.get("new_scientific_fits_evidenced") is not False
            or incident.get("new_forecasts_evidenced") is not False):
        raise ValueError("terminal failure cannot invent fit counts or fresh forecasts")
    if (incident.get("independent_invocation_receipt_readback_performed") is not True
            or incident.get("diagnostic_publication_status") != "FAILED"):
        raise ValueError("invocation readback and failed diagnostic archive must remain separate")
    phase = incident.get("startup_phase", {})
    if (any(phase.get(key) != 0 for key in ("new_fits", "new_scoring", "scientific_dispatches"))
            or incident.get("global_fit_counts_complete") is not False
            or incident.get("scientific_run_identity_selected") is not False):
        raise ValueError("startup phase zeros cannot become complete owner fit accounting")
    validate_r6_preparation(data)


def validate_r6_preparation(data):
    """Require distinct native, rehearsal and delivery evidence for readiness."""
    next_release = data["next_release_preparation"]
    preparation = data["r6_preparation"]
    native = preparation.get("native_qualification", {})
    rehearsal = preparation.get("exact_command_rehearsal", {})
    delivery = preparation.get("canonical_delivery", {})
    if (next_release.get("release_label") != "B120 R6"
            or next_release.get("new_forecasts_published") is not False
            or data.get("prepared_execution_status") != next_release.get("status")
            or preparation.get("status") != next_release.get("status")
            or preparation.get("main_owner_run_launched_by_preparer") is not False
            or preparation.get("new_forecasts_issued") != 0
            or preparation.get("scientific_control_writes") != 0):
        raise ValueError("preparation cannot issue forecasts or promote owner science")
    if native.get("status") != "PASS":
        if (next_release.get("status") != "NATIVE_QUALIFICATION_PENDING"
                or next_release.get("owner_launch_ready") is not False
                or next_release.get("native_qualification_status") != "PENDING"
                or next_release.get("verified_at_utc") is not None):
            raise ValueError("local repair tests cannot authorize native owner launch")
        return
    if (native.get("distinct_engineering_tests_passed") != 321
            or any(native.get(key) != 0 for key in ("failures", "errors", "skips", "new_estimator_fits", "new_calibration_fits", "new_residual_distribution_fits"))
            or native.get("all_four_stages_passed") is not True
            or native.get("current_source_and_runtime_verified") is not True
            or native.get("all_seven_owner_controls_unchanged") is not True
            or native.get("scientific_occupancy_qualified") is not False
            or native.get("newest_science_checkpoint_resolved") is not False
            or next_release.get("native_qualification_status") != "PASS"):
        raise ValueError("native qualification must retain exact engineering and no-science scope")
    if rehearsal.get("status") != "PASS":
        expected_status = "NATIVE_QUALIFIED_REHEARSAL_PENDING"
    elif delivery.get("status") != "PASS":
        expected_status = "NATIVE_QUALIFIED_DELIVERY_PENDING"
    else:
        expected_status = "PREPARED_AND_REHEARSED_USER_LAUNCH_READY"
    ready = expected_status == "PREPARED_AND_REHEARSED_USER_LAUNCH_READY"
    if (next_release.get("status") != expected_status
            or next_release.get("owner_launch_ready") is not ready
            or preparation.get("main_execution_command_ready") is not ready):
        raise ValueError("native qualification cannot authorize launch before rehearsal and delivery")
    if rehearsal.get("status") == "PASS":
        if (rehearsal.get("exit_code") != 0
                or rehearsal.get("same_qualified_archive_verified") is not True
                or rehearsal.get("all_seven_owner_controls_unchanged") is not True
                or rehearsal.get("newest_science_checkpoint_resolved") is not False
                or rehearsal.get("main_owner_run_launched") is not False):
            raise ValueError("rehearsal cannot claim checkpoint resolution or owner research")
    if ready:
        if (delivery.get("home_and_remote_bytes_verified") is not True
                or delivery.get("archive_members_and_reconstruction_verified") is not True
                or delivery.get("prepared_pointer_guarded_update_verified") is not True
                or delivery.get("all_six_science_controls_unchanged") is not True
                or delivery.get("main_owner_run_launched") is not False
                or next_release.get("owner_launch_state") != "USER_LAUNCH_REQUIRED"
                or next_release.get("verified_at_utc") != delivery.get("verified_at_utc")):
            raise ValueError("owner readiness requires actual delivery and unchanged science controls")
        clocks = [parse_time(gate["verified_at_utc"]) for gate in (native, rehearsal, delivery)]
        if any(clock.tzinfo is None for clock in clocks) or clocks != sorted(clocks):
            raise ValueError("native qualification, rehearsal and delivery clocks must remain ordered")
    elif next_release.get("verified_at_utc") is not None:
        raise ValueError("pending delivery cannot acquire a ready verification clock")


def validate_newer_checkpoint(data):
    checkpoint = data.get("r4_newer_checkpoint")
    if checkpoint is None:
        return
    if (checkpoint.get("schema") != "public.nba.selected_checkpoint_reconciliation.v1"
            or checkpoint.get("status") != "PINNED_SELECTED_FIELDS_RECONCILED_NOT_FULL_RETURN_RECONSTRUCTION"
            or checkpoint.get("fit_counts_complete") is not True
            or checkpoint.get("earlier_fit_counts_are_historical") is not True):
        raise ValueError("selected newer checkpoint requires its separate current-invocation scope")
    if any(checkpoint.get(key) != 0 for key in (
            "new_estimator_fits", "new_calibration_fits", "new_residual_distribution_fits",
            "reused_estimator_fits", "reused_calibration_fits", "reused_residual_distribution_fits")):
        raise ValueError("historical fits cannot become current checkpoint fit credit")
    if (any(checkpoint.get(key) is not False for key in (
            "execution_complete", "full_v13_complete", "physical_return_integrity_verified",
            "all_segments_expanded", "present_process_liveness_established",
            "terminal_cause_established", "new_current_forecasts_established"))
            or checkpoint.get("physical_return_status") != "SCIENCE_CHECKPOINT_VERIFIED_PHYSICAL_RETURN_PENDING"
            or checkpoint.get("frontier_status") != "PENDING"
            or checkpoint.get("feature_preparation_status") != "RUNNING"):
        raise ValueError("selected checkpoint cannot establish a full return or current process completion")
    dates = [parse_time(data["r4_owner_execution"]["verified_return_published_at_utc"]),
             parse_time(checkpoint["started_at_utc"]), parse_time(checkpoint["checkpoint_updated_at_utc"]),
             parse_time(data["r5_operational_execution"]["supervisor_started_at_utc"])]
    if dates != sorted(dates):
        raise ValueError("verified return, newer checkpoint and failed R5 clocks must remain ordered")


def validate_latest_operational_update(data):
    """Separate a killed owner, saved checkpoint, source gaps and preparation."""
    latest = data.get("latest_operational_update")
    if latest is None:
        return
    if (latest.get("schema") != "public.nba.operational_checkpoint.v1"
            or latest.get("release") != "B120 R6"
            or latest.get("status") != "SIGKILL_PARTIAL_RESUMABLE"
            or latest.get("child_returncode") != -9 or latest.get("exit_code") != 137
            or latest.get("last_stage") != "B110_MARKET_FEATURE_SHARDS"):
        raise ValueError("latest owner must preserve its observed signal and stage")
    for key in ("scientific_campaign_complete", "new_current_forecasts_established",
                "saved_forecasts_reissued_by_publication", "provider_quotes_refreshed_by_publication"):
        if latest.get(key) is not False:
            raise ValueError("incident publication cannot complete research or refresh forecasts")
    checkpoint = latest["checkpoint"]
    if (checkpoint.get("scope") != "LATEST_DURABLE_CHECKPOINT_CURRENT_INVOCATION_ONLY"
            or checkpoint.get("fit_counts_complete_for_checkpoint") is not True
            or checkpoint.get("final_post_checkpoint_global_fit_counts") is not None
            or checkpoint.get("earlier_completed_fits_preserved") is not True):
        raise ValueError("checkpoint counters cannot become final global fit accounting")
    for key in ("new_estimator_fits", "new_calibration_fits", "new_residual_distribution_fits",
                "reused_estimator_fits", "reused_calibration_fits", "reused_residual_distribution_fits"):
        if checkpoint.get(key) != 0:
            raise ValueError("latest checkpoint cannot claim historical fits as new work")
    clocks = [parse_time(latest["supervision_started_at_utc"]), parse_time(checkpoint["updated_at_utc"]),
              parse_time(latest["exit_observed_at_utc"]), parse_time(latest["reviewed_at_utc"])]
    if any(value.tzinfo is None for value in clocks) or clocks != sorted(clocks):
        raise ValueError("latest execution and checkpoint clocks must stay ordered")
    memory = latest["memory_evidence"]
    if (memory.get("cgroup_oom_kill_delta_during_supervision") != 1
            or memory.get("exact_child_termination_cause_established") is not False
            or memory.get("scope") != "SHARED_CGROUP_NOT_EXACT_KILLED_PID_ATTRIBUTION"):
        raise ValueError("shared cgroup OOM evidence cannot identify the killed process")
    for coverage in latest["injury_source_coverage"].values():
        counts = [coverage.get(key) for key in ("named_status_rows", "pending_report_rows", "missing_report_rows")]
        if (any(type(count) is not int or count < 0 for count in counts)
                or sum(counts) != coverage.get("team_horizon_rows")
                or coverage["team_horizon_rows"] != coverage["population_games"] * 2 * 2):
            raise ValueError("injury coverage must retain every team and horizon including gaps")
        if any(coverage.get(key) is not False for key in ("complete_team_injury_lists_proved",
                "historical_possession_proved_by_named_status_count", "missing_means_healthy")):
            raise ValueError("named injury rows cannot establish complete or historical availability")
    replacement = latest["replacement"]
    if (replacement.get("main_owner_run_launched_by_preparer") is not False
            or replacement.get("new_forecasts_issued") != 0):
        raise ValueError("replacement preparation cannot claim main research or new forecasts")
    if replacement.get("owner_launch_ready"):
        if (replacement.get("status") != "PREPARED_AND_VERIFIED_USER_LAUNCH_READY"
                or replacement.get("native_qualification_status") != "PASS"
                or replacement.get("canonical_delivery_status") != "PASS"
                or not replacement.get("verified_at_utc")
                or len(replacement.get("canonical_executable_sha256", "")) != 64):
            raise ValueError("replacement readiness needs native qualification and exact verified delivery")
    elif replacement.get("status") != "IN_PREPARATION" or replacement.get("verified_at_utc") is not None:
        raise ValueError("unfinished replacement must remain in preparation")


try:
    from .current_week_schedule import validate_current_week_schedule
except ImportError:
    from current_week_schedule import validate_current_week_schedule

def validate(data):
    from .frozen_forecast_board import validate_frozen_forecast_board, validate_current_owner_execution
    from .saved_market_overlay import validate_market_overlay
    from .last_observed_market import validate_last_observed_market, validate_latest_execution_observation, validate_public_evidence_status
    from .latest_calendar_overlay import validate_latest_calendar, latest_performance, performance_matches_saved
    if data.get("schema") != "public.nba.spread_totals.v1":
        raise ValueError("sanitized NBA board schema required")
    if data.get("owner") != "NBA" or data.get("selection_uses_test_labels") is not False:
        raise ValueError("NBA-only, validation-selected evidence required")
    if data.get("source_refresh_performed_by_publication") is not False:
        raise ValueError("publishing cannot claim a source refresh")
    if data.get("production_model_deployment") != "NOT_PERFORMED":
        raise ValueError("this renderer cannot establish production model deployment")
    validate_owner_execution(data)
    validate_failed_launch(data)
    validate_newer_checkpoint(data)
    validate_latest_operational_update(data)
    validate_frozen_forecast_board(data)
    validate_market_overlay(data)
    validate_last_observed_market(data)
    validate_latest_execution_observation(data)
    validate_public_evidence_status(data)
    validate_latest_calendar(data)
    if data.get("latest_calendar_observation") and not performance_matches_saved(data.get("latest_observed_performance"), latest_performance(data)):
        raise ValueError("later observed performance must score unchanged saved forecasts only")
    validate_current_owner_execution(data)
    freshness = data.get("forecast_freshness")
    if freshness is not None:
        if (freshness.get("schema") != "public.nba.saved_forecast_freshness.v1"
                or freshness.get("status") != "STALE_SAVED_OUTLOOKS"
                or freshness.get("forecast_values_changed") is not False
                or freshness.get("model_inputs_refreshed") is not False
                or freshness.get("new_forecasts_issued") != 0
                or freshness.get("age_threshold_used") is not False):
            raise ValueError("saved forecast freshness cannot claim a new model issue")
        if parse_time(freshness["reviewed_at_utc"]).tzinfo is None:
            raise ValueError("forecast freshness review clock required")
    # No private execution identity, recipe, provider payload, or model state can
    # pass through the public projection even if accidentally nested in a row.
    forbidden = {
        "candidate_id", "selected_candidate_id", "model_id", "recipe_id",
        "feature_names", "feature_values", "feature_values_sha256",
        "blend_weights", "blend_member_ids", "model_pin", "source_reference",
        "bucket", "s3", "private_rows", "raw_body", "pmf", "support",
        "credentials", "secret", "api_key", "private_fit_reference",
    }

    def scan(value):
        if isinstance(value, dict):
            if forbidden.intersection(value):
                raise ValueError("private fields in public projection")
            for child in value.values():
                scan(child)
        elif isinstance(value, list):
            for child in value:
                scan(child)
        elif isinstance(value, str):
            if any(token in value for token in ("/home/", "s3://", "AKIA", "sagemaker-sports-edge-lab-")):
                raise ValueError("private path or credential marker in public projection")
        elif isinstance(value, float) and not math.isfinite(value):
            raise ValueError("nonfinite public value")

    scan(data)
    games = data["games"]
    if len(games) != data["declared_games"]:
        raise ValueError("public game denominator differs from the observed manifest")
    if len({r["game_id"] for r in games}) != len(games):
        raise ValueError("duplicate observed game")
    if sum(r["completed"] for r in games) != data["completed_games"]:
        raise ValueError("completed game denominator differs")
    validate_week_calendar(data)
    validate_current_week_schedule(data)
    validate_observed_contracts(data)
    for game in games:
        if game["season"] != "2026-27":
            raise ValueError("this public snapshot has one declared NBA season")
        tip = parse_time(game["tip_at_utc"])
        for horizon, roles in game["horizons"].items():
            if horizon not in {"60", "120"}:
                raise ValueError("unknown model horizon")
            if set(roles) != {"winner", "margin", "total"}:
                raise ValueError("every selected role must remain present, including gaps")
            for target, role in roles.items():
                value = role["value"]
                if value is None:
                    if not role.get("missing_reason"):
                        raise ValueError("missing value without named reason")
                    continue
                if not role.get("issued_at_utc") or parse_time(role["issued_at_utc"]) >= tip:
                    raise ValueError("no public forecast value without a saved pregame issue")
                if target == "winner" and not 0 <= value <= 1:
                    raise ValueError("probability out of bounds")
                if target == "total" and value < 0:
                    raise ValueError("negative expected total")
                if role.get("public_role_alias") is None or role.get("coarse_family") is None:
                    raise ValueError("public model role identity is required")
                if role.get("nominal_horizon_is_actual_issue_claim") is not False:
                    raise ValueError("nominal horizon cannot replace issue time")
    for role in data["roles"]:
        annual = role["annual"]
        if [a["season"] for a in annual] != ["2024-25", "2025-26", "2026-27"]:
            raise ValueError("annual populations required")
        obj = role["objective"]
        expected = .5 * annual[0]["metrics"][obj] + .5 * annual[1]["metrics"][obj]
        if not math.isclose(role["primary_score"], expected, abs_tol=1e-9):
            raise ValueError("primary score must use unchanged annual validation metrics")
    for contract in data.get("contracts", []):
        if contract.get("qualification") not in {"QUALIFIED", "UNPRICED"}:
            raise ValueError("blocked contract cannot publish a trading side")
        if contract.get("side") not in {"YES", "NO"}:
            raise ValueError("binary contract side required")
        if contract.get("complement_check") is not True or contract.get("orientation_check") is not True or contract.get("monotonicity_check") is not True:
            raise ValueError("contract probability checks must pass")
        if not math.isclose(contract["p_yes"] + contract["p_no"], 1, abs_tol=1e-8):
            raise ValueError("contract complements do not sum to one")
    return data


def render(data):
    validate(data)
    compact = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    compact = compact.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    # The source template and generated page live at different depths. Keep
    # both real download links valid without changing the evidence contents.
    template = TEMPLATE.read_text().replace(
        'href="../../tracks/nba/current/board.json.gz"', 'href="board.json.gz"'
    )
    frozen_script = Path(__file__).with_name("frozen_forecast_board.js").read_text()
    full=template.replace("__BOARD_JSON__", compact).replace("__FROZEN_SCRIPT__", frozen_script)
    packed=base64.b64encode(gzip.compress(full.encode(),compresslevel=9,mtime=0)).decode()
    # The complete saved HTML remains embedded and works without a network.
    # Lossless gzip avoids repeating long immutable contract terms in transport.
    return '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NBA Spread &amp; Totals · Sports Edge Lab</title><style>body{font:18px/1.6 system-ui;background:#101f31;color:white;margin:0;padding:40px}a{color:#9cd7c8}main{max-width:760px;margin:10vh auto}</style><main><h1>NBA Spread &amp; Totals</h1><p id="loading-state">Opening the saved NBA board…</p><p><a href="board.json.gz" download>Download the complete public JSON snapshot</a></p><noscript>Enable JavaScript to use the game filters. The complete data remains available in the download.</noscript></main><script>(async()=>{try{const encoded="'''+packed+'''";const bytes=Uint8Array.from(atob(encoded),c=>c.charCodeAt(0));const text=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"))).text();document.open();document.write(text);document.close();}catch(error){document.getElementById("loading-state").textContent="This browser could not open the compressed board. Use an up-to-date browser or download the complete snapshot.";console.error(error);}})();</script></html>\n'''


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    data = json.loads(args.data.read_text())
    html = render(data)
    # Preserve every value while avoiding duplicated indentation in the web
    # download. The canonical research copy remains readable JSON.
    public_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n"
    expected = {"index.html": html.encode(), "board.json.gz": gzip.compress(public_json.encode(),compresslevel=9,mtime=0)}
    if args.check:
        for name, content in expected.items():
            if not (args.output / name).is_file() or (args.output / name).read_bytes() != content:
                raise SystemExit(f"public NBA board differs: {name}")
        print("NBA board matches sanitized evidence; issue, denominator and privacy checks passed.")
    else:
        args.output.mkdir(parents=True, exist_ok=True)
        for name, content in expected.items():
            (args.output / name).write_bytes(content)
        current=data.get("frozen_forecast_board")
        print(json.dumps({"games":current["declared_games"] if current else len(data["games"]),
            "retained_historical_games":len(data["games"]),
            "sha256":hashlib.sha256(html.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
