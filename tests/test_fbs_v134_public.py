"""Publication and evidence checks for the dated FBS V134 display projection."""
import base64
from collections import defaultdict
from copy import deepcopy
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
from build_v134_board import build, canonical, validate


class V134PublicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = ROOT / 'docs/fbs/spread-totals/v134'
        cls.data = json.loads((cls.folder / 'board.json').read_text())

    def reject(self, change, message):
        data = deepcopy(self.data)
        change(data)
        with self.assertRaisesRegex(ValueError, message):
            validate(data)

    def test_full_manifest_and_missing_identity_are_visible(self):
        validate(self.data)
        p = self.data['population']
        self.assertEqual((p['all_games'], p['completed'], p['upcoming'], p['current_week']), (902, 891, 11, 10))
        self.assertEqual((p['margin_forecasts'], p['total_forecasts']), (901, 901))
        gap = next(g for g in self.data['games'] if g['game_id'] == '401869534')
        self.assertEqual((gap['away'], gap['home']), ('UCLA', 'Indiana'))
        self.assertIsNone(gap['values']['expected_home_minus_away_margin'])
        self.assertIsNone(gap['values']['expected_combined_total'])
        self.assertTrue(gap['missing_inputs'])
        self.reject(lambda d: d['games'].pop(), 'full manifest')

    def test_held_current_winner_cannot_be_reintroduced(self):
        held = [g for g in self.data['games'] if not g['completed'] and
                'CURRENT_WINNER_FROM_HELD_MARGIN_MODEL_WITHHELD' in g['missing_inputs']]
        self.assertEqual(len(held), 10)
        self.assertTrue(all(g['values']['predicted_winner'] is None and g['values']['win_probability'] is None for g in held))
        def corrupt(data):
            game = next(g for g in data['games'] if g['game_id'] == held[0]['game_id'])
            game['values'].update(predicted_winner=game['home'], win_probability=.9, home_win_probability=.9)
            data['population']['winner_forecasts'] += 1
        self.reject(corrupt, 'held current winner')

    def test_point_winner_baseline_has_no_invented_probability(self):
        current = [g for g in self.data['games'] if not g['completed'] and g['values'].get('point_winner_baseline')]
        self.assertEqual(len(current), 10)
        self.assertTrue(all(g['values'].get('predicted_winner') is None for g in current))
        self.reject(lambda d: next(g for g in d['games'] if g['game_id'] == current[0]['game_id'])['values'].update(
            point_winner_baseline_probability=.75), 'no invented probability')

    def test_private_recipes_payloads_and_locations_are_rejected(self):
        self.reject(lambda d: d['models'][0].update(feature_names=['private']), 'private field')
        self.reject(lambda d: d['provenance'].append('s3://private-owner/path'), 'private text')
        self.reject(lambda d: d['games'][0].update(raw_payload={'licensed': True}), 'private field')

    def test_all_native_alternatives_and_no_push_selection(self):
        c = self.data['contract_coverage']
        self.assertEqual((c['observed'], c['qualified'], c['unbound']), (711, 171, 266))
        self.assertEqual(len(self.data['contracts']), 711)
        self.assertEqual(sum(x['primary'] for x in self.data['contracts']), 18)
        self.assertFalse(c['historical_contract_accuracy_claimed'])
        self.reject(lambda d: d['contracts'][0].update(side='PUSH'), 'binary native side')
        self.reject(lambda d: d['contracts'][0]['settlement'].update(half_credit=True), 'half-credit')
        self.reject(lambda d: d['contracts'][0].update(side_probability=.91), 'unqualified forecast')

    def test_strict_and_inclusive_point_boundaries(self):
        data = deepcopy(self.data)
        c = next(c for c in data['contracts'] if c.get('point_baseline_side') and not c['probability_qualified'])
        c['strike'] = str(c['point_baseline_value'])
        c.update(operator='GT', equality_settles='NO', point_baseline_side='NO')
        validate(data)
        c['point_baseline_side'] = 'YES'
        with self.assertRaisesRegex(ValueError, 'point baseline exact predicate'):
            validate(data)
        c.update(operator='GE', equality_settles='YES', point_baseline_side='YES')
        validate(data)
        c['equality_settles'] = 'NO'
        with self.assertRaisesRegex(ValueError, 'exact native equality'):
            validate(data)

    def test_probability_complements_and_strike_monotonicity(self):
        data = deepcopy(self.data)
        c = next(c for c in data['contracts'] if c['probability_qualified'])
        c['p_no'] = c['p_yes']
        with self.assertRaisesRegex(ValueError, 'YES/NO complement'):
            validate(data)
        data = deepcopy(self.data)
        groups = defaultdict(list)
        for c in data['contracts']:
            if c['probability_qualified']:
                groups[(c['game_id'], c['market'], c['yes_team_side'], c['operator'], c['model'])].append(c)
        group = next(rows for rows in groups.values() if len({c['strike'] for c in rows}) > 1)
        a, b = sorted(group, key=lambda c: float(c['strike']))[:2]
        a.update(p_yes=.01, p_no=.99, side='NO', side_probability=.99)
        b.update(p_yes=.99, p_no=.01, side='YES', side_probability=.99)
        with self.assertRaisesRegex(ValueError, 'strike monotonicity'):
            validate(data)

    def test_unbound_accounting_does_not_promote_native_contracts(self):
        report = {**self.data['contract_coverage']['unbound_breakdown'],
                  'fixtures': self.data['contract_coverage']['unbound_fixtures']}
        self.assertEqual((report['unbound_records'], report['outside_current_manifest_records'],
            report['current_fixture_ordered_binding_unresolved_records']), (266, 216, 50))
        self.assertEqual((report['outside_current_manifest_fixtures'],
            report['current_fixture_ordered_binding_unresolved_games']), (9, 1))
        aliases = {a for row in report['fixtures'] for a in row['contract_aliases']}
        unbound = [c for c in self.data['contracts'] if c['game_id'] is None]
        self.assertEqual(aliases, {c['alias'] for c in unbound})
        self.assertTrue(all(c['side'] is None and not c['probability_qualified'] for c in unbound))
        self.assertFalse(report['native_binding_changed'])
        self.assertEqual(report['unavailable_rows_promoted_to_eligible'], 0)

    def test_later_report_does_not_replace_unexported_per_game_outputs(self):
        replay = self.data['execution']['cached_replay']
        self.assertEqual(replay['status'], 'NEWER_CACHED_BOARD_WRITTEN; DISPLAY_EXPORT_NOT_YET_VERIFIED')
        self.assertEqual(replay['qualified_contract_probabilities'], 445)
        self.assertEqual(self.data['contract_coverage']['qualified'], 171)
        self.assertEqual((replay['new_fits'], replay['new_prediction_inferences']), (0, 0))
        self.assertGreater(replay['rendered_at'], self.data['snapshot']['as_of'])

    def test_later_weather_is_not_a_fitted_feature_claim(self):
        w = self.data['weather_coverage']
        self.assertEqual((w['any_forecast_or_advisory_games'], w['upcoming_manifest']), (11, 11))
        self.assertEqual((w['qualified_mos_games'], w['mex_only_games'], w['nbx_only_games']), (4, 6, 1))
        self.assertFalse(w['advisories_used_by_fitted_model'])
        self.assertTrue(all(m['feature_counts']['weather_forecast_feature_count'] == 0 for m in self.data['models']))
        self.assertTrue(all(m['feature_counts']['availability_registered_feature_count'] == 0 for m in self.data['models']))
        self.assertGreater(w['nbx_information_as_of'], self.data['snapshot']['as_of'])
        r = w['historical_status_reconciliation']
        self.assertEqual(r['total_source_games'], r['completed'] + r['current_season_upcoming'] + r['canceled_prior_season'])
        self.assertFalse(r['native_immutable_row_changed'])
        self.assertFalse(r['native_kalshi_settlement_inferred'])
        self.reject(lambda d: d['weather_coverage'].update(any_forecast_or_advisory_games=10), 'weather forecast/advisory')

    def test_saved_metrics_keep_original_cohort_and_exposure(self):
        self.assertEqual(self.data['selection']['selection_metric_cohort_as_of'], '2026-11-26T22:13:36.446763Z')
        self.assertEqual({r['manifest']['full_denominator'] for r in self.data['selection']['targets'].values()}, {824})
        self.assertEqual({r['metrics']['settled_games'] for r in self.data['objective_roles'] if r['target'] == 'margin'}, {601})
        self.assertEqual({r['metrics']['settled_games'] for r in self.data['objective_roles'] if r['target'] == 'total'}, {610})
        self.reject(lambda d: d['selection'].update({'2026_is_pristine_test': True}), 'exposed selection')
        self.reject(lambda d: d['execution'].update(new_v134_owner_fits=280), 'new V134 fitted result')
        self.reject(lambda d: d['contracts'][0].update(executable=True), 'unsupported current execution')

    def test_cards_cover_all_upcoming_and_match_bytes(self):
        cards = self.data['graphics']
        self.assertEqual({c['game_id'] for c in cards}, {g['game_id'] for g in self.data['games'] if not g['completed']})
        self.assertEqual(len(cards), 11)
        science_hash = hashlib.sha256(canonical({**self.data, 'graphics': []})).hexdigest()
        for card in cards:
            raw = (self.folder / card['file']).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), card['sha256'])
            self.assertEqual(len(raw), card['bytes'])
            self.assertEqual(struct.unpack('>II', raw[16:24]), (1290, 2796))
            self.assertEqual(card['public_science_sha256'], science_hash)
            self.assertLess(card['last_content_y'], 2710)
            self.assertFalse(card['new_forecast'])

    def test_exact_compressed_page_roundtrip(self):
        page = build(self.data)
        self.assertEqual(page, (self.folder / 'index.html').read_text())
        encoded = re.search(r'<script id="public-data-gzip" type="application/octet-stream">([^<]+)</script>', page).group(1)
        self.assertEqual(gzip.decompress(base64.b64decode(encoded)), canonical(self.data))
        self.assertIn(hashlib.sha256(canonical(self.data)).hexdigest(), page)
        self.assertIn('Point-baseline choices', page)
        self.assertIn('Historical status accounting', page)


if __name__ == '__main__':
    unittest.main()
