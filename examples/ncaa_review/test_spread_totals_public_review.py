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

    def test_preparation_is_separate_from_the_failed_owner_run(self):
        prep = self.data['engineering_preparation']
        self.assertEqual(prep['release'], 'B063R57')
        self.assertTrue(prep['prior_verified_preparation']['historical_preparation_snapshot'])
        prior = prep['prior_verified_preparation']
        self.assertEqual(prior['source_sha256'], '0fd1509cf5b4e4c8aaf11555755c09815c51826d9b07eb29e014d41748e6447e')
        self.assertEqual(prior['engineering_cases_verified'], 519)
        self.assertEqual(prior['actual_production_diagnostic']['target_fits'], 2)
        self.assertTrue(prior['superseded_by_subsequent_owner_execution'])
        self.assertFalse(prep['main_owner_run_launched_by_this_preparation'])
        self.assertEqual(prep['new_scientific_fits_by_this_preparation'], 0)
        if prep['status'] == 'CURRENTLY_IN_QUALIFICATION':
            self.assertIsNone(prep['source_sha256'])
            self.assertIsNone(prep['engineering_cases_verified'])
            self.assertFalse(prep['owner_command_available'])
        else:
            self.assertRegex(prep['source_sha256'], r'^[0-9a-f]{64}$')
            self.assertGreater(prep['source_bytes'], 0)
            self.assertGreater(prep['engineering_cases_verified'], 0)
        verification = json.loads((PAGE.parent / 'spread_totals_verification.json').read_text())
        self.assertEqual(verification['engineering']['source_sha256'], prep['source_sha256'])
        self.assertEqual(verification['engineering']['cases_verified'], prep['engineering_cases_verified'])
        self.assertFalse(self.data['availability_program']['active_champion_injury_adjustment_proved'])
        self.assertEqual(self.data['research_program']['graph_columns'], 33)
        self.assertEqual(self.data['research_program']['maximum_graph_contexts'], 120)
        self.assertEqual(self.data['research_program']['new_validation_context_budget'], 384)

    def test_accessible_fallback_uses_current_verified_status(self):
        fallback = re.search(r'<noscript>(.*?)</noscript>', self.html, re.S).group(1)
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


if __name__ == '__main__':
    unittest.main()
