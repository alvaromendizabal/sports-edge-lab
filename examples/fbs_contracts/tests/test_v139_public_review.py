"""Public V139 retention, claims and interaction-logic checks; no research fits."""
from __future__ import annotations
import copy
import gzip
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(os.environ.get('FBS_PUBLIC_REVIEW_ROOT', 'docs/fbs/spread-totals/v139'))
BUILDER = Path(__file__).parents[1] / 'spread_totals/build_v139_review.py'


class PublicReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.review = json.loads((ROOT / 'release-review.json').read_text())
        cls.markets = json.loads((ROOT / cls.review['active_market_comparison']['filename']).read_text())
        cls.raw_prior_board = gzip.decompress((ROOT / 'retained-board.json.gz').read_bytes())
        cls.prior_board = json.loads(cls.raw_prior_board)
        cls.raw_board = gzip.decompress((ROOT / cls.review['retained_board']['filename']).read_bytes())
        cls.board = json.loads(cls.raw_board)
        cls.graphics = json.loads((ROOT / 'share-cards/graphics.json').read_text())
        cls.weekly = json.loads((ROOT / 'weekly-public-data.json').read_text())

    def test_exact_previous_public_board_retained(self):
        self.assertEqual(hashlib.sha256(self.raw_prior_board).hexdigest(), '6e3f73958b23b16db6475567e602a529441b781873eeb787b6e7f388f89143aa')
        self.assertEqual(hashlib.sha256((ROOT / 'retained-board.json.gz').read_bytes()).hexdigest(), 'd77d6bbf152fc4173fb048d26e2081f178a8fe2dfc4012019640d58dba29facc')
        self.assertEqual(len(self.board['games']), 902)
        self.assertEqual(len({g['game_id'] for g in self.board['games']}), 902)
        self.assertEqual(sum(g['completed'] for g in self.board['games']), 891)
        self.assertEqual(len(self.board['contracts']), 711)

    def test_latest_actual_board_changes_have_exact_source_authority(self):
        self.assertEqual(hashlib.sha256(self.raw_board).hexdigest(), 'ddfa16594bdd7333237afaf634e588faf4833be9225cb8d3beb93134e984dd67')
        self.assertEqual(hashlib.sha256((ROOT / 'latest-board.json.gz').read_bytes()).hexdigest(), 'cbf06533e05a67394300a7d2f026c6285ec81b91764c11f5cd35c0d8f30372e6')
        self.assertEqual(self.board['snapshot']['as_of'], '2026-12-03T19:11:49.720463Z')
        self.assertEqual(self.board['snapshot']['source_owner_release'], 'V138')
        prior = {g['game_id']:g for g in self.prior_board['games']}
        current = {g['game_id']:g for g in self.board['games']}
        self.assertEqual(set(prior), set(current))
        for g in current.values():
            if g['completed']:
                self.assertEqual(g['values'], prior[g['game_id']]['values'])
        self.assertEqual(current['401858318']['values']['expected_home_minus_away_margin'], -3.111111)
        self.assertEqual(current['401869536']['values']['expected_combined_total'], 48.142187)
        contracts = {c['alias']:c for c in self.board['contracts']}
        miami = contracts[current['401858318']['preferred_total']]
        self.assertEqual((miami['strike'],miami['side'],miami['side_probability']), (57.5,'YES',0.50365))
        self.assertEqual(self.weekly['source_board_as_of'], self.board['snapshot']['as_of'])
        for row in self.weekly['games']:
            game = current[row['game_id']]
            self.assertEqual(row['home_margin'], round(game['values']['expected_home_minus_away_margin'],2))
            self.assertEqual(row['total'], round(game['values']['expected_combined_total'],2))
            for target in ('spread','total'):
                native = contracts.get(game['preferred_'+target])
                displayed = row['contracts'][target]
                self.assertEqual(native is None, displayed is None)
                if native:
                    self.assertEqual((native['strike'],native['side_probability']), (displayed['strike'],displayed['saved_side_probability']))

    def test_market_snapshot_is_separate_and_exactly_bound(self):
        rows = self.markets['quotes']
        games = {g['game_id']: g for g in self.board['games']}
        self.assertEqual(len(rows), 101)
        self.assertEqual(len({row['game_id'] for row in rows}), 11)
        self.assertEqual(self.markets['counts']['public_display_rows_by_provider'], {'DraftKings':33, 'Kalshi':31, 'Polymarket Global':27, 'Polymarket US':10})
        for row in rows:
            game = games[row['game_id']]
            self.assertEqual((row['home'], row['away'], row['kickoff_utc']), (game['home'], game['away'], game['kickoff_utc']))
            self.assertTrue(row['snapshot_only'])
            self.assertFalse(row['native_contract_settlement_verified'])
            self.assertFalse(row['current_executability_verified'])
            self.assertFalse(row['is_final_pregame_observation'])
            self.assertFalse(row['used_for_model_input'])
        self.assertEqual(self.markets['snapshot']['observed_at'], '2026-12-03T19:11:43Z')
        self.assertEqual(self.markets['snapshot']['forecast_board_as_of'], '2026-12-03T19:11:49.720463Z')

    def test_source_only_event_has_no_invented_forecast_or_manifest_id(self):
        self.assertEqual(len(self.markets['unmatched_source_events']), 1)
        gap = self.markets['unmatched_source_events'][0]
        self.assertIsNone(gap['game_id'])
        self.assertIsNone(gap['forecast'])
        self.assertFalse(gap['canonical_schedule_join_verified'])
        self.assertFalse(gap['eligible_fbs_game_confirmed'])
        self.assertEqual(gap['kickoff_utc'], '2026-12-22T18:30:00Z')
        self.assertIn('source-only', (ROOT / 'index.html').read_text().lower())

    def test_upcoming_probability_holds_are_preserved(self):
        upcoming = [g for g in self.board['games'] if not g['completed']]
        self.assertEqual(len(upcoming), 11)
        for game in upcoming:
            self.assertTrue(game['upcoming_winner_probability_held'])
            self.assertIsNone(game['values']['win_probability'])
            self.assertIsNone(game['values']['home_win_probability'])
        spreads = [c for c in self.board['contracts'] if c['market'] == 'spread']
        self.assertTrue(spreads)
        self.assertFalse(any(c['probability_qualified'] for c in spreads))

    def test_research_scope_and_denominators_do_not_become_results(self):
        self.assertTrue(self.review['release']['owner_research_launched'])
        self.assertEqual(self.review['release']['owner_execution_observation']['observed_at_utc'], '2026-12-03T21:25:59Z')
        self.assertFalse(self.review['release']['owner_execution_observation']['launched_by_preparation_assistant'])
        self.assertEqual(self.review['release']['owner_execution_observation']['verified_scientific_return'], 'PENDING')
        qualification = self.review['native_qualification']
        self.assertEqual(qualification['status'], 'PASS')
        self.assertEqual(qualification['focused_tests_passed'], 78)
        self.assertEqual((qualification['synthetic_base_fits'], qualification['synthetic_calibration_fits'], qualification['warm_new_fits'], qualification['warm_reused_jobs']), (4,8,0,4))
        self.assertFalse(qualification['synthetic_fits_are_FBS_performance_evidence'])
        self.assertEqual(qualification['production_sustained_occupancy_gate'], 'NOT_RUN')
        self.assertFalse(qualification['owner_campaign_launched'])
        self.assertEqual(self.review['release']['new_canonical_champions'], 0)
        self.assertFalse(any(self.review['claims'][name] for name in ('new_forecasts_issued','prospective_accuracy_established','target_70_percent_side_accuracy_attained','financial_return_established')))
        campaign = self.review['campaign']
        self.assertEqual(campaign['base_estimator_ceiling'] + campaign['learned_ensemble_ceiling'] + campaign['calibrator_ceiling'], 2256)
        self.assertTrue(campaign['ceiling_includes_compatible_prior_work'])
        self.assertFalse(campaign['weights_change_fits'])
        scores = self.review['saved_scorecards']
        self.assertEqual(scores['forecast_games'], 891)
        self.assertEqual({m['settled'] for m in scores['models']}, {601,610})
        self.assertIsNone(scores['native_kalshi_accuracy'])

    def test_all_graphic_bytes_and_game_membership(self):
        rows = self.graphics['artifacts']
        self.assertEqual(self.graphics['forecast_source_release'], 'V138')
        self.assertEqual(self.graphics['forecast_snapshot_utc'], self.board['snapshot']['as_of'])
        self.assertEqual(self.graphics['native_runtime_qualification'], 'PASS_BOUNDED_NATIVE_QUALIFICATION')
        self.assertEqual(self.graphics['production_sustained_occupancy_gate'], 'NOT_ESTABLISHED_BY_PREPARATION')
        self.assertEqual(self.graphics['owner_execution']['observed_status'], 'RUNNING')
        self.assertEqual(self.graphics['owner_execution']['verified_scientific_return'], 'PENDING')
        upcoming = {g['game_id'] for g in self.board['games'] if not g['completed']}
        individuals = [a for a in rows if a['kind']=='individual_game']
        overviews = [a for a in rows if a['kind']=='weekly_overview']
        self.assertEqual(len(rows), 17)
        self.assertEqual(len(individuals), 11)
        self.assertEqual(len(overviews), 4)
        self.assertEqual({g for a in individuals for g in a['game_ids']}, upcoming)
        self.assertEqual({g for a in overviews for g in a['game_ids']}, upcoming)
        self.assertEqual(sum(len(a['game_ids']) for a in overviews), 11)
        self.assertEqual(sum(a['kind']=='unmatched_source_event' for a in rows), 1)
        for row in rows:
            raw = (ROOT / 'share-cards' / row['filename']).read_bytes()
            self.assertEqual(len(raw), row['bytes'])
            self.assertEqual(hashlib.sha256(raw).hexdigest(), row['sha256'])
            self.assertEqual(raw[:8], b'\x89PNG\r\n\x1a\n')
            self.assertEqual((int.from_bytes(raw[16:20], 'big'), int.from_bytes(raw[20:24], 'big')), (1080,1920))

    def test_exact_rebuild_and_embedded_data(self):
        spec = importlib.util.spec_from_file_location('v139_public_builder', BUILDER)
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        page = (ROOT/'index.html').read_text()
        self.assertEqual(builder.build(ROOT), page)
        self.assertEqual(builder.gallery(ROOT), (ROOT/'share-cards/index.html').read_text())
        match = re.search(r'<script id="review-data" type="application/json">(.*?)</script>', page, re.S)
        self.assertEqual(json.loads(match.group(1)), self.review)
        match = re.search(r'<script id="market-data" type="application/json">(.*?)</script>', page, re.S)
        self.assertEqual(json.loads(match.group(1)), self.markets)
        self.assertNotIn('__BOARD_GZIP_BASE64__', page)

    def test_page_logic_filters_missing_values_binary_choices_and_claim_mutations(self):
        script = r'''
const assert=require('node:assert/strict'),fs=require('node:fs'),zlib=require('node:zlib'),p=require('node:path');
const root=process.argv[1],api=require(p.resolve(root,'review.js'));
const review=JSON.parse(fs.readFileSync(p.join(root,'release-review.json')));
const board=JSON.parse(zlib.gunzipSync(fs.readFileSync(p.join(root,review.retained_board.filename))));
const markets=JSON.parse(fs.readFileSync(p.join(root,review.active_market_comparison.filename)));
assert.equal(api.verifyShape(board,review,markets),true);
assert.equal(api.filterGames(board.games,{population:'all'}).length,902);
assert.equal(api.filterGames(board.games,{population:'completed'}).length,891);
assert.equal(api.filterGames(board.games).length,11);
assert.ok(api.filterGames(board.games,{population:'all',query:'Liberty'}).every(g=>[g.home,g.away,g.home_conference,g.away_conference,g.venue].join(' ').toLowerCase().includes('liberty')));
assert.equal(api.filterGames(board.games,{population:'all',query:'__NO_SUCH_TEAM__'}).length,0);
assert.equal(api.number(null),'—');assert.equal(api.percent(null),'Held');assert.equal(api.number(0),'0.0');
assert.equal(api.winner({home:'Home',away:'Away',values:{expected_home_minus_away_margin:0}}),'Home');
assert.equal(api.chosenContract({terms_verified:true,probability_qualified:false,point_baseline_comparison_checked:true,point_baseline_side:'NO'}).side,'NO');
assert.equal(api.chosenContract({terms_verified:false,probability_qualified:true,side:'YES',side_probability:.7}).side,null);
assert.equal(api.filterMarkets(markets.quotes,'all','DraftKings').length,33);
assert.equal(api.filterMarkets(markets.quotes,'all','Kalshi').length,31);
assert.equal(api.filterMarkets(markets.quotes,'missing','DraftKings').length,0);
assert.match(api.time('2026-12-03T07:56:12.514804Z'),/Dec 2, 2026.*11:56 PM PST/);
const changed=structuredClone(review);changed.claims.new_forecasts_issued=true;assert.throws(()=>api.verifyShape(board,changed,markets));
const bad=structuredClone(markets);bad.quotes[0].native_contract_settlement_verified=true;assert.throws(()=>api.verifyShape(board,review,bad));
const missing=structuredClone(board);missing.games.pop();assert.throws(()=>api.verifyShape(missing,review,markets));
console.log('Public interaction-logic and failure cases: PASS');
'''
        result = subprocess.run(['node','-e',script,str(ROOT)],text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def test_public_payload_has_no_private_execution_or_identity_fields(self):
        forbidden = re.compile(r'(?:/home/sagemaker-user|s3://|arn:aws:|AKIA[0-9A-Z]{16}|private_feature_recipe|raw_provider_payload|BEGIN [A-Z ]*PRIVATE KEY)', re.I)
        forbidden_keys = {'access_token','api_key','credential','account_id','model_path','feature_columns','private_recipe','event_ticker','market_ticker','contract_id','provider_event_id'}
        def walk(value):
            if isinstance(value,dict):
                self.assertFalse(forbidden_keys.intersection(value), forbidden_keys.intersection(value))
                for item in value.values(): walk(item)
            elif isinstance(value,list):
                for item in value: walk(item)
        for value in (self.review,self.markets,self.graphics,self.board,self.prior_board,self.weekly):
            walk(value)
            self.assertIsNone(forbidden.search(json.dumps(value)))
        for file in ROOT.rglob('*'):
            if file.is_file() and file.suffix in {'.html','.css','.js','.md','.json'}:
                text = file.read_text()
                # The authenticated compressed board is scanned after decoding
                # above. Random base64 substrings are not credential evidence.
                text = re.sub(r'(<script id="retained-board-data" type="application/octet-stream">)[A-Za-z0-9+/=]+(</script>)', r'\1\2', text)
                self.assertIsNone(forbidden.search(text),str(file))


if __name__ == '__main__':
    unittest.main()
