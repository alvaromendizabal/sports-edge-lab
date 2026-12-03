"""Invented source receipts exercise public projection boundaries."""
from copy import deepcopy
import unittest

from examples.ncaa_review.build_observed_owner_inventory import normalized_observations,unresolved_inventory


def source_fixture():
    row={'league':'ncaam','event_id':'ncaam:espn:event:999','native_event_id':'999','native_event_uid':'s:40~l:41~e:999',
         'season_end_year':2027,'home_team':'Invented Home','away_team':'Invented Away','home_score':70,'home_points':70,'away_score':60,'away_points':60,
         'event_time':'2026-12-01T20:00:00Z','event_time_utc':'2026-12-01T20:00:00Z','observed_at_utc':'2026-12-02T20:00:00Z',
         'time_precision':'exact','time_valid_reported':True,'source_sha256':'1'*64,'source_bytes':1234,
         'source_raw_reference':{'sha256':'1'*64,'bytes':1234,'full_readback_verified':True},
         'monitoring_only':True,'may_enter_fitting_feature_selection_or_promotion':False,'is_model_forecast_or_executable_quote':False,
         'status':'completed','completed':True,'completed_reported':True,'predicted_home_score':82,'private_path':'/home/invented/private'}
    return {'league':'ncaam','full_universe_verified':False,'games':[row],'official_games':[],'reconciliation':[]},{'league':'ncaam','frozen_feature_issue':'2026-12-03T20:00:00Z','acquisition':{'games':1}}


def official_fixture():
    return {'league':'ncaam','official_event_id':'ncaam:ncaa:contest:123','home_full_name':'Invented Home','away_full_name':'Invented Away',
            'event_time':None,'observed_at':'2026-12-02T20:00:00Z','status':'scheduled','query_date':'2026-12-01','time_precision':'unknown',
            'source_raw_reference':{'sha256':'2'*64,'bytes':500,'full_readback_verified':True}}


class ObservedInventoryTests(unittest.TestCase):
    def test_projection_allows_source_fields_and_excludes_model_outputs_and_private_paths(self):
        manifest,coverage=source_fixture();original=deepcopy(manifest)
        rows=normalized_observations(manifest,coverage,'ncaam')
        self.assertEqual(rows[0]['event_id'],'999');self.assertEqual(rows[0]['home_score'],70)
        self.assertNotIn('predicted_home_score',rows[0]);self.assertNotIn('private_path',rows[0]);self.assertEqual(manifest,original)

    def test_wrong_owner_hash_clock_and_monitoring_flags_are_rejected(self):
        for patch in ({'league':'ncaaw'},{'source_sha256':'3'*64},{'observed_at_utc':'2026-12-04T20:00:00Z'},
                      {'monitoring_only':False},{'may_enter_fitting_feature_selection_or_promotion':True}):
            with self.subTest(patch=patch):
                manifest,coverage=source_fixture();manifest['games'][0].update(patch)
                with self.assertRaises(ValueError):normalized_observations(manifest,coverage,'ncaam')

    def test_unknown_completion_status_is_retained_without_a_completed_grade(self):
        manifest,coverage=source_fixture();manifest['games'][0].update(status='source_status_unqualified',completed=False,completed_reported=False)
        row=normalized_observations(manifest,coverage,'ncaam')[0]
        self.assertFalse(row['completed_reported']);self.assertEqual(row['status'],'source_status_unqualified')

    def test_unknown_official_clock_stays_null_outside_distinct_game_counts(self):
        manifest,_=source_fixture();manifest['official_games']=[official_fixture()]
        rows,matches=unresolved_inventory(manifest,'ncaam')
        self.assertEqual(matches,{});self.assertIsNone(rows[0]['event_time']);self.assertIsNone(rows[0]['event_time_pacific'])
        self.assertTrue(rows[0]['possible_cross_source_duplicate']);self.assertTrue(rows[0]['not_additional_distinct_game']);self.assertFalse(rows[0]['forecasts_available'])

    def test_only_matching_owner_membership_and_exact_clock_remove_an_official_record(self):
        manifest,_=source_fixture();official=official_fixture();official['event_time']=manifest['games'][0]['event_time'];manifest['official_games']=[official]
        alias={'league':'ncaam','kind':'matched','official_event_id':official['official_event_id'],'event_id':manifest['games'][0]['event_id'],'event_time':official['event_time']}
        manifest['reconciliation']=[alias]
        rows,matches=unresolved_inventory(manifest,'ncaam');self.assertEqual(rows,[]);self.assertEqual(len(matches),1)
        for patch in ({'league':'ncaaw'},{'event_id':'ncaam:espn:event:888'},{'event_time':'2026-12-01T21:00:00Z'}):
            with self.subTest(patch=patch):
                altered=deepcopy(manifest);altered['reconciliation'][0].update(patch)
                with self.assertRaises(ValueError):unresolved_inventory(altered,'ncaam')


if __name__=='__main__':unittest.main(verbosity=2)
