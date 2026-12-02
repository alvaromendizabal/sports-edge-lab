"""A separate observed-pregame quote lane paired with unchanged saved outlooks.

Forecast family horizons are provenance, never quote-horizon assertions. This
module only validates and displays captured evidence; it performs no inference.
"""
from __future__ import annotations

import math

from .frozen_forecast_board import finite, moment, validate_frozen_forecast_board


def last_observed_row(data, game, horizon, row):
    overlay = data.get("last_observed_pregame_market") or {}
    match = next((r for r in overlay.get("rows", [])
                  if r["game_id"] == game["game_id"]
                  and r["forecast_horizon_minutes"] == int(horizon)), None)
    if not match:
        return row
    row = dict(row)
    row["retained_earlier_market_contracts"] = row.get("contracts", [])
    row["last_observed_market_lane"] = True
    row["last_observed_market_captured_at_utc"] = overlay["captured_at_utc"]
    row["last_observed_market_notes"] = match.get("missing_inputs", [])
    if match.get("spread_total_observed"):
        row["contracts"] = match["contracts"]
        for target in ("spread", "total"):
            primary = [c for c in row["contracts"] if c.get("primary_strike")
                       and (c.get("variable") == "total") == (target == "total")]
            selected = primary[0] if primary and finite(primary[0].get("p_yes")) else None
            row["preferred_" + target] = ({"contract_id": selected["contract_id"],
                "side": selected["most_probable_side"],
                "probability": selected["chosen_side_probability"]} if selected else None)
    if match.get("winner_observed"):
        row["winner_contracts"] = match["winner_contracts"]
    return row


