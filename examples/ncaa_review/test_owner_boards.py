"""Public owner-board integrity checks with invented fixtures only."""
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import unittest

from examples.ncaa_review.attach_owner_navigation import attach,embedded
from examples.ncaa_review.build_owner_review_pages import validate_status,page,phone,weekly_roster_section

ROOT=Path(__file__).resolve().parents[2]

class OwnerBoardTests(unittest.TestCase):
    def test_weekly_roster_counts_are_owner_scoped_and_cutoff_bounded(self):
        context = {
            'owner': 'ncaam', 'source_observed_at_utc': '2026-12-04T21:00:00Z',
            'production_link_verified_at_utc': '2026-12-04T21:05:00Z',
            'registered_teams': 8, 'registered_games': 5, 'roster_teams': 7, 'coach_teams': 6,
            'both_rosters': 4, 'both_rosters_by_cutoff': 3,
            'both_prior_production_denominators': 3, 'both_prior_production_denominators_by_cutoff': 2,
        }
        row = {'weekly_roster_context': context}
        self.assertIn('3 of 5', weekly_roster_section('ncaam', row))
        self.assertEqual('', weekly_roster_section('ncaam', {}))
        with self.assertRaisesRegex(ValueError, 'matching owner'):
            weekly_roster_section('ncaaw', row)
        context['both_rosters_by_cutoff'] = 5
        with self.assertRaisesRegex(ValueError, 'Cutoff coverage'):
            weekly_roster_section('ncaam', row)

    def status(self):
        status=json.loads((ROOT/'docs/ncaa/owner_execution_status.json').read_text())
        status.update(schema='sel.ncaa.separate_owner.execution_status.v2',release='NCAA_V13_FRONTIER_R03',
            canonical_source_sha256='6'*64,canonical_source_bytes=1234,readiness='PENDING_FINAL_QUALIFICATION',owner_commands_delivered=False)
        status.pop('observed_board',None);status.pop('prepared_research_scope',None)
        for owner,row in status['owners'].items():
            row.pop('predecessor_recovery',None);row.pop('registered_campaign',None)
            row['campaign']={'release':status['release'],'status':'AWAITING_OWNER_LAUNCH','main_runs':0,'owner_scientific_fit_credit':0}
            row['owner_command_delivered']=False
            row['latest_owner_attempt']={'owner':owner,'release':'NCAA_V13_FRONTIER_R02','status':'RUNNING','run_id':'INVENTED_OWNER_RUN',
                'source_sha256':'3'*64,'evidence_sha256':'4'*64,'owner_main_launched':True,'started_at_utc':'2026-12-03T19:55:00Z',
                'status_observed_at_utc':'2026-12-03T20:05:00Z','completed_at_utc':None,'new_scientific_fits':55,
                'fit_count_basis':'INVENTED_FIXTURE_ARTIFACT_COUNT','verified_returns':[]}
            row['historical_owner_attempts']=[]
            row['qualification']=dict(status='PENDING_FINAL_RECEIPT',source_sha256='6'*64,receipt_sha256=None,qualified_at_utc=None,three_minute_occupancy_gate='NOT_RUN')
        return status

    def qualify(self,status,owner):
        status['owners'][owner]['qualification'].update(status='PASS',receipt_sha256='4'*64,qualified_at_utc='2026-12-03T21:00:00Z',
            real_data_diagnostic_fits=10,calibrations=4,exact_reuses=2,worker_cpu_seconds=25.6,peak_scientific_workers=4,
            interruption_recovery_verified=True,publication_recovery_verified=True,three_minute_occupancy_gate='NOT_PROVEN')

    def test_final_output_requires_both_native_receipts_and_delivered_commands(self):
        status=self.status();validate_status(status)
        with self.assertRaisesRegex(ValueError,'before publication output'):validate_status(status,require_qualified=True)
        status['readiness']='QUALIFIED_AWAITING_OWNER_LAUNCH';self.qualify(status,'ncaam')
        with self.assertRaisesRegex(ValueError,'both owner qualification'):validate_status(status,require_qualified=True)
        self.qualify(status,'ncaaw')
        with self.assertRaisesRegex(ValueError,'delivered commands'):validate_status(status,require_qualified=True)
        status['owner_commands_delivered']=True
        for row in status['owners'].values():row['owner_command_delivered']=True
        validate_status(status,require_qualified=True)
        status['owners']['ncaaw']['qualification']['source_sha256']='5'*64
        with self.assertRaisesRegex(ValueError,'source mismatch'):validate_status(status)

    def test_actual_prior_owner_run_is_not_relabelled_as_replacement_qualification(self):
        status=self.status();html=page('ncaam',status);svg=phone('ncaam',status)
        self.assertIn('Latest observed owner run · R02',html);self.assertIn('55 observed scientific fits',html)
        self.assertIn('55 observed scientific fits',svg);self.assertNotIn('0 main runs',html)
        status['owners']['ncaam']['latest_owner_attempt']['status']='COMPLETED_VERIFIED'
        with self.assertRaisesRegex(ValueError,'stop clock'):validate_status(status)

    def test_partial_owner_run_keeps_verified_fit_count_and_recorded_stop_clock(self):
        status=self.status();attempt=status['owners']['ncaam']['latest_owner_attempt']
        attempt.update(status='PARTIAL_RESUMABLE',completed_at_utc='2026-12-03T20:00:00Z',new_scientific_fits=53)
        validate_status(status)
        self.assertIn('Partial · resumable',page('ncaam',status));self.assertIn('53 observed scientific fits',phone('ncaam',status))
        attempt['completed_at_utc']=None
        with self.assertRaisesRegex(ValueError,'stop clock'):validate_status(status)

    def test_unverified_completion_preserves_last_observed_fits_without_invented_source_or_start(self):
        status=self.status();attempt=status['owners']['ncaaw']['latest_owner_attempt']
        attempt.update(status='STATUS_NOT_VERIFIED',source_sha256=None,started_at_utc=None,new_scientific_fits=60)
        validate_status(status)
        self.assertIn('Completion unverified',page('ncaaw',status));self.assertIn('60 observed scientific fits',phone('ncaaw',status))
        attempt['status']='COMPLETED_VERIFIED'
        with self.assertRaisesRegex(ValueError,'observed-run evidence'):validate_status(status)

    def test_pending_replacement_has_no_launch_prepared_claim(self):
        status=self.status();status['release']='NCAA_V13_FRONTIER_R04'
        for row in status['owners'].values():row['campaign']['release']=status['release']
        validate_status(status)
        for text in [page('ncaam',status),phone('ncaam',status)]:
            self.assertIn('Qualification and command pending',text);self.assertNotIn('Owner launch prepared',text)

    def test_recovered_components_never_change_latest_attempt_or_new_fit_credit(self):
        status=self.status();row=status['owners']['ncaaw']
        row['predecessor_recovery']={'status':'PASS','owner':'ncaaw','source_sha256':status['canonical_source_sha256'],
            'receipt_sha256':'a'*64,'base_model_components':60,'calibrator_components':0,'completed_worker_envelopes_without_parent_commit':10,
            'original_indexes_unchanged':True,'actual_new_fit_credit':0,'actual_calibration_credit':0,'staging_is_not_actual_reuse':True,
            'scope':'PREDECESSOR_COMPONENT_INTEGRITY_AND_STAGING_NOT_NEWEST_ATTEMPT_FIT_COUNT'}
        row['latest_owner_attempt']['new_scientific_fits']=None
        validate_status(status);svg=phone('ncaaw',status)
        self.assertIn('Fit count unavailable',svg);self.assertIn('60 prior model + 0 calibrator components retained.',svg)
        row['predecessor_recovery']['actual_new_fit_credit']=60
        with self.assertRaisesRegex(ValueError,'new owner fit or reuse credit'):validate_status(status)

    def test_prepared_scope_is_a_source_bound_budget_without_completion_credit(self):
        status=self.status();status['prepared_research_scope']={'status':'SEALED_SOURCE_DEFAULTS_NOT_COMPLETED_RESEARCH',
            'source_sha256':status['canonical_source_sha256'],'receipt_sha256':'b'*64,'maximum_new_fit_contexts_per_owner':32,
            'canonical_fit_context_budget':24,'exploratory_fit_context_budget':8,'maximum_calibration_contexts_per_track':5,
            'maximum_feature_candidates':100,'scientific_fit_credit':0,'all_features_or_models_exhausted':False,
            'registered_estimator_families':['invented'],'training_windows':['invented'],'source_dependent_branches':[],'deferred_branches':[]}
        validate_status(status)
        status['prepared_research_scope']['scientific_fit_credit']=32
        with self.assertRaisesRegex(ValueError,'zero completion credit'):validate_status(status)

    def test_observed_current_release_run_replaces_awaiting_launch_state(self):
        status=self.status();row=status['owners']['ncaam'];attempt=row['latest_owner_attempt']
        attempt.update(release=status['release'],source_sha256=status['canonical_source_sha256'])
        with self.assertRaisesRegex(ValueError,'exact observed run'):validate_status(status)
        row['campaign'].update(main_runs=1,status=attempt['status'],run_id=attempt['run_id'],evidence_sha256=attempt['evidence_sha256'],
            asof_utc=attempt['status_observed_at_utc'],owner_scientific_fit_credit=None)
        validate_status(status)
        self.assertIn('Running at last observation',phone('ncaam',status));self.assertNotIn('Owner launch prepared',phone('ncaam',status))
        for owner in status['owners']:self.qualify(status,owner);status['owners'][owner]['owner_command_delivered']=True
        status.update(readiness='QUALIFIED_AWAITING_OWNER_LAUNCH',owner_commands_delivered=True)
        with self.assertRaisesRegex(ValueError,'cannot remain awaiting'):validate_status(status,require_qualified=True)
        status['readiness']='QUALIFIED_OWNER_EXECUTION_AVAILABLE';validate_status(status,require_qualified=True)
        row['campaign']['evidence_sha256']='9'*64
        with self.assertRaisesRegex(ValueError,'exact observed run'):validate_status(status)

    def test_registration_counts_keep_zero_completed_credit_and_owner_receipt(self):
        status=self.status();self.qualify(status,'ncaam')
        status['owners']['ncaam']['registered_campaign']={'status':'REGISTERED_NOT_EXECUTED','owner':'ncaam',
            'source_sha256':status['canonical_source_sha256'],'receipt_sha256':'c'*64,'qualification_receipt_sha256':'4'*64,
            'asof_utc':'2026-12-03T20:00:00Z','registered_contexts':8,'canonical_contexts':6,'exploratory_contexts':2,
            'recipe_descriptors':10,'recipes_with_contexts':3,'feature_candidates':20,'cataloged_feature_views':4,
            'distinct_training_contexts':2,'direct_market_contexts':0,'calibrator_task_ids_materialized':0,
            'new_fit_credit':0,'new_calibration_credit':0,'main_launch_must_refresh_and_reregister':True,
            'all_catalog_views_claimed_in_each_track':False,'source_family_gaps':['invented_missing_source']}
        validate_status(status);status['owners']['ncaam']['registered_campaign']['new_fit_credit']=8
        with self.assertRaisesRegex(ValueError,'Registration counts'):validate_status(status)

    def test_observed_inventory_keeps_original_board_and_unresolved_source_records_separate(self):
        status=self.status();status['observed_board']={'path':'invented_source_fixture.json','bytes':1234,'sha256':'a'*64,
            'capture_completed_at':'2026-12-03T20:00:00Z','review_cutoff':'2026-12-03T20:01:00Z',
            'full_official_census_verified':False,'qualification_predictions_published':False,
            'per_owner':{'ncaam':{'games':2000,'completed':1500,'captured_week':300,'unresolved_source_records':40}}}
        validate_status(status);html=page('ncaam',status);svg=phone('ncaam',status)
        self.assertIn('Unresolved NCAA observations',html);self.assertIn('Next seven days at source review',html)
        self.assertIn('original dated board remains available',html);self.assertIn('2,000 games · 1,500 completed',svg)
        status['observed_board']['qualification_predictions_published']=True
        with self.assertRaisesRegex(ValueError,'source-only descriptor'):validate_status(status)

    def test_private_runtime_paths_are_rejected_from_public_status(self):
        status=self.status();status['owners']['ncaam']['latest_owner_attempt']['status_summary']='s3://invented-private/path'
        with self.assertRaisesRegex(ValueError,'Private paths'):validate_status(status)

    def test_javascript_owner_and_probability_contracts(self):
        run=subprocess.run(['node','--test',str(Path(__file__).with_suffix('.cjs'))],cwd=ROOT,capture_output=True,text=True,timeout=30)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)

    def test_navigation_preserves_both_saved_embedded_objects_byte_exact(self):
        data={'schema':'sel.ncaa.r58.all_game_cards.v1','product':'Spread & Totals','games':[{'league':league,'event_id':'INVENTED_SHARED','winner':None}for league in ('ncaam','ncaaw')]}
        html='<!doctype html><html><head></head><body><script>const D='+json.dumps(data)+';const OWNER_STATUS='+json.dumps({'status':'RETAINED_PRIOR_FAILURE','owner_command_available':False})+';</script></body></html>'
        updated,receipt=attach(html)
        self.assertEqual(embedded(updated,'D'),embedded(html,'D'));self.assertEqual(embedded(updated,'OWNER_STATUS'),embedded(html,'OWNER_STATUS'))
        self.assertEqual(receipt['saved_game_count'],2);self.assertEqual(receipt['new_forecasts'],0)
        with self.assertRaisesRegex(ValueError,'already applied'):attach(updated)
        with self.assertRaisesRegex(ValueError,'NCAA rows'):attach(html.replace('ncaaw','nba'))

    def test_static_pages_keep_distinct_owners_and_complete_controls(self):
        class Elements(HTMLParser):
            def __init__(self):super().__init__();self.ids=set();self.body={};self.links=[]
            def handle_starttag(self,tag,attrs):
                attrs=dict(attrs)
                if 'id'in attrs:self.ids.add(attrs['id'])
                if tag=='body':self.body=attrs
                if tag=='script':self.links.append(attrs.get('src'))
        required={'execution','source-cutoff','source-hash','canonical-source','qualification-evidence','current-source-diagnostic','observed-count','completed-count','week-count','forecast-count','data-state','coverage','settlement-ledger','search','view','sort','count','cards','page','previous','next','download-status','spread-ranks','total-ranks'}
        for route,owner in [('men','ncaam'),('women','ncaaw')]:
            text=(ROOT/'docs/ncaa'/f'{route}.html').read_text();p=Elements();p.feed(text)
            self.assertEqual(p.body['data-ncaa-owner'],owner);self.assertTrue(required<=p.ids)
            self.assertEqual(p.links,['share_cards_presentation.js','owner_boards.js']);self.assertNotIn('data-ncaa-owner="all"',text)

if __name__=='__main__':unittest.main(verbosity=2)
