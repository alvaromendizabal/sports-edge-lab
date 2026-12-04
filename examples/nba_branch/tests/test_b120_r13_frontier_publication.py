"""Guard the R13 public presentation against loss or relabeling of saved science.

These tests compare delivered artifacts with the authenticated retained board;
they do not import the presentation builder or fit, infer, refresh, or publish.
"""
from collections import Counter
from datetime import datetime
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import unittest


def repository_root():
    override = os.environ.get('SEL_NBA_FRONTIER_REVIEW_ROOT')
    if override:
        return Path(override).resolve()
    for parent in Path(__file__).resolve().parents:
        if (parent / 'tracks/nba/current/board.json.gz').is_file():
            return parent
    raise RuntimeError('NBA repository with retained board.json.gz is required')


class R13FrontierPublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = repository_root()
        cls.folder = cls.root / 'docs/nba/frontier'
        cls.source_gzip = (cls.root / 'tracks/nba/current/board.json.gz').read_bytes()
        cls.source_raw = gzip.decompress(cls.source_gzip)
        cls.source = json.loads(cls.source_raw)
        cls.frozen = cls.source['frozen_forecast_board']
        cls.original = {g['game_id']: g for g in cls.frozen['games']}
        cls.board = json.loads((cls.folder / 'frontier.json').read_bytes())
        cls.projected = {g['id']: g for g in cls.board['games']}
        cls.html = (cls.folder / 'index.html').read_text()
        cls.receipt = json.loads((cls.folder / 'projection_validation.json').read_bytes())
        # This test protects the exact dated R14 observation; R15 has its own status guards.
        cls.status = json.loads((cls.folder / 'r14_preparation_status.json').read_bytes())
        cls.winner_contracts = {}
        for row in cls.source.get('current_market_overlay', {}).get('winner_rows', []):
            contracts = [c for c in row['contracts'] if c.get('primary_contract')]
            if len(contracts) > 1:
                raise ValueError('Multiple original winner primaries')
            cls.winner_contracts[(row['game_id'], str(row['horizon_minutes']))] = contracts[0] if contracts else None

    def rows(self):
        for game in self.board['games']:
            for horizon, row in game['forecasts'].items():
                yield game, horizon, row, self.original[game['id']]['horizons'][horizon]

    def test_source_pin_and_standalone_payload_are_exact(self):
        self.assertEqual(hashlib.sha256(self.source_gzip).hexdigest(), self.receipt['canonical_gzip_sha256'])
        self.assertEqual(hashlib.sha256(self.source_raw).hexdigest(), self.receipt['canonical_decompressed_json_sha256'])
        match = re.search(r'<script id="frontier-data" type="application/json">(.*?)</script>', self.html, re.S)
        self.assertIsNotNone(match)
        self.assertEqual(json.loads(match.group(1)), self.board)
        self.assertNotRegex(self.html, r'<script\b[^>]*\bsrc=')

    def test_every_game_including_unpriced_games_survives(self):
        self.assertEqual(len(self.projected), len(self.board['games']))
        self.assertEqual(set(self.projected), set(self.original))
        self.assertEqual(self.board['manifest_count'], len(self.original))
        self.assertEqual(self.board['completed_count'], sum(g['completed'] for g in self.original.values()))
        lo, hi = self.board['window']
        pairs = (('date', 'pacific_date'), ('tip', 'tip_at_utc'), ('away', 'away'), ('home', 'home'),
                 ('completed', 'completed'), ('actual_away', 'away_score'), ('actual_home', 'home_score'))
        for game in self.board['games']:
            source = self.original[game['id']]
            for displayed, original in pairs:
                self.assertEqual(game[displayed], source[original], (game['id'], displayed))
            selected = source['completed'] or lo <= source['pacific_date'] <= hi
            expected = set(source['horizons']).intersection({'60', '120'}) if selected else set()
            self.assertEqual(set(game['forecasts']), expected, game['id'])
        december_seven = [g for g in self.board['games'] if g['date'] == '2026-12-07']
        self.assertEqual(len(december_seven), 4)
        self.assertTrue(all(set(g['forecasts']) == {'60', '120'} for g in december_seven))

    def test_replays_issues_horizons_and_exposure_are_not_reclassified(self):
        pairs = (('winner', 'predicted_winner'), ('lane', 'evidence_lane'),
                 ('issued', 'forecast_issued_at_utc'), ('computed', 'computed_at_utc'),
                 ('cutoff', 'nominal_cutoff_at_utc'), ('prior_exposure', 'prior_test_exposure'))
        for game, horizon, row, original in self.rows():
            for displayed, source in pairs:
                self.assertEqual(row[displayed], original.get(source), (game['id'], horizon, displayed))
            if row['lane'] == 'RETROSPECTIVE_REPLAY':
                self.assertIsNone(row['issued'], 'Retrospective replays cannot acquire issue times')
            self.assertTrue(row['prior_exposure'], 'The R11 exposed history must remain labeled')
        self.assertEqual(self.board['source_asof'], self.frozen['source_as_of_at_utc'])
        self.assertEqual(self.board['forecast_projected'], self.frozen['projected_at_utc'])
        self.assertIs(self.board['source_refresh_by_page'], False)
        self.assertEqual(self.board['new_main_campaign_fits'], 0)

    def test_selected_markets_preserve_authentic_primary_rules_and_quotes(self):
        for game, horizon, row, original in self.rows():
            primaries = [c for c in original.get('contracts', []) if c.get('primary_strike')]
            expected = {
                'spread': [c for c in primaries if c.get('variable') in ('home_margin', 'away_margin')],
                'total_market': [c for c in primaries if c.get('variable') == 'total'],
                'winner_market': [self.winner_contracts[(game['id'], horizon)]]
                    if self.winner_contracts.get((game['id'], horizon)) else [],
            }
            for target, candidates in expected.items():
                self.assertLessEqual(len(candidates), 1)
                displayed = row[target]
                if not candidates:
                    self.assertIsNone(displayed, (game['id'], horizon, target))
                    continue
                source = candidates[0]
                for key, source_key in (('contract', 'contract_id'), ('proposition', 'proposition'),
                        ('side', 'most_probable_side'), ('operator', 'operator'), ('strike', 'strike'),
                        ('variable', 'variable'), ('overtime', 'overtime_included'),
                        ('observed', 'observed_at_utc'), ('correct', 'correct')):
                    self.assertEqual(displayed[key], source.get(source_key), (game['id'], horizon, target, key))
                self.assertIn(displayed['side'], ('YES', 'NO'))
                self.assertEqual(displayed['probability'], round(source['chosen_side_probability'], 4))
                self.assertIs(displayed['quote_current'], False)
                self.assertIs(displayed['fees_qualified'], False)
                prices = source.get('observed_prices', source)
                for key in ('yes_bid', 'yes_ask', 'no_bid', 'no_ask'):
                    value = prices.get(key)
                    self.assertEqual(displayed[key], round(value, 4) if value is not None else None)

    def test_headline_metrics_keep_exact_cohorts_and_full_denominators(self):
        for source_key, public_key in (('performance', 'performance'), ('spread_total_performance', 'side_performance')):
            original = [{k: v for k, v in p.items() if k != 'missing_or_settlement_status_game_ledger'}
                        for p in self.frozen[source_key] if p['horizon_minutes'] in (60, 120)]
            self.assertEqual(self.board[public_key], original)
        counted = Counter()
        for game, horizon, row, _ in self.rows():
            if not game['completed']:
                continue
            for target, key in (('spread', 'spread'), ('total', 'total_market')):
                market = row[key]
                if market and market['settlement'] == 'SETTLED':
                    self.assertIn(market['correct'], (0, 1), 'Binary contracts cannot receive pushes or half credit')
                    counted[(horizon, target, 'settled')] += 1
                    counted[(horizon, target, 'correct')] += market['correct']
        for metric in self.board['side_performance']:
            horizon, target = str(metric['horizon_minutes']), metric['target']
            self.assertEqual(metric['full_completed_game_denominator'], self.board['completed_count'])
            self.assertEqual(metric['settled'], counted[(horizon, target, 'settled')])
            self.assertEqual(metric['correct'], counted[(horizon, target, 'correct')])
            self.assertEqual(metric['missing_completed_games'] + metric['settled'], self.board['completed_count'])
            self.assertIs(metric['half_credit_used'], False)
            if not metric['settled']:
                self.assertIsNone(metric['accuracy'])

    def test_display_strings_come_from_original_values_without_double_rounding(self):
        for game, horizon, row, original in self.rows():
            display = row['display']
            total, margin = original['expected_total'], original['expected_away_minus_home_margin']
            self.assertEqual(display['winner_probability'], format(original['win_probability'] * 100, '.1f'))
            self.assertEqual(display['total'], format(total, '.1f'))
            self.assertEqual(display['away_score'], format((total + margin) / 2, '.1f'))
            self.assertEqual(display['home_score'], format((total - margin) / 2, '.1f'))
            precision = '.2f' if abs(margin) < .1 else '.1f'
            self.assertEqual(display['margin'], format(abs(margin), precision))
            if float(display['margin']) == 0:
                self.assertEqual(display['margin_label'], 'Even · rounded center')
            else:
                favorite = game['a'] if margin > 0 else game['h']
                self.assertEqual(display['margin_label'], favorite + ' +' + display['margin'])
        examples = {'0022600337': ('margin_label', 'MIA +13.5'),
                    '0022600340': ('margin_label', 'POR +11.5'),
                    '0022601207': ('winner_probability', '54.0')}
        for identity, (field, value) in examples.items():
            self.assertEqual(self.projected[identity]['forecasts']['60']['display'][field], value)

    def test_public_payload_does_not_disclose_runtime_or_exact_model_recipes(self):
        forbidden_keys = {'candidate_id', 'model_path', 'model_configuration', 'hyperparameters',
                          'coefficients', 'feature_names', 'selected_features', 'estimator_state',
                          'access_token', 'secret_access_key', 'session_token', 's3_bucket',
                          's3_key', 'account_id', 'aws_account_id'}
        def inspect(value):
            if isinstance(value, dict):
                self.assertFalse(forbidden_keys.intersection(str(k).lower() for k in value))
                for child in value.values():
                    inspect(child)
            elif isinstance(value, list):
                for child in value:
                    inspect(child)
        inspect(self.board)
        inspect(self.status)
        for game, horizon, row, original in self.rows():
            for target, model in row['models'].items():
                self.assertEqual(set(model), {'alias', 'family'})
                self.assertEqual(model['family'], original['models'][target].get('family'))
        payload = self.html + json.dumps(self.status)
        for forbidden in ('/home/', '/workspace/', 's3://',
                          'aws_secret_access_key', 'sha256sum -c', 'SPORTS_EDGE_LAB_NBA_'):
            self.assertNotIn(forbidden, payload)
        self.assertNotRegex(payload, r'arn:aws[^:\s]*:[^:\s]*:[^:\s]*:\d{12}:')
        self.assertNotRegex(payload, r'sagemaker-sports-edge-lab-\d{12}')
        self.assertNotRegex(payload, r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b')

    def test_preparation_progress_and_science_checkpoint_have_separate_clocks(self):
        # Preserve the dated R13-preparation observation of the R12 interruption.
        historical = self.status['earlier_preparation_execution_statuses'][0]
        execution = historical['latest_actual_owner_execution']
        self.assertNotIn('latest_checkpoint_observed_at_utc', execution)
        checkpoint = datetime.fromisoformat(execution['latest_durable_scientific_checkpoint_at_utc'].replace('Z', '+00:00'))
        progress = datetime.fromisoformat(execution['last_runtime_component_progress_at_utc'].replace('Z', '+00:00'))
        self.assertLess(checkpoint, progress)
        self.assertIs(execution['runtime_component_progress_is_scientific_checkpoint'], False)
        self.assertIsNone(execution['final_whole_invocation_fit_counts'])
        self.assertIs(execution['compact_diagnostic_is_complete_scientific_return'], False)
        prepared = self.status['prepared_release']
        self.assertIs(prepared['research_completed'], False)
        self.assertIs(prepared['engineering_fits_are_campaign_results'], False)
        self.assertEqual(prepared['new_main_campaign_results'], 0)
        self.assertEqual(prepared['new_canonical_or_exploratory_champions'], 0)

    def test_dated_r14_status_preserves_partial_science_and_dated_forecasts(self):
        prepared = self.status['prepared_release']
        current = self.status['latest_actual_owner_execution']
        self.assertEqual(prepared['release'], 'B120 R14')
        self.assertEqual(current['release'], 'B120 R13')
        self.assertFalse(prepared['main_owner_campaign_launched_by_preparer'])
        self.assertFalse(current['execution_complete'])
        self.assertFalse(current['known_component_fit_counts']['fit_counts_complete'])
        self.assertEqual(current['frozen_current_application']['failed_tasks'], 0)
        self.assertEqual(current['registered_frontier_first_tranche']['stage_failures'], 1)
        self.assertEqual(current['registered_frontier_first_tranche']['completed_tasks'], 0)
        self.assertTrue(current['return_integrity']['full_payload_readback_verified'])
        self.assertEqual(len(current['unresolved_acceptance_gate_ids']), 9)
        self.assertFalse(current['new_R13_forecast_values_published_in_this_status_update'])
        basis = self.status['published_forecast_basis']
        self.assertEqual(basis['release'], 'B120 R11')
        self.assertEqual(basis['completed_games'], self.board['completed_count'])
        historical = self.status['earlier_preparation_execution_statuses'][0]
        self.assertEqual(basis, historical['published_forecast_basis'])
        archived = json.loads((self.root / 'tracks/nba/reports/b120_r13_preparation_status.json').read_bytes())
        self.assertEqual(historical, archived)
        self.assertEqual(current['current_source_inventory']['completed_games'], 321)
        self.assertIn('R14 prepared and qualified', self.html)
        self.assertIn('full fit accounting remains incomplete', self.html)
        self.assertEqual(self.status['research_scope']['registered_configurations'], 284)
        self.assertFalse(self.status['research_scope']['registered_configurations_are_completed_experiments'])

    def test_later_injury_context_remains_separate_from_saved_forecasts(self):
        context = self.board['injury_context']
        self.assertEqual(context['scope'], 'SELECTED_STATUS_CONTEXT_ONLY')
        self.assertEqual(context['report_at_utc'], '2026-12-03T00:45:00Z')
        self.assertEqual(context['observed_at_utc'], '2026-12-03T01:05:32Z')
        self.assertEqual(context['source_url'],
                         'https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_07_45PM.pdf')
        self.assertEqual(context['source_report_pages'], 9)
        for field in ('complete_player_coverage_claimed', 'medical_reasons_included',
                      'source_bytes_hash_verified', 'incorporated_into_saved_R11_inputs',
                      'forecasts_reissued', 'phone_graphics_changed'):
            self.assertIs(context[field], False, field)
        self.assertEqual(context['model_inference_calls'], 0)
        report = datetime.fromisoformat(context['report_at_utc'].replace('Z', '+00:00'))
        observed = datetime.fromisoformat(context['observed_at_utc'].replace('Z', '+00:00'))
        self.assertLess(datetime.fromisoformat(self.board['source_asof']), report)
        self.assertLess(datetime.fromisoformat(self.board['forecast_projected']), report)
        self.assertLess(report, observed)
        selected = {g['id']: g for g in self.board['games'] if 'current_context' in g}
        self.assertEqual(set(selected), {'0022600334', '0022600335', '0022600337',
                                        '0022600338', '0022600340'})
        self.assertEqual(len(selected), context['game_count'])
        self.assertEqual(sum(len(g['current_context']['selected_statuses'])
                             for g in selected.values()), context['selected_player_count'])
        self.assertEqual(context['selected_player_count'], 19)
        for identity, game in selected.items():
            later = game['current_context']
            self.assertEqual(later['game_id'], identity)
            self.assertEqual(later['pacific_date'], game['date'])
            self.assertEqual(later['matchup'], game['a'] + '@' + game['h'])
            self.assertFalse(game['completed'])
            self.assertLess(observed, datetime.fromisoformat(game['tip'].replace('Z', '+00:00')))
            for row in game['forecasts'].values():
                self.assertNotIn('current_context', row)
                self.assertNotIn('injury_context', row)
                self.assertLess(datetime.fromisoformat(row['issued'].replace('Z', '+00:00')), report)
            for player in later['selected_statuses']:
                self.assertEqual(set(player), {'team', 'player', 'status'})
                self.assertIn(player['team'], (game['a'], game['h']))
        pending = selected['0022600340']['current_context']
        self.assertEqual(pending['selected_statuses'], [])
        self.assertEqual(pending['team_report_status'],
                         {'UTA': 'NOT_YET_SUBMITTED', 'POR': 'NOT_YET_SUBMITTED'})
        # Removing only the additive context must recover the exact reviewed R11
        # public projection: all forecasts, clocks, markets and metrics included.
        original_projection = json.loads(json.dumps(self.board))
        original_projection.pop('injury_context')
        for game in original_projection['games']:
            game.pop('current_context', None)
        encoded = json.dumps(original_projection, separators=(',', ':'), ensure_ascii=False)
        encoded = encoded.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026') + '\n'
        self.assertEqual(hashlib.sha256(encoded.encode()).hexdigest(),
                         'b89ac43de141d3d6345a95cee16fd88b6070fd3d6ad1c5a7ddb5f11402cf9057')

    def test_actual_javascript_uses_preserved_strings_and_filters(self):
        # Author display rules must not override the native hidden attribute.
        self.assertRegex(self.html, r'\[hidden\]\s*\{\s*display\s*:\s*none\s*!important\s*;?\s*\}')
        node = shutil.which('node')
        if not node:
            self.skipTest('Node unavailable; Python data-boundary checks remain required')
        harness = r'''
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(process.argv[2],'utf8');
const packed=html.match(/<script id="frontier-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const script=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
const nodes={};for(const id of ['metrics','metricnote','date','search','horizon','games','result-count','view-label','more','window-note','print'])nodes['#'+id]={value:id==='horizon'?'60':'',innerHTML:'',textContent:'',hidden:false,addEventListener(){}};
const buttons=['upcoming','completed','season'].map(view=>({dataset:{view},addEventListener(){},setAttribute(){}}));
const context=vm.createContext({document:{getElementById(){return {textContent:packed}},querySelector(s){assert(nodes[s],s);return nodes[s]},querySelectorAll(){return buttons}},window:{print(){}},console});
vm.runInContext(script,context,{timeout:3000});
assert(nodes['#result-count'].innerHTML.includes('29 games'));
assert(nodes['#games'].innerHTML.includes('MIA +13.5'));
assert(nodes['#games'].innerHTML.includes('POR +11.5'));
assert(vm.runInContext("gamecard(D.games.find(g=>g.id==='0022601207'))",context).includes('54.0%'));
assert.strictEqual(nodes['#more'].hidden,true);assert(!/Show -\d/.test(nodes['#more'].textContent));
nodes['#date'].value='2026-12-03';vm.runInContext('render();',context);assert(nodes['#result-count'].innerHTML.includes('3 games'));
assert.strictEqual(nodes['#more'].hidden,true);assert.strictEqual(nodes['#more'].textContent,'Show more games');
const injury=vm.runInContext("availability(D.games.find(g=>g.id==='0022600335'))",context);
assert(injury.includes('Rudy Gobert'));assert(injury.includes('Questionable'));
assert(injury.includes(vm.runInContext('clock(D.injury_context.report_at_utc)',context)));
assert(injury.includes(vm.runInContext('clock(D.injury_context.observed_at_utc)',context)));
assert(injury.includes('not incorporated into saved R11 inputs'));assert(injury.includes('not a complete availability list'));
const pending=vm.runInContext("availability(D.games.find(g=>g.id==='0022600340'))",context);
assert(pending.includes('UTA'));assert(pending.includes('POR'));assert(pending.includes('not yet submitted'));
assert.strictEqual((pending.match(/Missing submission does not mean healthy/g)||[]).length,2);
nodes['#date'].value='';
vm.runInContext("view='completed';dates();render();",context);assert(nodes['#result-count'].innerHTML.includes('311 games'));assert(nodes['#metrics'].innerHTML.includes('3/7'));
assert.strictEqual(nodes['#more'].hidden,false);assert.strictEqual(nodes['#more'].textContent,'Show 30 more games');
nodes['#horizon'].value='120';vm.runInContext('render();',context);assert(nodes['#metrics'].innerHTML.includes('1/5'));
vm.runInContext("view='season';dates();render();",context);assert(nodes['#result-count'].innerHTML.includes('1,226 games'));
nodes['#date'].value='2026-12-07';vm.runInContext('render();',context);assert(nodes['#result-count'].innerHTML.includes('4 games'));
nodes['#search'].value='Brooklyn';vm.runInContext('render();',context);assert(nodes['#result-count'].innerHTML.includes('1 games'));
assert.strictEqual(nodes['#more'].hidden,true);assert.strictEqual(nodes['#more'].textContent,'Show more games');
nodes['#search'].value='no-such-team';vm.runInContext('render();',context);assert(nodes['#result-count'].innerHTML.includes('0 games'));
assert.strictEqual(nodes['#more'].hidden,true);assert.strictEqual(nodes['#more'].textContent,'Show more games');
const noAsk=vm.runInContext("(()=>{const g=JSON.parse(JSON.stringify(D.games.find(g=>g.forecasts['120']?.winner_market)));const c=g.forecasts['120'].winner_market;c.yes_ask=null;c.no_ask=null;c.display.selected_ask=null;return gamecard(g)})()",context);
assert(noAsk.includes('Ask unavailable'));assert(!noAsk.includes('0.0¢ observed ask'));
console.log('PASS_PUBLIC_RENDERER_BOUNDARIES');
'''
        result = subprocess.run([node, '-', str(self.folder / 'index.html')], input=harness,
                                text=True, capture_output=True, timeout=10, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('PASS_PUBLIC_RENDERER_BOUNDARIES', result.stdout)


if __name__ == '__main__':
    unittest.main()