def validate_last_observed_market(data):
    overlay = data.get("last_observed_pregame_market")
    if not overlay:
        return
    base = data["frozen_forecast_board"]
    if overlay.get("schema") != "public.nba.last_observed_pregame_saved_outlook.v1" or overlay.get("owner") != "NBA":
        raise ValueError("last observed lane requires its separate NBA schema")
    if overlay.get("base_public_projection_sha256") != data["frozen_projection_identity"]["sha256"]:
        raise ValueError("last observed lane must bind the exact saved projection")
    for key in ("forecast_reissued", "nominal_quote_horizon_claimed", "model_selection_performed",
                "current_executable_price_claimed", "exact_fees_qualified", "main_owner_run_launched"):
        if overlay.get(key) is not False:
            raise ValueError("current observation cannot claim a new forecast, horizon, selection or execution")
    if any(overlay.get(key) != 0 for key in ("new_model_fits", "new_calibration_fits", "new_inference_calls")):
        raise ValueError("last observed lane must retain zero scientific work accounting")
    games = {g["game_id"]: g for g in base["games"]}
    week_ids = {g["game_id"] for g in base["games"] if g["in_current_week"]}
    if overlay.get("week_games") != len(week_ids):
        raise ValueError("last observed lane must retain the full week denominator")
    for flag, count_key in (("spread_total_observed", "week_spread_total_games_observed"),
                            ("winner_observed", "week_winner_games_observed")):
        actual = len({r["game_id"] for r in overlay["rows"] if r.get(flag) and r["game_id"] in week_ids})
        if overlay.get(count_key) != actual:
            raise ValueError("last observed market coverage differs from its actual game rows")
    capture = moment(overlay["captured_at_utc"])
    seen = set()
    check_games = {}
    for record in overlay["rows"]:
        key = (record["game_id"], record["forecast_horizon_minutes"])
        game = games.get(key[0])
        if key in seen or not game or str(key[1]) not in game["horizons"]:
            raise ValueError("last observed game and saved forecast identity differ")
        seen.add(key)
        original = game["horizons"][str(key[1])]
        if record.get("original_forecast_issued_at_utc") != original.get("forecast_issued_at_utc"):
            raise ValueError("last observed lane cannot rewrite the forecast issue")
        if record.get("original_model_input_as_of_at_utc") != game["source_as_of_at_utc"]:
            raise ValueError("last observed lane cannot rewrite the model input cutoff")
        if record.get("model_identities") != {k: v["model_identity"] for k, v in original["models"].items()}:
            raise ValueError("last observed lane cannot change selected model identities")
        for c in record["contracts"] + record["winner_contracts"]:
            if c.get("game_id") != game["game_id"] or c.get("forecast_horizon_minutes") != key[1]:
                raise ValueError("contract must preserve its saved forecast binding")
            if c.get("horizon_minutes") is not None or c.get("quote_nominal_horizon_minutes") is not None:
                raise ValueError("a current quote cannot inherit a nominal forecast horizon")
            seen_at = moment(c["observed_at_utc"])
            tip = moment(game["tip_at_utc"])
            if not moment(game["source_as_of_at_utc"]) <= seen_at <= capture or not seen_at < tip:
                raise ValueError("last observed quote must have a real pregame observation time")
            actual_lead = (tip - seen_at).total_seconds() / 60
            if not math.isclose(c.get("actual_quote_minutes_to_tip", -1), actual_lead, abs_tol=1e-9):
                raise ValueError("actual quote horizon differs from the observed clock")
            if c.get("quoted_prices_are_current_live_execution_claim") is not False or c.get("best_net_return_side") is not None:
                raise ValueError("dated quotes cannot qualify current execution or fee returns")
            if c.get("most_probable_side") not in (None, "YES", "NO"):
                raise ValueError("a normal Kalshi selection has only YES or NO")
            if not c.get("source_response_sha256") or not c.get("terms_document_sha256"):
                raise ValueError("current quotes require authenticated response and actual terms identities")
        for c in record["winner_contracts"]:
            role = c.get("yes_team_role")
            expected = original["p_home_win"] if role == "home" else original["p_away_win"] if role == "away" else None
            if expected is None or not math.isclose(c["p_yes"], expected, abs_tol=1e-9) or not math.isclose(c["p_no"], 1 - expected, abs_tol=1e-9):
                raise ValueError("winner contract must use the exact saved named-team probability")
            side = "YES" if expected >= .5 else "NO"
            if c["most_probable_side"] != side or not math.isclose(c["chosen_side_probability"], max(expected, 1-expected), abs_tol=1e-9):
                raise ValueError("winner selection is not the most probable binary side")
            if c.get("primary_contract") and game[role] != original["predicted_winner"]:
                raise ValueError("primary winner proposition differs from saved predicted winner")
        if record.get("checks", {}).get("status") != "PASS":
            raise ValueError("last observed probabilities require passing complement and curve checks")
        updated = check_games.setdefault(game["game_id"], {**game, "horizons": dict(game["horizons"])})
        updated["horizons"][str(key[1])] = last_observed_row(data, game, key[1], original)
    selected = list(check_games.values())
    check = {**base, "games": selected, "declared_games": len(selected), "performance": [],
        "completed_games": sum(g["completed"] for g in selected),
        "current_week_games": sum(g["in_current_week"] for g in selected),
        "current_qualified_forecasts": sum(r.get("current_qualified_forecast") is True
            for g in selected for r in g["horizons"].values())}
    validate_frozen_forecast_board({"frozen_forecast_board": check})


