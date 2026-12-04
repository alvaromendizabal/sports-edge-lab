"""Keep engineering progress separate from launch readiness and owner science."""
from pathlib import Path
import copy
import json
import unittest

from update_pending_preparation import STATE, validate_observed_prepare
from update_verified_capture import STATE as QUALIFIED_STATE


class PendingPreparation(unittest.TestCase):
    def test_observed_failure_cannot_be_upgraded_to_ready_or_an_explained_failure(self):
        evidence = {'status': STATE, 'owner_command_available': False,
            'main_owner_runs_launched': 0, 'new_scientific_fits': 0,
            'reviewed_at': '2026-12-01T07:49:55Z',
            'observed_prepare_check': {'status': 'STAGE_FAILED_OR_DEFERRED_NO_AUTOMATIC_RETRY',
                'exit_code': 1, 'authenticated_completion_receipt_available': False,
                'cause': None, 'owner_launched': False, 'wall_seconds': 50.67939295100223}}
        self.assertEqual(validate_observed_prepare(evidence), evidence['observed_prepare_check'])
        for field, value in [('owner_command_available', True), ('status', 'PREPARED_FOR_OWNER_LAUNCH'),
                             ('main_owner_runs_launched', 1), ('new_scientific_fits', 1)]:
            altered = copy.deepcopy(evidence); altered[field] = value
            with self.assertRaises(ValueError):
                validate_observed_prepare(altered)
        for field, value in [('authenticated_completion_receipt_available', True),
                             ('cause', 'Invented failure explanation'), ('owner_launched', True)]:
            altered = copy.deepcopy(evidence); altered['observed_prepare_check'][field] = value
            with self.assertRaises(ValueError):
                validate_observed_prepare(altered)

    def test_verified_preparation_preserves_prior_failure_without_claiming_owner_science(self):
        root = Path(__file__).resolve().parents[2] / 'docs/ncaa'
        data = json.loads((root / 'spread_totals_latest.json').read_text())
        prep = data['engineering_preparation']
        self.assertEqual(prep['status'], QUALIFIED_STATE)
        self.assertEqual(prep['engineering_cases_verified'], 773)
        self.assertEqual(prep['native_qualification_status'], 'PASS')
        self.assertEqual(prep['actual_prepare_only_receipt']['sha256'], 'ac2a75d1bd8af99ccd46143ff3f809389a1b0dfd65fb8c872ef0f82cfc41b6ef')
        self.assertFalse(prep['owner_command_available'])
        self.assertFalse(prep['main_owner_run_launched_by_this_preparation'])
        self.assertTrue(prep['observed_prepare_check']['authenticated_completion_receipt_available'])
        self.assertEqual(prep['observed_prepare_check']['attempt'], 6)
        self.assertEqual(prep['observed_prepare_check']['exit_code'], 0)
        self.assertEqual(prep['observed_prepare_check']['new_scientific_fits'], 0)
        self.assertFalse(prep['observed_prepare_check']['production_worker_occupancy_certified'])
        prior = prep['prior_observed_prepare_checks'][-1]
        self.assertFalse(prior['authenticated_completion_receipt_available'])
        self.assertIsNone(prior['cause'])
        self.assertEqual(data['owner_return']['release'], 'B063R56')
        self.assertEqual(data['latest_observed_attempt']['release'], 'B063R57')
        cards = json.loads((root / 'share_cards_latest.json').read_text())
        self.assertEqual(cards['source_projection']['release_label'], 'R58 · launch preparation verified')
        self.assertEqual(cards['source_projection']['capture_completed_at'], '2026-12-01T19:15:30.818881Z')
        self.assertEqual(cards['new_forecasts_created'], 0)


if __name__ == '__main__':
    unittest.main()
