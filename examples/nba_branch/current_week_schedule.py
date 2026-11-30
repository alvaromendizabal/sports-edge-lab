"""Validate an independently dated public NBA schedule without creating forecasts."""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta
import re
from zoneinfo import ZoneInfo


def _require(condition, message):
    if not condition:
        raise ValueError("current-week schedule: " + message)


def _clock(value):
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, TypeError, AttributeError) as exc:
        raise ValueError("current-week schedule: valid source clock required") from exc
    _require(parsed.tzinfo is not None, "timezone-aware source clock required")
    return parsed


def validate_current_week_schedule(data):
    schedule = data.get("current_week_schedule")
    if schedule is None:
        return
    _require(schedule.get("schema") == "public.nba.current_week_schedule.v1"
             and schedule.get("owner") == "NBA"
             and schedule.get("observation_scope") == "WEEK_ONLY_SEPARATE_FROM_SAVED_FORECASTS",
             "NBA source-only scope required")
    for key in ("forecast_inputs_refreshed", "forecasts_reissued", "full_season_census_refreshed",
                "saved_forecasts_modified", "owner_controls_read_or_modified"):
        _require(schedule.get(key) is False, "calendar cannot refresh research or saved forecasts")
    for key in ("new_fits", "model_inference_calls", "model_selection_calls", "current_qualified_forecasts"):
        _require(schedule.get(key) == 0, "calendar cannot establish fitting, selection or forecasts")
    _require(schedule.get("current_qualified_forecast_status") == "MISSING", "missing forecast status required")
    start = datetime.fromisoformat(schedule["week_start_pacific"]).date()
    end = datetime.fromisoformat(schedule["week_end_pacific"]).date()
    _require((end - start).days == 6, "exact seven-date window required")
    dates = [(start + timedelta(days=i)).isoformat() for i in range(7)]
    sources = ["https://www.nba.com/games?date=" + date for date in dates]
    checked = _clock(schedule["checked_at_utc"])
    _require(_clock(schedule["source_collection_started_at_utc"]) <= checked,
             "collection finish predates its start")
    ledger = schedule.get("date_source_ledger", [])
    _require(schedule.get("requested_date_count") == 7
             and [row.get("date") for row in ledger] == dates
             and [row.get("source_url") for row in ledger] == sources
             and schedule.get("source_urls") == sources,
             "all seven date sources, including failed or empty dates, must remain visible")
    _require(schedule.get("date_coverage_complete") is all(row.get("source_collection_verified") is True for row in ledger),
             "date coverage differs from the source ledger")
    _require(schedule.get("date_game_counts") == {row["date"]: row.get("official_game_rows") for row in ledger},
             "observed per-date denominator differs")
    for row in ledger:
        if row.get("source_collection_verified") is True:
            _require(type(row.get("official_game_rows")) is int and row["official_game_rows"] >= 0,
                     "verified date requires its actual row count")
            _require(_clock(row["source_observed_at_utc"]) <= _clock(row["source_checked_at_utc"]) <= checked,
                     "date source clocks are not ordered")
            _require(isinstance(row.get("source_sha256"), str)
                     and re.fullmatch(r"[a-f0-9]{64}", row["source_sha256"]) is not None,
                     "verified date requires its source hash")
        else:
            _require(row.get("official_game_rows") is None, "unobserved day is unknown, not zero")
    rows = schedule.get("games", [])
    ids = [row.get("game_id") for row in rows]
    _require(len(ids) == len(set(ids)) == schedule.get("visible_games")
             and sorted(ids) == schedule.get("game_ids"), "complete unique visible-game denominator required")
    _require(type(schedule.get("retained_week_games")) is int
             and schedule["visible_games"] >= schedule["retained_week_games"],
             "retained games cannot disappear with missing sources")
    _require(schedule.get("visible_date_game_counts") == {
        date: sum(row.get("game_date_pacific") == date for row in rows) for date in dates},
        "visible date denominator differs")
    _require(schedule.get("status_counts") == dict(Counter(row.get("status") for row in rows)),
             "status ledger differs")
    _require(schedule.get("observed_games") == sum(row.get("calendar_source_status") == "VERIFIED_CURRENT_OFFICIAL_DATE" for row in rows),
             "observed source denominator differs")
    null_fields = ("predicted_winner", "win_probability", "expected_away_minus_home_margin",
                   "expected_total", "preferred_spread", "preferred_total", "model_identity", "forecast_issued_at_utc")
    for row in rows:
        _require(row.get("current_qualified_forecast_status") == "MISSING"
                 and row.get("source_observation_is_model_forecast") is False
                 and all(row.get(key) is None for key in null_fields),
                 "source-only row cannot invent a forecast, model, rank or chosen side")
        _require(isinstance(row.get("missing_inputs"), list)
                 and "CURRENT_QUALIFIED_FROZEN_MODEL_APPLICATION" in row["missing_inputs"],
                 "missing forecast input must remain named")
        tip = _clock(row["tip_at_utc"])
        day = tip.astimezone(ZoneInfo("America/Los_Angeles")).date().isoformat()
        _require(_clock(row["start_utc"]) == tip
                 and row.get("game_date_pacific") == row.get("pacific_date") == day and day in dates,
                 "game date and start identity differ")
        _require(row.get("status") in {"FINAL", "SCHEDULED", "LIVE", "POSTPONED", "CANCELED", "SUSPENDED", "UNAVAILABLE"}
                 and row.get("completed") is (row["status"] == "FINAL"), "game status differs")
        if row.get("source_url") is not None:
            _require(row["source_url"] in sources, "only the seven observed official date sources may be linked")
            observed = _clock(row["source_observed_at_utc"])
            _require(observed == _clock(row["source_as_of_at_utc"])
                     and observed <= _clock(row["source_checked_at_utc"]) <= checked,
                     "per-game source clocks are not ordered")
        else:
            _require(row.get("calendar_source_status") in {"RETAINED_MANIFEST_ONLY", "RETAINED_GAME_NOT_OBSERVED_ON_REFRESHED_DATE"}
                     and all(row.get(key) is None for key in ("source_observed_at_utc", "source_as_of_at_utc", "source_checked_at_utc", "source_sha256")),
                     "retained-only game cannot acquire a new observation clock")
        if row["completed"]:
            _require(row.get("source_url") is not None and tip < _clock(row["source_observed_at_utc"])
                     and all(type(row.get(key)) is int and row[key] >= 0 for key in ("home_score", "away_score")),
                     "final game requires observed final scores")
        else:
            _require(row.get("home_score") is None and row.get("away_score") is None,
                     "nonfinal game cannot invent a final score")