def validate_latest_execution_observation(data):
    observation = data.get("latest_execution_observation")
    if not observation:
        return
    if observation.get("schema") not in {"public.nba.execution_recovery_observation.v1", "public.nba.execution_recovery_observation.v2"} or observation.get("owner") != "NBA":
        raise ValueError("execution recovery observation requires NBA identity")
    if observation.get("main_run_launched_by_publisher") is not False:
        raise ValueError("a publication cannot launch the owner run")
    if observation.get("verified_return_release") != data["current_owner_execution"]["release"]:
        raise ValueError("latest execution cannot silently replace the verified return")
    if observation.get("current_model_projection_sha256") != data["frozen_projection_identity"]["sha256"]:
        raise ValueError("execution recovery cannot change the saved model projection")
    observed_at = moment(observation["observed_at_utc"])
    if observation.get("next_release_status") == "PREPARED_AND_VERIFIED_USER_LAUNCH_READY":
        delivery = observation.get("next_release_verification") or {}
        if delivery.get("release") != observation.get("next_release") or delivery.get("status") != "VERIFIED_NATIVE_DELIVERY_AND_PREPARED_RELEASE":
            raise ValueError("ready release requires its verified native delivery")
        preparation_only = delivery.get("schema") == "public.nba.prepared_release_delivery.v2"
        reconstruction_key = "reconstructable_preparation_package_verified" if preparation_only else "reconstructable_return_verified"
        if any(delivery.get(key) is not True for key in ("native_delivery_verified",
                reconstruction_key, "prepared_pointer_readback_verified",
                "scientific_controls_unchanged")):
            raise ValueError("ready release requires every delivery verification gate")
        if any(delivery.get(key) != 0 for key in ("main_owner_runs_by_preparer",
                "new_scientific_fits", "new_calibration_fits", "new_residual_distribution_fits")):
            raise ValueError("prepared delivery cannot claim new research work")
        if delivery.get("research_result_verified") is not False or delivery.get("forecasts_reissued") is not False:
            raise ValueError("prepared delivery is not a research result or forecast issue")
        if moment(delivery["verified_at_utc"]) > observed_at:
            raise ValueError("ready observation cannot precede verified delivery")
        if preparation_only:
            if (delivery.get("native_qualification_status") != "PASS"
                    or type(delivery.get("native_engineering_tests_passed")) is not int
                    or delivery["native_engineering_tests_passed"] <= 0
                    or delivery.get("native_engineering_tests_failed") != 0
                    or type(delivery.get("preparation_phases_total")) is not int
                    or delivery["preparation_phases_total"] <= 0
                    or delivery.get("preparation_phases_passed") != delivery["preparation_phases_total"]):
                raise ValueError("ready preparation requires complete native phases and passed engineering checks")
            if (delivery.get("reconstruction_scope") != "PREPARATION_PACKAGE_ONLY_NOT_NEW_SCIENTIFIC_RETURN"
                    or delivery.get("main_launch_reserved_for_owner") is not True
                    or delivery.get("newest_durable_checkpoint_resolved_at_owner_launch") is not True
                    or delivery.get("newest_durable_checkpoint_resolution_performed_by_preparer") is not False
                    or delivery.get("native_cpu_occupancy_acceptance_claimed") is not False):
                raise ValueError("prepared package cannot become a research return, owner launch or occupancy claim")
    if observation.get("next_release_status") in {"LOCAL_ENGINEERING_PASSED_NATIVE_QUALIFICATION_PENDING_CONNECTION", "LOCAL_ENGINEERING_PASSED_NATIVE_QUALIFICATION_IN_PROGRESS"}:
        delivery = observation.get("next_release_verification") or {}
        if (observation.get("schema") != "public.nba.execution_recovery_observation.v2"
                or delivery.get("release") != observation.get("next_release")
                or delivery.get("native_qualification_status") != ("IN_PROGRESS" if observation["next_release_status"].endswith("IN_PROGRESS") else "AWAITING_CONNECTION")):
            raise ValueError("local repair requires explicit pending native qualification")
        if (type(delivery.get("local_runtime_regression_tests_passed")) is not int
                or delivery["local_runtime_regression_tests_passed"] <= 0
                or delivery.get("local_runtime_regression_tests_failed") != 0
                or delivery.get("scientific_controls_unchanged") is not True):
            raise ValueError("local repair requires passed checks and unchanged scientific controls")
        if (delivery.get("main_owner_runs_launched") != 0
                or any(delivery.get(key) is not False for key in (
                    "native_cpu_occupancy_acceptance_claimed", "research_result_verified", "forecasts_reissued"))):
            raise ValueError("local repair is not native acceptance, research success or a new forecast")
        if (observation.get("component_task_cpu_is_new_optimizer_fit_proof") is not False
                or observation.get("latest_run_fit_accounting_fully_verified") is not False
                or observation.get("failure_exit_does_not_establish_full_fit_accounting") is not True):
            raise ValueError("component task activity cannot establish completed new-fit accounting")
        if moment(observation["progress_guard_observed_at_utc"]) > observed_at:
            raise ValueError("execution observation cannot predate its progress guard evidence")


