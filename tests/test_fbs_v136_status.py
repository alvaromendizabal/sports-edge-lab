"""Public status, preserved science and unsupported-claim regressions."""
import base64
import copy
import gzip
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'examples/fbs_contracts/spread_totals'))
from build_v136_status_board import SAVED_SHA, build, canonical, validate


class V136StatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = ROOT / 'docs/fbs/spread-totals/v136'
        cls.saved = json.loads((ROOT / 'docs/fbs/spread-totals/v134/board.json').read_text())
        cls.status = json.loads((cls.folder / 'release-status.json').read_text())
        cls.page = (cls.folder / 'index.html').read_text()

    def test_embedded_all_game_data_remains_byte_exact_and_complete(self):
        embedded = re.search(r'<script id="public-data-gzip" type="application/octet-stream">([^<]+)</script>', self.page).group(1)
        raw = gzip.decompress(base64.b64decode(embedded))
        self.assertEqual(raw, canonical(self.saved))
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SAVED_SHA)
        self.assertEqual(len(json.loads(raw)['games']), 902)
        self.assertEqual(sum(not g['completed'] for g in self.saved['games']), 11)
        self.assertEqual(sum(g['current_week'] for g in self.saved['games']), 10)

    def test_local_qualification_cannot_claim_native_or_owner_results(self):
        for mutate in (
            lambda d: d['launch'].update(owner_run_observed=True),
            lambda d: d['launch'].update(new_owner_fits=25),
            lambda d: d['launch'].update(native_qualification='PASS'),
            lambda d: d['qualification'].update(fixtures_are_owner_research=True),
            lambda d: d['qualification'].update(production_occupancy_claimed=True),
        ):
            d = copy.deepcopy(self.status); mutate(d)
            with self.assertRaises(ValueError): validate(d, self.saved)

    def test_budgets_tracks_and_registered_columns_are_not_results(self):
        for mutate in (
            lambda d: d['campaign'].update(completed_research_jobs=522),
            lambda d: d['campaign'].update(budget_is_completed_work=True),
            lambda d: d['features'].update(registered_columns_are_selected_model_inputs=True),
            lambda d: d['tracks']['A'].update(selection_seasons=[2025, 2026]),
            lambda d: d['tracks']['B'].update(test_is_independent=True),
        ):
            d = copy.deepcopy(self.status); mutate(d)
            with self.assertRaises(ValueError): validate(d, self.saved)

    def test_coverage_and_held_forecasts_cannot_be_silently_upgraded(self):
        d = copy.deepcopy(self.status)
        d['source_status']['availability']['both_team_games'] = 902
        with self.assertRaisesRegex(ValueError, 'source coverage changed'): validate(d, self.saved)
        saved = copy.deepcopy(self.saved)
        game = next(g for g in saved['games'] if not g['completed'] and g['values'].get('point_winner_baseline'))
        game['values']['win_probability'] = .8
        with self.assertRaises(ValueError): validate(self.status, saved)
        self.assertIn('UCLA–Indiana identity gap', self.page)
        self.assertIn('zero weather and zero availability inputs', self.page)

    def test_deterministic_render_and_all_saved_board_views_remain(self):
        self.assertEqual(build(self.status, self.saved), self.page)
        for tab in ('games', 'spread', 'total', 'sources', 'evidence', 'cards'):
            self.assertIn('data-tab="' + tab + '"', self.page)
        self.assertIn('id="v136-readiness"', self.page)
        self.assertIn('Owner run pending', self.page)
        self.assertIn('December 2, 8:58 a.m. Pacific export', self.page)
        self.assertIn('Saved snapshot execution history', self.page)
        self.assertIn('V136 status publication:', self.page)
        self.assertIn('hosted publication requires its own verified deployment receipt', self.page)
        self.assertNotIn('Deployment: ${location.origin', self.page)
        self.assertNotIn('%%PUBLIC_', self.page)

    def test_public_status_rejects_private_source_fields_and_paths(self):
        for item in ({'owner_relative_path': 'private'}, {'label': '/home/private/owner.pyz'},
                {'label': 's3://private-owner/artifact'}):
            d = copy.deepcopy(self.status); d['evidence'].append(item)
            with self.assertRaisesRegex(ValueError, 'private'): validate(d, self.saved)
        png = (self.folder / 'release-status.png').read_bytes()
        self.assertEqual(png[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(struct.unpack('>II', png[16:24]), (1290, 2796))


if __name__ == '__main__': unittest.main(verbosity=2)
