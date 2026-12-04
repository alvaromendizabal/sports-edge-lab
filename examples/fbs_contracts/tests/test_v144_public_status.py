"""Verify the public denominator, pregame timing, exact settlement and recovery arithmetic."""
from collections import Counter
import csv
from datetime import datetime, timedelta
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]
RELEASE = ROOT / 'docs/fbs/spread-totals/v144'

def time(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))

class V144Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = json.loads((RELEASE/'release-status.json').read_text())
        with (RELEASE/'settled-primaries.csv').open() as f:
            cls.rows = list(csv.DictReader(f))

    def test_all_evaluated_contracts_precede_kickoff_and_match_final_score(self):
        native = self.report['native_pregame_cohort']
        self.assertEqual(len({r['ticker'] for r in self.rows}), native['observed_final_settlements'])
        self.assertEqual(len(self.rows), native['observed_final_settlements'])
        cells = Counter((r['game'],r['market']) for r in self.rows)
        game_ids = {r['game'] for r in self.rows}
        self.assertEqual(len(game_ids), native['qualifying_games'])
        self.assertEqual(cells, Counter((g,k) for g in game_ids for k in ('spread','total')))
        for r in self.rows:
            with self.subTest(contract=r['ticker']):
                kick = time(r['kickoff'])
                self.assertLess(time(native['server_merge_utc']), kick)
                self.assertLess(time(r['forecast_at']), kick)
                self.assertLessEqual(time(r['market_seen']), kick-timedelta(minutes=60))
                self.assertGreaterEqual(time(r['settled_at']), kick)
                self.assertEqual(r['operator'],'GT')
                h,a = int(r['home_score']),int(r['away_score'])
                value = {'home':h-a, 'away':a-h, 'combined':h+a}[r['yes_orientation']]
                self.assertEqual(r['official_outcome'], 'YES' if value>float(r['strike']) else 'NO')
                self.assertEqual(r['correct']=='True', r['archived_side']==r['official_outcome'])
        for k in ('spread','total'):
            self.assertEqual(sum(r['market']==k and r['correct']=='True' for r in self.rows), native[k+'_correct'])
        self.assertEqual(len(game_ids)+native['missing_games'], self.report['forecast_scope']['completed'])

    def test_actuals_coverage_and_registered_plans(self):
        s=self.report
        self.assertEqual(sum(s['preparation'].values()),0)
        self.assertEqual(s['native_checks']['passed'],s['native_checks']['total'])
        reuse=s['reuse']
        self.assertEqual(reuse['models_recovered_after_interruption']+reuse['new_after_resume'],reuse['total'])
        self.assertEqual(reuse['refits_for_changed_quotes'],0)
        self.assertTrue(reuse['canonical_policy_unchanged_when_2026_grades_changed'])
        f=s['forecast_scope']
        self.assertEqual(f['named_upcoming']+f['unassigned']+f['fcs_only'],f['schedule_observations'])
        self.assertEqual(f['both_availability']+f['remaining_availability'],f['current_week'])
        updated=s['current_availability_update']
        self.assertGreater(time(updated['observed_utc']), time(s['current_capture']['utc']))
        self.assertEqual(updated['games_with_both_reports']+updated['remaining'], f['current_week'])
        m=s['current_capture']
        self.assertEqual(m['winner']+m['spread']+m['total'], m['distinct_tickers'])
        p=s['prior_issue']
        self.assertEqual(p['graded']+p['pending'], p['total'])
        self.assertLessEqual(p['winner_correct'],p['graded'])
        c=s['scientific_campaign']
        self.assertNotIn(c['canonical_test_year'],c['canonical_validation_years'])
        self.assertFalse(c['canonical_2026_selection'])
        self.assertEqual(c['production_champion_promotions'],0)

if __name__ == '__main__':
    unittest.main()
