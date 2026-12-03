#!/usr/bin/env python3
"""Allowlisted display projection of pinned, already-qualified NBA evidence."""
from __future__ import annotations
import argparse, copy, hashlib, json, math
from pathlib import Path
from urllib.parse import urlparse
from r14_publication import PT, PREPARATION, SCHEMA, SOURCE_BOARD_SHA, TEAMS, parse_clock, read_json, validate_data

CORE_METRIC_FIELDS = ("accuracy","brier","correct","coverage","expected_completed_games","full_completed_census_qualified","half_credit_used","horizon_minutes","lane","log_loss","missing_completed_games","model_or_threshold_selection_performed","settled")
SIDE_FIELDS = ("accuracy","all_game_accuracy_established","authentic_primary_contract_games","correct","evidence_lane","full_completed_game_denominator","half_credit_used","horizon_minutes","missing_authentic_contract_games","missing_completed_games","new_model_or_probability_selection_performed","new_settlement_inference_from_final_scores","pushes_introduced","saved_settlement_evidence_missing_contract_games","scope","season","settled","settled_game_coverage","target","threshold_or_strike_selection_performed","uncertainty_limitation","settlement_observed_at_utc")
UNCERTAINTY_FIELDS = ("clusters","estimate","lower_95","method","n","replicates","seed","status","upper_95")
POINT_FIELDS = ("expected_completed_games","mae","rmse","scored")
def pick(row, names):
    return {name:row[name] for name in names if name in row}

def finite_round(value, n):
    return None if value is None else round(float(value), n)

def metric(row):
    r=pick(row,CORE_METRIC_FIELDS)
    r["accuracy_uncertainty"]=pick(row["accuracy_uncertainty"],UNCERTAINTY_FIELDS) if row.get("accuracy_uncertainty") else None
    for key in ("margin","total"):
        r[key]=pick(row.get(key,{}),POINT_FIELDS)
    return r

def side_metric(row):
    r=pick(row,SIDE_FIELDS)
    r["accuracy_uncertainty"]=pick(row["accuracy_uncertainty"],UNCERTAINTY_FIELDS) if row.get("accuracy_uncertainty") else None
    r["all_game_accuracy_bounds"]=pick(row.get("all_game_accuracy_bounds",{}),("lower","upper","meaning"))
    r["completed_game_status_ledger"]={str(k):int(v) for k,v in row.get("completed_game_status_ledger",{}).items() if k in ("NO_QUALIFIED_PRIMARY_CONTRACT","PENDING","SETTLED","VOID","UNRESOLVED","CONFLICT")}
    return r

def market(c):
    if c.get("source")!="kalshi" or c.get("primary_strike") is not True or c.get("input_status",{}).get("admitted") is not True:
        raise ValueError("PUBLIC_MARKET_REQUIRES_SAVED_ADMITTED_PRIMARY")
    side=c["most_probable_side"]
    p=c["chosen_side_probability"]
    ask=c.get("observed_prices",{}).get(side.lower()+"_ask")
    out={
        "contract":c["contract_id"],"proposition":c.get("proposition"),
        "side":side,"probability":finite_round(p,4),
        "yes_probability":finite_round(c.get("p_yes"),4),
        "selected_ask":finite_round(ask,4),
        "ask_difference_pp":None if ask is None else round((p-ask)*100,2),
        "observed":c.get("observed_at_utc"),"operator":c.get("operator"),
        "strike":c.get("strike"),"variable":c.get("variable"),
        "overtime":c.get("overtime_included"),
        "settlement":c.get("settlement",{}).get("status"),
        "correct":c.get("correct"),
        "quote_lane":"Saved observation; executable quote not qualified" if not c.get("input_status",{}).get("executable_quote_qualified") else "Saved pregame quote; not a live-price claim",
        "quote_current":False,"fees_qualified":False,
        "price_qualified":c.get("input_status",{}).get("price_qualified") is True,
        "settlement_observed_at_utc":c.get("settlement_observed_at_utc"),
        "saved_settlement_status":c.get("saved_settlement_status"),
    }
    post=c.get("postgame_settlement")
    if post:
        if post.get("status")!="NORMAL_SETTLED" or post.get("correct") not in (0,1) or post.get("original_forecast_probability_side_strike_and_quote_unchanged") is not True:
            raise ValueError("POSTGAME_SETTLEMENT_OVERLAY_NOT_QUALIFIED")
        out["postgame_settlement"]=pick(post,("status","correct","observed_at_utc","official_status","official_result","yes_outcome","no_outcome","source_url","source_fingerprint","overlay_fingerprint"))
    return out

