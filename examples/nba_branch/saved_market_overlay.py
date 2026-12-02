"""Join a public source-only capture to unchanged saved NBA forecast values."""
from __future__ import annotations

import math

from .frozen_forecast_board import finite, moment, validate_frozen_forecast_board


def overlay_row(data, game, horizon, *, include_last=True):
    """Display later observed terms; never reissue or alter point forecasts."""
    original=game["horizons"].get(str(horizon))
    if original is None:
        return None
    row=dict(original)
    overlay=data.get("current_market_overlay") or {}
    match=next((r for r in overlay.get("spread_total_rows", [])
                if r["game_id"]==game["game_id"] and r["horizon_minutes"]==int(horizon)), None)
    if match:
        row["contracts"]=match["contracts"]
        row["retained_original_contracts"]=original.get("contracts", [])
        row["market_overlay_observed_at_utc"]=overlay["captured_at_utc"]
        for target in ("spread","total"):
            primary=[c for c in match["contracts"] if c.get("primary_strike") and
                     ((c.get("variable")=="total")== (target=="total"))]
            if len(primary)>1:
                raise ValueError("later source has multiple primary strikes for one target")
            row["preferred_"+target]=({"contract_id":primary[0]["contract_id"],
                "side":primary[0]["most_probable_side"],"probability":primary[0]["chosen_side_probability"]}
                if primary else None)
    winner=next((r for r in overlay.get("winner_rows", [])
                 if r["game_id"]==game["game_id"] and r["horizon_minutes"]==int(horizon)), None)
    row["winner_contracts"]=winner["contracts"] if winner else []
    if include_last:
        from .last_observed_market import last_observed_row
        row = last_observed_row(data, game, horizon, row)
    return row


def winner_contract(row):
    return next((c for c in (row or {}).get("winner_contracts",[]) if c.get("primary_contract")),None)


