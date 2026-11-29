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
        games = [g for g in self.data['games'] if '2026-11-23' <= local_day(g['event_time']) <= '2026-11-29']
        self.assertEqual(len(games), 735)
        self.assertEqual(sum(g['league'] == 'ncaam' for g in games), 363)
        self.assertEqual(sum(g['league'] == 'ncaaw' for g in games), 372)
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
        self.assertEqual(r['release'], 'B063R54')
        self.assertEqual(r['sha256'], 'a0679de2401c288dc2f08556cd82f6900b368ce3f357667055bda0f0726db766')
        self.assertEqual(r['new_owner_fits'], 0)
        self.assertEqual(r['previously_completed_stages_reused'], 0)
        self.assertEqual(r['new_science_stages_completed'], 0)
        self.assertEqual(r['science_stages_completed'], 0)
        self.assertEqual(r['science_stages_registered'], 21)
        self.assertEqual(r['failure']['message'], 'B083_NEWEST_ARRAY_CONTEXT:native_contract_observations')
        self.assertEqual(r['independent_payloads_verified'], 344)
        self.assertEqual(self.data['previous_verified_return']['sha256'], '069e0bbdfbf1b06d6ab2bb16201dab20be117137912d3ae8bc94edea430a7936')
        self.assertEqual(r['started_at'], '2026-11-29T05:07:47.947121+00:00')
        self.assertEqual(r['completed_at'], '2026-11-29T05:16:08.415469+00:00')
        self.assertEqual(r['observer_terminal_at'], '2026-11-29T05:16:10.319312+00:00')
        self.assertEqual(r['owner_exit_code'], 2)
        self.assertLess(r['elapsed_seconds'], 9 * 60)
        self.assertEqual(r['run_id'], '20261129T050743Z_d33f4a5e')
        self.assertIsNone(r['historical_distinct_fit_count'])
        self.assertTrue(all(value == 0 for value in r['other_fit_types'].values()))
        self.assertEqual(r['other_fit_types_scope'], 'VERIFIED_COMMITTED_WORK_ONLY')
        self.assertTrue(r['typed_fit_ledger']['committed_count_tracking_complete'])
        self.assertEqual(r['typed_fit_ledger']['verified_committed_contracts'], 0)
        self.assertEqual(r['typed_fit_ledger']['sha256'], '2cf61dcc0da9ddbcc4cb994d9e9f47cbd6cceccfff4bd3582fc6aca45014b79d')
        self.assertEqual(r['typed_fit_ledger']['uncommitted_estimation'], 'UNKNOWN_NOT_ASSERTED_ZERO')
        self.assertEqual(r['typed_fit_ledger']['unconfirmed_or_uncommitted_estimation'], 'UNKNOWN_NOT_ASSERTED_ZERO')
        self.assertIn('unknown', r['fit_count_public_note'])
        self.assertEqual(r['new_owner_fit_display_label'], 'verified new fit commits')
        self.assertIn('PRIOR_VALID_WORK_REMAINS_PRESERVED', r['stage_count_scope'])
        self.assertTrue(self.data['engineering_preparation']['prior_verified_preparation']['historical_preparation_snapshot'])
        prep = self.data['engineering_preparation']
        self.assertEqual(prep['source_sha256'], '96852d1259551aea785b9f6543e6e7b8a098ecc0e8fcc9f0c3213d55de02a096')
        self.assertEqual(prep['engineering_cases_verified'], 500)
        self.assertEqual(prep['final_launch_prepare_status'], 'PASS')
        self.assertEqual(prep['final_launch_prepare_report_sha256'], '3108d26c4c55d7490fb98311de74a3b10d37e24b496c251080c70ec48e93f17a')
        self.assertTrue(prep['qualified_owner_command_available'])
        self.assertFalse(prep['main_owner_run_launched_by_this_preparation'])
        self.assertEqual(prep['new_scientific_fits_by_this_preparation'], 0)
        self.assertTrue(prep['final_launch_prepare']['resources_closed'])

    def test_accessible_fallback_uses_current_verified_status(self):
        fallback = re.search(r'<noscript>(.*?)</noscript>', self.html, re.S).group(1)
        self.assertIn('Latest verified return: R54, failed partial work preserved.', fallback)
        self.assertIn('0 of 21 workflow stages completed (0 new, 0 reused)', fallback)
        self.assertIn('0 verified new fit commits', fallback)
        self.assertIn(self.data['engineering_preparation']['status'], fallback)
        self.assertNotIn('Last verified return: R52', fallback)
        self.assertNotIn('R54 engineering verified; owner launch pending', fallback)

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