def validation_summary(row):
    obj,target=row["objective"],row["target"]
    key={"point_mae":"mae","point_rmse":"rmse","distribution_crps":"crps",
         "distribution_interval_score_90":"interval_score_90","winner_logloss":"winner_logloss",
         "winner_brier":"winner_brier","winner_accuracy":"winner_accuracy"}.get(obj)
    if key is None:
        return None
    def describe(season):
        m=row["annual"][season]["metrics"]
        if key=="winner_accuracy":
            return f'{100*m[key]:.2f}% · {m["winner_correct"]}/{m["winner_settled"]}'
        value=m.get(key)
        return ("Unavailable" if value is None else f"{value:.4f}" if key in ("winner_logloss","winner_brier") else f"{value:.2f}")+f' · n={m["n"]}'
    return {
        "objective":target+" / "+obj.replace("_"," "),
        "horizon_minutes":row["horizon_minutes"],
        "season_2024_25":describe("2024-25"),
        "season_2025_26":describe("2025-26"),
        "scope":row["family"]+" · retained validation role; no R14 promotion",
    }

def attach_injury_context(out, injury, fingerprint):
    if (injury.get("schema") != "public.nba.current_injury_context.v2"
            or injury.get("frozen_board_fingerprint") != SOURCE_BOARD_SHA
            or injury.get("current_context_only") is not True
            or injury.get("incorporated_into_frozen_forecasts") is not False
            or injury.get("forecast_values_changed") is not False
            or injury.get("new_fits") != 0 or injury.get("new_inference_calls") != 0):
        raise ValueError("INJURY_CONTEXT_AUTHORITY_CHANGED")
    rows = {g["id"]: g for g in out["games"]}
    seen = set()
    for entry in injury["games"]:
        ident = entry["game_id"]
        g = rows.get(ident)
        if ident in seen or not g or g["completed"] or entry["away"] != g["away"] or entry["home"] != g["home"] or entry["pacific_date"] != g["date"]:
            raise ValueError("INJURY_CONTEXT_GAME_IDENTITY_MISMATCH")
        if entry.get("current_context_only") is not True or entry.get("incorporated_into_frozen_forecasts") is not False:
            raise ValueError("INJURY_CONTEXT_NOT_SEPARATE")
        for k in ("report_at_utc", "observed_at_utc"):
            if parse_clock(entry.get(k)) is None or parse_clock(entry[k]).tzinfo is None:
                raise ValueError("INJURY_CONTEXT_CLOCK_MISSING")
        if parse_clock(entry["report_at_utc"]) > parse_clock(entry["observed_at_utc"]):
            raise ValueError("INJURY_CONTEXT_CLOCK_ORDER")
        url = urlparse(entry.get("source_url", ""))
        if url.scheme != "https" or url.hostname != "ak-static.cms.nba.com" or url.username or url.password:
            raise ValueError("INJURY_CONTEXT_SOURCE_NOT_OFFICIAL")
        players = []
        for p in entry.get("players", []):
            if p.get("team") not in (g["a"], g["h"]) or not p.get("player") or not p.get("status"):
                raise ValueError("INJURY_CONTEXT_PLAYER_AUTHORITY")
            players.append(pick(p, ("team", "player", "status")))
        g["availability"] = pick(entry, ("report_at_utc", "observed_at_utc", "scope", "source_url", "team_report_status", "current_context_only", "incorporated_into_frozen_forecasts"))
        g["availability"]["players"] = players
        seen.add(ident)
    if len(seen) != injury.get("game_count") or sum(len(rows[k]["availability"]["players"]) for k in seen) != injury.get("player_status_count"):
        raise ValueError("INJURY_CONTEXT_POPULATION_MISMATCH")
    out["current_injury_context"] = {"sha256": fingerprint, "game_count": len(seen), "player_status_count": injury["player_status_count"], "report_at_utc": injury["report_at_utc"], "observed_at_utc": injury["observed_at_utc"], "incorporated_into_frozen_forecasts": False}
    out["availability_gap"] = f"Current official injury context is attached to {len(seen)} games, with {injury['player_status_count']} named statuses. Unsubmitted reports and omitted players remain explicit; confirmed starters, complete rotations and venue details are not established. These later observations and calendar gaps were not incorporated into the saved forecasts."

