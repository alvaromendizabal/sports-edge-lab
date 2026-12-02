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
    if observation.get("schema") != "public.nba.execution_recovery_observation.v1" or observation.get("owner") != "NBA":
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
        if any(delivery.get(key) is not True for key in ("native_delivery_verified",
                "reconstructable_return_verified", "prepared_pointer_readback_verified",
                "scientific_controls_unchanged")):
            raise ValueError("ready release requires every delivery verification gate")
        if any(delivery.get(key) != 0 for key in ("main_owner_runs_by_preparer",
                "new_scientific_fits", "new_calibration_fits", "new_residual_distribution_fits")):
            raise ValueError("prepared delivery cannot claim new research work")
        if delivery.get("research_result_verified") is not False or delivery.get("forecasts_reissued") is not False:
            raise ValueError("prepared delivery is not a research result or forecast issue")
        if moment(delivery["verified_at_utc"]) > observed_at:
            raise ValueError("ready observation cannot precede verified delivery")
