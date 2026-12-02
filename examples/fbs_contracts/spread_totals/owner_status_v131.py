"""Sanitized V131 execution/source status over an unchanged saved FBS replay.

Source preparation, owner execution and website publication have separate
states. This renderer cannot create a forecast, price, fit or accuracy result.
"""
from __future__ import annotations

from datetime import datetime
from html import escape
import hashlib
import json
from pathlib import Path
import re

if __package__:
    from . import owner_status_v130 as prior
else:
    import owner_status_v130 as prior

SCHEMA = "fbs.v131.source-progress-and-preserved-replay-public.v1"
RELEASE_SHA256 = "163d49b6f75b48fc9c357945230fa8303dd6d2017cbffe55ecda4b22ed5082bf"
ROOT_KEYS = set("schema owner product observed_at_utc owner_attempt preparation training source_coverage displayed_snapshot publication phone_cards evidence graphics".split())
FORBIDDEN = prior.FORBIDDEN
HEX = re.compile(r"^[a-f0-9]{64}$")


def require(value, message):
    if not value:
        raise ValueError(message)


def validate(status):
    require(set(status) == ROOT_KEYS and status["schema"] == SCHEMA
        and status["owner"] == "FBS" and status["product"] == "Spread & Totals", "V131 public status scope")
    require(not FORBIDDEN.search(json.dumps(status)), "private V131 public status material")
    require(datetime.fromisoformat(status["observed_at_utc"].replace("Z", "+00:00")).tzinfo is not None,
        "V131 explicit status clock")
    attempt = status["owner_attempt"]
    require(set(attempt) == set("release status reason new_model_fits new_calibration_components source_work_preserved research_complete verified_scientific_return".split()),
        "V131 owner-attempt allowlist")
    require(attempt == {"release": "V130", "status": "INTERRUPTED_BEFORE_MODEL_FITTING",
        "reason": "OWNER_GUARDIAN_STOPPED_STALLED_SCOPE", "new_model_fits": 0,
        "new_calibration_components": 0, "source_work_preserved": True,
        "research_complete": False, "verified_scientific_return": "V125"}, "V131 observed attempt is not new research")
    p = status["preparation"]
    require(set(p) == set("release status release_sha256 private_delivery_status verified_preparation_at_utc owner_run_observed maximum_retained_base_fits maximum_retained_calibration_components maximum_new_source_control_base_fits maximum_new_source_control_calibration_components maximum_combined_base_fits maximum_combined_calibration_components cores_min cores_max compute_guard_usd wall_minutes new_owner_fits scientific_improvement_established".split()),
        "V131 preparation allowlist")
    require(p["release"] == "V131" and p["status"] in ("PREPARATION_PENDING_FINAL_VERIFICATION", "VERIFIED_PREPARED_NO_NEW_VERIFIED_RETURN"),
        "V131 preparation status")
    if p["status"] == "VERIFIED_PREPARED_NO_NEW_VERIFIED_RETURN":
        require(p["release_sha256"] == RELEASE_SHA256 and p["private_delivery_status"] == "UPLOADED_AND_READBACK_VERIFIED",
            "V131 ready claim requires final verified delivery")
        require(p["verified_preparation_at_utc"] == "2026-12-02T01:40:34.140633+00:00", "V131 native preparation clock")
    else:
        require(p["release_sha256"] is None and p["private_delivery_status"] == "PENDING_FINAL_VERIFICATION" and p["verified_preparation_at_utc"] is None,
            "V131 pending preparation cannot assert final delivery")
    require(p["owner_run_observed"] is False and p["new_owner_fits"] == 0
        and p["scientific_improvement_established"] is False, "V131 preparation cannot promote science")
    require((p["maximum_retained_base_fits"], p["maximum_retained_calibration_components"],
        p["maximum_new_source_control_base_fits"], p["maximum_new_source_control_calibration_components"],
        p["maximum_combined_base_fits"], p["maximum_combined_calibration_components"]) == (168,336,112,224,280,560),
        "V131 separate finite branch budgets")
    require((p["cores_min"],p["cores_max"],p["compute_guard_usd"],p["wall_minutes"]) == (4,42,200,0),
        "V131 resource policy")
    t = status["training"]
    require(t == {"seasons": list(range(2020,2026)), "prepared_optimizer_rows": 4774,
        "disjoint_late_2025_calibration_rows": 342, "selection_season": 2026,
        "selection_status": "EXPOSED_2026_DEVELOPMENT", "selection_labels_used_in_optimizer_or_calibrator": False,
        "season_training_reweighting": False}, "V131 six-year training and honest selection")
    s = status["source_coverage"]
    require(set(s) == set("observed_at_utc full_context_games completed_games completed_weather_source_qualified completed_weather_source_missing qualified_weather_by_season prior_remaining_physical_field_gap_games additional_global_field_source_prepared source_preparation_is_fitted_feature_use upcoming_games upcoming_qualified_mos_forecasts upcoming_extended_advisories current_season_manifest current_season_completed current_season_availability_both_sides_t60 availability_six_year_complete native_outcome_evaluation_pending_owner_execution".split()),
        "V131 source-coverage allowlist")
    require((s["full_context_games"],s["completed_games"],s["completed_weather_source_qualified"],s["completed_weather_source_missing"]) == (6019,6007,6007,0),
        "V131 actual full-context source coverage")
    require(s["qualified_weather_by_season"] == {"2020":570,"2021":887,"2022":896,"2023":910,"2024":919,"2025":934,"2026":891},
        "V131 completed annual weather denominators")
    require(s["prior_remaining_physical_field_gap_games"] == 10 and s["additional_global_field_source_prepared"] is True
        and s["source_preparation_is_fitted_feature_use"] is False, "V131 field backfill is not fitted use")
    require((s["upcoming_games"],s["upcoming_qualified_mos_forecasts"],s["upcoming_extended_advisories"],
        s["current_season_manifest"],s["current_season_completed"],s["current_season_availability_both_sides_t60"]) == (11,0,10,902,891,29)
        and s["availability_six_year_complete"] is False
        and s["native_outcome_evaluation_pending_owner_execution"] is True, "V131 source gaps stay explicit")
    snapshot = status["displayed_snapshot"]
    require(set(snapshot) == set("data_sha256 forecast_input_cutoff_utc market_capture_utc replay_generated_at_utc forecasts_preserved quotes_executable".split())
        and snapshot["data_sha256"] == prior.DATA_SHA256 and snapshot["forecasts_preserved"] is True
        and snapshot["quotes_executable"] is False, "V131 saved snapshot preservation")
    require(status["publication"] == {"source_status": "VERIFIED_FBS_SOURCE_PREPARED",
        "website_deployment": "NOT_VERIFIED_FOR_THIS_UPDATE", "public_source_is_forecast_refresh": False},
        "V131 publication cannot assert deployment or refresh")
    cards = status["phone_cards"]
    require(set(cards) == set("status index_path source_snapshot_sha256 games new_forecasts original_v130_assets_preserved footer".split())
        and cards["status"] == "SAVED_REPLAY_GALLERY_WITH_CURRENT_STATUS"
        and cards["index_path"] == "phone-cards-v131/index.html"
        and cards["source_snapshot_sha256"] == prior.DATA_SHA256
        and cards["games"] == 11 and cards["new_forecasts"] == 0
        and cards["original_v130_assets_preserved"] is True, "V131 phone cards preserve source identity")
    require(set(status["evidence"]) == {"source_coverage_summary_sha256", "prior_public_status_sha256"}
        and all(HEX.fullmatch(str(v)) for v in status["evidence"].values()), "V131 bounded public evidence")
    require(status["graphics"] == [], "V131 status gallery has no unverified new graphic")
    return status


