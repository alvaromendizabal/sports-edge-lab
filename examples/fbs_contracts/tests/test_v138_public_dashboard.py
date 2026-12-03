"""Public evidence guards, lossless delivery, and complete weekly game joins."""
from __future__ import annotations
import base64
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'examples/fbs_contracts/spread_totals'))
from build_v138_board import build, canonical, payload_bytes, read_json, validate

DEST=ROOT/'docs/fbs/spread-totals/v138'


class V138PublicDashboard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.status=read_json(DEST/'release-status.json');cls.data=read_json(DEST/'board.json.gz')
        cls.science=read_json(DEST/'science-summary.json');cls.graphics=read_json(DEST/'weekly-graphics.json')

    def repin(self,data):
        status=deepcopy(self.status);status['retained_snapshot']['public_data_sha256']=hashlib.sha256(canonical(data)).hexdigest();return status

    def test_full_manifest_retains_separate_metric_cohort(self):
        validate(self.status,self.data,self.science,self.graphics)
        self.assertEqual(len(self.data['games']),902)
        self.assertEqual(sum(g['completed'] for g in self.data['games']),891)
        self.assertEqual({r['metrics']['full_manifest_completed_games'] for r in self.data['objective_roles']},{824})

    def test_qualification_is_thirteen_fresh_plus_one_prior(self):
        q=self.status['qualification'];self.assertEqual(q['exact_sealed_passes'],13)
        self.assertEqual(q['reused_source_equivalent_preparation_passes'],1)
        self.assertEqual(q['preparation_retry_status'],'BLOCKED_AT_INITIAL_RESOURCE_ADMISSION')
        self.assertFalse(q['free_resources_currently_certified'])
        self.assertFalse(q['production_180_second_75_percent_occupancy_pass_claimed'])
        status=deepcopy(self.status);status['qualification']['exact_sealed_passes']=14
        with self.assertRaisesRegex(ValueError,'qualification counts'):validate(status,self.data)

    def test_fixture_fits_never_become_owner_results(self):
        self.assertFalse(self.status['release']['owner_research_launched'])
        self.assertEqual(self.status['release']['new_owner_base_fits'],0)
        self.assertTrue(self.status['qualification']['fixture']['synthetic_fixture_only'])
        status=deepcopy(self.status);status['release']['new_owner_base_fits']=48
        with self.assertRaisesRegex(ValueError,'unexecuted owner research'):validate(status,self.data)

    def test_held_winner_cannot_be_promoted(self):
        data=deepcopy(self.data);row=next(g for g in data['games'] if g['upcoming_winner_probability_held'])
        row['values']['win_probability']=.85
        with self.assertRaisesRegex(ValueError,'held winner probability'):validate(self.repin(data),data)

    def test_all_native_alternatives_retain_final_qualification_authority(self):
        contracts=self.data['contracts'];self.assertEqual(len(contracts),711)
        spread=[c for c in contracts if c['market']=='spread']
        self.assertTrue(all(c['p_yes'] is None and c['p_no'] is None and c['side'] is None for c in spread))
        self.assertEqual(sum(c['primary'] and c['point_baseline_comparison_checked'] for c in spread),9)
        totals=[c for c in contracts if c['probability_qualified']]
        self.assertEqual(len(totals),171);self.assertEqual(sum(c['primary'] for c in totals),9)
        self.assertTrue(all(c['market']=='total' and c['qualification_authority']=='qualified_probability' and not c['legacy_secondary_probability_flag'] for c in totals))
        self.assertTrue(all(not c['executable'] and c['net_return'] is None for c in contracts))

    def test_unqualified_native_probability_is_rejected(self):
        data=deepcopy(self.data);c=next(c for c in data['contracts'] if not c['probability_qualified']);c['p_yes']=.7
        with self.assertRaisesRegex(ValueError,'unqualified probability'):validate(self.repin(data),data)

    def test_probability_fallback_does_not_remove_point_forecasts(self):
        for target in ['margin','total']:
            rows=[g for g in self.data['games'] if g['probability_fallback'][target]]
            self.assertEqual(len(rows),281);self.assertTrue(all(g['completed'] for g in rows))
            self.assertTrue(all(g['values']['expected_home_minus_away_margin'] is not None and g['values']['expected_combined_total'] is not None for g in rows))

    def test_replay_diagnostic_is_distinct_from_old_market_scores(self):
        r=self.science['current_point_replay_diagnostic'];self.assertEqual(r,read_json(DEST/'selected-replay-diagnostic.json'))
        self.assertEqual(r['cohorts']['full_891']['point_winner_correct'],662)
        self.assertEqual(r['cohorts']['additional_67']['probability_prior_fallback_games'],{'margin':67,'total':67})
        self.assertEqual(r['cohorts']['full_891']['point_role_prior_fallback_games'],{'margin':0,'total':0})
        self.assertFalse(r['prospective_testing_claimed']);self.assertFalse(r['old_824_sportsbook_metrics_extended'])
        self.assertEqual({x['metrics']['settled_games'] for x in self.data['objective_roles']},{601,610})
        science=deepcopy(self.science);science['current_point_replay_diagnostic']['prospective_testing_claimed']=True
        with self.assertRaisesRegex(ValueError,'point replay cannot become'):validate(self.status,self.data,science)

    def test_complete_schedule_labels_are_reconstructions(self):
        self.assertTrue(all(g['home_conference'] and g['away_conference'] and g['venue'] for g in self.data['games']))
        self.assertTrue(all(g['schedule_labels_are_reconstruction'] for g in self.data['games']))
        self.assertTrue(self.data['schedule_label_coverage']['current_schedule_and_kickoff_epoch_revalidated'])
        self.assertFalse(self.data['schedule_label_coverage']['forecasts_changed'])

    def test_current_clocks_and_model_reuse_are_explicit(self):
        self.assertEqual(self.data['snapshot']['as_of'],'2026-12-03T07:56:12.514804Z')
        self.assertEqual(self.data['source_coverage']['source_capture_as_of'],'2026-12-03T07:56:09.392206Z')
        self.assertTrue(self.data['selection']['all_four_selected_model_state_identities_revalidated'])
        self.assertTrue(self.data['selection']['current_point_selection_registry_reference_differs_from_previous_snapshot'])
        self.assertFalse(self.data['selection']['registry_change_is_new_fit_claim'])

    def test_every_weekly_game_matches_current_board_and_holds(self):
        weekly=read_json(DEST/'weekly-public-data.json');upcoming={g['game_id']:g for g in self.data['games'] if not g['completed']}
        self.assertEqual({g['game_id'] for g in weekly['games']},set(upcoming));self.assertEqual(len(weekly['games']),11)
        for row in weekly['games']:
            g=upcoming[row['game_id']]
            self.assertEqual(row['home_margin'],round(g['values']['expected_home_minus_away_margin'],2))
            self.assertEqual(row['total'],round(g['values']['expected_combined_total'],2))
            self.assertIsNone(row['winner_probability'])
        by_home={g['home']:g for g in weekly['games']}
        self.assertEqual(by_home['Liberty']['home_margin'],15.89)
        self.assertEqual(by_home['Buffalo']['home_margin'],-7.11);self.assertEqual(by_home['Buffalo']['total'],47.14)

    def test_all_graphic_bytes_and_overview_membership_are_verified(self):
        assets=self.graphics['assets'];self.assertEqual(len(assets),16)
        upcoming={g['game_id'] for g in self.data['games'] if not g['completed']}
        individuals=[a for a in assets if a['kind']=='individual_game']
        self.assertEqual({g for a in individuals for g in a['game_ids']},upcoming)
        overview=[a for a in assets if a['kind']=='weekly_overview']
        self.assertEqual(len(overview),4);self.assertEqual({g for a in overview for g in a['game_ids']},upcoming)
        self.assertEqual(sum(len(a['game_ids']) for a in overview),11)
        for asset in assets:
            self.assertTrue(asset['all_text_bounds_verified']);self.assertEqual((asset['width'],asset['height']),(1080,1920))
            for kind in ['png','svg']:
                raw=(DEST/asset[kind]).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(),asset[kind+'_sha256'])
                self.assertEqual(len(raw),asset[kind+'_bytes'])

    def test_private_fields_and_unproved_acceptance_are_rejected(self):
        data=deepcopy(self.data);data['games'][0]['model_id']='private-recipe'
        with self.assertRaisesRegex(ValueError,'private source fields'):validate(self.repin(data),data)
        status=deepcopy(self.status);status['qualification']['full_campaign_acceptance_claimed']=True
        with self.assertRaisesRegex(ValueError,'full acceptance'):validate(status,self.data)

    def test_snapshot_integrity_detects_changed_forecast(self):
        data=deepcopy(self.data);data['games'][0]['values']['expected_combined_total']+=1
        with self.assertRaisesRegex(ValueError,'public snapshot integrity'):validate(self.status,data)

    def test_compact_delivery_is_lossless_and_rebuild_exact(self):
        page=build(self.status,self.data,self.science,self.graphics)
        self.assertEqual(page,(DEST/'index.html').read_text())
        packed,expected=re.search(r'const packed="([A-Za-z0-9+/=]+)",expectedHash="([0-9a-f]{64})";',page).groups()
        plain=gzip.decompress(base64.b64decode(packed))
        self.assertEqual(plain,payload_bytes(self.status,self.data,self.science,self.graphics))
        self.assertEqual(hashlib.sha256(plain).hexdigest(),expected)
        self.assertEqual(gzip.decompress((DEST/'board.json.gz').read_bytes()),canonical(self.data))

if __name__=='__main__':unittest.main()
