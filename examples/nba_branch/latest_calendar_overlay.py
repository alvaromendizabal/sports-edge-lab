"""Report later official finals against unchanged saved forecasts only."""
from collections import defaultdict
import math
import random

from .frozen_forecast_board import finite, moment


def performance_matches_saved(actual, expected):
    """Keep counts and provenance exact; allow only float reduction roundoff.

    Python 3.12 changed float sum accumulation. The same frozen predictions
    can therefore differ by a few final bits from Python 3.11 aggregates.
    This tolerance cannot conceal a changed outcome or a displayed metric.
    """
    if isinstance(expected, dict):
        return (isinstance(actual, dict) and actual.keys() == expected.keys()
                and all(performance_matches_saved(actual[key], value)
                        for key, value in expected.items()))
    if isinstance(expected, list):
        return (isinstance(actual, list) and len(actual) == len(expected)
                and all(performance_matches_saved(a, e) for a, e in zip(actual, expected)))
    if isinstance(expected, float):
        return (isinstance(actual, float) and finite(actual) and finite(expected)
                and math.isclose(actual, expected, rel_tol=1e-13, abs_tol=1e-14))
    return type(actual) is type(expected) and actual == expected


def validate_latest_calendar(data):
    calendar=data.get("latest_calendar_observation")
    if not calendar:return
    base=data["frozen_forecast_board"]
    if calendar.get("schema")!="public.nba.current_daily_status_observation.v1" or calendar.get("base_public_projection_sha256")!=data["frozen_projection_identity"]["sha256"]:
        raise ValueError("later calendar must bind the exact saved NBA projection")
    if calendar.get("full_new_census_claimed") is not False or calendar.get("source_only") is not True or calendar.get("new_fits")!=0 or calendar.get("new_inference")!=0:
        raise ValueError("later daily calendar is a source-only supplement")
    if calendar.get("retained_completed_denominator")!=base["completed_games"]:
        raise ValueError("later calendar cannot replace the frozen performance denominator")
    by_id={g["game_id"]:g for g in base["games"]}
    named={g["game_id"]:g for g in data["games"]}
    named.update({g["game_id"]:g for g in data.get("current_week_schedule",{}).get("games",[])})
    seen=set();added=[]
    capture=moment(calendar["observed_at_utc"])
    for observed in calendar["rows"]:
        gid=observed["game_id"];game=by_id.get(gid);teams=named.get(gid)
        if gid in seen or not game or not teams or observed["home"]!=teams["home_abbr"] or observed["away"]!=teams["away_abbr"] or moment(observed["tip_utc"])!=moment(game["tip_at_utc"]):
            raise ValueError("later official game identity, ordered teams or tip differs")
        seen.add(gid)
        if not moment(base["source_as_of_at_utc"])<=moment(observed["source_checked_at_utc"])<=capture:
            raise ValueError("later official source clock differs")
        if observed["status"]=="FINAL":
            if not all(finite(observed.get(k)) and observed[k]>=0 and observed[k]==int(observed[k]) for k in ("home_points","away_points")) or observed["home_points"]==observed["away_points"]:
                raise ValueError("later normal NBA final requires integer non-tied scores")
            if not moment(game["tip_at_utc"])<moment(observed["actual_end_utc"])<=moment(observed["label_available_at_utc"])<=capture:
                raise ValueError("later final availability must follow its actual game")
            if game["completed"]:
                if (observed["home_points"],observed["away_points"])!=(game["home_score"],game["away_score"]):raise ValueError("observed final changes an already-scored historical result")
            else:added.append(gid)
    if sorted(added)!=sorted(calendar["newly_observed_finals"]):raise ValueError("later final denominator differs")


def latest_performance(data):
    """Pure report-only scoring: no forecast, component or selection update."""
    validate_latest_calendar(data)
    base=data["frozen_forecast_board"];calendar=data["latest_calendar_observation"]
    latest={r["game_id"]:r for r in calendar["rows"]}
    completed=[]
    for game in base["games"]:
        observed=latest.get(game["game_id"])
        if observed and observed["status"]=="FINAL":scores=(observed["away_points"],observed["home_points"])
        elif game["completed"]:scores=(game["away_score"],game["home_score"])
        else:continue
        completed.append((game,scores))
    reports=[]
    for horizon in base["horizons_minutes"]:
        for lane in ("ALL_AVAILABLE_LOCKED_FORECASTS_REPLAY_INCLUDED","SAVED_AS_ISSUED_ONLY"):
            correct=0;losses=[];briers=[];margins=[];totals=[];clusters=defaultdict(list)
            for game,(away,home) in completed:
                row=game["horizons"][str(horizon)]
                if lane=="SAVED_AS_ISSUED_ONLY" and row.get("evidence_lane")!="SAVED_AS_ISSUED":continue
                p=row.get("p_home_win")
                if not finite(p):continue
                actual=int(home>away);win=int((p>=.5)==bool(actual));correct+=win
                briers.append((p-actual)**2);clipped=min(max(p,1e-15),1-1e-15)
                losses.append(-math.log(clipped if actual else 1-clipped));clusters[game["pacific_date"]].append(win)
                if finite(row.get("expected_away_minus_home_margin")):margins.append(row["expected_away_minus_home_margin"]-(away-home))
                if finite(row.get("expected_total")):totals.append(row["expected_total"]-(away+home))
            n=len(briers);interval=None
            if n:
                values=list(clusters.values());rng=random.Random(1202026);replicates=[]
                for _ in range(400):
                    sample=[values[rng.randrange(len(values))] for _ in values]
                    replicates.append(sum(sum(v) for v in sample)/sum(len(v) for v in sample))
                replicates.sort()
                def quantile(q):
                    index=(len(replicates)-1)*q;left=math.floor(index);return replicates[left]+(replicates[min(left+1,len(replicates)-1)]-replicates[left])*(index-left)
                interval={"method":"SLATE_CLUSTER_BOOTSTRAP_PERCENTILE","cluster_definition":"PACIFIC_GAME_DATE","replicates":400,"seed":1202026,"clusters":len(values),"lower_95":quantile(.025),"upper_95":quantile(.975),"random_generator":"PYTHON_RANDOM_MT19937_REPORT_ONLY"}
            def point(errors):return {"scored":len(errors),"mae":sum(abs(e) for e in errors)/len(errors) if errors else None,"rmse":math.sqrt(sum(e*e for e in errors)/len(errors)) if errors else None}
            reports.append({"horizon_minutes":horizon,"lane":lane,"expected_completed_games":len(completed),"settled":n,"correct":correct,"accuracy":correct/n if n else None,"coverage":n/len(completed),"missing_completed_games":len(completed)-n,"brier":sum(briers)/n if n else None,"log_loss":sum(losses)/n if n else None,"margin":point(margins),"total":point(totals),"accuracy_uncertainty":interval,"observed_results_at_utc":calendar["observed_at_utc"],"source_scope":"BOUND_FROZEN_CENSUS_PLUS_LATER_DAILY_OBSERVATIONS","full_new_census_claimed":False,"half_credit_used":False,"model_or_threshold_selection_performed":False})
    return reports