def heading(status):
    return ("V131 ready · no new verified research return" if status["preparation"]["status"] == "VERIFIED_PREPARED_NO_NEW_VERIFIED_RETURN"
        else "V130 interrupted · V131 preparation in progress")


def render(status):
    validate(status)
    ready = status["preparation"]["status"] == "VERIFIED_PREPARED_NO_NEW_VERIFIED_RETURN"
    delivery = ("The replacement release is uploaded and hash verified. No new verified research return has been incorporated."
        if ready else "The replacement release is being verified. An owner execution has not been observed.")
    annual = "; ".join(str(y) + " · " + str(n) for y,n in status["source_coverage"]["qualified_weather_by_season"].items())
    return ('<section id="v131-execution-status" class="status" aria-labelledby="v131-status-heading">'
        '<h3 id="v131-status-heading">'+escape(heading(status))+'</h3>'
        '<p><strong>The repaired V130 launch reached source work, then its own guardian interrupted a stalled scope.</strong> '
        'It recorded zero new model fits and zero calibration components. Its authenticated source gains remain available; '
        'the latest verified scientific return remains V125.</p>'
        '<p><strong>'+escape(delivery)+'</strong> The preparation was verified at '+escape(status['preparation']['verified_preparation_at_utc'] or 'not yet established')+'. This status does not track a later owner-started execution. V131 retains the 2020–2025 training population: '
        '4,774 optimizer rows and 342 disjoint late-2025 calibration rows. Completed 2026 outcomes remain exposed development selection; '
        'they are excluded from optimizer and calibrator inputs.</p>'
        '<p>The retained campaign has a ceiling of 168 base fits and 336 calibration components. '
        'A separate source-control campaign adds at most 112 base fits and 224 components for market-only, strict no-market '
        'and pooled-weather comparisons. The combined ceiling is 280 / 560, before valid reuse and source eligibility. '
        'These are registered budgets, not completed work.</p>'
        '<h4>Weather source coverage: 6,007 / 6,007 completed games</h4>'
        '<p>The 2020–2026 source census contains 6,019 game records. Every completed game has a qualified archived MOS or global GFS source. '
        'Ten remaining gaps in individual temperature or wind fields have a separately prepared global GFS supplement. '
        'The next source-control recipes pool qualified fields and preserve the source of each value; this preparation has not changed the displayed models.</p>'
        '<p class="tiny">Completed games with qualified weather sources by season: '+escape(annual)+'. '
        'The 11 upcoming games still have no qualified MOS forecast at the registered model horizon; 10 have extended-range advisories. '
        'An advisory does not establish final-hour weather coverage.</p>'
        '<h4>Availability and native-contract results still need the next return</h4>'
        '<p>The dated source audit retains both-team T60 availability for 29 of 902 current-season games. '
        'The replacement includes dated-report parser repairs, but complete six-year availability is not established. '
        'Native Kalshi outcome accuracy will admit separately qualified unpriced contracts and preserve exact YES/NO settlement. '
        'No missing contract becomes a push, half-win or invented line.</p>'
        '<p>Execution retains 4–42 safely available cores, a 42-worker ceiling, a USD 200 guard, no wall-time limit, '
        'bounded native threads and resumable checkpoints. No 70% spread or totals result is claimed.</p>'
        '<p class="tiny"><strong>Displayed forecasts are still the saved V125/V126 replay.</strong> '
        'Inputs: '+escape(status['displayed_snapshot']['forecast_input_cutoff_utc'])+'. '
        'Market capture: '+escape(status['displayed_snapshot']['market_capture_utc'])+'. '
        'Prices are stale and nonexecutable. Website deployment of this source revision has not been verified by this status record.</p>'
        '<p><a href="owner-status-v131.json" download>Sanitized execution and coverage status</a> · '
        '<a href="phone-cards-v131/index.html">Saved game cards with current status</a></p></section>')


