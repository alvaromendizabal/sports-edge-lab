"""Keep engineering progress separate from launch readiness and owner science."""
from pathlib import Path
import copy
import json
import unittest

from update_pending_preparation import STATE, validate_observed_prepare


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

    def test_published_progress_has_no_prepare_pass_receipt_or_ready_command(self):
        root = Path(__file__).resolve().parents[2] / 'docs/ncaa'
        data = json.loads((root / 'spread_totals_latest.json').read_text())
        prep = data['engineering_preparation']
        self.assertEqual(prep['status'], STATE)
        self.assertEqual(prep['engineering_cases_verified'], 773)
        self.assertEqual(prep['native_qualification_status'], 'PASS')
        self.assertIsNone(prep['actual_prepare_only_receipt'])
        self.assertFalse(prep['owner_command_available'])
        self.assertFalse(prep['main_owner_run_launched_by_this_preparation'])
        self.assertFalse(prep['observed_prepare_check']['authenticated_completion_receipt_available'])
        self.assertIsNone(prep['observed_prepare_check']['cause'])
        self.assertEqual(data['owner_return']['release'], 'B063R56')
        self.assertEqual(data['latest_observed_attempt']['release'], 'B063R57')
        cards = json.loads((root / 'jmac_latest.json').read_text())
        self.assertEqual(cards['source_projection']['release_label'], 'R58 · launch check incomplete')
        self.assertEqual(cards['source_projection']['capture_completed_at'], '2026-12-01T00:32:22.094621Z')
        self.assertEqual(cards['new_forecasts_created'], 0)


if __name__ == '__main__':
    unittest.main()
