"""Render a sanitized operational notice without changing saved FBS forecasts."""
from __future__ import annotations

from datetime import datetime, timezone
from html import escape
import json
import re

ROOT_KEYS = set("schema owner observed_at_utc owner_attempt preparation displayed_snapshot source_return_sha256".split())
ATTEMPT_KEYS = set("release status started_at_utc return_created_at_utc known_base_fits_lower_bound known_calibrations_lower_bound counts_complete quality_base_fits quality_calibrations frontier_base_fits frontier_calibrations frontier_registered_jobs frontier_undispatched_jobs prior_unresolved_jobs reused_opponent_fit_states reused_weather_fit_states combined_selection_complete partial_selection_promoted exposed_2026_selection native_kalshi_historical_accuracy_available spread_totals_70_percent_established".split())
PREPARATION_KEYS = set("release qualification_status qualification_completed_at_utc installation_verified_at_utc engineering_base_fits engineering_calibration_components original_driver_reused_jobs owner_research_launched_by_preparation automatic_retry_prior_unresolved default_wall_minutes maximum_workers compute_budget_usd supported_instances".split())
SNAPSHOT_KEYS = set("forecast_input_cutoff_utc market_capture_utc replay_generated_at_utc data_sha256 forecasts_preserved phone_cards_preserved quotes_executable".split())
FORBIDDEN = re.compile(r"/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|owner_relative_path|fit_identity|feature_names|model_state|api_key|access_token|password", re.I)


def require(value, message):
    if not value:
        raise ValueError(message)


def validate(status):
    require(set(status) == ROOT_KEYS, "owner-status root allowlist")
    require(status["schema"] == "fbs.v127.owner-attempt-public-status.v1" and status["owner"] == "FBS", "owner-status scope")
    require(not FORBIDDEN.search(json.dumps(status)), "private owner-status material")
    attempt, prep, snapshot = (status[key] for key in ("owner_attempt", "preparation", "displayed_snapshot"))
    require(set(attempt) == ATTEMPT_KEYS and set(prep) == PREPARATION_KEYS and set(snapshot) == SNAPSHOT_KEYS, "owner-status nested allowlist")
    require(attempt["release"] == "V126" and attempt["status"] == "SAFE_PARTIAL_FAILURE_V13" and attempt["counts_complete"] is False, "partial attempt and unknown counts")
    require((attempt["quality_base_fits"], attempt["quality_calibrations"], attempt["frontier_base_fits"], attempt["frontier_calibrations"]) == (56, 112, 47, 94), "authenticated committed work")
    require((attempt["known_base_fits_lower_bound"], attempt["known_calibrations_lower_bound"]) == (103, 206), "committed lower bounds")
    require((attempt["frontier_registered_jobs"], attempt["frontier_undispatched_jobs"], attempt["prior_unresolved_jobs"]) == (140, 92, 1), "registered partial frontier")
    require(attempt["reused_opponent_fit_states"] == attempt["reused_weather_fit_states"] == 72, "reused states separate")
    require(not attempt["combined_selection_complete"] and not attempt["partial_selection_promoted"] and attempt["exposed_2026_selection"] is True, "incomplete selection scope")
    require(not attempt["native_kalshi_historical_accuracy_available"] and not attempt["spread_totals_70_percent_established"], "unsupported performance claim")
    require(prep["release"] == "V127" and prep["owner_research_launched_by_preparation"] is False and prep["automatic_retry_prior_unresolved"] is False, "preparation is not owner execution")
    require((prep["default_wall_minutes"], prep["maximum_workers"], prep["compute_budget_usd"]) == (360, 42, 200), "bounded preparation")
    require(prep["supported_instances"] == ["ml.c7i.2xlarge", "ml.c7i.4xlarge", "ml.c7i.8xlarge", "ml.c7i.12xlarge"], "registered instance types")
    require(prep["qualification_status"] in ("PENDING", "PASS"), "qualification status")
    if prep["qualification_status"] == "PENDING":
        require(all(prep[key] is None for key in ("qualification_completed_at_utc", "installation_verified_at_utc", "engineering_base_fits", "engineering_calibration_components", "original_driver_reused_jobs")), "pending qualification cannot claim completed engineering")
    else:
        require(prep["qualification_completed_at_utc"] and prep["installation_verified_at_utc"] and (prep["engineering_base_fits"], prep["engineering_calibration_components"], prep["original_driver_reused_jobs"]) == (14, 28, 14), "native qualification evidence required")
    require(snapshot["forecasts_preserved"] is True and snapshot["phone_cards_preserved"] is True and snapshot["quotes_executable"] is False, "dated forecasts and stale prices")
    for value in (status["source_return_sha256"], snapshot["data_sha256"]):
        require(re.fullmatch("[0-9a-f]{64}", value), "evidence digest")
    return status