def graphics(status):
    validate(status)
    return ('<section class="v131-game-card-gallery"><h3>Saved game cards · 11 games</h3>'
        '<p>Winner, margin, total, YES/NO propositions and source clocks remain the saved replay. '
        'The gallery states current execution readiness and retains the original asset manifest.</p>'
        '<p><a href="phone-cards-v131/index.html">Open all 11 saved game cards</a></p></section>')


def update_gallery(original_html, status):
    """Add current context without rewriting historical PNG/SVG/source assets."""
    validate(status)
    html = original_html.replace('href="fbs_v130_saved_', 'href="../phone-cards-v130/fbs_v130_saved_')
    html = html.replace('src="fbs_v130_saved_', 'src="../phone-cards-v130/fbs_v130_saved_')
    html = html.replace('href="cards-source.json"', 'href="../phone-cards-v130/cards-source.json"')
    html = html.replace('href="manifest.json"', 'href="../phone-cards-v130/manifest.json"')
    html = html.replace('11 scheduled games · saved replay · V130 results awaiting verified return',
        '11 saved game cards · ' + escape(heading(status)))
    html = html.replace('Source preparation for V130 has not updated these probabilities.',
        'V130 source work and V131 preparation have not updated these probabilities.')
    notice = ('<section class="notes" aria-label="Current card status"><h2>Current execution status</h2>'
        '<p>'+escape(status['phone_cards']['footer'])+'</p><p>The images below are preserved historical assets. '
        'Their V130 operational footer records the earlier preparation state; this gallery supplies the later interruption and V131 status. '
        'Their forecast values, source clocks and downloadable manifest remain unchanged.</p>'
        '<p><a href="../owner-status-v131.json">Current status evidence</a></p></section>')
    html = html.replace('<main>', notice + '<main>', 1)
    html = html.replace('<footer>', '<footer><p class="warning">'+escape(status['phone_cards']['footer'])+'</p>', 1)
    require(not FORBIDDEN.search(html), "private V131 gallery material")
    return html