def validate_market_overlay(data):
    overlay=data.get("current_market_overlay")
    if overlay is None:
        return
    base=data["frozen_forecast_board"]
    earlier_quote_join = overlay.get("schema") == "public.nba.saved_forecast_market_overlay.v2"
    if overlay.get("schema") not in {"public.nba.saved_forecast_market_overlay.v1", "public.nba.saved_forecast_market_overlay.v2"} or overlay.get("owner")!="NBA" or overlay.get("product")!="Spread & Totals":
        raise ValueError("later market capture requires the sanitized NBA schema")
    if overlay.get("base_public_projection_sha256")!=data["frozen_projection_identity"]["sha256"] or overlay.get("original_forecast_source_as_of_at_utc")!=base["source_as_of_at_utc"]:
        raise ValueError("later source must bind the exact unchanged saved projection")
    for key in ("all_original_point_forecasts_preserved","later_quotes_do_not_change_original_forecast_time","source_only_refresh_with_saved_probabilities"):
        if overlay.get(key) is not True:
            raise ValueError("later source cannot rewrite saved forecast provenance")
    for key in ("main_owner_run_launched","test_selection_performed","current_executable_price_claimed","exact_fees_qualified"):
        if overlay.get(key) is not False:
            raise ValueError("source-only capture cannot claim new selection, research or current execution")
    if any(overlay.get(key)!=0 for key in ("new_calibration_fits","new_inference_calls","new_model_fits")):
        raise ValueError("later source must retain zero fit and inference accounting")
    capture=moment(overlay["captured_at_utc"])
    if earlier_quote_join:
        if (overlay.get("quote_model_clock_semantics") != "AUTHENTIC_EARLIER_OBSERVED_QUOTE_PAIRED_WITH_LATER_SAVED_FROZEN_APPLICATION"
                or overlay.get("source_refresh_performed_by_join") is not False
                or overlay.get("spread_total_base_board_retained") is not True
                or overlay.get("spread_total_rows") != []
                or not overlay.get("source_report_sha256") or not overlay.get("source_terms_document_sha256")
                or not capture < moment(base["source_as_of_at_utc"]) <= moment(overlay["joined_at_utc"])):
            raise ValueError("earlier quote join requires exact dated pregame source proof without replacing spread/total rows")
    elif capture<moment(base["source_as_of_at_utc"]):
        raise ValueError("later source capture precedes saved model inputs")
    games={g["game_id"]:g for g in base["games"]}
    seen=set()
    selected_games=set()
    for record in overlay["spread_total_rows"]:
        identity=(record["game_id"],record["horizon_minutes"])
        game=games.get(identity[0])
        if identity in seen or game is None or str(identity[1]) not in game["horizons"]:
            raise ValueError("later market game/horizon is duplicated or outside the frozen manifest")
        seen.add(identity);selected_games.add(identity[0])
        if record.get("checks",{}).get("status")!="PASS" or record["checks"].get("violations"):
            raise ValueError("later source contract checks must pass")
        for contract in record["contracts"]:
            if contract.get("horizon_minutes")!=identity[1] or not moment(base["source_as_of_at_utc"])<=moment(contract["observed_at_utc"])<=capture<moment(game["tip_at_utc"]):
                raise ValueError("later market observation must bind its actual pregame horizon row")
    # Reuse the exact complement/orientation/monotonicity oracle on the changed
    # market rows only. It does not grade, select, refit or infer any forecast.
    selected=[]
    for gid in sorted(selected_games):
        game=dict(games[gid]);game["horizons"]={h:overlay_row(data,game,h,include_last=False) for h in game["horizons"]};selected.append(game)
    check=dict(base)
    check.update(games=selected,declared_games=len(selected),completed_games=sum(g["completed"] for g in selected),
        current_week_games=sum(g["in_current_week"] for g in selected),performance=[],
        current_qualified_forecasts=sum(r.get("current_qualified_forecast") is True for g in selected for r in g["horizons"].values()))
    validate_frozen_forecast_board({"frozen_forecast_board":check})
    seen=set()
    for record in overlay["winner_rows"]:
        identity=(record["game_id"],record["horizon_minutes"])
        game=games.get(identity[0])
        if identity in seen or game is None or str(identity[1]) not in game["horizons"]:
            raise ValueError("winner source game/horizon identity differs")
        seen.add(identity)
        row=game["horizons"][str(identity[1])]
        contracts=record["contracts"]
        if len({c["contract_id"] for c in contracts})!=len(contracts) or sum(c.get("primary_contract") is True for c in contracts)!=1:
            raise ValueError("winner source requires one saved predicted-winner primary and unique alternatives")
        for contract in contracts:
            role=contract.get("yes_team_role")
            if role not in {"home","away"} or contract.get("game_id")!=identity[0] or (contract.get("forecast_horizon_minutes") if earlier_quote_join else contract.get("horizon_minutes"))!=identity[1]:
                raise ValueError("winner contract named-team orientation differs")
            yes,no=contract.get("p_yes"),contract.get("p_no")
            expected=row["p_home_win"] if role=="home" else row["p_away_win"]
            if not all(finite(p) and 0<=p<=1 for p in (yes,no)) or not math.isclose(yes+no,1,abs_tol=1e-9) or not math.isclose(yes,expected,abs_tol=1e-9):
                raise ValueError("winner contract must preserve saved calibrated probability and its complement")
            side=contract.get("most_probable_side")
            if side not in {"YES","NO"} or not math.isclose(contract["chosen_side_probability"],max(yes,no),abs_tol=1e-9) or not math.isclose(contract["chosen_side_probability"],yes if side=="YES" else no,abs_tol=1e-9):
                raise ValueError("winner contract offers exactly one valid binary side")
            if contract.get("primary_contract") and game[role]!=row["predicted_winner"]:
                raise ValueError("primary winner contract is not the frozen predicted winner")
            if contract.get("quoted_prices_are_current_live_execution_claim") is not False or contract.get("numeric_strike_created") is not False or contract.get("net_return_qualified") is not False or contract.get("push_selection_offered") is not False:
                raise ValueError("winner source cannot invent strike, execution, fee return or push")
            if contract.get("offered_sides")!=["YES","NO"] or contract.get("period")!="FULL_GAME" or contract.get("overtime_included") is not True or not contract.get("proposition"):
                raise ValueError("winner contract requires actual full-game binary terms")
            observed, retrieved, tip = moment(contract["observed_at_utc"]), moment(contract["retrieved_at_utc"]), moment(game["tip_at_utc"])
            if not observed <= retrieved <= capture < tip or (not earlier_quote_join and observed < moment(base["source_as_of_at_utc"])):
                raise ValueError("winner source observation is not bound to a pregame clock")
            if earlier_quote_join:
                if (contract.get("horizon_minutes") is not None or contract.get("quote_nominal_horizon_minutes") is not None
                        or contract.get("forecast_issued_at_utc") != row.get("forecast_issued_at_utc")
                        or contract.get("original_model_input_as_of_at_utc") != game["source_as_of_at_utc"]
                        or contract.get("quote_clock_relation_to_model_input") != "OBSERVED_BEFORE_CURRENT_MODEL_INPUT_CUTOFF"
                        or not observed < moment(game["source_as_of_at_utc"])
                        or not math.isclose(contract.get("actual_quote_minutes_to_tip", -1), (tip-observed).total_seconds()/60, abs_tol=1e-9)):
                    raise ValueError("earlier quote must preserve its actual clock and separate forecast horizon")
                if (not contract.get("source_response_sha256")
                        or contract.get("terms_document_sha256") != overlay["source_terms_document_sha256"]
                        or not contract.get("postponement_rule") or not contract.get("void_rule")
                        or contract.get("best_net_return_side") is not None
                        or contract.get("model_inference_performed_for_join") is not False):
                    raise ValueError("earlier quote needs authenticated terms and cannot claim new inference or returns")
    schedule=overlay.get("schedule_observation") or {}
    if schedule.get("changes_frozen_forecast_or_performance_denominator") is not False or schedule.get("full_manifest_n")!=base["declared_games"]:
        raise ValueError("later schedule attempt cannot replace the saved census")
