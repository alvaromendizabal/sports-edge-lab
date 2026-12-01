"""Validate saved NBA forecasts without changing probabilities or selection.

Only already-sanitized selected-role output is accepted here. This module
performs no model fitting, inference, source collection or contract invention.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime
import math


def moment(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("frozen forecast timestamp requires a timezone")
    return result


def finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def primary_forecast(game):
    """Use declared T60, then T120; never choose the most confident horizon."""
    for key in ("60", "120"):
        row = game.get("horizons", {}).get(key)
        if row and all(finite(row.get(field)) for field in
                       ("win_probability", "expected_away_minus_home_margin", "expected_total")):
            return key, row, "PRIMARY_T60" if key == "60" else "T120_MISSING_T60_FALLBACK"
    return None, None, "NO_COMPLETE_SELECTED_POINT_FORECAST"


def contract_for(row, target):
    preferred = (row or {}).get("preferred_" + target)
    if not preferred:
        return None
    return next((contract for contract in row.get("contracts", [])
                 if contract.get("contract_id") == preferred["contract_id"]), None)


def validate_frozen_forecast_board(data):
    board = data.get("frozen_forecast_board")
    if board is None:
        return
    if board.get("owner") != "NBA" or board.get("product") != "Spread & Totals":
        raise ValueError("frozen board must identify NBA Spread & Totals")
    for key in ("test_selection_performed", "forecast_reissuance_performed", "source_refresh_performed_by_projection"):
        if board.get(key) is not False:
            raise ValueError("public projection cannot select, collect or reissue")
    if any(board.get(key) != 0 for key in ("new_model_fits", "new_calibration_fits", "new_inference_calls")):
        raise ValueError("public projection cannot claim new scientific work")
    source_clock, projected_clock = moment(board["source_as_of_at_utc"]), moment(board["projected_at_utc"])
    if projected_clock < source_clock:
        raise ValueError("projection cannot precede its source cutoff")
    games = board["games"]
    if len(games) != board["declared_games"] or len({g["game_id"] for g in games}) != len(games):
        raise ValueError("frozen full game denominator differs")
    if sum(g["completed"] for g in games) != board["completed_games"]:
        raise ValueError("frozen completed game denominator differs")
    if sum(g["in_current_week"] for g in games) != board["current_week_games"]:
        raise ValueError("frozen week denominator differs")
    qualified = 0
    for game in games:
        tip = moment(game["tip_at_utc"])
        if game["season"] != "2026-27" or game.get("source_as_of_at_utc") != board["source_as_of_at_utc"]:
            raise ValueError("frozen game season or source clock differs")
        if set(game["horizons"]) != {str(h) for h in board["horizons_minutes"]}:
            raise ValueError("every frozen horizon must remain visible")
        for horizon, row in game["horizons"].items():
            if row.get("horizon_minutes") != int(horizon) or row.get("nominal_horizon_is_actual_issue_claim") is not False:
                raise ValueError("nominal horizon cannot become an issue claim")
            if row.get("prior_test_exposure") is not True:
                raise ValueError("prior test exposure must remain explicit")
            issued = row.get("forecast_issued_at_utc")
            if issued and moment(issued) >= tip:
                raise ValueError("frozen forecast cannot claim a postgame issue")
            current = row.get("current_qualified_forecast") is True
            qualified += current
            if current and (not issued or game["completed"] or row.get("evidence_lane") not in
                            {"CURRENT_FROZEN_EARLY_OUTLOOK", "CURRENT_FROZEN_PREGAME_APPLICATION"}):
                raise ValueError("current forecast needs its qualified pregame issue")
            p_home, p_away = row.get("p_home_win"), row.get("p_away_win")
            if row.get("winner_probability_available"):
                if not all(finite(p) and 0 <= p <= 1 for p in (p_home, p_away)) or not math.isclose(p_home + p_away, 1, abs_tol=1e-9):
                    raise ValueError("frozen winner probability complements differ")
                expected = game["home"] if p_home >= .5 else game["away"]
                if row.get("predicted_winner") != expected or not math.isclose(row["win_probability"], max(p_home, p_away), abs_tol=1e-9):
                    raise ValueError("frozen winner orientation differs")
            for field in ("expected_away_minus_home_margin", "expected_total"):
                if row.get(field) is not None and not finite(row[field]):
                    raise ValueError("nonfinite frozen point forecast")
            margin = row.get("expected_away_minus_home_margin")
            if finite(margin) and margin != 0 and row.get("favorite") != (game["away"] if margin > 0 else game["home"]):
                raise ValueError("frozen named margin favorite is reversed")
            curves = defaultdict(list)
            signed_curves = defaultdict(list)
            by_id = {}
            for contract in row.get("contracts", []):
                cid = contract["contract_id"]
                if cid in by_id or str(contract.get("game_id")) != str(game["game_id"]):
                    raise ValueError("duplicate or mismatched frozen contract")
                by_id[cid] = contract
                if contract.get("quoted_prices_are_current_live_execution_claim") is not False:
                    raise ValueError("captured quote cannot become a current executable price")
                if contract.get("most_probable_side") not in (None, "YES", "NO"):
                    raise ValueError("Kalshi has only YES and NO selections")
                yes, no = contract.get("p_yes"), contract.get("p_no")
                if yes is None and no is None:
                    if contract.get("most_probable_side") is not None:
                        raise ValueError("missing probability cannot offer a selection")
                    continue
                if not all(finite(p) and 0 <= p <= 1 for p in (yes, no)) or not math.isclose(yes + no, 1, abs_tol=1e-9):
                    raise ValueError("Kalshi probability complements differ")
                side = contract.get("most_probable_side")
                if side not in ("YES", "NO") or not math.isclose(contract["chosen_side_probability"], yes if side == "YES" else no, abs_tol=1e-9):
                    raise ValueError("Kalshi selected side probability differs")
                if (yes if side == "YES" else no) + 1e-9 < max(yes, no):
                    raise ValueError("Kalshi most probable side is reversed")
                operator = contract.get("operator")
                if operator not in {"gt", "ge", "lt", "le"} or not finite(contract.get("strike")) or not contract.get("proposition"):
                    raise ValueError("exact contract proposition, operator and strike required")
                curves[(contract.get("variable"), operator, contract.get("period"), contract.get("overtime_included"), contract.get("observed_at_utc"))].append((contract["strike"], yes))
                variable, strike = contract.get("variable"), contract["strike"]
                if variable in {"away_margin", "home_margin"}:
                    if variable == "away_margin":
                        threshold = math.floor(strike) if operator in {"gt", "le"} else math.ceil(strike) - 1
                        survival = yes if operator in {"gt", "ge"} else 1 - yes
                    else:
                        threshold = math.ceil(-strike) - 1 if operator in {"gt", "le"} else math.floor(-strike)
                        survival = 1 - yes if operator in {"gt", "ge"} else yes
                    signed_curves[(contract.get("period"), contract.get("overtime_included"), contract.get("observed_at_utc"))].append((threshold, survival))
                settlement = contract.get("settlement") or {}
                if settlement.get("status") == "SETTLED":
                    if settlement.get("yes_outcome") not in (0, 1, False, True) or settlement.get("no_outcome") != 1 - settlement["yes_outcome"]:
                        raise ValueError("normal Kalshi settlement must remain binary without half credit")
                    if game["completed"] and all(finite(game.get(key)) for key in ("away_score", "home_score")):
                        actual = game["away_score"] + game["home_score"] if variable == "total" else game["away_score"] - game["home_score"] if variable == "away_margin" else game["home_score"] - game["away_score"]
                        expected = {"gt": actual > strike, "ge": actual >= strike, "lt": actual < strike, "le": actual <= strike}[operator]
                        if bool(settlement["yes_outcome"]) != expected:
                            raise ValueError("equality must settle under the actual contract operator")
            for key, values in curves.items():
                values.sort()
                direction = -1 if key[1] in {"gt", "ge"} else 1
                if any(direction * (b[1] - a[1]) < -1e-9 for a, b in zip(values, values[1:])):
                    raise ValueError("Kalshi adjacent strike monotonicity failed")
            for values in signed_curves.values():
                values.sort()
                for left, right in zip(values, values[1:]):
                    if right[1] > left[1] + 1e-9 or (right[0] == left[0] and not math.isclose(right[1], left[1], abs_tol=1e-9)):
                        raise ValueError("Kalshi home/away orientation across integer thresholds failed")
            for target in ("spread", "total"):
                preferred = row.get("preferred_" + target)
                if preferred:
                    selected = by_id.get(preferred["contract_id"])
                    if not selected or selected.get("primary_strike") is not True or preferred.get("side") not in {"YES", "NO"}:
                        raise ValueError("preferred side must use the preregistered observed primary strike")
                    if preferred["side"] != selected["most_probable_side"] or not math.isclose(preferred["probability"], selected["chosen_side_probability"], abs_tol=1e-9):
                        raise ValueError("preferred primary side differs from saved contract")
                    if (selected.get("variable") == "total") != (target == "total"):
                        raise ValueError("preferred spread/total target differs")
    if qualified != board["current_qualified_forecasts"]:
        raise ValueError("qualified forecast row denominator differs")
    for metric in board.get("performance", []):
        if metric.get("expected_completed_games") != board["completed_games"] or metric.get("half_credit_used") is not False or metric.get("model_or_threshold_selection_performed") is not False:
            raise ValueError("performance requires the full manifest and binary report-only grading")
        if metric["settled"] + metric["missing_completed_games"] != board["completed_games"]:
            raise ValueError("settled and unavailable performance rows must cover every completed game")
        if metric["settled"] and not math.isclose(metric["accuracy"], metric["correct"] / metric["settled"], abs_tol=1e-10):
            raise ValueError("performance must report correct divided by settled")


def validate_current_owner_execution(data):
    run = data.get("current_owner_execution")
    if run is None:
        return
    if run.get("owner") != "NBA" or run.get("main_run_launched_by_publisher") is not False:
        raise ValueError("public owner summary cannot launch research")
    if run.get("full_v13_complete") is not False or run.get("status") != "VERIFIED_PARTIAL_RESUMABLE":
        raise ValueError("partial owner return cannot become completed V13")
    counts = run["fit_counts"]
    for key, value in counts.items():
        if type(value) is not int or value < 0:
            raise ValueError("owner fit categories must have explicit nonnegative counts")
    tasks = run["current_application_tasks"]
    if tasks["completed"] + tasks["failed"] + tasks["remaining"] != tasks["planned"]:
        raise ValueError("current application task denominator differs")
    for key in ("source_observed_at_utc", "science_finished_at_utc", "return_verified_at_utc"):
        if run.get(key):
            moment(run[key])
