"""Protect the public NCAA review's evidence boundary and full dated population."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import base64
import gzip
import hashlib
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
        self.assertEqual(r['release'], 'B063R55')
        self.assertEqual(r['sha256'], 'c3253b2b21171501c96ac828d7bbec9c1b63040c368f83de2571b2ec91444952')
        self.assertEqual(r['new_owner_fits'], 0)
        self.assertEqual(r['previously_completed_stages_reused'], 3)
        self.assertEqual(r['new_science_stages_completed'], 1)
        self.assertEqual(r['science_stages_completed'], 4)
        self.assertEqual(r['science_stages_registered'], 21)
        self.assertEqual(r['failure']['message'], 'MISSING_LOCAL_PINNED_R34_SURVIVOR_MANIFEST_IN_SOURCE_RECOVERY')
        self.assertEqual(r['independent_payloads_verified'], 394)
        self.assertEqual(self.data['previous_verified_return']['sha256'], 'a0679de2401c288dc2f08556cd82f6900b368ce3f357667055bda0f0726db766')
        self.assertEqual(r['started_at'], '2026-11-30T01:37:28.241466+00:00')
        self.assertEqual(r['completed_at'], '2026-11-30T01:46:09.356476+00:00')
        self.assertEqual(r['observer_terminal_at'], '2026-11-30T01:46:12.350340+00:00')
        self.assertEqual(r['owner_exit_code'], 2)
        self.assertLess(r['elapsed_seconds'], 9 * 60)
        self.assertEqual(r['run_id'], '20261130T013723Z_e9beb2cd')
        self.assertIsNone(r['historical_distinct_fit_count'])
        self.assertEqual(r['historical_stage03_fits_adopted'], 108)
        self.assertTrue(all(value == 0 for value in r['other_fit_types'].values()))
        self.assertEqual(r['other_fit_types_scope'], 'VERIFIED_COMMITTED_WORK_ONLY')
        self.assertTrue(r['typed_fit_ledger']['committed_count_tracking_complete'])
        self.assertTrue(r['typed_fit_ledger']['classification_complete'])
        self.assertEqual(r['typed_fit_ledger']['pending_publication_classifications'], 0)
        self.assertEqual(r['typed_fit_ledger']['verified_reused_target_fits'], 0)
        self.assertEqual(r['typed_fit_ledger']['uncommitted_estimation'], 'UNKNOWN_NOT_ASSERTED_ZERO')
        self.assertIn('unknown', r['fit_count_public_note'])
        self.assertEqual(r['new_owner_fit_display_label'], 'verified new fit commits')
        self.assertIn('PRIOR_VALID_WORK_REMAINS_PRESERVED', r['stage_count_scope'])
        self.assertEqual(r['qualified_input_readiness']['status'], 'BLOCKED_NO_PINNED_QUALIFICATION_INPUTS')
        self.assertEqual(r['qualified_input_readiness']['contexts'], 0)
        refresh = self.data['source_refresh_status']
        self.assertEqual(refresh['registered_provider_date_tasks'], 24)
        self.assertEqual(refresh['completed_provider_date_tasks'], 0)
        self.assertEqual(refresh['retained_source_newer_observation_rows'], 0)
        self.assertFalse(refresh['current_refresh_verified'])
        self.assertEqual(self.data['schedule_snapshot']['newest_row_observation'], '2026-11-25T04:21:26.822412+00:00')

    def test_preparation_is_separate_from_the_failed_owner_run(self):
        prep = self.data['engineering_preparation']
        self.assertTrue(prep['prior_verified_preparation']['historical_preparation_snapshot'])
        self.assertEqual(prep['source_sha256'], '0fd1509cf5b4e4c8aaf11555755c09815c51826d9b07eb29e014d41748e6447e')
        self.assertEqual(prep['engineering_cases_verified'], 519)
        self.assertEqual(prep['native_acceptance_report_sha256'], 'ceedb89a12b85c254b10d11910d2abbd62c3374eb39cfa9d47b975a80d7edbbc')
        self.assertEqual(prep['final_launch_prepare_status'], 'PASS')
        self.assertTrue(prep['qualified_owner_command_available'])
        self.assertEqual(prep['final_launch_prepare_report_sha256'], '36d66647df0ddcc7ac2159eaf54ad7ba8b861771dfb0c73e9997db01a1752f69')
        self.assertFalse(prep['main_owner_run_launched_by_this_preparation'])
        self.assertEqual(prep['new_scientific_fits_by_this_preparation'], 2)
        self.assertEqual(prep['actual_production_diagnostic']['status'], 'PASS_CLOSED')
        self.assertEqual(prep['actual_production_diagnostic']['target_fits'], 2)
        self.assertEqual(prep['actual_production_diagnostic']['owner_campaigns'], 0)
        self.assertTrue(prep['actual_production_diagnostic']['source_observation_clocks_unchanged'])
        self.assertTrue(prep['latest_native_attempt']['native_resource_guard_closed'])

    def test_accessible_fallback_uses_current_verified_status(self):
        fallback = re.search(r'<noscript>(.*?)</noscript>', self.html, re.S).group(1)
        self.assertIn('Latest verified return: R55, failed partial work preserved.', fallback)
        self.assertIn('4 of 21 workflow stages completed (1 new, 3 reused)', fallback)
        self.assertIn('0 verified new fit commits', fallback)
        self.assertIn(self.data['engineering_preparation']['status'], fallback)
        self.assertNotIn('Last verified return: R52', fallback)
        self.assertNotIn('R55 engineering verified; owner command ready', fallback)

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