def attach_market_context(out, context, fingerprint):
    if (context.get("schema") != "public.nba.r14.current_market_context.reconciled.v1"
            or context.get("new_fits") != 0 or context.get("new_inference_calls") != 0
            or context.get("frozen_forecasts_changed") is not False
            or context.get("historical_market_prices_changed") is not False):
        raise ValueError("CURRENT_MARKET_AUTHORITY_CHANGED")
    games = {g["id"]: g for g in out["games"]}
    groups = {}
    providers = {"KALSHI":"Kalshi", "DRAFTKINGS":"DraftKings", "POLYMARKET_US":"Polymarket US", "POLYMARKET_INTERNATIONAL":"Polymarket international", "POLYMARKET":"Polymarket international"}
    for row in context["rows"]:
        g = games.get(row.get("game_id"))
        if not g or g["completed"] or g.get("calendar_only") or not out["window"][0] <= g["date"] < out["window"][1]:
            raise ValueError("CURRENT_MARKET_GAME_NOT_IN_VERIFIED_UPCOMING_POPULATION")
        if (row.get("current_context_only") is not True or row.get("incorporated_into_frozen_forecasts") is not False
                or row.get("primary_historical_grading_eligible") is not False or row.get("model_probability_at_observed_line") is not None):
            raise ValueError("CURRENT_MARKET_CONTEXT_NOT_SEPARATE")
        if row.get("provider") not in providers or not row.get("market_id"):
            raise ValueError("CURRENT_MARKET_PROVIDER_OR_ID_UNSUPPORTED")
        if parse_clock(row.get("observed_at_utc")) is None or parse_clock(row["observed_at_utc"]).tzinfo is None:
            raise ValueError("CURRENT_MARKET_OBSERVATION_CLOCK_REQUIRED")
        kind = {"h2h":"winner", "spreads":"spread", "totals":"total", "basketball_team_full_game_winner":"winner"}.get(row.get("market_type"))
        if row["provider"] == "KALSHI":
            kind = {"KXNBAGAME":"winner", "KXNBASPREAD":"spread", "KXNBATOTAL":"total"}.get(row["market_id"].split("-")[0])
        if kind is None:
            kind = "other observed contract"
        groups.setdefault((g["id"], row["provider"], kind), []).append(row)
    chosen_counts = {}
    for (ident, provider, kind), candidates in sorted(groups.items()):
        g = games[ident]
        saved_key = {"winner":"winner_market", "spread":"spread", "total":"total_market"}.get(kind)
        saved = g.get("forecasts", {}).get("60", {}).get(saved_key) if saved_key else None
        def rank(row):
            same = saved is not None and saved.get("contract") == row["market_id"]
            bid, ask = row.get("yes_bid"), row.get("yes_ask")
            midpoint_distance = abs((bid + ask) / 2 - 0.5) if isinstance(bid, (int,float)) and isinstance(ask, (int,float)) and 0 <= bid <= ask <= 1 else 2
            return (not same, midpoint_distance, row["market_id"])
        selected = min(candidates, key=rank)
        same = saved is not None and saved.get("contract") == selected["market_id"]
        entry = {"provider":providers[provider], "type":kind, "title":selected.get("title") or kind.title(),
            "observed":selected["observed_at_utc"], "provider_updated":selected.get("provider_metadata_updated_at_utc"),
            "line":finite_round(selected.get("line"), 2), "selection_reason":"Same contract as the saved nominal T60 role" if same else "Display reference: quoted midpoint nearest 50%, then stable source identity; no predictive selection",
            "observed_alternatives":len(candidates), "current_context_only":True, "incorporated_into_frozen_forecasts":False,
            "primary_historical_grading_eligible":False, "model_probability_at_observed_line":None,
            "game_binding_status":selected.get("game_binding_status"),
            "provider_tip_at_utc":selected.get("provider_tip_at_utc") or selected.get("provider_tip_utc"),
            "official_tip_at_utc":selected.get("official_tip_at_utc") or selected.get("official_tip_utc"),
            "tip_discrepancy_seconds":selected.get("provider_tip_difference_seconds", selected.get("tip_discrepancy_seconds")),
        }
        for key in ("yes_bid", "yes_ask", "no_bid", "no_ask"):
            value = selected.get(key)
            if value is not None and (not isinstance(value, (float,int)) or not math.isfinite(value) or not 0 <= value <= 1):
                raise ValueError("CURRENT_BINARY_PRICE_INVALID")
            entry[key] = finite_round(value, 4)
        if provider == "DRAFTKINGS":
            entry["outcomes"] = []
            for outcome in selected.get("outcomes", []):
                price, point = outcome.get("decimal_price"), outcome.get("point")
                if price is not None and (not isinstance(price, (float,int)) or not math.isfinite(price) or price <= 1):
                    raise ValueError("CURRENT_SPORTSBOOK_PRICE_INVALID")
                if point is not None and (not isinstance(point, (float,int)) or not math.isfinite(point)):
                    raise ValueError("CURRENT_SPORTSBOOK_THRESHOLD_INVALID")
                entry["outcomes"].append({"name":outcome.get("name"), "decimal_price":finite_round(price, 3), "point":finite_round(point, 2)})
            entry["selection_reason"] = "Captured bookmaker market; exact ordered teams and Pacific date, with any source tip discrepancy shown"
        if provider == "POLYMARKET_US":
            if selected.get("raw_outcome_prices_are_not_assumed_to_be_complementary_outcome_probabilities") is not True:
                raise ValueError("POLYMARKET_SIDE_QUOTE_SEMANTICS_NOT_VERIFIED")
            entry["side_quotes"] = []
            for side in selected.get("side_quotes", []):
                ordering = side.get("team_ordering")
                quote = side.get("quote", {})
                if ordering not in ("away", "home") or side.get("team_name") != g[ordering] or quote.get("currency") != "USD":
                    raise ValueError("POLYMARKET_NAMED_SIDE_IDENTITY_OR_CURRENCY_MISMATCH")
                value = float(quote["value"])
                if not math.isfinite(value) or not 0 <= value <= 1:
                    raise ValueError("POLYMARKET_NAMED_SIDE_QUOTE_INVALID")
                entry["side_quotes"].append({"team":side["team_name"], "ordering":ordering, "quote":round(value, 4), "currency":"USD", "tradable":side.get("tradable") is True})
            if len(entry["side_quotes"]) != 2 or {s["ordering"] for s in entry["side_quotes"]} != {"away", "home"}:
                raise ValueError("POLYMARKET_BOTH_NAMED_SIDE_QUOTES_REQUIRED")
            entry["selection_reason"] = "Captured named-team side quotes, not complementary probabilities, order-book depth or executable prices"
        g.setdefault("current_markets", []).append(entry)
        chosen_counts.setdefault(providers[provider], set()).add(ident)
    latest_observation = max((r["observed_at_utc"] for r in context["rows"]), key=parse_clock)
    out["current_market_context"] = {"sha256":fingerprint, "observed_at_utc":latest_observation, "source_document_observed_at_utc":context["observed_at_utc"],
        "provider_game_counts":{k:len(v) for k,v in chosen_counts.items()}, "current_context_only":True,
        "provider_market_game_counts":{provider:{kind:sum(any(r["provider"] == provider and r["type"] == kind for r in g.get("current_markets", [])) for g in out["games"]) for kind in ("winner", "spread", "total")} for provider in chosen_counts},
        "provider_coverage_is_exhaustive":False, "new_inference_calls":0,
        "scope":"Selected display references from bounded later captures; frozen model outputs, original quotes and historical grading remain unchanged. No final pregame or executable-price qualification.",
        "source_limitations":"Polymarket international returned HTTP 406. The initial US inventory exceeded its size bound; a later bounded NBA page supplied the named-team quotes. Missing matches do not prove market nonexistence.",
    }
    for provider in ("DraftKings", "Polymarket"):
        n = sum(len(v) for k,v in chosen_counts.items() if k.startswith(provider))
        out["provider_gaps"][provider] = f"Later selected comparison context is shown where available ({n} provider-game matches); gaps do not prove market nonexistence."

