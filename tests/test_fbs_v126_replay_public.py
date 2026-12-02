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
import owner_status_v128
import owner_status_v129
import owner_status_v130
import owner_status_v131

class V126PublicReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/'docs/fbs/spread-totals';cls.data=json.loads((cls.folder/'verified-replay-v126.json').read_text())
        # Historical V127 status pins the original, incorrectly cross-family comparison.
        # Reconstruct only that single derived field to retain exact historical render tests.
        cls.prior_data=deepcopy(cls.data)
        cls.prior_data['weather_comparisons']['spread_matched_control_correct']=418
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
        self.assertEqual(status['displayed_snapshot']['data_sha256'],hashlib.sha256((json.dumps(self.prior_data,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest())
        self.assertIn('The combined weather/frontier selection did not finish',build(self.prior_data,status))
        self.assertIn('complete return and dependency verification remains unfinished',build(self.prior_data,status))
        self.assertIn('V127 preparation does not promote that return',build(self.prior_data,status))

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
        with self.assertRaisesRegex(ValueError,'cannot refresh snapshot clocks'):build(self.prior_data,status)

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

    def test_v128_status_distinguishes_failed_attempt_prior_work_and_engineering(self):
        status=owner_status_v128.validate(json.loads((self.folder/'owner-status-v128.json').read_text()))
        attempt,prior,prep=(status[key] for key in ('owner_attempt','prior_work','preparation'))
        self.assertEqual((attempt['new_model_fits'],attempt['new_calibrator_fits'],attempt['reused_snapshot_fit_states']),(0,0,7))
        self.assertIs(attempt['fit_counts_complete'],True)
        self.assertEqual((prior['known_base_fits_lower_bound'],prior['known_calibrations_lower_bound']),(103,206))
        self.assertIs(prior['counts_complete'],False)
        self.assertEqual((prep['qualification_groups'],prep['regression_tests'],prep['engineering_base_fits']),(6,112,14))
        self.assertEqual(prep['new_regression_tests']+prep['retained_regression_tests'],prep['regression_tests'])
        self.assertEqual((prep['owner_research_executions_by_preparation'],prep['new_owner_model_fits']),(0,0))
        html=build(self.data,status)
        self.assertIn('0 new model fits',html);self.assertIn('7 selected states reused',html)
        self.assertIn('invented-data test',html);self.assertIn('preparation only',html)
        self.assertIn('do not track a later owner-started run',html)
        self.assertIn('V128 preparation does not promote that return',html)
        self.assertEqual(status['displayed_snapshot']['data_sha256'],hashlib.sha256((self.folder/'verified-replay-v126.json').read_bytes()).hexdigest())

    def test_v128_cannot_promote_fixtures_or_partial_work_or_relax_guards(self):
        base=json.loads((self.folder/'owner-status-v128.json').read_text())
        for part,key,value in [
            ('owner_attempt','new_model_fits',14),('owner_attempt','verified_return_pointer_advanced',True),
            ('preparation','new_owner_model_fits',14),('preparation','qualification_groups',5),
            ('preparation','engineering_base_fits',15),('preparation','completed_branch_receipts_reused',3),
            ('preparation','full_campaign_completion_guaranteed',True),('preparation','maximum_workers',48),
            ('preparation','default_wall_minutes',0),('preparation','maximum_wall_minutes',1440),
            ('preparation','compute_budget_usd',201),('prior_work','counts_complete',True),
            ('prior_work','partial_selection_promoted',True),('prior_work','spread_totals_70_percent_established',True),
            ('displayed_snapshot','quotes_executable',True)]:
            with self.subTest(part=part,key=key):
                status=deepcopy(base);status[part][key]=value
                with self.assertRaises(ValueError):owner_status_v128.validate(status)
        status=deepcopy(base);status['preparation']['supported_instances'].pop()
        with self.assertRaisesRegex(ValueError,'four supported'):owner_status_v128.validate(status)

    def test_v128_cannot_redate_or_replace_saved_forecasts(self):
        base=json.loads((self.folder/'owner-status-v128.json').read_text())
        for key in ('forecast_input_cutoff_utc','market_capture_utc','replay_generated_at_utc'):
            status=deepcopy(base);status['displayed_snapshot'][key]='2026-12-01T07:04:13Z'
            with self.assertRaisesRegex(ValueError,'cannot refresh snapshot clocks'):build(self.data,status)
        changed=deepcopy(self.data);changed['games'][0]['total']+=.1
        with self.assertRaisesRegex(ValueError,'saved forecast bytes'):build(changed,base)

    def test_v128_public_status_rejects_private_fields_and_material(self):
        status=json.loads((self.folder/'owner-status-v128.json').read_text())
        status['owner_attempt']['owner_relative_path']='private'
        with self.assertRaisesRegex(ValueError,'private V128'):owner_status_v128.validate(status)
        status=json.loads((self.folder/'owner-status-v128.json').read_text())
        status['graphics'][0]['alt']='s3://private-bucket/return'
        with self.assertRaisesRegex(ValueError,'private V128'):owner_status_v128.validate(status)

    def test_v128_operational_card_is_separate_from_six_saved_cards(self):
        status=json.loads((self.folder/'owner-status-v128.json').read_text())
        self.assertEqual(len(status['graphics']),1)
        item=status['graphics'][0];raw=(self.folder/item['file']).read_bytes()
        self.assertEqual((len(raw),hashlib.sha256(raw).hexdigest()),(item['bytes'],item['sha256']))
        self.assertEqual(struct.unpack('>II',raw[16:24]),(1290,2796))
        self.assertNotIn(item['file'],[x['file'] for x in self.data['graphics']])
        html=build(self.data,status)
        self.assertIn('Current execution update',html);self.assertIn('Preserved phone cards',html)

    def test_phone_game_pages_cover_every_upcoming_game_and_missing_contract(self):
        games=sorted((g for g in self.data['games'] if not g['completed']),key=lambda g:(g['kickoff_utc'],g['id']))
        self.assertEqual(len(games),11);self.assertEqual(sum(g['current_week'] for g in games),10)
        cards={x['file']:x for x in self.data['graphics'] if '/fbs_v126_games_' in x['file']}
        self.assertEqual(len(cards),4)
        covered=[]
        for offset in range(0,len(games),3):
            card=cards[f'graphics/fbs_v126_games_{offset//3+1:02}.png']
            for g in games[offset:offset+3]:
                self.assertIn(g['away']+' at '+g['home'],card['alt']);covered.append(g['id'])
                self.assertIsNotNone(g['winner_probability']);self.assertIsNotNone(g['home_minus_away']);self.assertIsNotNone(g['total'])
                primary=[c for c in self.data['contracts'] if c['game_id']==g['id'] and c['primary']]
                if g['current_week']:
                    self.assertEqual({c['market'] for c in primary},{'spread','total'})
                    self.assertTrue(all(c['side'] in ('YES','NO') and not c['executable'] for c in primary))
                else:self.assertEqual(primary,[])
        self.assertEqual(covered,[g['id'] for g in games])

    def test_weather_comparison_correction_preserves_all_other_snapshot_fields(self):
        pair=self.data['weather_comparisons']
        self.assertEqual((pair['spread_matched_control_correct'],pair['spread_with_weather_correct'],pair['spread_games']),(421,453,854))
        self.assertEqual(pair['spread_with_weather_correct']-pair['spread_matched_control_correct'],32)
        self.assertEqual(next(m for m in self.data['models'] if m['alias']=='M01')['metrics']['correct'],418)
        original=(json.dumps(self.prior_data,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
        self.assertEqual(hashlib.sha256(original).hexdigest(),'7e73b7377bb8ca11edbdbd042f130741ee10c3be2b51cb299f96502b3f8b0653')
        self.assertIn('matched LightGBM control (+32 correct)',build(self.data))

    def test_v129_actual_failure_and_next_preparation_remain_separate(self):
        status=owner_status_v129.validate(json.loads((self.folder/'owner-status-v129.json').read_text()))
        attempt,prep=status['owner_attempt'],status['preparation']
        self.assertEqual((attempt['child_exit_code'],attempt['new_model_fits'],attempt['new_calibrator_fits'],attempt['reused_fit_states']),(2,0,0,0))
        self.assertEqual(attempt['latest_verified_scientific_release'],'V125')
        self.assertFalse(attempt['portable_return_verified'])
        self.assertFalse(attempt['verified_return_pointer_advanced'])
        html=build(self.data,status)
        self.assertIn('V128: 0 new model fits',html)
        self.assertIn('Metadata traversal hit its container limit',html)
        self.assertIn('no wall-time limit, USD 200 compute guard',html)
        self.assertIn('prices remain stale and nonexecutable',html.lower())
        self.assertEqual(prep['new_owner_model_fits'],0)
        if prep['status']=='IN_PREPARATION':
            self.assertIn('Native qualification, installation and the owner launch command are not established',html)
        else:
            self.assertIn('do not track a later owner-started run',html)

    def test_v129_missing_receipts_cannot_be_reported_as_installed(self):
        base=json.loads((self.folder/'owner-status-v129.json').read_text())
        base['preparation'].update(status='IN_PREPARATION',qualification_status='PENDING',qualification_completed_at_utc=None,
            installation_verified_at_utc=None,qualification_summary=None,release_sha256=None,installation_receipt_sha256=None)
        base['planned_research']['status']='PLANNED'
        base['evidence']['qualification_report_sha256']=None
        owner_status_v129.validate(base)
        for field,value in [('qualification_summary','Synthetic check passed'),('installation_verified_at_utc','2026-12-01T19:27:10Z'),('release_sha256','a'*64)]:
            status=deepcopy(base);status['preparation'][field]=value
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,'no invented qualification or installation'):
                owner_status_v129.validate(status)
        base['preparation'].update(status='QUALIFIED_AND_INSTALLED',qualification_status='PASS')
        with self.assertRaisesRegex(ValueError,'requires receipt evidence'):owner_status_v129.validate(base)

    def test_v129_no_wall_limit_does_not_remove_cost_or_resource_guards(self):
        base=json.loads((self.folder/'owner-status-v129.json').read_text())
        for key,value in [('default_wall_minutes',360),('maximum_wall_minutes',1380),('maximum_workers',48),('compute_budget_usd',201),('stall_guard_preserved',False),('safe_admission_required',False),('cancellation_preserved',False)]:
            status=deepcopy(base);status['requested_policy'][key]=value
            with self.subTest(key=key),self.assertRaises(ValueError):owner_status_v129.validate(status)

    def test_v129_preserves_forecasts_and_cannot_promote_incomplete_science(self):
        base=json.loads((self.folder/'owner-status-v129.json').read_text())
        self.assertEqual(base['displayed_snapshot']['data_sha256'],hashlib.sha256((self.folder/'verified-replay-v126.json').read_bytes()).hexdigest())
        for part,key,value in [('owner_attempt','new_model_fits',28),('owner_attempt','verified_return_pointer_advanced',True),('preparation','new_owner_model_fits',28),('planned_research','completed_comparison_required',False),('planned_research','availability_missing_is_unknown',False),('prior_work','partial_selection_promoted',True)]:
            status=deepcopy(base);status[part][key]=value
            with self.subTest(part=part,key=key),self.assertRaises(ValueError):owner_status_v129.validate(status)
        status=deepcopy(base);status['displayed_snapshot']['forecast_input_cutoff_utc']='2026-12-01T19:27:10Z'
        with self.assertRaisesRegex(ValueError,'cannot refresh snapshot clocks'):build(self.data,status)
        changed=deepcopy(self.data);changed['games'][0]['total']+=.1
        with self.assertRaisesRegex(ValueError,'saved forecast bytes'):build(changed,base)

    def test_v129_public_status_and_operational_graphic_are_sanitized_and_pinned(self):
        status=json.loads((self.folder/'owner-status-v129.json').read_text())
        self.assertEqual(len(status['graphics']),1)
        image=status['graphics'][0];raw=(self.folder/image['file']).read_bytes()
        self.assertEqual((len(raw),hashlib.sha256(raw).hexdigest()),(image['bytes'],image['sha256']))
        self.assertEqual(struct.unpack('>II',raw[16:24]),(1290,2796))
        self.assertNotIn(image['file'],[g['file'] for g in self.data['graphics']])
        status['graphics'][0]['alt']='s3://private-bucket/return'
        with self.assertRaisesRegex(ValueError,'private V129'):owner_status_v129.validate(status)

class V130PublicAccountingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/'docs/fbs/spread-totals'
        cls.data=json.loads((cls.folder/'verified-replay-v126.json').read_text())
        cls.status=json.loads((cls.folder/'owner-status-v130.json').read_text())

    def test_prepared_release_is_not_an_owner_result(self):
        status=owner_status_v130.validate(self.status)
        self.assertEqual(status['preparation']['release_sha256'],owner_status_v130.RELEASE_SHA256)
        self.assertEqual(status['preparation']['software_tests_passed'],146)
        self.assertEqual(status['preparation']['native_runtime_qualification'],'PENDING_AT_OWNER_LAUNCH')
        self.assertEqual(status['scientific_status']['later_v129_owner_result'],'UNVERIFIED')
        for field,value in [('new_owner_model_fits',168),('new_owner_calibrator_fits',336),('native_runtime_qualification','PASS')]:
            changed=deepcopy(status);changed['preparation'][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):owner_status_v130.validate(changed)

    def test_launch_wrapper_repair_cannot_claim_science_or_native_qualification(self):
        repair=self.status['launch_repair']
        self.assertEqual(repair['failed_phase'],'BEFORE_NATIVE_QUALIFICATION_AND_RESEARCH')
        self.assertTrue(repair['original_virtualenv_invocation_preserved'])
        for field,value in [('native_qualification_observed',True),('new_owner_fits',1),('canonical_research_executable_changed',True),('forecast_or_price_refresh',True)]:
            changed=deepcopy(self.status);changed['launch_repair'][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):owner_status_v130.validate(changed)
        self.assertIn('V130 launch repaired',build(self.data))

    def test_exact_training_population_and_exposed_selection(self):
        training=self.status['training']
        self.assertEqual(sum(training['rows_by_season'].values()),4774)
        self.assertEqual(training['seasons'],list(range(2020,2026)))
        self.assertEqual(training['calibration_rows'],342)
        for field,value in [('selection_status','PRISTINE_HOLDOUT'),('2026_optimizer_labels_hidden',False),('prepared_optimizer_rows',1511)]:
            changed=deepcopy(self.status);changed['training'][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):owner_status_v130.validate(changed)

    def test_saved_forecast_bytes_and_clocks_are_unchanged(self):
        raw=(self.folder/'verified-replay-v126.json').read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),owner_status_v130.DATA_SHA256)
        changed=deepcopy(self.status);changed['displayed_snapshot']['forecast_input_cutoff_utc']=self.status['observed_schedule']['captured_at_utc']
        with self.assertRaisesRegex(ValueError,'cannot refresh snapshot clocks'):build(self.data,changed)
        page=build(self.data)
        self.assertIn('V130 results are not yet incorporated',page)
        self.assertIn('Preserved V128 / V129 execution record',page)

    def test_complete_ledger_recomputes_without_changing_predictions(self):
        spec=self.status['accounting'];raw=(self.folder/spec['file']).read_bytes()
        self.assertEqual((len(raw),hashlib.sha256(raw).hexdigest()),(spec['bytes'],spec['sha256']))
        ledger=json.loads(raw)
        self.assertEqual(ledger,owner_status_v130.accounting(self.data))
        self.assertEqual(len(ledger['rows']),902)
        self.assertEqual({r['game_id'] for r in ledger['rows']},{g['id'] for g in self.data['games']})
        for target,summary in ledger['targets'].items():
            self.assertEqual(summary['full_manifest_games'],902)
            self.assertEqual(sum(summary['status_buckets'].values()),902)
        self.assertEqual((ledger['targets']['winner']['correct'],ledger['targets']['winner']['settled_games']),(690,891))
        for target in ('spread','total'):
            self.assertEqual(ledger['targets'][target]['settled_games'],0)
            self.assertIsNone(ledger['targets'][target]['accuracy'])
            self.assertEqual(ledger['targets'][target]['status_buckets'],{
                'NO_QUALIFIED_NATIVE_PAIR_IN_SAVED_PROJECTION':892,'PENDING_NORMAL_SETTLEMENT':10})

    def test_native_sides_and_missing_games_never_become_pushes(self):
        ledger=owner_status_v130.accounting(self.data)
        for row in ledger['rows']:
            for target in ('spread','total'):
                self.assertIn(row[target]['selection'],('YES','NO',None))
        army=next(r for r in ledger['rows'] if r['game_id']=='401862844')
        self.assertIsNotNone(army['winner']['selection'])
        self.assertIsNone(army['spread']['selection']);self.assertIsNone(army['total']['selection'])
        self.assertFalse(ledger['kalshi_half_credit'])
        self.assertEqual(ledger['sportsbook_comparison']['spread_refund_games'],13)

    def test_accounting_rejects_row_shrinkage_and_duplicate_primary(self):
        changed=deepcopy(self.data);changed['games'].pop()
        with self.assertRaisesRegex(ValueError,'full manifest'):owner_status_v130.accounting(changed)
        changed=deepcopy(self.data);changed['contracts'].append(next(c for c in changed['contracts'] if c['primary']))
        with self.assertRaisesRegex(ValueError,'unique binary primary'):owner_status_v130.accounting(changed)
        changed=deepcopy(self.data);next(c for c in changed['contracts'] if c['primary'])['status']='YES'
        with self.assertRaisesRegex(ValueError,'settlement cannot be invented'):owner_status_v130.accounting(changed)

    def test_policy_and_current_schedule_do_not_refresh_forecasts(self):
        self.assertFalse(self.status['observed_schedule']['forecast_values_refreshed'])
        self.assertEqual(self.status['execution_policy']['default_wall_minutes'],0)
        for part,key,value in [('execution_policy','compute_budget_usd',None),('execution_policy','maximum_workers',48),
                ('observed_schedule','forecast_values_refreshed',True),('scientific_status','new_v130_results_available',True)]:
            changed=deepcopy(self.status);changed[part][key]=value
            with self.subTest(part=part,key=key),self.assertRaises(ValueError):owner_status_v130.validate(changed)

    def test_operational_graphic_and_prior_evidence_have_exact_pins(self):
        for image in self.status['graphics']:
            raw=(self.folder/image['file']).read_bytes()
            self.assertEqual((len(raw),hashlib.sha256(raw).hexdigest()),(image['bytes'],image['sha256']))
            self.assertEqual(struct.unpack('>II',raw[16:24]),(1290,2796))
        self.assertEqual(hashlib.sha256((self.folder/'owner-status-v129.json').read_bytes()).hexdigest(),
            self.status['evidence']['prior_public_status_sha256'])
        changed=deepcopy(self.status);changed['graphics'][0]['alt']='s3://private/owner'
        with self.assertRaisesRegex(ValueError,'private V130'):owner_status_v130.validate(changed)

    def test_all_phone_cards_bind_exact_saved_games_contracts_and_clocks(self):
        folder=self.folder/'phone-cards-v130'
        manifest=owner_status_v130.validate_phone_cards(self.data,(folder/'manifest.json').read_bytes(),
            lambda name:(folder/name).read_bytes())
        self.assertEqual(self.status['phone_cards']['status'],'SAVED_REPLAY_CARDS_READY')
        self.assertEqual({c['game_id'] for c in manifest['cards']},{g['id'] for g in self.data['games'] if not g['completed']})
        self.assertEqual(manifest['missing_primary_contract_games'],['401862844'])
        self.assertEqual((manifest['games_current_week'],manifest['games_next_week']),(10,1))
        self.assertEqual(len(list(folder.iterdir())),25)

    def test_phone_source_rejects_probability_clock_or_side_changes(self):
        folder=self.folder/'phone-cards-v130';manifest_raw=(folder/'manifest.json').read_bytes()
        original=json.loads((folder/'cards-source.json').read_text())
        for section,key,value in [('games','winner_probability',0.99),('games','input_as_of','2026-12-01T20:26:12Z'),
                ('contracts','side','push'),('contracts','executable',True)]:
            changed=deepcopy(original);changed[section][0][key]=value
            def read(name):
                return json.dumps(changed).encode() if name=='cards-source.json' else (folder/name).read_bytes()
            with self.subTest(section=section,key=key),self.assertRaisesRegex(ValueError,'exact saved values'):
                owner_status_v130.validate_phone_cards(self.data,manifest_raw,read)

    def test_phone_assets_and_manifest_reject_tampering(self):
        folder=self.folder/'phone-cards-v130';manifest_raw=(folder/'manifest.json').read_bytes()
        changed=json.loads(manifest_raw);changed['new_forecasts']=11
        with self.assertRaisesRegex(ValueError,'phone manifest changed'):
            owner_status_v130.validate_phone_cards(self.data,json.dumps(changed).encode(),lambda name:(folder/name).read_bytes())
        def corrupted(name):
            return b'changed' if name.endswith('.png') else (folder/name).read_bytes()
        with self.assertRaisesRegex(ValueError,'phone asset integrity'):
            owner_status_v130.validate_phone_cards(self.data,manifest_raw,corrupted)


class V131PublicSourceStatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/'docs/fbs/spread-totals'
        cls.data=json.loads((cls.folder/'verified-replay-v126.json').read_text())
        cls.status=json.loads((cls.folder/'owner-status-v131.json').read_text())

    def test_verified_preparation_cannot_promote_a_result_or_false_release(self):
        status=owner_status_v131.validate(self.status)
        self.assertEqual(status['preparation']['release_sha256'],owner_status_v131.RELEASE_SHA256)
        for section,key,value in [('owner_attempt','new_model_fits',1),
                ('preparation','new_owner_fits',112),('preparation','scientific_improvement_established',True),
                ('preparation','release_sha256','a'*64),('preparation','private_delivery_status','PENDING'),
                ('publication','website_deployment','DEPLOYED')]:
            changed=deepcopy(status);changed[section][key]=value
            with self.subTest(section=section,key=key),self.assertRaises(ValueError):
                owner_status_v131.validate(changed)

    def test_source_qualification_is_not_full_availability_or_fitted_use(self):
        status=owner_status_v131.validate(self.status)
        weather=status['source_coverage']
        self.assertEqual(sum(weather['qualified_weather_by_season'].values()),6007)
        self.assertEqual((weather['full_context_games'],weather['current_season_manifest']),(6019,902))
        for key,value in [('source_preparation_is_fitted_feature_use',True),
                ('availability_six_year_complete',True),('upcoming_qualified_mos_forecasts',11),
                ('native_outcome_evaluation_pending_owner_execution',False)]:
            changed=deepcopy(status);changed['source_coverage'][key]=value
            with self.subTest(key=key),self.assertRaises(ValueError):owner_status_v131.validate(changed)

    def test_preparation_does_not_redate_or_rewrite_predictions(self):
        self.assertEqual(self.status['displayed_snapshot']['data_sha256'],
            hashlib.sha256((self.folder/'verified-replay-v126.json').read_bytes()).hexdigest())
        for key in ('forecast_input_cutoff_utc','market_capture_utc','replay_generated_at_utc'):
            changed=deepcopy(self.status);changed['displayed_snapshot'][key]=self.status['observed_at_utc']
            with self.subTest(key=key),self.assertRaisesRegex(ValueError,'cannot refresh snapshot clocks'):
                build(self.data,changed)
        changed=deepcopy(self.data);changed['games'][0]['total']+=0.1
        with self.assertRaisesRegex(ValueError,'saved forecast bytes'):build(changed,self.status)

    def test_new_phone_gallery_preserves_original_assets_and_current_context(self):
        original=(self.folder/'phone-cards-v130/index.html').read_text()
        current=(self.folder/'phone-cards-v131/index.html').read_text()
        self.assertEqual(current,owner_status_v131.update_gallery(original,self.status))
        self.assertIn('no new verified research return',current)
        self.assertIn('preserved historical assets',current)
        self.assertEqual(current.count('<article'),11)
        self.assertNotIn('src="fbs_v130_saved_',current)
        self.assertIn('../phone-cards-v130/cards-source.json',current)
        self.assertIn('../phone-cards-v130/manifest.json',current)
        self.assertIn('This status does not track a later owner-started execution',owner_status_v131.render(self.status))


if __name__=='__main__':unittest.main()