def clock(value):
    value = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    return value.strftime("%b %d, %Y at %H:%M UTC")


def render(status):
    validate(status)
    attempt, prep = status["owner_attempt"], status["preparation"]
    qualification = "V127 prepared · native qualification pending" if prep["qualification_status"] == "PENDING" else "V127 native qualification passed · installation verified"
    receipt_clock = "" if prep["qualification_status"] == "PENDING" else (
        '<p class="tiny">Qualification completed '+escape(clock(prep["qualification_completed_at_utc"]))+
        '; installation verified '+escape(clock(prep["installation_verified_at_utc"]))+
        '. These receipts cover preparation only and do not track a later owner-started run.</p>')
    return (
        '<section id="owner-attempt-status" class="status" aria-labelledby="owner-status-heading">'
        '<h3 id="owner-status-heading">Latest inspected owner attempt: incomplete</h3>'
        '<p class="tiny">Status checked '+escape(clock(status["observed_at_utc"]))+' · V126 return recorded '+escape(clock(attempt["return_created_at_utc"]))+'</p>'
        '<p><strong>103 committed base fits · 206 calibration components · 1 unresolved optimizer.</strong> '
        'These are known lower bounds. The combined weather/frontier selection did not finish.</p>'
        '<p class="warning"><strong>'+escape(qualification)+'</strong></p>'
        +receipt_clock+
        '<p class="tiny">The forecasts and phone cards below retain their earlier snapshot and source clocks. '
        'This status update adds no forecasts; quoted prices remain stale and nonexecutable.</p>'
        '<details><summary>Completed work, recovery and stage numbers</summary>'
        '<p>V126 partial work is authenticated, but complete return and dependency verification remains unfinished; '
        'V127 preparation does not promote that return.</p>'
        '<p>The attempt completed 56 opponent-quality fits and 112 calibrations, plus 47 frontier fits and 94 calibrations. '
        'It reused 72 opponent and 72 weather states. Of 140 registered frontier jobs, 92 were undispatched and one prior optimizer remains unresolved. '
        'Its intent is preserved without automatic retry; compatible completed work is authenticated again at launch.</p>'
        '<p>Stages are stable workflow IDs. Stage 53 saves checkpoint dependencies; a jump from stage 13 does not certify the intervening research. '
        'In this attempt, later research was blocked by an interrupted prerequisite. Earlier explicitly deferred work and authenticated reuse remain separate.</p>'
        '<p>V127 supports all four c7i sizes from 2xlarge through 12xlarge, with CPU/memory admission, up to 42 workers, '
        'a six-hour default wall budget and an independent USD 200 compute guard. Preparation is not a new owner run.</p>'
        '<p>The partial after-opponents selection is not promoted into this published board. Exposed-2026 selection, '
        'unestablished native Kalshi historical accuracy and the unmet 70% spread/totals target remain disclosed.</p>'
        '<p><a href="owner-status-v127.json" download>Download sanitized run-status evidence</a></p>'
        '</details></section>'
    )
