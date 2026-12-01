"""Render a sanitized, dated FBS return without reading private research inputs.

The legacy public-board schema and its original evaluation policy remain intact.
This explicit schema describes a separately labeled, exposed-2026 comparison.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import json
import math
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT_KEYS = {
    "schema", "owner", "product", "release", "snapshot_utc", "forecast_input_cutoff_utc",
    "market_capture_utc", "provenance", "publication", "science", "population", "coverage",
    "comparison", "probability_checks", "primary_strike_rule", "contract_terms_summary",
    "uncertainty_note", "models", "games", "contracts", "graphics", "source_preparation", "forecast_audit",
}
PRIVATE = re.compile(r"s3://|/home/sagemaker-user|/workspace/|AKIA[A-Z0-9]{16}|secret_access_key|access_token|api[_-]?key|authorization:|v1\d\d/T\d+/|v1\d\d_opponent/", re.I)
FORBIDDEN_KEYS = {"feature_names", "ordered_raw_feature_names", "model_state_sha256", "fit_identity",
                  "registered_parameters", "source_pins", "orderbook", "observed_depth", "market_id"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate(data):
    require(set(data) == ROOT_KEYS, "unreviewed public root field")
    require(data["schema"] == "fbs.spread-totals.verified-return-public.v1", "wrong schema")
    require(data["owner"] == "FBS" and data["product"] == "Spread & Totals", "wrong owner")
    raw = json.dumps(data, allow_nan=False)
    require(not PRIVATE.search(raw), "private material in public projection")
    def inspect(value):
        if isinstance(value, dict):
            require(not (set(value) & FORBIDDEN_KEYS), "unreviewed private field")
            for child in value.values(): inspect(child)
        elif isinstance(value, list):
            for child in value: inspect(child)
    inspect(data)
    science, population = data["science"], data["population"]
    require(science["selection_regime"] == "2026_EXPOSED_VALIDATION" and not science["2026_is_pristine_test"], "current selection exposure must be explicit")
    require(not science["prospective_success_claimed"] and not science["native_historical_kalshi_performance_supported"], "unsupported prospective or native performance")
    require(not science["net_returns_supported"], "fees and net-return evidence unavailable")
    require(not data["publication"]["snapshot_is_live"], "dated snapshot is not a live feed")
    preparation=data["source_preparation"]
    require(all(preparation[k]==0 for k in ("new_model_fits","new_calibrator_fits","model_scoring_executions","model_selection_executions","owner_research_executions")), "source preparation cannot claim research execution")
    require(not preparation["used_by_displayed_models"] and not preparation["advisory_is_fitted_model_input"], "source preparation cannot replace fitted inputs")
    require(not preparation["historical_possession_backdated"] and not preparation["undated_archive_is_model_input"], "source clocks cannot be backdated")
    require(sum(r["weather_forecast_available"] for r in preparation["weather_by_season"])==preparation["weather_games"], "preparation weather denominator mismatch")
    require(preparation["weather_manifest"]==population["historical_feature_manifest"], "preparation weather manifest changed")
    audit=data["forecast_audit"]
    timing_status="QUOTE_TIMING_EXTRAPOLATION_UNVALIDATED"
    require(audit["status"]==timing_status and audit["all_existing_nonfallback_pmfs_exactly_reproduced"], "quote-timing evidence missing")
    require(not any(audit[k] for k in ("historical_spread_accuracy_changed", "saved_owner_predictions_modified", "current_snapshot_horizon_validated", "diagnostic_values_are_replacement_forecasts", "diagnostic_used_for_selection")), "diagnostic must not become a forecast or selection")
    require(all(audit[k]==0 for k in ("new_model_fits", "new_calibrator_fits", "new_scientific_published_predictions")), "diagnostic cannot claim new scientific work")
    affected_ids=set(audit["affected_game_ids"])
    require(len(affected_ids)==audit["existing_nonfallback_margin_games_reproduced"]==10, "quote-timing affected game population changed")
    games = data["games"]
    ids = {g["game_id"] for g in games}
    require(len(ids) == len(games) == population["all_observed_2026_games"], "full game manifest changed")
    require(sum(g["completed"] for g in games) == population["completed"], "completed denominator changed")
    require(sum(not g["completed"] for g in games) == population["upcoming"], "upcoming denominator changed")
    require(sum(g["current_week"] for g in games) == population["current_week"], "current-week denominator changed")
    for g in games:
        require(not g["winner_calibrated_for_winner_target"], "dedicated winner calibration unsupported")
        require(not g["original_historical_issue_claimed"], "reconstruction cannot become historical issue")
        require(g["forecast_kind"] in {"2026_SELECTED_RECONSTRUCTION", "PREGAME_SNAPSHOT_WITH_2026_SELECTED_MODEL"}, "unknown forecast kind")
        require(not g["prospective_current_horizon_validated"], "current horizon validation unsupported")
        if not g["completed"]:
            require(g["forecast_horizon_validation_status"]=="EARLY_PREGAME_HORIZON_UNVALIDATED", "current horizon label missing")
            require(g["winner_probability"] is None and g["home_probability"] is None and g["predicted_winner"] is None and not g["current_margin_probability_eligible"], "current winner probability must remain withheld")
            reason=timing_status if g["game_id"] in affected_ids else "MISSING_MARKET_PRIOR_FALLBACK"
            require(g["quote_timing_extrapolation_status"]==reason and reason in g["missing_inputs"], "current probability hold reason changed")
    models = {m["alias"]: m for m in data["models"]}
    require(len(models) == science["selected_variants"], "selected variant count changed")
    for alias, model in models.items():
        require(re.fullmatch(r"M\d{2}", alias), "public model alias required")
        m = model["metrics"]
        require(m["forecast_games"] == population["completed"], "point forecast population mismatch")
        require(m["primary_observed_contract_games"] == population["primary_sportsbook_games"], "sportsbook comparison rows changed")
        require(m["correct"] <= m["settled_games"] and math.isclose(m["accuracy"], m["correct"]/m["settled_games"], abs_tol=1e-12), "accuracy denominator mismatch")
        require(model["weather_value_features"] == 0 and model["player_availability_features"] == 0, "unverified source feature claim")
    require(models["M01"]["metrics"]["correct"]==431 and models["M01"]["metrics"]["settled_games"]==772, "historical spread result changed during current qualification")
    pair = data["comparison"]
    require(pair["identical_settled_rows"] == population["total_settled"] and pair["same_rows_quotes_thresholds_outcomes_verified"], "paired cohorts must match")
    require(pair["new_total_correct"]-pair["old_total_correct"] == pair["new_right_old_wrong"]-pair["old_right_new_wrong"], "paired gain changed")
    require(not pair["selection_adjusted"] and not pair["statistically_established_improvement_claimed"], "post-selection interval qualification missing")
    groups = defaultdict(list)
    withheld=[]
    for c in data["contracts"]:
        require(c["game_id"] in ids, "contract game missing")
        require(c["operator"] in {"GT", "GE", "LT", "LE"}, "unreviewed predicate")
        require(c["equality_settles"] == ("NO" if c["operator"] in {"GT", "LT"} else "YES"), "equality settlement mismatch")
        require(c["chosen_side"] in {None, "YES", "NO"}, "only YES or NO offered")
        require(c["net_return"] is None and not c["current_executability_claimed"], "unsupported execution or fees claim")
        require(not c["prospective_current_horizon_validated"] and c["forecast_horizon_validation_status"]=="EARLY_PREGAME_HORIZON_UNVALIDATED", "current contract horizon label missing")
        require(c["probability_qualification_scope"]=="STRUCTURAL_CONTRACT_CHECKS_ONLY_CURRENT_HORIZON_UNVALIDATED", "structural checks cannot establish current horizon accuracy")
        timing_affected=c["game_id"] in affected_ids and c["target"]=="margin" and c["probability_model"]==audit["affected_model_alias"]
        if timing_affected:
            withheld.append(c)
            require(not c["qualified_probability"] and not c["current_ranking_eligible"] and c["chosen_side"] is None and c["chosen_probability"] is None and c["p_yes"] is None and c["p_no"] is None, "quote-timing affected probabilities must remain withheld")
            require(c["probability_publication_status"]=="WITHHELD_"+timing_status and timing_status in c["gaps"], "quote-timing hold reason missing")
            require(math.isclose(c["research_only_saved_probability_yes"]+c["research_only_saved_probability_no"],1,abs_tol=1e-9), "saved diagnostic probabilities changed")
        require(c["current_ranking_eligible"]==bool(c["qualified_probability"] and c["chosen_side"]), "unqualified contract promoted into ranking")
        if c["qualified_probability"]:
            require(c["p_yes"] is not None and c["p_no"] is not None, "qualified probability missing")
            require(0 <= c["p_yes"] <= 1 and math.isclose(c["p_yes"]+c["p_no"], 1, abs_tol=1e-9), "probabilities must be complements")
            require(c["chosen_side"] == ("YES" if c["p_yes"] >= .5 else "NO"), "side orientation changed")
            require(math.isclose(c["chosen_probability"], max(c["p_yes"],c["p_no"]), abs_tol=.00011), "chosen probability mismatch")
            require(c["probability_model"] in models, "unidentified probability model")
            groups[c["game_id"],c["target"],c["team_side"],c["operator"]].append(c)
        else:
            require(c["p_yes"] is None and c["p_no"] is None and c["chosen_side"] is None, "unqualified probability published")
    for (_, _, _, op), rows in groups.items():
        rows.sort(key=lambda c: float(c["strike"]))
        for left, right in zip(rows, rows[1:]):
            require(right["p_yes"] <= left["p_yes"] + 1e-8 if op in {"GT","GE"} else right["p_yes"] >= left["p_yes"] - 1e-8, "adjacent-strike monotonicity failed")
    require(len(data["contracts"]) == data["coverage"]["kalshi_terms_verified"], "terms-qualified alternatives discarded")
    require(sum(c["qualified_probability"] for c in data["contracts"]) == data["coverage"]["kalshi_probability_qualified"], "probability coverage changed")
    require(len(withheld)==audit["withheld_contract_alternatives"]==data["coverage"]["kalshi_withheld_quote_timing"]==274, "quote-timing withheld population changed")
    require(sum(c["primary"] for c in withheld)==audit["withheld_primary_spread_probabilities"]==9, "primary spread hold population changed")
    require(sum(c["qualified_probability"] for c in data["contracts"])==audit["remaining_probability_qualified_contracts"]==190, "remaining total probability population changed")
    for target,key,expected in (("margin","current_spread_primary_rank_eligible",0),("total","current_total_primary_rank_eligible",10)):
        require(sum(c["target"]==target and c["primary"] and c["current_ranking_eligible"] for c in data["contracts"])==data["coverage"][key]==expected, "current probability ranking population changed")
    require(data["probability_checks"]["source_audit_passed"] and not data["probability_checks"]["half_credit_used"], "source probability audit failed")
    return data

def build(data):
    validate(data)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c").replace("&", "\\u0026")
    return (HERE / "verified_return_board.html.in").read_text().replace("@@DATA@@", payload)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = args.output or args.data.with_name("verified-v124.html")
    result = build(json.loads(args.data.read_text()))
    if args.check:
        require(output.read_text() == result, "rendered page differs from dated public snapshot")
    else:
        output.write_text(result)
    print(json.dumps({"status": "PASS", "schema": "fbs.spread-totals.verified-return-public.v1", "check_only": args.check}))

if __name__ == "__main__":
    main()