def validate_public_evidence_status(data):
    """Tie compact target/coverage claims to unchanged saved public records."""
    summary = data.get("public_evidence_status")
    if summary is None:
        return
    if summary.get("schema") == "public.nba.evidence_status.v2":
        from .recovered_checkpoint_evidence import validate_recovered_evidence
        return validate_recovered_evidence(data)
    if (summary.get("schema") != "public.nba.evidence_status.v1"
            or summary.get("owner") != "NBA" or summary.get("product") != "Spread & Totals"):
        raise ValueError("public evidence status requires NBA Spread & Totals identity")
    if any(summary.get(key) is not False for key in ("full_current_census_verified",
            "point_error_is_side_accuracy", "new_forecast_issue_performed",
            "prices_are_current_executable_claim", "test_selection_performed")):
        raise ValueError("saved evidence cannot claim a fresh census, forecast, selection or side accuracy from point error")
    moment(summary["prepared_at_utc"])
    frozen = data["frozen_forecast_board"]
    market = data["last_observed_pregame_market"]
    metric = next(row for row in data["latest_observed_performance"]
                  if row["horizon_minutes"] == 60 and row["lane"] == "ALL_AVAILABLE_LOCKED_FORECASTS_REPLAY_INCLUDED")
    issued = next(row for row in data["latest_observed_performance"]
                  if row["horizon_minutes"] == 60 and row["lane"] == "SAVED_AS_ISSUED_ONLY")
    expected_winner = {key: metric[key] for key in ("correct", "settled", "accuracy")}
    expected_winner.update(horizon_minutes=60, lane="RETROSPECTIVE_REPLAY",
                          lower_95=metric["accuracy_uncertainty"]["lower_95"],
                          upper_95=metric["accuracy_uncertainty"]["upper_95"],
                          as_issued_settled=issued["settled"],
                          as_issued_expected_completed=issued["expected_completed_games"])
    if summary.get("winner") != expected_winner:
        raise ValueError("winner headline must retain the saved replay metrics and separate issued coverage")
    statuses = {row["game_id"]: row for row in data["latest_calendar_observation"]["rows"]}
    completed = sum(statuses[g["game_id"]]["status"] == "FINAL"
                    if g["game_id"] in statuses else bool(g["completed"]) for g in frozen["games"])
    expected_counts = {
        "manifest_games": frozen["declared_games"], "completed_at_original_cutoff": frozen["completed_games"],
        "known_completed_games": completed, "other_manifest_rows_with_retained_status": len(frozen["games"]) - completed,
        "saved_weekly_forecasts": frozen["current_week_games"], "saved_phone_cards": data["frozen_phone_graphics"]["games"],
        "weekly_observed_winner_market_games": market["week_winner_games_observed"],
        "weekly_observed_spread_total_market_games": market["week_spread_total_games_observed"],
    }
    if any(summary.get(key) != value for key, value in expected_counts.items()):
        raise ValueError("coverage headline must retain the observed manifest and dated source denominators")
    expected_clocks = {
        "model_release": data["current_owner_execution"]["release"],
        "forecast_source_cutoff_at_utc": frozen["source_as_of_at_utc"], "saved_projection_at_utc": frozen["projected_at_utc"],
        "results_observed_at_utc": metric["observed_results_at_utc"], "last_quote_observed_at_utc": market["captured_at_utc"],
    }
    if any(summary.get(key) != value for key, value in expected_clocks.items()):
        raise ValueError("evidence headline cannot replace model, results or quote clocks")
    contracts = {contract["contract_id"]: contract for row in market["rows"] for contract in row["contracts"]}
    for target in ("spread", "total"):
        rows = [c for c in contracts.values() if (c["variable"] == "total") == (target == "total")]
        resolved = [c for c in rows if c["settlement"]["status"] == "SETTLED"]
        correct = sum(int(c["most_probable_side"] == ("YES" if c["settlement"]["yes_outcome"] else "NO")) for c in resolved)
        expected = {"settled": len(resolved), "correct": correct if resolved else None,
                    "accuracy": correct / len(resolved) if resolved else None,
                    "pending_distinct_contracts": sum(c["settlement"]["status"] == "PENDING" for c in rows)}
        if summary.get(target) != expected:
            raise ValueError("side headline requires distinct exact contracts and normally settled binary outcomes")
    if summary.get("side_metrics_scope") != "EXACT_KALSHI_CONTRACTS_IN_LAST_OBSERVED_QUOTE_LAYER":
        raise ValueError("side headline requires its exact observed contract scope")
