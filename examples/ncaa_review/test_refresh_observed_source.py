"""Invented identity, clock and preservation tests for public source refresh."""
from copy import deepcopy
import unittest

from examples.ncaa_review.refresh_observed_source import refresh_observed_source, TBD_MISSING


def row(eid='1', league='ncaam', *, completed=False):
    return {'league': league, 'event_id': eid, 'native_event_uid': f"s:40~l:{'41' if league=='ncaam' else '54'}~e:{eid}",
            'season_end_year': 2027, 'home_team': 'Invented Home', 'away_team': 'Invented Away',
            'event_time_utc': '2026-12-01T12:00:00Z', 'observed_at_utc': '2026-12-01T19:00:00Z',
            'source_sha256': 'a' * 64, 'monitoring_only': True,
            'may_enter_fitting_feature_selection_or_promotion': False,
            'is_model_forecast_or_executable_quote': False, 'status': 'completed' if completed else 'scheduled',
            'completed_reported': completed, **({'home_score': 80, 'away_score': 70} if completed else {})}


def previous():
    return {'games': [{'league': 'ncaam', 'event_id': 'ncaam:espn:event:1', 'season_end_year': 2027,
                      'home_team': 'TBD', 'away_team': 'Invented Away', 'source_observed_at': '2026-11-30T19:00:00Z',
                      'event_time': '2026-12-01T12:00:00Z', 'completed': False, 'source_status': 'scheduled',
                      'missing_inputs': [TBD_MISSING], 'winner': None, 'predictions': [], 'kalshi_positions': [],
                      'preferred_spread': None, 'preferred_total': None}],
            'asof_utc': '2026-11-30T20:00:00Z', 'rankings': {'ncaam': {'spread': [], 'total': [], 'net_return': []}},
            'week': {'start_utc': '2026-11-30T08:00:00Z', 'end_utc': '2026-12-07T08:00:00Z'},
            'coverage': [{'league': 'ncaam', 'season_end_year': 2027, 'winner_settled': 0}]}


def summary(n):
    return {'new_target_fits': 0, 'new_calibrations': 0, 'paid_requests': 0, 'model_cache_modified': False,
            'complete_official_denominator': False, 'unique_games': n, 'latest_source_capture': '2026-12-01T19:00:00Z'}


class ObservedSourceRefresh(unittest.TestCase):
    def test_new_result_named_opponent_and_history_do_not_create_forecasts(self):
        before = previous(); saved = deepcopy(before)
        after, proof = refresh_observed_source(before, {'rows': [row(completed=True)]}, summary(1))
        self.assertEqual(before, saved)
        self.assertEqual(after['asof_utc'], before['asof_utc'])
        self.assertIsNone(after['games'][0]['winner'])
        self.assertEqual(after['completed_games'], 1)
        self.assertEqual(after['games'][0]['actual_outcomes'], {'margin': 10, 'total': 150, 'win': 1})
        self.assertNotIn(TBD_MISSING, after['games'][0]['missing_inputs'])
        self.assertEqual(proof['previous_observations'][0]['previous_observation']['home_team'], 'TBD')
        self.assertEqual(proof['counts']['prior_tbd_now_named'], 1)

    def test_same_native_id_in_other_league_is_distinct_and_absent_prior_survives(self):
        after, proof = refresh_observed_source(previous(), {'rows': [row(league='ncaaw')]}, summary(1))
        self.assertEqual(after['known_games'], 2)
        self.assertEqual(len(proof['retained_absent_games']), 1)
        self.assertEqual({c['league'] for c in after['games']}, {'ncaam', 'ncaaw'})

    def test_older_capture_cannot_replace_newer_saved_observation(self):
        old = row(); old['observed_at_utc'] = '2026-11-29T19:00:00Z'
        after, _ = refresh_observed_source(previous(), {'rows': [old]}, summary(1))
        self.assertEqual(after['games'][0]['home_team'], 'TBD')

    def test_actual_tbd_display_does_not_invent_team_identity_or_forecasts(self):
        tbd = row('2'); tbd.update(home_team='TBD', away_team='TBD', display_only_reason='SOURCE_TEAM_ID_UNQUALIFIED')
        after, proof = refresh_observed_source(previous(), {'rows': []}, summary(0), [tbd])
        card = next(c for c in after['games'] if c['event_id'].endswith(':2'))
        self.assertEqual(card['home_team'], 'TBD')
        self.assertNotIn('home_team_id', card)
        self.assertFalse(card['manifest_member'])
        self.assertIsNone(card['winner'])
        self.assertEqual(proof['display_only_current_observations'], 1)

    def test_saved_forecast_contract_ranking_values_are_not_recomputed(self):
        before = previous()
        before['games'][0]['winner'] = {'team': 'Invented Away', 'side_probability': 0.63, 'correct': None}
        before['games'][0]['kalshi_positions'] = [{'contract_id': 'invented', 'selected_side': 'NO', 'probability': 0.6}]
        saved = deepcopy(before)
        after, proof = refresh_observed_source(before, {'rows': [row(completed=True)]}, summary(1))
        for key in ('winner', 'kalshi_positions'):
            self.assertEqual(after['games'][0][key], saved['games'][0][key])
        self.assertEqual(after['rankings'], saved['rankings'])
        self.assertTrue(proof['forecast_contract_ranking_values_unchanged'])

    def test_conflicting_identity_and_invalid_final_score_are_rejected(self):
        bad = row(); bad['native_event_uid'] = 's:40~l:54~e:1'
        with self.assertRaises(ValueError): refresh_observed_source(previous(), {'rows': [bad]}, summary(1))
        with self.assertRaises(ValueError): refresh_observed_source(previous(), {'rows': [row(), row()]}, summary(2))
        tied = row(completed=True); tied['away_score'] = 80
        with self.assertRaises(ValueError): refresh_observed_source(previous(), {'rows': [tied]}, summary(1))


if __name__ == '__main__':
    unittest.main()
