"""Protect the public NCAA review's evidence boundary and full dated population."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import base64
import gzip
import hashlib
import html as html_escape
import importlib.util
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / 'docs/ncaa/spread_totals.html'


class PublicSpreadTotalsReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text()
        encoded = re.search(r'<script id="board-data"[^>]*>(.*?)</script>', cls.html, re.S).group(1)
        cls.payload = gzip.decompress(base64.b64decode(encoded, validate=True))
        cls.data = json.loads(cls.payload)
        cls.summary = json.loads((PAGE.parent / 'spread_totals_latest.json').read_text())

    def test_preserved_entire_original_public_game_projection(self):
        games = self.data['games']
        self.assertEqual(len(games), 3910)
        self.assertEqual(len({g['event_id'] for g in games}), 3910)
        canonical = json.dumps(games, sort_keys=True, separators=(',', ':')).encode()
        self.assertEqual(hashlib.sha256(canonical).hexdigest(), '93517097ba01cc9956b77d2e133f3e445ac3c05be8d50ae0846fa5a2c7c5ca50')

    def test_week_uses_pacific_event_dates_and_separate_leagues(self):
        def local_day(s):
            return datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat()
        review = self.data['current_review']
        games = [g for g in self.data['games'] if review['week_start_pacific'] <= local_day(g['event_time']) <= review['week_end_pacific']]
        self.assertEqual(len(games), review['week_captured_rows'])
        self.assertEqual(sum(g['league'] == 'ncaam' for g in games), review['week_captured_men_rows'])
        self.assertEqual(sum(g['league'] == 'ncaaw' for g in games), review['week_captured_women_rows'])
        self.assertEqual(local_day('2026-11-23T02:00:00Z'), '2026-11-22')
        self.assertEqual(local_day('2026-11-30T02:00:00Z'), '2026-11-29')
        self.assertFalse(self.data['current_review']['week_official_completeness'])

    def test_unavailable_forecasts_are_never_zero_filled_or_ranked(self):
        for g in self.data['games']:
            for key in ('predicted_winner', 'calibrated_win_probability', 'expected_home_minus_away_margin', 'expected_total', 'preferred_spread_side', 'preferred_total_side'):
                self.assertIsNone(g[key])
            self.assertTrue(g['missing_inputs'])
        self.assertFalse(self.data['scientific_state']['target_achieved'])
        self.assertIsNone(self.data['scientific_state']['qualified_spread_totals_metrics'])

    def test_current_failure_replaces_only_execution_status(self):
        r = self.data['owner_return']
        self.assertEqual(r['status'], 'FAILED_PARTIAL_WORK_PRESERVED')
        self.assertEqual(r['release'], 'B063R56')
        self.assertEqual(r['sha256'], '54eda9f036be9b8fe415b1d8540b2061883c8880e62172e147727117620fcfa7')
        self.assertEqual(r['new_owner_fits'], 0)
        self.assertEqual(r['previously_completed_stages_reused'], 4)
        self.assertEqual(r['new_science_stages_completed'], 0)
        self.assertEqual(r['science_stages_completed'], 4)
        self.assertEqual(r['science_stages_registered'], 21)
        self.assertEqual(r['failure']['message'], 'B032_OBSERVATION_JOURNAL_VERIFICATION:AdmissionDeferred')
        self.assertEqual(r['independent_payloads_verified'], 1263)
        self.assertEqual(self.data['previous_verified_return']['sha256'], 'c3253b2b21171501c96ac828d7bbec9c1b63040c368f83de2571b2ec91444952')
        self.assertEqual(r['started_at'], '2026-11-30T19:30:52.301048+00:00')
        self.assertEqual(r['completed_at'], '2026-11-30T19:50:59.980163+00:00')
        self.assertNotIn('observer_terminal_at', r)
        self.assertGreater(r['elapsed_seconds'], 20 * 60)
        self.assertLess(r['elapsed_seconds'], 21 * 60)
        self.assertEqual(r['run_id'], '20261130T193045Z_a67cbbfb')
        self.assertIsNone(r['historical_distinct_fit_count'])
        self.assertEqual(r['historical_stage03_fits_adopted'], 108)
        self.assertTrue(all(value == 0 for value in r['other_fit_types'].values()))
        self.assertEqual(r['other_fit_types_scope'], 'VERIFIED_COMMITTED_WORK_ONLY')
        self.assertTrue(r['typed_fit_ledger']['committed_count_tracking_complete'])
        self.assertEqual(r['typed_fit_ledger']['new_target_estimator_fits'], 0)
        self.assertEqual(r['typed_fit_ledger']['new_scalar_calibration_fits'], 0)
        self.assertEqual(r['typed_fit_ledger']['new_empirical_residual_fits'], 0)
        self.assertEqual(r['current_physical_fit_reuses'], 0)
        self.assertEqual(r['typed_fit_ledger']['uncommitted_estimation'], 'UNKNOWN_NOT_ASSERTED_ZERO')
        self.assertIn('unknown', r['fit_count_public_note'])
        self.assertEqual(r['new_owner_fit_display_label'], 'verified new fit commits')
        self.assertIn('PRIOR_VALID_WORK_REMAINS_PRESERVED', r['stage_count_scope'])
        self.assertEqual(r['qualified_input_readiness']['status'], 'BLOCKED_NO_PINNED_QUALIFICATION_INPUTS')
        self.assertEqual(r['qualified_input_readiness']['contexts'], 0)
        refresh = self.data['source_refresh_status']
        self.assertEqual(refresh['normalized_source_task_receipts'], 443)
        self.assertEqual(refresh['normalized_box_task_receipts'], 407)
        self.assertEqual(refresh['normalized_scoreboard_task_receipts'], 36)
        self.assertEqual(refresh['normalized_receipts_reported_new_HTTP_dispatch_credit'], 0)
        self.assertFalse(refresh['current_refresh_verified'])
        self.assertEqual(self.data['schedule_snapshot']['newest_row_observation'], '2026-11-25T04:21:26.822412+00:00')

    def test_latest_failed_attempt_is_not_substituted_for_verified_return(self):
        attempt = self.data['latest_observed_attempt']
        self.assertEqual(attempt['release'], 'B063R57')
        self.assertEqual(attempt['run_id'], '20261130T225542Z_28f74380')
        self.assertEqual(attempt['source_sha256'], '31efff3a099ad30fa72311f90eef991371f3b70648c12c198a93161e0e356927')
        self.assertEqual(attempt['status'], 'RETURN_PACKAGING_FAILED_RESUMABLE')
        self.assertEqual(attempt['new_committed_scientific_fits'], 0)
        self.assertFalse(attempt['scientific_work_launched'])
        self.assertFalse(attempt['verified_return_authority'])
        self.assertEqual(attempt['last_verified_return_preserved'], 'B063R56')
        self.assertRegex(attempt['evidence_sha256'], r'^[0-9a-f]{64}$')
        self.assertIn('manifest route', attempt['public_summary'])
        self.assertIn('delivery schema', attempt['public_summary'])
        self.assertEqual(self.data['current_review']['reported_execution_release'], 'B063R57')

    def test_binary_public_contract_does_not_offer_push_or_half_credit(self):
        rule = self.data['binary_scoring']
        self.assertEqual(rule['offered_sides'], ['YES', 'NO'])
        self.assertFalse(rule['push_selection'])
        self.assertFalse(rule['half_credit'])
        self.assertTrue(rule['exact_terms_control_equality'])
        self.assertEqual(rule['accuracy_counts'], 'INTEGER_CORRECT_OVER_NORMALLY_SETTLED')
        self.assertEqual(rule['kalshi_choice_at_probability_half'], 'YES')
        self.assertEqual(rule['winner_choice_at_probability_half'], 'HOME')
        self.assertFalse(rule['new_binary_champions_verified'])
        self.assertFalse(rule['point_side_baseline_is_calibrated_probability'])

    def test_preparation_is_separate_from_the_failed_owner_run(self):
        prep = self.data['engineering_preparation']
        self.assertEqual(prep['release'], 'B063R58')
        self.assertTrue(prep['prior_verified_preparation']['historical_preparation_snapshot'])
        prior = prep['prior_verified_preparation']
        self.assertEqual(prior['source_sha256'], '31efff3a099ad30fa72311f90eef991371f3b70648c12c198a93161e0e356927')
        self.assertEqual(prior['engineering_cases_verified'], 583)
        self.assertEqual(prior['new_scientific_fits_by_this_preparation'], 0)
        earlier = prior['prior_verified_preparation']
        self.assertEqual(earlier['engineering_cases_verified'], 519)
        self.assertEqual(earlier['actual_production_diagnostic']['target_fits'], 2)
        self.assertTrue(prior['superseded_by_subsequent_owner_execution'])
        self.assertFalse(prep['main_owner_run_launched_by_this_preparation'])
        self.assertEqual(prep['new_scientific_fits_by_this_preparation'], 0)
        self.assertRegex(prep['source_sha256'], r'^[0-9a-f]{64}$')
        self.assertGreater(prep['source_bytes'], 0)
        if prep['native_qualification_status'] != 'PASS':
            self.assertIsNone(prep['engineering_cases_verified'])
            self.assertFalse(prep['owner_command_available'])
        else:
            self.assertGreater(prep['engineering_cases_verified'], 0)
            self.assertRegex(prep['native_qualification_receipt']['sha256'], r'^[0-9a-f]{64}$')
        self.assertEqual(prep['owner_command_available'], prep['status'] == 'PREPARED_FOR_OWNER_LAUNCH')
        if prep['owner_command_available']:
            self.assertEqual(prep['native_qualification_status'], 'PASS')
            self.assertRegex(prep['actual_prepare_only_receipt']['sha256'], r'^[0-9a-f]{64}$')
        verification = json.loads((PAGE.parent / 'spread_totals_verification.json').read_text())
        self.assertEqual(verification['engineering']['source_sha256'], prep['source_sha256'])
        self.assertEqual(verification['engineering']['cases_verified'], prep['engineering_cases_verified'])
        self.assertFalse(self.data['availability_program']['active_champion_injury_adjustment_proved'])
        self.assertEqual(self.data['research_program']['graph_columns'], 33)
        self.assertEqual(self.data['research_program']['maximum_graph_contexts'], 120)
        self.assertEqual(self.data['research_program']['new_validation_context_budget'], 384)

    def test_accessible_fallback_uses_current_verified_status(self):
        fallback = re.search(r'<noscript>(.*?)</noscript>', self.html, re.S).group(1)
        self.assertIn('Latest observed attempt: R57, failed before science', fallback)
        self.assertIn('Latest verified return: R56, failed with partial work preserved.', fallback)
        self.assertIn('Four of 21 workflow stages were reused; zero new stages completed.', fallback)
        self.assertIn('Zero new fit commits; 108 historical fits were adopted.', fallback)
        self.assertIn(self.data['engineering_preparation']['public_summary'], html_escape.unescape(fallback))
        self.assertNotIn('Last verified return: R52', fallback)
        self.assertNotIn('R55 engineering verified; owner command ready', fallback)

    def test_prepared_artifact_does_not_mislabel_a_live_deployment(self):
        publication = json.loads((PAGE.parent / 'publication.json').read_text())
        self.assertIsNone(self.data['deployed'])
        self.assertNotEqual(self.data['deployment_status'], 'UPDATED_SOURCE_NOT_YET_PUBLISHED')
        self.assertEqual(publication['current_publication'], self.data['current_publication'])
        self.assertEqual(publication['current_publication']['current_release_publication_receipt_scope'],
                         'EXTERNAL_TO_PREPARED_ARTIFACT')
        self.assertNotIn('source_commit_sha', publication)
        self.assertNotIn('deployment_receipt', publication)
        self.assertTrue(all(r['historical_only'] for r in publication['current_publication']['historical_verified_deployments']))
        self.assertNotIn('last_verified_deployment', publication['current_publication'])
        self.assertIn('id="strip-publication"', self.html)
        self.assertIn("'Live public board'", self.html)
        self.assertIn("'Preview / copy'", self.html)
        for name, expected in publication['current_assets'].items():
            path = PAGE.parent / name
            # index.html is a Sites route; GitHub retains its older review page.
            if name == 'index.html':
                continue
            raw = path.read_bytes()
            self.assertEqual(len(raw), expected['bytes'], name)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), expected['sha256'], name)

    def test_status_updater_cannot_change_science_or_publish_private_sources(self):
        spec = importlib.util.spec_from_file_location('public_status', Path(__file__).with_name('update_spread_totals_status.py'))
        updater = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(updater)
        for change in ({'games': []}, {'scientific_state': {'target_achieved': True}},
                       {'release': 's3://private-owner/raw'},
                       {'owner_return': {'sha256': '0' * 64, 'retained_return_integrity_verified': False}}):
            with self.assertRaises(ValueError):
                updater.apply_status(self.data, change)
        result = updater.apply_status(self.data, {'release': 'Status-only review'})
        self.assertEqual(result['games'], self.data['games'])
        self.assertEqual(result['scientific_state'], self.data['scientific_state'])
        self.assertEqual(updater.week_label({'week_start_pacific': '2026-11-30', 'week_end_pacific': '2026-12-06'}), 'Nov 30–Dec 6')
        with self.assertRaises(ValueError):
            updater.week_label({'week_start_pacific': '2026-11-23', 'week_end_pacific': '2026-12-06'})

    def test_summary_roundtrip_and_private_boundary(self):
        self.assertEqual(self.summary['public_projection_sha256'], hashlib.sha256(self.payload).hexdigest())
        self.assertEqual(self.data['native_menus'], [])
        self.assertEqual(self.data['public_native_contract_rows'], 0)
        self.assertFalse(self.data['private_credentials_included'])
        text = self.payload.decode()
        for forbidden in ('s3://', '/home/sagemaker-user', 'sagemaker-sports-edge-lab-', 'BEGIN PRIVATE KEY', 'AKIA'):
            self.assertNotIn(forbidden, text)
        self.assertEqual(self.summary['owner_return'], self.data['owner_return'])

class PublicShareCardSourceUnion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = PAGE.parent
        cls.data = json.loads((cls.folder / 'share_cards_latest.json').read_text())
        cls.proof = json.loads((cls.folder / 'share_cards_verification.json').read_text())
        cls.html = (cls.folder / 'share-cards.html').read_text()
        records = {}
        documents = {}
        for name, expected in cls.proof['files'].items():
            if name.startswith('history/share_cards_'):
                body = (cls.folder / name).read_bytes()
                if len(body) != expected['bytes'] or hashlib.sha256(body).hexdigest() != expected['sha256']:
                    raise AssertionError('Historical public observation pin changed: ' + name)
                parsed = json.loads(gzip.decompress(body) if name.endswith('.gz') else body)
                if parsed['schema'] in records:
                    raise AssertionError('Duplicate public history schema: ' + parsed['schema'])
                records[parsed['schema']] = parsed['rows']
                documents[parsed['schema']] = (parsed, expected)
        cls.previous = records['sel.ncaa.r58.public_share_cards_adapter.v1.retained_public_history']
        cls.observed = records['sel.ncaa.r58.public_share_cards_adapter.v1.new_public_history']
        cls.gap_ledger, cls.gap_pin = documents.get('sel.ncaa.r58.public_calendar_source_gaps.v1', (None, None))
        cls.gaps = cls.gap_ledger['rows'] if cls.gap_ledger is not None else []

    @staticmethod
    def identity(row):
        league = row['league']
        value = str(row['event_id'])
        if value.isdigit():
            value = league + ':espn:event:' + value
        if re.fullmatch(re.escape(league) + r':espn:event:[1-9][0-9]*', value) is None:
            raise AssertionError('Invalid source-native league/event identity')
        return league, value

    @staticmethod
    def clock(value):
        result = datetime.fromisoformat(value.replace('Z', '+00:00'))
        if result.tzinfo is None:
            raise AssertionError('Source clock must retain a timezone')
        return result

    def test_every_original_row_preserved_in_history_and_exact_new_source_union(self):
        original_bytes = json.dumps(self.previous, sort_keys=True, separators=(',', ':')).encode()
        self.assertEqual(len(self.previous), 3910)
        self.assertEqual(hashlib.sha256(original_bytes).hexdigest(), '93517097ba01cc9956b77d2e133f3e445ac3c05be8d50ae0846fa5a2c7c5ca50')
        old_keys = {self.identity(row) for row in self.previous}
        new_keys = {self.identity(row) for row in self.observed}
        gap_keys = {self.identity(row) for row in self.gaps}
        card_keys = {self.identity(row) for row in self.data['games']}
        self.assertEqual(len(old_keys), len(self.previous))
        self.assertEqual(len(new_keys), len(self.observed))
        self.assertEqual(len(gap_keys), len(self.gaps))
        self.assertFalse(gap_keys & (old_keys | new_keys))
        self.assertEqual(len(card_keys), len(self.data['games']))
        self.assertEqual(card_keys, old_keys | new_keys | gap_keys)
        self.assertEqual(self.data['known_games'], len(card_keys))
        self.assertEqual(self.proof['known_games'], len(card_keys))
        projection = self.data['source_projection']
        self.assertEqual(projection['retained_public_games'], len(old_keys))
        self.assertEqual(projection['diagnostic_observed_games'], len(new_keys))
        self.assertEqual(projection.get('unqualified_source_display_games', 0), len(gap_keys))
        self.assertEqual(projection['known_source_union_games'], len(card_keys))
        self.assertTrue(projection['all_previous_public_games_retained'])
        self.assertFalse(projection['official_census_constructed_from_source_union'])
        self.assertFalse(self.data['official_full_census_verified'])
        self.assertEqual({row['league'] for row in self.data['games']}, {'ncaam', 'ncaaw'})

    def test_each_displayed_source_clock_and_matchup_matches_the_newest_exact_observation(self):
        expected = {}
        for row in self.previous:
            expected[self.identity(row)] = dict(observed=row['source_observed_at'], event=row['event_time'],
                home=row['home_team'], away=row['away_team'], status=row['source_status'], source_sha256=row['source_sha256'])
        for row in self.observed:
            key = self.identity(row)
            item = dict(observed=row['observed_at_utc'], event=row['event_time_utc'], home=row['home_team'],
                away=row['away_team'], status=row['status'], source_sha256=row['source_sha256'])
            self.assertTrue(row['monitoring_only'])
            self.assertFalse(row['may_enter_fitting_feature_selection_or_promotion'])
            self.assertFalse(row['is_model_forecast_or_executable_quote'])
            self.assertTrue(row['source_url'].startswith('https://site.api.espn.com/apis/site/v2/sports/basketball/'))
            prior = expected.get(key)
            if prior is None or self.clock(item['observed']) > self.clock(prior['observed']):
                expected[key] = item
            elif self.clock(item['observed']) == self.clock(prior['observed']):
                self.assertEqual((item['home'], item['away'], self.clock(item['event']), item['status']),
                    (prior['home'], prior['away'], self.clock(prior['event']), prior['status']))
        for row in self.gaps:
            key = self.identity(row)
            self.assertNotIn(key, expected)
            expected[key] = dict(observed=row['observed_at_utc'], event=row['event_time_utc'],
                home=row['home_team'], away=row['away_team'], status=row['status'], source_sha256=row['source_sha256'])
        for card in self.data['games']:
            actual = expected[self.identity(card)]
            self.assertEqual(self.clock(card['source_observed_at']), self.clock(actual['observed']))
            self.assertEqual(self.clock(card['event_time']), self.clock(actual['event']))
            self.assertEqual((card['home_team'], card['away_team']), (actual['home'], actual['away']))
            self.assertEqual(card['source_sha256'], actual['source_sha256'])
            self.assertEqual(card['completed'], actual['status'] == 'completed')
            self.assertFalse(card['official_manifest_membership_verified'])
            self.assertFalse(card['manifest_member'])

    def test_week_and_counts_are_computed_from_actual_rows_without_a_hardcoded_new_count(self):
        week = self.data['week']
        self.assertEqual(week['timezone'], 'America/Los_Angeles')
        start, end = self.clock(week['start_utc']), self.clock(week['end_utc'])
        count = 0
        for row in self.data['games']:
            belongs = start <= self.clock(row['event_time']) < end
            self.assertEqual(row['this_week_pacific'], belongs)
            count += belongs
        self.assertEqual(self.data['current_week_games'], count)
        self.assertEqual(self.proof['current_week_games'], count)
        self.assertEqual(self.data['completed_games'], sum(row['completed'] for row in self.data['games']))
        self.assertEqual(sum(row['all_known_scheduled_games'] for row in self.data['coverage']), self.data['known_games'])
        self.assertTrue(all(row['winner_settled'] == 0 and row['winner_accuracy'] is None for row in self.data['coverage']))
        self.assertEqual(len(self.proof['decisions']), len(self.observed) + len(self.gaps))
        self.assertEqual({self.identity(row) for row in self.proof['decisions']},
                         {self.identity(row) for row in self.observed + self.gaps})

    def test_authentic_tbd_gap_rows_remain_separate_and_ineligible_for_science(self):
        if self.gap_ledger is None:
            self.assertNotIn('unqualified_source_gap_ledger', self.proof['inputs'])
            self.assertEqual(self.data['source_projection'].get('unqualified_source_display_games', 0), 0)
            return
        ledger = self.gap_ledger
        self.assertEqual(self.proof['inputs']['unqualified_source_gap_ledger'], self.gap_pin)
        self.assertEqual(ledger['purpose'], 'AUTHENTIC_UNQUALIFIED_SCHEDULE_ROWS_FOR_DISPLAY_ONLY')
        self.assertEqual(ledger['normalized_public_rows_sha256'], self.proof['inputs']['calendar_public_json']['sha256'])
        self.assertEqual(ledger['strict_normalized_public_rows'], len(self.observed))
        self.assertEqual(ledger['unqualified_display_rows'], len(self.gaps))
        self.assertFalse(ledger['qualified_for_model_inputs'])
        self.assertEqual(ledger['new_model_forecasts'], 0)
        self.assertFalse(ledger['official_NCAA_census_complete'])
        self.assertTrue(ledger['source_clocks_preserved'])
        self.assertEqual(ledger['source_capture_completed_at'], self.data['source_projection']['capture_completed_at'])
        self.assertEqual(ledger['source_request_coverage'], self.data['source_projection']['source_request_coverage'])
        captured = {row['request_id']: row for row in ledger['source_request_coverage']['captured_requests']}
        cards = {self.identity(row): row for row in self.data['games']}
        decisions = {self.identity(row): row for row in self.proof['decisions']}
        for row in self.gaps:
            key = self.identity(row)
            card = cards[key]
            self.assertIn(row['request_id'], captured)
            self.assertEqual(row['source_row_qualification'], 'UNQUALIFIED_DISPLAY_ONLY_TBD_TEAM')
            self.assertFalse(row['strict_normalization_passed'])
            self.assertEqual(row['strict_rejection_reason'], 'MONITOR_POSITIVE_NATIVE_ID')
            self.assertFalse(row['qualified_for_model_inputs'])
            self.assertFalse(row['may_enter_fitting_feature_selection_or_promotion'])
            self.assertFalse(row['is_model_forecast_or_executable_quote'])
            self.assertFalse(row['completed_reported'])
            self.assertEqual(row['status'], 'scheduled')
            self.assertIsNone(row['home_score'])
            self.assertIsNone(row['away_score'])
            self.assertGreaterEqual(sum(row[side+'_team_id_reported'] == '-1' and row[side+'_team'] == 'TBD'
                                        for side in ('home', 'away')), 1)
            for side in ('home', 'away'):
                reported = row[side+'_team_id_reported']
                self.assertTrue((re.fullmatch(r'-[1-9][0-9]*', reported) and row[side+'_team'] == 'TBD') or
                                re.fullmatch(r'[1-9][0-9]*', reported))
                self.assertNotIn(side+'_team_id', card)
            self.assertLessEqual(self.clock(row['observed_started_utc']), self.clock(row['observed_at_utc']))
            self.assertLessEqual(self.clock(row['observed_at_utc']), self.clock(ledger['source_capture_completed_at']))
            self.assertEqual(card['source_row_qualification'], row['source_row_qualification'])
            self.assertEqual(card['source_projection_disposition'], 'ADDED_AUTHENTIC_TBD_EVENT_DISPLAY_ONLY_NOT_SCIENTIFIC_INPUT')
            self.assertFalse(card['may_enter_fitting_feature_selection_or_promotion'])
            self.assertIn(row['missing_input'], card['missing_inputs'])
            self.assertEqual(card['actual_outcomes'], {})
            self.assertFalse(card['completed'])
            self.assertEqual(decisions[key]['decision'], 'ADDED_AUTHENTIC_TBD_EVENT_DISPLAY_ONLY_NOT_SCIENTIFIC_INPUT')
            self.assertTrue(decisions[key]['display_only'])
            self.assertEqual(decisions[key]['source_observed_at'], row['observed_at_utc'])

    def test_source_refresh_does_not_create_forecasts_availability_or_quotes(self):
        for card in self.data['games']:
            for key in ('winner', 'expected_home_minus_away_margin', 'expected_away_minus_home_margin',
                        'expected_total', 'preferred_spread', 'preferred_total'):
                self.assertIsNone(card[key])
            self.assertEqual(card['predictions'], [])
            self.assertEqual(card['kalshi_positions'], [])
            self.assertFalse(card['half_credit_used'])
            self.assertTrue(card['missing_inputs'])
            self.assertEqual(card['availability_status'], 'UNKNOWN_NOT_INFERRED_FROM_SOURCE_SCOREBOARD')
        self.assertEqual(self.data['new_model_fits'], 0)
        self.assertEqual(self.data['new_forecasts_created'], 0)
        for name in ('model_forecasts', 'scientific_fits', 'inference_calls', 'provider_requests', 'external_publications'):
            self.assertEqual(self.proof[name], 0)
        self.assertFalse(self.data['source_projection']['source_only_diagnostic_is_new_scientific_evidence'])
        self.assertFalse(self.data['source_projection']['main_owner_research_launched_by_builder'])
        self.assertFalse(self.data['source_projection']['current_availability_inferred'])
        self.assertEqual(self.data['score_policy'], 'R58_BINARY_INTEGER_CORRECT_SETTLED_HOME_OR_YES_AT_HALF')
        for league in ('ncaam', 'ncaaw'):
            self.assertEqual(self.data['rankings'][league], {'spread': [], 'total': [], 'net_return': []})

    def test_exact_public_render_assets_and_privacy_boundary(self):
        rendered, consumed = json.JSONDecoder().raw_decode(self.html.split('const D=', 1)[1])
        self.assertEqual(rendered, self.data)
        for name, expected in self.proof['files'].items():
            raw = (self.folder / name).read_bytes()
            self.assertEqual(len(raw), expected['bytes'], name)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), expected['sha256'], name)
            if name.endswith(('.json', '.html', '.svg', '.json.gz')):
                if name.endswith('.gz'):
                    raw = gzip.decompress(raw)
                for forbidden in ('s3://', '/home/sagemaker-user', '/workspace/', 'sagemaker-sports-edge-lab-',
                                  'BEGIN PRIVATE KEY', 'Authorization: Bearer', 'http.extraheader'):
                    self.assertNotIn(forbidden, raw.decode(), name)
        for asset in ('share_cards_sample.png', 'share_cards_sample.svg', 'share_cards_latest.json', 'spread_totals.html'):
            self.assertTrue((self.folder / asset).is_file(), asset)
        self.assertIn('0 qualified model forecasts', self.html)
        self.assertIn('Source observed', self.html)
        self.assertIn('id="league"', self.html)
        self.assertIn('Live public board', self.html)
        self.assertIn('Preview / copy', self.html)
        self.assertFalse(self.proof['private_content_included'])
        self.assertFalse(self.data['private_sources_or_trading_credentials_included'])
        self.assertRegex(self.proof['inputs']['source_archive_sha256'], r'^[0-9a-f]{64}$')
        self.assertEqual(self.proof['inputs']['source_archive_sha256'], self.data['release_source_sha256'])

    def test_main_board_share_cards_link_and_counts_bind_the_served_projection(self):
        main_html = PAGE.read_text()
        encoded = re.search(r'<script id="board-data"[^>]*>(.*?)</script>', main_html, re.S).group(1)
        board = json.loads(gzip.decompress(base64.b64decode(encoded, validate=True)))
        fresh = board['fresh_public_game_cards']
        served = (self.folder / 'share_cards_latest.json').read_bytes()
        self.assertEqual(fresh['url'], 'share-cards.html')
        self.assertEqual(fresh['summary_pin'], {
            'bytes': len(served), 'sha256': hashlib.sha256(served).hexdigest()})
        self.assertEqual(fresh['known_games'], self.data['known_games'])
        self.assertEqual(fresh['current_week_games'], self.data['current_week_games'])
        self.assertEqual(fresh['source_capture_completed_at'], self.data['source_projection']['capture_completed_at'])
        self.assertEqual(fresh['source_scope'], self.data['source_projection']['provider_scope'])
        coverage = self.data['source_projection'].get('source_request_coverage')
        if coverage is not None:
            self.assertEqual(fresh['source_request_coverage'], {name: coverage[name] for name in
                ('status', 'planned_source_dates', 'captured_source_dates', 'uncaptured_source_dates')})
            self.assertEqual(coverage['captured_source_dates'] + coverage['uncaptured_source_dates'], 74)
            self.assertIn(str(coverage['captured_source_dates']) + ' of 74 date/league responses captured', main_html)
            self.assertIn(str(coverage['uncaptured_source_dates']) + ' remain uncaptured', main_html)
        self.assertEqual(fresh['model_forecasts'], 0)
        self.assertFalse(fresh['full_official_census_verified'])
        self.assertEqual(self.proof['inputs']['source_archive_sha256'],
                         board['engineering_preparation']['source_sha256'])
        self.assertEqual(self.proof['source_projection'], self.data['source_projection'])
        self.assertIn('href="share-cards.html"', main_html)
        self.assertIn('Latest game cards', main_html)
        for name in ('share_cards_latest.json', 'share-cards.html', 'share_cards_sample.svg'):
            body = (self.folder / name).read_bytes()
            self.assertEqual(self.proof['files'][name], {
                'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest()})
        verification = json.loads((self.folder / 'spread_totals_verification.json').read_text())
        publication = json.loads((self.folder / 'publication.json').read_text())
        self.assertEqual(verification['fresh_game_cards'], fresh)
        self.assertEqual(publication['fresh_game_cards'], fresh)
        self.assertTrue(publication['fresh_source_capture_claimed'])
        current_status = json.loads((self.folder / 'owner_status_latest.json').read_bytes())
        self.assertEqual(current_status['status'], 'FAILED_RESUMABLE_SUCCESSOR_QUALIFICATION_PENDING')
        self.assertEqual(current_status['source_display']['saved_card_data_pin'], fresh['summary_pin'])
        self.assertEqual(current_status['owner_run']['verified_partial_return']['sha256'],
                         '5d3e04a78085ab80f569a72d3e897114f2afc39d98c971b5684b49fa4e3dfdc6')
        self.assertEqual(current_status['owner_run']['scientific_stages_completed'], 0)
        self.assertFalse(current_status['owner_command_available'])
        self.assertEqual(publication['current_owner_return'], current_status['owner_run']['verified_partial_return'])
        self.assertEqual(publication['status'], current_status['status'])
        self.assertIn('R58 main run failed · successor qualification pending', main_html)
        self.assertIn('Retained research snapshot below.', main_html)



if __name__ == '__main__':
    unittest.main()
