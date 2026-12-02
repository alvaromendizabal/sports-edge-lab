"""Verify report-only current checkpoint claims against its saved game rows."""
from collections import Counter
import math

from .frozen_forecast_board import contract_for, moment


def validate_recovered_evidence(data):
    summary = data["public_evidence_status"]
    board = data["frozen_forecast_board"]
    checkpoint = data["current_forecast_checkpoint"]
    identity = data["frozen_projection_identity"]
    if summary.get("owner") != "NBA" or summary.get("product") != "Spread & Totals":
        raise ValueError("recovered evidence requires NBA Spread & Totals identity")
    for key in ("point_error_is_side_accuracy", "new_forecast_issue_performed", "prices_are_current_executable_claim",
                "test_selection_performed", "full_future_schedule_completeness_proved", "research_target_achieved"):
        if summary.get(key) is not False:
            raise ValueError("recovered evidence cannot invent selection, issue, side accuracy or future census")
    if (summary.get("full_current_census_verified") is not True or board.get("full_completed_census_qualified") is not True
            or checkpoint.get("status") != "EXACT_PINNED_DURABLE_CHECKPOINT_APPLICATION_RECOVERED"
            or checkpoint.get("selection_lock_reused") is not True
            or checkpoint.get("complete_research_return_verified") is not False
            or checkpoint.get("cumulative_run_fit_counts_complete") is not False
            or checkpoint.get("last_verified_reconstructable_return_release") != data["current_owner_execution"]["release"]
            or any(checkpoint.get(k) != 0 for k in ("new_estimator_fits", "new_calibration_fits", "new_residual_distribution_fits", "test_selection_calls"))):
        raise ValueError("checkpoint application evidence cannot become a complete new-fit return")
    if not (summary["model_release"] == checkpoint["release"] == identity["forecast_release"] == board["forecast_release"]):
        raise ValueError("active forecast release differs from the exact recovered checkpoint")
    cutoff = board["source_as_of_at_utc"]
    if (summary.get("full_current_census_verified_as_of_at_utc") != cutoff
            or summary.get("forecast_source_cutoff_at_utc") != cutoff
            or summary.get("results_observed_at_utc") != cutoff
            or summary.get("saved_projection_at_utc") != board["projected_at_utc"]
            or checkpoint.get("source_as_of_at_utc") != cutoff):
        raise ValueError("evidence headline cannot replace source, results or quote clocks")
    if not moment(cutoff) <= moment(checkpoint["application_finished_at_utc"]) <= moment(board["projected_at_utc"]):
        raise ValueError("recovered checkpoint application clocks are out of order")
    games = board["games"]
    completed = [g for g in games if g["completed"]]
    week = [g for g in games if g["in_current_week"]]
    overlay = data.get("current_market_overlay") or {}
    winner_ids = {r["game_id"] for r in overlay.get("winner_rows", []) if r["horizon_minutes"] == 60}
    expected_counts = dict(manifest_games=len(games), completed_at_original_cutoff=len(completed),
        known_completed_games=len(completed), other_manifest_rows_with_retained_status=len(games)-len(completed),
        saved_weekly_forecasts=len(week), saved_phone_cards=len(week),
        week_completed_games=sum(g["completed"] for g in week), week_future_games=sum(not g["completed"] for g in week),
        weekly_observed_winner_market_games=sum(g["game_id"] in winner_ids for g in week),
        weekly_observed_spread_total_market_games=sum(bool(g["horizons"]["60"]["contracts"]) for g in week))
    if any(summary.get(k) != v for k, v in expected_counts.items()):
        raise ValueError("coverage headline must retain exact source denominators")
    if data.get("frozen_phone_graphics") and data["frozen_phone_graphics"]["games"] != len(week):
        raise ValueError("phone cards must cover the exact saved week")
    quote_clocks = [c["observed_at_utc"] for g in games for row in g["horizons"].values() for c in row["contracts"]]
    side_clock = max(quote_clocks, key=moment)
    winner_clock = overlay.get("captured_at_utc")
    if (summary.get("spread_total_quote_observed_at_utc") != side_clock
            or summary.get("winner_quote_observed_at_utc") != winner_clock
            or summary.get("last_quote_observed_at_utc") != max((side_clock, winner_clock), key=moment)):
        raise ValueError("evidence headline cannot replace observed quote clocks")
    metric = next(r for r in board["performance"] if r["horizon_minutes"] == 60 and r["lane"] == "ALL_AVAILABLE_LOCKED_FORECASTS_REPLAY_INCLUDED")
    issued = next(r for r in board["performance"] if r["horizon_minutes"] == 60 and r["lane"] == "SAVED_AS_ISSUED_ONLY")
    correct = sum(g["horizons"]["60"]["predicted_winner"] == (g["home"] if g["home_score"] > g["away_score"] else g["away"]) for g in completed)
    expected = {k: metric[k] for k in ("correct", "settled", "accuracy")}
    expected.update(horizon_minutes=60, lane="RETROSPECTIVE_REPLAY", lower_95=metric["accuracy_uncertainty"]["lower_95"],
        upper_95=metric["accuracy_uncertainty"]["upper_95"], as_issued_settled=issued["settled"],
        as_issued_expected_completed=len(completed), full_completed_game_denominator=len(completed), missing_completed_games=0)
    if (summary.get("winner") != expected or metric["correct"] != correct or metric["settled"] != len(completed)
            or not math.isclose(metric["accuracy"], correct/len(completed), abs_tol=1e-12)):
        raise ValueError("winner headline must retain saved replay metrics and separate issued coverage")
    if summary.get("side_metrics_scope") != "ONE_PREREGISTERED_T60_PRIMARY_PER_COMPLETED_GAME_IN_FROZEN_BOARD":
        raise ValueError("side headline requires one declared primary per completed game")
    for target in ("spread", "total"):
        distinct = {c["contract_id"]: c for g in games for c in g["horizons"]["60"]["contracts"]
                    if (c["variable"] == "total") == (target == "total")}
        all_statuses = Counter(c["settlement"]["status"] for c in distinct.values())
        statuses = Counter()
        correct = settled = 0
        for game in completed:
            c = contract_for(game["horizons"]["60"], target)
            status = c["settlement"]["status"] if c else "NO_QUALIFIED_PRIMARY_CONTRACT"
            statuses[status] += 1
            if status == "SETTLED":
                settled += 1
                correct += int(c["most_probable_side"] == ("YES" if c["settlement"]["yes_outcome"] else "NO"))
        expected_side = dict(target=target, horizon_minutes=60, season="2026-27", correct=correct, settled=settled,
            accuracy=correct/settled if settled else None, full_completed_game_denominator=len(completed),
            missing_completed_games=len(completed)-settled, settled_game_coverage=settled/len(completed),
            completed_game_status_ledger=dict(statuses), distinct_observed_contracts=len(distinct),
            all_observed_contract_status_ledger=dict(all_statuses), pending_distinct_contracts=all_statuses["PENDING"],
            scope="ONE_PREREGISTERED_T60_PRIMARY_PER_COMPLETED_GAME", all_game_accuracy_established=settled==len(completed),
            half_credit_used=False, threshold_or_strike_selection_performed=False)
        if any(summary[target].get(k) != v for k, v in expected_side.items()):
            raise ValueError("side headline requires distinct exact contracts and the full completed-game denominator")
        saved = next(r for r in board["spread_total_performance"] if r["target"] == target and r["horizon_minutes"] == 60)
        if summary[target].get("accuracy_uncertainty") != saved.get("accuracy_uncertainty"):
            raise ValueError("side uncertainty must retain its saved report-only scope")