def normalize(source, source_sha256, settlement_overlay=None, research=None, injury=None, injury_sha256=None, markets=None, markets_sha256=None):
    if source.get("board_fingerprint")!=SOURCE_BOARD_SHA or source.get("completed_games")!=321:
        raise ValueError("WRONG_SOURCE_BOARD_OR_CENSUS")
    if source.get("forecast_reissuance_performed") is not False or source.get("test_selection_performed") is not False:
        raise ValueError("SOURCE_PROJECTION_SCOPE_CHANGED")
    rows=[]
    for g in source["games"]:
        tip=g.get("tip_at_utc")
        if not tip or parse_clock(tip).tzinfo is None:
            raise ValueError("FROZEN_MANIFEST_TIP_NOT_VERIFIED")
        date=parse_clock(tip).astimezone(PT).date().isoformat()
        row={
            "id":g["game_id"],"date":date,"tip":tip,
            "away":g["away"],"home":g["home"],
            "a":TEAMS.get(g["away"],g["away"]),"h":TEAMS.get(g["home"],g["home"]),
            "completed":g["completed"],"actual_away":g.get("away_score"),"actual_home":g.get("home_score"),
            "status":g.get("status"),"phase":g.get("phase"),"source_url":g.get("source_url"),
            "venue":None,"availability":None,"forecasts":{},"calendar_only":False,
        }
        for horizon,f in g.get("horizons",{}).items():
            if str(horizon) not in ("60","120"):
                continue
            margin,total=f["expected_away_minus_home_margin"],f["expected_total"]
            away_score=(total+margin)/2 if total is not None and margin is not None else None
            home_score=(total-margin)/2 if total is not None and margin is not None else None
            winner=f.get("predicted_winner")
            actual_winner=None
            if g["completed"]:
                actual_winner=g["away"] if g["away_score"]>g["home_score"] else g["home"]
            lane={
                "winner":winner,"probability":finite_round(f.get("win_probability"),4),
                "p_home":finite_round(f.get("p_home_win"),4),
                "margin":finite_round(margin,2),"total":finite_round(total,2),
                "away_score":finite_round(away_score,1),"home_score":finite_round(home_score,1),
                "lane":f["evidence_lane"],"issued":f.get("forecast_issued_at_utc"),
                "computed":f.get("computed_at_utc"),"cutoff":f.get("nominal_cutoff_at_utc"),
                "actual_lead_minutes":f.get("actual_lead_minutes"),
                "prior_exposure":f.get("prior_test_exposure"),
                "winner_correct":None if actual_winner is None or winner is None else winner==actual_winner,
                "models":{},"winner_market":None,"spread":None,"total_market":None,
                "missing_inputs":[str(x) for x in f.get("missing_inputs",[])],
                "display":{
                    "winner_probability":None if f.get("win_probability") is None else f'{100*f["win_probability"]:.1f}',
                    "away_score":"—" if away_score is None else f"{away_score:.1f}",
                    "home_score":"—" if home_score is None else f"{home_score:.1f}",
                    "total":"—" if total is None else f"{total:.1f}",
                    "margin_label":"Unavailable" if margin is None else (row["a"]+" by "+f"{margin:.1f}" if margin>0 else row["h"]+" by "+f"{-margin:.1f}" if margin<0 else "Even mean margin"),
                },
            }
            for target,m in f.get("models",{}).items():
                if target not in ("margin","total","winner","spread_probability","total_probability"):
                    raise ValueError("UNEXPECTED_SELECTED_ROLE")
                lane["models"][target]={"family":m.get("family"),"alias":f'FROZEN_{target.upper()}_T{horizon}'}
            for c in f.get("contracts",[]):
                if c.get("variable") in ("away_margin","home_margin"):
                    key="spread"
                elif c.get("variable")=="total":
                    key="total_market"
                else:
                    raise ValueError("UNEXPECTED_PRIMARY_CONTRACT_VARIABLE")
                if lane[key] is not None:
                    raise ValueError("MULTIPLE_SAVED_PRIMARY_CONTRACTS")
                lane[key]=market(c)
            row["forecasts"][str(horizon)]=lane
        rows.append(row)
    ids={r["id"] for r in rows}
    calendar=source["official_calendar_refresh"]
    for receipt in calendar["date_receipts"]:
        if receipt["status"]!="VERIFIED_EXACT_OFFICIAL_DATE":
            raise ValueError("CALENDAR_DATE_NOT_VERIFIED")
        for entry in receipt["rows"]:
            if entry["gameId"] in ids:
                continue
            if entry.get("team_identity_status")!="UNRESOLVED_OFFICIAL_TEAMS":
                raise ValueError("NEW_RESOLVED_GAME_WITHOUT_FROZEN_MANIFEST_REVIEW")
            rows.append({
                "id":entry["gameId"],"date":entry["requested_date"],"tip":None,
                "away":"Team to be determined","home":"Team to be determined","a":"TBD","h":"TBD",
                "completed":False,"actual_away":None,"actual_home":None,
                "status":"TEAMS_AND_TIME_TBD","phase":"NBA Cup semifinal",
                "source_url":entry["source_url"],"venue":None,"availability":None,
                "forecasts":{},"calendar_only":True,
                "date_semantics":"OFFICIAL_SELECTED_DATE_NOT_CONFIRMED_PACIFIC_TIP",
                "provider_declared_tip":entry.get("gameTimeUtc"),
                "schedule_note":"The official December 8 feed marks teams and tipoff TBD, with date subject to change. Its declared timestamp is 2026-12-08T05:00Z (December 7 at 9pm Pacific); it is not used as a confirmed tipoff.",
                "schedule_observed_at_utc":entry.get("source_observed_at_utc"),
                "schedule_gap_days":{"away":None,"home":None},
            })
            ids.add(entry["gameId"])
    previous={}
    for g in sorted((r for r in rows if r.get("tip")),key=lambda r:r["tip"]):
        gaps={}
        for side in ("away","home"):
            prior=previous.get(g[side])
            gaps[side]=None if prior is None else (parse_clock(g["tip"]).astimezone(PT).date()-prior).days
            previous[g[side]]=parse_clock(g["tip"]).astimezone(PT).date()
        g["schedule_gap_days"]=gaps
    summaries=[]
    for row in source.get("retained_validation_role_metrics",[]):
        if row["horizon_minutes"] in (60,120):
            s=validation_summary(row)
            if s:
                summaries.append(s)
    weights=[]
    for row in source.get("retained_validation_weight_sensitivity",[]):
        if not row["role"].endswith((":T60",":T120")):
            continue
        weights.append({
            "role":row["role"],
            "selection_weights_only":row["selection_weights_only"],
            "refits_or_training_row_weight_changes":row["refits_or_training_row_weight_changes"],
            "evaluations":[pick(v,("validation_season_weights","same_winner_as_primary","winner_available")) for v in row["evaluations"]],
        })
    out={
        "schema":SCHEMA,"release":"R14 prepared; recovered R13 selected forecast snapshot",
        "source_digest":SOURCE_BOARD_SHA,"compact_source_sha256":source_sha256,
        "source_asof":source["source_as_of_at_utc"],"forecast_completed":source["application_finished_at_utc"],
        "forecast_projected":source["projected_at_utc"],"window":["2026-12-03","2026-12-10"],
        "manifest_count":source["declared_games"],"completed_count":source["completed_games"],
        "games":rows,"performance":[metric(r) for r in source["performance"] if r["horizon_minutes"] in (60,120)],
        "side_performance":[side_metric(r) for r in source["spread_total_performance"]],
        "saved_side_performance":[side_metric(r) for r in source.get("saved_spread_total_performance",[])],
        "postgame_settlement_observed_at_utc":source.get("postgame_settlement_observed_at_utc"),
        "postgame_settlement_overlay_fingerprint":source.get("postgame_settlement_overlay_fingerprint"),
        "validation_summaries":summaries,"validation_weight_sensitivity":weights,
        "validation_contract_selection_gap":source.get("validation_contract_selection_gap"),
        "validation_scope":"Saved validation-selected research roles from the board serving lock. Full-season Kalshi-qualified champion promotion is not established.",
        "schedule_checked":calendar["observed_at_utc"],
        "schedule_gap_notice":"December 3–9 Pacific window: all seven official date pages were observed on December 3 at 12:25pm PT. Eighteen resolved matchups retain saved forecasts. Two December 8 NBA Cup fixtures have teams and tipoffs TBD and appear as separate calendar-only rows. The December 9 page publishes no games. Provider placeholder dates are not confirmed tipoffs.",
        "provider_gaps":{
            "DraftKings":"No verified selected comparison in this saved forecast snapshot.",
            "Polymarket":"No verified selected comparison in this saved forecast snapshot.",
            "Kalshi_winner":"No verified winner-market comparison in this saved forecast snapshot.",
        },
        "availability_gap":"Current injury, starter and rotation observations and venue details are not attached to these saved forecasts. Calendar gaps are source-only context and were not injected into saved model inputs.",
        "preparation":copy.deepcopy(PREPARATION),
        "new_model_fits":0,"new_inference_calls":0,"forecast_reissuance_performed":False,
        "new_champion_selection":False,"new_market_threshold_selection":False,
        "public_projection_method":"EXPLICIT_FIELD_ALLOWLIST_SINGLE_ROUNDING_FROM_ORIGINAL_VALUES",
    }
    if settlement_overlay is not None:
        raise ValueError("SETTLEMENT_OVERLAY_ADAPTER_REQUIRES_EXACT_VERIFIED_SCHEMA")
    if research:
        if research.get("current_completed_manifest_matches_B130_serving_projection") is not True or research.get("new_selection_calls")!=0 or research.get("full_season_qualified_champions"):
            raise ValueError("RESEARCH_COMPARISON_AUTHORITY_CHANGED")
        comparisons=[]
        for row in research["roles"]:
            objective=row["objective"]
            annual={}
            for year in row["annual"]:
                value=year["metrics"].get(objective)
                n=year["scored_games"]
                if objective=="accuracy":
                    display=f'{100*value:.2f}% · {year["correct"]}/{n}'
                else:
                    display=("Unavailable" if value is None else f'{value:.4f}' if objective in ("brier","log_loss") else f'{value:.2f}')+f' · n={n}'
                annual[year["season"]]=display
            training=row.get("training_custody_summary",{})
            comparisons.append({"role":row["role"],"family":row["family"],"annual":annual,
                "evidence_class":row["evidence_class"],"qualification":row["qualification"],
                "training_rows":training.get("base_n"),"calibration_rows":training.get("calibration_n")})
        out["research_comparison"]={"candidate_metric_count":research["candidate_metric_count"],
            "frozen_primary_role_count":research["frozen_primary_role_count"],
            "full_season_qualified_champions":0,"strict_historical_pit_qualified":False,
            "source_scope":research["source_scope"],"roles":comparisons}
    if injury is not None:
        attach_injury_context(out, injury, injury_sha256)
    if markets is not None:
        attach_market_context(out, markets, markets_sha256)
    validate_data(out,321)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",required=True)
    p.add_argument("--expected-source-sha256",required=True)
    p.add_argument("--output",required=True)
    p.add_argument("--research")
    p.add_argument("--expected-research-sha256")
    p.add_argument("--injury")
    p.add_argument("--expected-injury-sha256")
    p.add_argument("--markets")
    p.add_argument("--expected-markets-sha256")
    a=p.parse_args()
    source=read_json(a.source,a.expected_source_sha256)
    research=read_json(a.research,a.expected_research_sha256) if a.research else None
    injury=read_json(a.injury,a.expected_injury_sha256) if a.injury else None
    markets=read_json(a.markets,a.expected_markets_sha256) if a.markets else None
    result=normalize(source,a.expected_source_sha256,research=research,injury=injury,injury_sha256=a.expected_injury_sha256,markets=markets,markets_sha256=a.expected_markets_sha256)
    raw=(json.dumps(result,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
    target=Path(a.output);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print(json.dumps({"status":"PASS_ALLOWLISTED_NORMALIZATION","bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"rows":len(result["games"]),"completed":result["completed_count"]}))

if __name__=="__main__":
    main()

