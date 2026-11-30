"""Public-boundary regressions for the NBA selected-role board."""
import copy
import json
import unittest
from datetime import timedelta

from examples.nba_branch.build_spread_totals import DATA, parse_time, validate


class PublicBoardBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text())

    def test_shared_oom_event_cannot_be_promoted_to_exact_child_kill_cause(self):
        data = copy.deepcopy(self.data)
        data["latest_operational_update"]["memory_evidence"]["exact_child_termination_cause_established"] = True
        with self.assertRaisesRegex(ValueError, "shared cgroup OOM"):
            validate(data)

    def test_replacement_cannot_be_ready_without_native_and_delivery_evidence(self):
        # An invented logical fixture checks each readiness gate independently.
        # This does not establish or publish an actual delivery receipt.
        ready = copy.deepcopy(self.data)
        ready["latest_operational_update"]["replacement"].update(
            status="PREPARED_AND_VERIFIED_USER_LAUNCH_READY", owner_launch_ready=True,
            native_qualification_status="PASS", canonical_delivery_status="PASS",
            verified_at_utc=self.data["latest_operational_update"]["reviewed_at_utc"],
            canonical_executable_sha256="a" * 64)
        validate(ready)
        for key, value in (("status", "IN_PREPARATION"),
                ("native_qualification_status", "NOT_COMPLETE"),
                ("canonical_delivery_status", "NOT_COMPLETE"),
                ("verified_at_utc", None), ("canonical_executable_sha256", "")):
            with self.subTest(missing_evidence=key):
                data = copy.deepcopy(ready)
                data["latest_operational_update"]["replacement"][key] = value
                with self.assertRaisesRegex(ValueError, "replacement readiness"):
                    validate(data)

    def test_injury_missing_rows_cannot_disappear_from_denominator(self):
        data = copy.deepcopy(self.data)
        data["latest_operational_update"]["injury_source_coverage"]["current"]["missing_report_rows"] -= 1
        with self.assertRaisesRegex(ValueError, "injury coverage"):
            validate(data)

    def test_saved_checkpoint_zero_is_not_final_owner_fit_count(self):
        data = copy.deepcopy(self.data)
        data["latest_operational_update"]["checkpoint"]["final_post_checkpoint_global_fit_counts"] = 0
        with self.assertRaisesRegex(ValueError, "final global fit"):
            validate(data)

    def test_observed_manifest_and_week_are_preserved(self):
        data = validate(self.data)
        self.assertEqual(len(data["games"]), 1200)
        week = [g for g in data["games"] if g["in_week"]]
        self.assertEqual(len(week), 48)
        self.assertEqual(sum(g["completed"] for g in week), 13)
        game = next(g for g in week if g["game_id"] == "0022600305")
        self.assertIsNone(game["horizons"]["120"]["total"]["value"])
        self.assertIn("fixture time", game["horizons"]["120"]["total"]["missing_reason"])

    def test_private_recipe_field_is_rejected_even_when_nested(self):
        data = copy.deepcopy(self.data)
        data["games"][0]["horizons"]["120"]["winner"]["candidate_id"] = "private"
        with self.assertRaisesRegex(ValueError, "private fields"):
            validate(data)

    def test_reconstruction_cannot_become_pregame_issue(self):
        data = copy.deepcopy(self.data)
        game = next(g for g in data["games"] if g["horizons"]["120"]["winner"]["value"] is not None)
        game["horizons"]["120"]["winner"]["issued_at_utc"] = game["tip_at_utc"]
        with self.assertRaisesRegex(ValueError, "pregame issue"):
            validate(data)

    def test_missing_game_cannot_shrink_denominator(self):
        data = copy.deepcopy(self.data)
        data["games"].pop()
        with self.assertRaisesRegex(ValueError, "denominator"):
            validate(data)

    def test_test_result_cannot_replace_primary_validation_score(self):
        data = copy.deepcopy(self.data)
        role = data["roles"][0]
        role["primary_score"] = role["annual"][2]["metrics"][role["objective"]]
        with self.assertRaisesRegex(ValueError, "annual validation"):
            validate(data)

    def test_new_week_calendar_retains_saved_research_population_and_gap(self):
        data = validate(self.data)
        self.assertEqual(data["completed_games"], 261)
        self.assertEqual(data["latest_week_calendar"]["final_games"], 22)
        self.assertEqual(data["latest_week_calendar"]["scheduled_games"], 26)
        self.assertEqual(data["latest_week_calendar"]["status_or_score_updated_games"], 9)
        self.assertEqual(data["latest_week_calendar"]["date_game_counts"]["2026-11-26"], 0)
        changed = [g for g in data["games"] if g.get("calendar_observation", {}).get("completed") and not g["completed"]]
        self.assertEqual(len(changed), 9)
        self.assertTrue(all(g["pacific_date"] == "2026-11-25" for g in changed))

    def test_week_calendar_cannot_drop_game_or_claim_season_research_refresh(self):
        data = copy.deepcopy(self.data)
        next(g for g in data["games"] if g["in_week"]).pop("calendar_observation")
        with self.assertRaisesRegex(ValueError, "full saved week"):
            validate(data)
        data = copy.deepcopy(self.data)
        data["latest_week_calendar"]["full_season_census_refreshed"] = True
        with self.assertRaisesRegex(ValueError, "cannot claim"):
            validate(data)

    def test_week_calendar_rejects_rebound_tip_and_unobserved_future_clock(self):
        data = copy.deepcopy(self.data)
        game = next(g for g in data["games"] if g["in_week"])
        game["calendar_observation"]["tip_at_utc"] = "2026-11-01T00:00:00Z"
        with self.assertRaisesRegex(ValueError, "rebind"):
            validate(data)
        data = copy.deepcopy(self.data)
        after_check = parse_time(data["latest_week_calendar"]["checked_at_utc"]) + timedelta(minutes=1)
        next(g for g in data["games"] if g["in_week"])["calendar_observation"]["source_checked_at_utc"] = after_check.isoformat()
        with self.assertRaisesRegex(ValueError, "outside its observed interval"):
            validate(data)

    def test_week_calendar_rejects_invented_scheduled_score(self):
        data = copy.deepcopy(self.data)
        game = next(g for g in data["games"] if g.get("calendar_observation", {}).get("status") == "SCHEDULED")
        game["calendar_observation"]["away_score"] = 1
        with self.assertRaisesRegex(ValueError, "invent final scores"):
            validate(data)

    def test_live_status_remains_nonfinal_and_cannot_gain_final_score(self):
        data = copy.deepcopy(self.data)
        game = next(g for g in data["games"] if g.get("calendar_observation", {}).get("status") == "SCHEDULED")
        game["calendar_observation"]["status"] = "LIVE"
        calendar = data["latest_week_calendar"]
        calendar["scheduled_games"] -= 1
        calendar["status_counts"]["SCHEDULED"] -= 1
        calendar["status_counts"]["LIVE"] = 1
        calendar["status_or_score_updated_games"] += 1
        self.assertFalse(validate(data)["games"][data["games"].index(game)]["calendar_observation"]["completed"])
        game["calendar_observation"]["away_score"] = 50
        with self.assertRaisesRegex(ValueError, "invent final scores"):
            validate(data)

    def test_calendar_refresh_does_not_establish_fresh_forecasts(self):
        data = copy.deepcopy(self.data)
        data["forecast_freshness"]["model_inputs_refreshed"] = True
        with self.assertRaisesRegex(ValueError, "freshness cannot claim a new model issue"):
            validate(data)

    def test_partial_owner_result_keeps_full_current_denominator_and_fit_categories(self):
        data = validate(self.data)
        run = data["r4_owner_execution"]
        self.assertEqual((run["new_estimator_fits"], run["new_calibration_fits"],
                          run["new_residual_distribution_fits"]), (593, 439, 327))
        self.assertEqual((run["v10_full_manifest_game_horizon_rows"],
                          run["v10_available_validation_game_horizon_rows"],
                          run["v10_current_unavailable_game_horizon_rows"]), (15476, 10572, 4904))
        self.assertEqual(run["v10_current_manifest_games"], 1226)
        self.assertEqual(run["new_current_v10_forecasts_published"], 0)

    def test_partial_owner_result_cannot_turn_validation_rows_into_current_forecasts(self):
        data = copy.deepcopy(self.data)
        run = data["r4_owner_execution"]
        run["v10_current_available_game_horizon_rows"] = 1
        run["v10_current_unavailable_game_horizon_rows"] -= 1
        run["new_current_v10_forecasts_published"] = 1
        with self.assertRaisesRegex(ValueError, "cannot establish new current forecasts"):
            validate(data)

    def test_partial_owner_missing_rows_and_nested_failures_cannot_be_hidden(self):
        for field, replacement, message in (
                ("v10_current_unavailable_game_horizon_rows", 4903, "denominator"),
                ("failed_current_feature_bank_tasks", 0, "nested current bank failures")):
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                data["r4_owner_execution"][field] = replacement
                with self.assertRaisesRegex(ValueError, message):
                    validate(data)

    def test_return_publication_and_observation_clocks_stay_separate_from_science(self):
        data = copy.deepcopy(self.data)
        data["r4_owner_execution"]["verified_return_published_at_utc"] = "2026-11-28T20:00:00Z"
        with self.assertRaisesRegex(ValueError, "clocks must remain separate and ordered"):
            validate(data)
        data = copy.deepcopy(self.data)
        data["owner_control_observation"]["observed_at_utc"] = "2026-11-29T01:00:00Z"
        with self.assertRaisesRegex(ValueError, "clocks must remain separate and ordered"):
            validate(data)

    def test_observed_contracts_keep_alternatives_and_no_model_probability(self):
        self.assertEqual(len(validate(self.data)["observed_contracts"]), 682)
        data = copy.deepcopy(self.data)
        data["observed_contracts"][0]["p_yes"] = .7
        with self.assertRaisesRegex(ValueError, "cannot infer a model probability"):
            validate(data)
        data = copy.deepcopy(self.data)
        data["observed_contracts"].pop()
        with self.assertRaisesRegex(ValueError, "contract denominator"):
            validate(data)

    def test_unavailable_no_ask_quantity_is_not_replaced_with_zero(self):
        data = copy.deepcopy(self.data)
        data["observed_contracts"][0]["no_ask_quantity"] = 0
        with self.assertRaisesRegex(ValueError, "quantity availability differs"):
            validate(data)

    def test_failed_launch_stays_separate_from_verified_r4_and_native_readiness(self):
        data = validate(self.data)
        self.assertEqual(data["r5_operational_execution"]["child_exit_code"], 2)
        self.assertIsNone(data["r5_operational_execution"]["new_scientific_fit_count"])
        self.assertEqual(data["owner_control_observation"]["latest_verified_owner_run"], "B120 R4")
        self.assertFalse(data["r6_preparation"]["main_owner_run_launched_by_preparer"])

    def test_local_repair_tests_cannot_become_native_launch_authority(self):
        for key, value in (("owner_launch_ready", True), ("native_qualification_status", "PASS"),
                           ("verified_at_utc", "2026-11-30T01:50:00Z"), ("new_forecasts_published", True)):
            with self.subTest(key=key):
                data = copy.deepcopy(self.data)
                data["r6_preparation"]["native_qualification"] = {"status": "PENDING"}
                data["r6_preparation"]["status"] = "NATIVE_QUALIFICATION_PENDING"
                data["prepared_execution_status"] = "NATIVE_QUALIFICATION_PENDING"
                data["next_release_preparation"].update(status="NATIVE_QUALIFICATION_PENDING",
                    owner_launch_ready=False, native_qualification_status="PENDING", verified_at_utc=None)
                data["next_release_preparation"][key] = value
                with self.assertRaisesRegex(ValueError, "cannot"):
                    validate(data)

    def test_native_pass_cannot_replace_rehearsal_or_delivery(self):
        for missing_gate in ("exact_command_rehearsal", "canonical_delivery"):
            with self.subTest(missing_gate=missing_gate):
                data = copy.deepcopy(self.data)
                data["r6_preparation"][missing_gate] = {"status": "PENDING"}
                data["r6_preparation"]["status"] = "PREPARED_AND_REHEARSED_USER_LAUNCH_READY"
                data["r6_preparation"]["main_execution_command_ready"] = True
                data["prepared_execution_status"] = "PREPARED_AND_REHEARSED_USER_LAUNCH_READY"
                data["next_release_preparation"].update(
                    status="PREPARED_AND_REHEARSED_USER_LAUNCH_READY", owner_launch_ready=True)
                with self.assertRaisesRegex(ValueError, "cannot authorize launch"):
                    validate(data)

    def test_native_diagnostics_cannot_be_scientific_occupancy_or_checkpoint_resolution(self):
        for key in ("scientific_occupancy_qualified", "newest_science_checkpoint_resolved"):
            with self.subTest(key=key):
                data = copy.deepcopy(self.data)
                data["r6_preparation"]["native_qualification"][key] = True
                with self.assertRaisesRegex(ValueError, "no-science scope"):
                    validate(data)

    def test_failed_invocation_cannot_invent_fits_or_erase_readback(self):
        for key, value, message in (("new_scientific_fit_count", 0, "cannot invent fit"),
                                    ("new_forecasts_evidenced", True, "cannot invent fit"),
                                    ("independent_invocation_receipt_readback_performed", False, "readback and failed diagnostic")):
            with self.subTest(key=key):
                data = copy.deepcopy(self.data)
                data["r5_operational_execution"][key] = value
                with self.assertRaisesRegex(ValueError, message):
                    validate(data)


    def test_startup_phase_zero_counters_do_not_fill_unknown_owner_counters(self):
        data = copy.deepcopy(self.data)
        self.assertEqual(data["r5_operational_execution"]["startup_phase"]["scientific_dispatches"], 0)
        data["r5_operational_execution"]["global_fit_counts_complete"] = True
        with self.assertRaisesRegex(ValueError, "complete owner fit accounting"):
            validate(data)

    def test_retained_prior_fits_cannot_be_recounted_in_later_metadata_resume(self):
        data = copy.deepcopy(self.data)
        self.assertEqual(data["r4_owner_execution"]["new_estimator_fits"], 593)
        self.assertEqual(data["r4_newer_checkpoint"]["new_estimator_fits"], 0)
        data["r4_newer_checkpoint"]["new_estimator_fits"] = 593
        with self.assertRaisesRegex(ValueError, "historical fits cannot"):
            validate(data)

    def test_selected_checkpoint_cannot_claim_physical_return_or_live_process(self):
        for key in ("physical_return_integrity_verified", "all_segments_expanded",
                    "present_process_liveness_established", "new_current_forecasts_established"):
            with self.subTest(key=key):
                data = copy.deepcopy(self.data)
                data["r4_newer_checkpoint"][key] = True
                with self.assertRaisesRegex(ValueError, "cannot establish a full return"):
                    validate(data)



class CurrentWeekScheduleBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text())

    def test_separate_current_week_keeps_all_visible_games_and_missing_forecasts(self):
        data = validate(self.data)
        schedule = data["current_week_schedule"]
        self.assertEqual(schedule["visible_games"], len(schedule["games"]))
        self.assertGreaterEqual(schedule["visible_games"], schedule["retained_week_games"])
        self.assertEqual(len(schedule["date_source_ledger"]), 7)
        self.assertEqual(data["latest_week_calendar"]["week_start_pacific"], "2026-11-23")
        self.assertEqual(schedule["week_start_pacific"], "2026-11-30")
        self.assertTrue(all(row["current_qualified_forecast_status"] == "MISSING" for row in schedule["games"]))

    def test_current_source_capture_cannot_invent_a_forecast(self):
        data = copy.deepcopy(self.data)
        data["current_week_schedule"]["games"][0]["win_probability"] = 0.7
        with self.assertRaisesRegex(ValueError, "source-only row cannot invent"):
            validate(data)

    def test_current_week_cannot_drop_a_game_or_a_date(self):
        for key in ("games", "date_source_ledger"):
            with self.subTest(omitted=key):
                data = copy.deepcopy(self.data)
                data["current_week_schedule"][key].pop()
                with self.assertRaisesRegex(ValueError, "current-week schedule"):
                    validate(data)

    def test_current_week_requires_separate_timezone_aware_source_clock(self):
        data = copy.deepcopy(self.data)
        data["current_week_schedule"]["checked_at_utc"] = "2026-11-30T22:00:00"
        with self.assertRaisesRegex(ValueError, "timezone-aware source clock"):
            validate(data)

if __name__ == "__main__":
    unittest.main()
