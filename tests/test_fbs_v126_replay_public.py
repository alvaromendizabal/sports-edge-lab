"""Publication boundary and scientific-role checks for the exact V126 replay."""
from copy import deepcopy
import csv
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/'examples/fbs_contracts/spread_totals'
sys.path.insert(0,str(MODULE))
from build_v126_replay_board import build,validate
import owner_status_v127

class V126PublicReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/'docs/fbs/spread-totals';cls.data=json.loads((cls.folder/'verified-replay-v126.json').read_text())
    def reject(self,change,message):
        d=deepcopy(self.data);change(d)
        with self.assertRaisesRegex(ValueError,message):validate(d)
    def test_exact_render_and_full_denominators(self):
        self.assertEqual(build(self.data),(self.folder/'latest.html').read_text())
        self.assertEqual((len(self.data['games']),len(self.data['contracts'])),(902,495))
        self.assertEqual(sum(g['current_week'] for g in self.data['games']),10)
        self.reject(lambda d:d['games'].pop(),'full game manifest')
        self.reject(lambda d:d['population'].update(settled_spreads=867),'sportsbook denominators')
    def test_winner_is_separate_from_contract_accuracy(self):
        o={x['objective']:x for x in self.data['objectives'] if x['target']=='Winner'}
        self.assertEqual((o['winner_accuracy']['metrics']['correct'],o['winner_accuracy']['metrics']['settled_games']),(690,891))
        self.assertEqual(o['winner_accuracy']['model'],'W01')
        self.assertNotEqual(o['winner_accuracy']['model'],o['winner_brier']['model'])
        self.reject(lambda d:d['science'].update(winner_separate_calibration_verified=True),'unsupported winner')
    def test_private_payload_recipe_and_extra_fields_are_rejected(self):
        self.reject(lambda d:d['models'][0].update(feature_names=['private']),'model allowlist')
        self.reject(lambda d:d['notes'].update(extra='s3://private-bucket/key'),'private owner material')
        self.reject(lambda d:d['contracts'][0].update(orderbook={'raw':1}),'contract allowlist')
        self.reject(lambda d:d['games'][0].update(fit_identity='secret'),'private owner material')
    def test_new_preparation_is_not_a_new_research_run(self):
        self.reject(lambda d:d['science'].update(new_v126_owner_fits=140),'actual fit counts')
        self.reject(lambda d:d['coverage'].update(restored_availability_used_by_displayed_models=True),'source preparation')
        self.reject(lambda d:d['models'][0].update(availability_features=42),'source preparation')
    def test_exposure_and_issuance_cannot_be_promoted(self):
        self.reject(lambda d:d['science'].update({'2026_is_pristine_test':True}),'exposure')
        self.reject(lambda d:d['games'][0].update(originally_issued=True),'replay')
        self.reject(lambda d:d['publication'].update(snapshot_is_live=True),'dated snapshot')
        self.reject(lambda d:d['science'].update(native_kalshi_historical_accuracy_available=True),'unsupported winner or Kalshi')
    def test_actual_equality_complements_and_binary_side(self):
        self.reject(lambda d:d['contracts'][0].update(side='PUSH'),'only YES or NO')
        self.reject(lambda d:d['contracts'][0].update(p_no=.1),'probability complements')
        self.reject(lambda d:d['contracts'][0].update(equality_settles='YES'),'exact equality')
    def test_current_hold_does_not_erase_historical_leader(self):
        spread=next(o for o in self.data['objectives'] if o['target']=='Spread' and o['objective']=='side_accuracy')
        self.assertEqual((spread['metrics']['correct'],spread['metrics']['settled_games']),(461,854))
        self.assertFalse(spread['current_eligible'])
        self.assertNotEqual(self.data['current_roles']['margin_probability'],spread['model'])
        self.reject(lambda d:d['current_roles'].update(margin_probability=spread['model']),'held current role')
        self.reject(lambda d:d['contracts'][0].update(model=spread['model']),'held current state')
    def test_stale_prices_are_not_executable_returns(self):
        self.reject(lambda d:d['contracts'][0].update(executable=True),'execution or fee')
        self.reject(lambda d:d['contracts'][0].update(net_return=.05),'execution or fee')
    def test_all_alternatives_and_unpriced_games_remain(self):
        upcoming=[g for g in self.data['games'] if not g['completed']]
        self.assertEqual(len(upcoming),11)
        army=next(g for g in upcoming if g['home']=='Army')
        self.assertFalse(army['current_week'])
        self.assertFalse(any(c['game_id']==army['id'] for c in self.data['contracts']))
        self.assertTrue(army['winner_probability'] is not None)
        self.assertEqual(sum(c['primary'] for c in self.data['contracts']),20)
        self.assertEqual(sum('MISSING_MARKET_INPUT_FALLBACK' in g['missing_inputs'] for g in upcoming),0)
    def test_all_game_csv_matches_selected_public_rows(self):
        with (self.folder/'verified-v126-all-games.csv').open(newline='') as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),902)
        self.assertEqual({r['id'] for r in rows},{g['id'] for g in self.data['games']})
        self.assertTrue(all(r['originally_issued']=='False' for r in rows))
    def test_paired_interval_keeps_exposure_and_uncertainty(self):
        u=next(x for x in self.data['uncertainty'] if x['target']=='Total' and x['objective']=='side_accuracy')
        self.assertEqual(u['eligible_games'],867)
        self.assertLess(u['improvement_ci95'][0],0);self.assertGreater(u['improvement_ci95'][1],0)
        self.assertLess(abs(u['improvement']-1/867),1e-6)
    def test_phone_graphic_bytes_dimensions_and_limits(self):
        self.assertEqual(len(self.data['graphics']),6)
        self.assertLess(sum(x['bytes'] for x in self.data['graphics']),2_000_000)
        for item in self.data['graphics']:
            raw=(self.folder/item['file']).read_bytes()
            self.assertEqual(len(raw),item['bytes']);self.assertEqual(hashlib.sha256(raw).hexdigest(),item['sha256'])
            self.assertEqual(struct.unpack('>II',raw[16:24]),(1290,2796));self.assertGreater(len(item['alt']),30)
    def test_javascript_syntax(self):
        js=re.findall(r'<script>([\s\S]*?)</script>',(MODULE/'v126_replay_board.html.in').read_text())[-1]
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'board.js';p.write_text(js);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    def test_archived_snapshot_is_exact_old_builder(self):
        from build_verified_return_board import build as old_build
        old=json.loads((self.folder/'verified-return-v124.json').read_text())
        self.assertEqual((self.folder/'verified-v124.html').read_text(),old_build(old))

    def test_latest_attempt_notice_keeps_forecast_snapshot_and_unknown_counts(self):
        status=owner_status_v127.validate(json.loads((self.folder/'owner-status-v127.json').read_text()))
        attempt=status['owner_attempt']
        self.assertEqual((attempt['known_base_fits_lower_bound'],attempt['known_calibrations_lower_bound'],attempt['prior_unresolved_jobs']),(103,206,1))
        self.assertIs(attempt['counts_complete'],False)
        self.assertEqual(status['displayed_snapshot']['data_sha256'],hashlib.sha256((self.folder/'verified-replay-v126.json').read_bytes()).hexdigest())
        self.assertIn('The combined weather/frontier selection did not finish',build(self.data,status))
        self.assertIn('complete return and dependency verification remains unfinished',build(self.data,status))
        self.assertIn('V127 preparation does not promote that return',build(self.data,status))

    def test_latest_attempt_cannot_promote_partial_science_or_retry_old_unknown(self):
        base=json.loads((self.folder/'owner-status-v127.json').read_text())
        for part,key,value in [('owner_attempt','counts_complete',True),('owner_attempt','partial_selection_promoted',True),('owner_attempt','spread_totals_70_percent_established',True),('preparation','owner_research_launched_by_preparation',True),('preparation','automatic_retry_prior_unresolved',True)]:
            status=deepcopy(base);status[part][key]=value
            with self.assertRaises(ValueError):owner_status_v127.validate(status)
        status=deepcopy(base);status['preparation'].update(qualification_status='PENDING',qualification_completed_at_utc=None,engineering_base_fits=14,engineering_calibration_components=None,original_driver_reused_jobs=None)
        with self.assertRaisesRegex(ValueError,'pending qualification'):owner_status_v127.validate(status)

    def test_latest_attempt_cannot_redate_old_forecasts(self):
        status=json.loads((self.folder/'owner-status-v127.json').read_text())
        status['displayed_snapshot']['forecast_input_cutoff_utc']='2026-12-01T02:40:10Z'
        with self.assertRaisesRegex(ValueError,'cannot refresh snapshot clocks'):build(self.data,status)

    def test_qualification_receipts_do_not_claim_a_later_owner_run_state(self):
        status=json.loads((self.folder/'owner-status-v127.json').read_text())
        html=owner_status_v127.render(status)
        self.assertIs(status['preparation']['owner_research_launched_by_preparation'],False)
        if status['preparation']['qualification_status']=='PASS':
            self.assertIn('do not track a later owner-started run',html)
            self.assertIn('installation verified',html)
            self.assertNotIn('owner launch pending',html)
            changed=deepcopy(status);changed['preparation']['installation_verified_at_utc']=None
            with self.assertRaisesRegex(ValueError,'native qualification evidence'):owner_status_v127.validate(changed)

if __name__=='__main__':unittest.main()
