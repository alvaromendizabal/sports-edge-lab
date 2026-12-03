"""Publication-boundary and denominator regressions for the V137 FBS board."""
from __future__ import annotations
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'examples/fbs_contracts/spread_totals'))
from build_v137_board import build, canonical, validate

DEST = ROOT / 'docs/fbs/spread-totals/v137'


class V137PublicDashboard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.status = json.loads((DEST / 'release-status.json').read_text())
        cls.data = json.loads((DEST / 'board.json').read_text())
        cls.graphics = json.loads((DEST / 'weekly-graphics.json').read_text())

    def test_full_manifest_and_distinct_metric_cohort(self):
        validate(self.status, self.data)
        self.assertEqual(len(self.data['games']), 902)
        self.assertEqual(sum(g['completed'] for g in self.data['games']), 891)
        self.assertEqual({r['metrics']['full_manifest_completed_games'] for r in self.data['objective_roles']}, {824})

    def test_publication_cannot_promote_held_winner(self):
        data = deepcopy(self.data)
        row = next(g for g in data['games'] if g['upcoming_winner_probability_held'])
        row['values']['win_probability'] = .85
        status = deepcopy(self.status)
        status['retained_snapshot']['public_data_sha256'] = hashlib.sha256(canonical(data)).hexdigest()
        with self.assertRaisesRegex(ValueError, 'held winner probability'):
            validate(status, data)

    def test_unqualified_spread_probabilities_never_leak(self):
        spread = [c for c in self.data['contracts'] if c['market'] == 'spread']
        self.assertTrue(spread)
        self.assertTrue(all(c['p_yes'] is None and c['p_no'] is None and c['side'] is None for c in spread))
        self.assertEqual(sum(c['primary'] and c['point_baseline_comparison_checked'] for c in spread), 9)
        totals = [c for c in self.data['contracts'] if c['market'] == 'total' and c['probability_qualified']]
        self.assertEqual(len(totals), 171)
        self.assertEqual(sum(c['primary'] for c in totals), 9)
        self.assertTrue(all(c['qualification_authority'] == 'qualified_probability' for c in totals))
        self.assertTrue(all(c['legacy_secondary_probability_flag'] is False for c in totals))

    def test_probability_fallbacks_retain_point_forecasts(self):
        for target in ['margin', 'total']:
            rows = [g for g in self.data['games'] if g['probability_fallback'][target]]
            self.assertEqual(len(rows), 281)
            self.assertTrue(all(g['completed'] for g in rows))
            self.assertTrue(all(g['values']['expected_home_minus_away_margin'] is not None and
                                g['values']['expected_combined_total'] is not None for g in rows))

    def test_schedule_labels_cover_every_retained_identity(self):
        rows = self.data['games']
        self.assertEqual(len(rows), 902)
        self.assertTrue(all(g['home_conference'] and g['away_conference'] and g['venue'] for g in rows))
        self.assertTrue(all(isinstance(g['neutral_site'], bool) and isinstance(g['conference_game'], bool) for g in rows))
        self.assertTrue(all(g['schedule_labels_are_reconstruction'] for g in rows))
        self.assertFalse(self.data['schedule_label_coverage']['forecasts_changed'])

    def test_graphics_cover_same_upcoming_games_and_values(self):
        weekly = json.loads((DEST / 'weekly-public-data.json').read_text())
        upcoming = {g['game_id']: g for g in self.data['games'] if not g['completed']}
        self.assertEqual({g['game_id'] for g in weekly['games']}, set(upcoming))
        for row in weekly['games']:
            game = upcoming[row['game_id']]
            self.assertEqual(round(game['values']['expected_home_minus_away_margin'], 2), row['home_margin'])
            self.assertEqual(round(game['values']['expected_combined_total'], 2), row['total'])
            self.assertIsNone(row['winner_probability'])
        individuals = [a for a in self.graphics['assets'] if a['kind'] == 'individual_game']
        self.assertEqual({g for a in individuals for g in a['game_ids']}, set(upcoming))
        for asset in self.graphics['assets']:
            for kind in ['png', 'svg']:
                path = DEST / asset[kind]
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), asset[kind + '_sha256'])

    def test_private_fields_and_campaign_claims_rejected(self):
        data = deepcopy(self.data)
        data['games'][0]['model_id'] = 'private-recipe'
        status = deepcopy(self.status)
        status['retained_snapshot']['public_data_sha256'] = hashlib.sha256(canonical(data)).hexdigest()
        with self.assertRaisesRegex(ValueError, 'private source fields'):
            validate(status, data)
        status = deepcopy(self.status)
        status['qualification']['full_campaign_acceptance_claimed'] = True
        with self.assertRaisesRegex(ValueError, 'full campaign acceptance'):
            validate(status, self.data)

    def test_rebuild_is_exact(self):
        science_path = DEST / 'science-summary.json'
        science = json.loads(science_path.read_text()) if science_path.exists() else None
        self.assertEqual((DEST / 'index.html').read_text(), build(self.status, self.data, self.graphics, science))


if __name__ == '__main__':
    unittest.main()
