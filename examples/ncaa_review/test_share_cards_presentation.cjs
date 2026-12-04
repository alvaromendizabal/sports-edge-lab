/* Invented probability/price fixtures and the explicitly published source
 * projection. No new provider retrievals or model forecasts. */
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const P = require('../../docs/ncaa/share_cards_presentation.js');

function position() {
  return {
    contract_id: 'invented-spread', target: 'margin', primary_strike: true,
    horizon_minutes: 60, selected_side: 'YES', selected_side_probability: 0.70,
    yes_probability: 0.70, no_probability: 0.30, proposition: 'Invented Home wins by more than 7',
    strike: 7, operator: '>', model_id: 'invented-model', candidate_status: 'POINT_SIDE_BASELINE',
    market_quote_time: '2026-11-30T19:00:00Z', status: 'pending',
    price_comparison: {
      most_probable_side: 'YES', best_net_return_side: 'NO',
      net_return_qualification: 'OBSERVED_PRICE_AND_EXPLICIT_FEE',
      sides: {
        YES: {probability: 0.70, observed_ask: 0.75, fee_per_unit: 0.02,
          executable_unit_at_observation: true, expected_net_per_unit: -0.07},
        NO: {probability: 0.30, observed_ask: 0.20, fee_per_unit: 0.01,
          executable_unit_at_observation: true, expected_net_per_unit: 0.09}
      }
    }
  };
}
function card(p = position()) {
  return {league: 'ncaam', event_id: 'invented-event', home_team: 'Invented Home', away_team: 'Invented Away',
    completed: false, source_status: 'scheduled', this_week_pacific: true, preferred_spread: p, preferred_total: null, winner: null,
    expected_total: null, expected_home_minus_away_margin: null, kalshi_positions: p ? [p] : [],
    event_time_pacific: '2026-11-30T12:30:00-08:00', source_observed_at: '2026-11-30T18:00:00Z',
    evaluation_role: 'EXPOSED_TEST_EVALUATION'};
}
function payload(c = card()) {
  return {asof_utc: '2026-11-30T19:30:00Z', games: [c], rankings: {ncaam: {net_return: c.preferred_spread ? [{rank: 1, event_id: c.event_id,
    contract_id: c.preferred_spread.contract_id, target: 'margin', side: 'NO',
    expected_net_per_unit: c.preferred_spread.price_comparison.sides.NO.expected_net_per_unit}] : []},
    ncaaw: {net_return: []}}, source_projection: {release_label: 'Invented renderer fixture'}};
}

test('source status uses the fixed review cutoff for future, reached and past starts', () => {
  const data = payload(), c = data.games[0]; c.evaluation_role = 'CURRENT_PREGAME';
  const original = JSON.stringify(c);
  assert.equal(P.gameState(c, data).label, 'Upcoming at review');
  assert.equal(P.gameState(c, data).detail, 'At last capture: scheduled');
  data.presentation_review_prepared_at = '2026-11-30T20:30:00Z';
  assert.equal(P.gameState(c, data).label, 'Result not refreshed');
  data.presentation_review_prepared_at = '2026-12-01T07:49:55Z';
  assert.equal(P.gameState(c, data).label, 'Result not refreshed');
  assert.equal(P.evaluationLabel(c, data), 'Result not refreshed');
  assert.equal(JSON.stringify(c), original);
  assert.doesNotMatch(P.gameState.toString(), /Date\.now/);
});
test('completed games and missing clocks have explicit non-inferred display status', () => {
  const c = card(), data = payload(c);
  assert.equal(P.gameState(c, {}).label, 'Review time unavailable');
  assert.equal(P.gameState(c, {...data, presentation_review_prepared_at: 'invalid'}).label, 'Review time unavailable');
  c.event_time_pacific = null;
  assert.equal(P.gameState(c, data).label, 'Game time unavailable');
  c.completed = true;
  assert.equal(P.gameState(c, {}).label, 'Completed');
});
test('past-start cards retain observations but do not appear as upcoming returns or pregame exports', () => {
  const data = payload(), c = data.games[0]; c.evaluation_role = 'CURRENT_PREGAME';
  data.presentation_review_prepared_at = '2026-12-01T07:49:55Z';
  const original = JSON.stringify(data);
  const board = P.returnBoard(data);
  assert.equal(board.rows.length, 0);
  assert.equal(board.unsupportedRows, 1);
  const svg = P.cardSvg(c, data);
  assert.match(svg, /Result not refreshed/);
  assert.match(svg, /At last capture: scheduled/);
  assert.doesNotMatch(svg, /Current pregame/);
  assert.equal(JSON.stringify(data), original);
});

test('most likely YES and best quoted return NO remain separate', () => {
  const p = position();
  assert.deepEqual(P.mostLikely(p), {side: 'YES', probability: 0.70});
  assert.equal(P.bestReturn(p).side, 'NO');
  assert.equal(P.bestReturn(p).net, 0.09);
  const html = P.positionHtml(p, 'Preferred spread');
  assert.match(html, /Most likely side<\/span><strong>YES · 70\.0%/);
  assert.match(html, /Best return at quoted prices<\/span><strong>NO · 30\.0%/);
  assert.match(html, /\+\$0\.0900 expected net per contract after fees/);
  assert.match(html, /Observed ask \$0\.2000 · fee \$0\.0100 per contract/);
  assert.match(html, /Quote observed 2026-11-30T19:00:00Z/);
});
function reviewedTerms() {
  return {status: 'VERIFIED_EXACT_REVIEWED_JOIN', period: 'full_game', includes_overtime: true,
    postponement_rule: 'Invented postponement <rule>', void_rule: 'Invented exceptional settlement',
    settlement_scope_id: 'invented-scope', source: {provider: 'Kalshi', metadata_observed_at: '2026-11-30T18:59:00Z',
      metadata_sha256: 'a'.repeat(64), contract_sha256: 'b'.repeat(64)},
    reviewed_terms: {bytes: 100, sha256: 'c'.repeat(64)},
    official_terms: {url: 'https://assets.kalshi.com/contract_terms/BASKETBALLSPREADS.pdf', bytes: 100,
      sha256: 'd'.repeat(64), retrieved_at_utc: '2026-11-01T00:00:00Z'},
    review: {parser_version: 'invented-parser', ledger_sha256: 'e'.repeat(64), record_sha256: 'f'.repeat(64)},
    hints: {period_basis: 'Invented period proof', normal_resolution_only: true, fair_price_is_not_binary_no: true,
      historical_asof_or_rights_qualification_inferred: false}, private_extra: 'PRIVATE-DO-NOT-EXPORT'};
}
test('verified exact rules are visible while original sides, prices and clocks remain unchanged', () => {
  const p = position(); p.operator = 'gt'; p.coordinate = 'home_minus_away';
  p.metadata_observed_at = '2026-11-30T18:59:00Z'; p.contract_terms = reviewedTerms();
  const saved = JSON.stringify(p), html = P.positionHtml(p, 'Spread');
  assert.match(html, /Strictly greater than 7 · home minus away/);
  assert.match(html, /Full game · overtime included/);
  assert.match(html, /Invented postponement &lt;rule&gt;/);
  assert.match(html, /fair-price exception is not a resolved NO/);
  assert.match(html, /href="https:\/\/assets\.kalshi\.com\/contract_terms\/BASKETBALLSPREADS.pdf"/);
  assert.match(html, /Native metadata SHA-256/);
  assert.match(html, /Quote observed 2026-11-30T19:00:00Z/);
  assert.doesNotMatch(html, /PRIVATE-DO-NOT-EXPORT/);
  const svg = P.cardSvg(card(p), payload(card(p)));
  assert.match(svg, /Full game · overtime included · exact rules on board/);
  assert.match(svg, /reviewed_terms_sha256/);
  assert.doesNotMatch(svg, /PRIVATE-DO-NOT-EXPORT/);
  assert.equal(JSON.stringify(p), saved);
});
test('missing or unverified terms stay unavailable and unsafe links are never rendered', () => {
  const p = position(); p.operator = 'gt'; p.coordinate = 'home_minus_away'; p.metadata_observed_at = '2026-11-30T18:59:00Z';
  assert.match(P.positionHtml(p, 'Spread'), /Settlement details unavailable/);
  for (const change of [t => { t.official_terms.url = 'javascript:alert(1)'; },
    t => { t.source.metadata_observed_at = '2026-11-30T18:58:00Z'; },
    t => { t.includes_overtime = null; }, t => { t.reviewed_terms.sha256 = null; },
    t => { t.settlement_scope_id = null; }]) {
    p.contract_terms = reviewedTerms(); change(p.contract_terms);
    const html = P.positionHtml(p, 'Spread');
    assert.match(html, /Settlement details unavailable/);
    assert.doesNotMatch(html, /<a href=|Full game · overtime included/);
    assert.doesNotMatch(P.cardSvg(card(p), payload(card(p))), /official_terms_url/);
  }
  p.contract_terms = {status: 'UNAVAILABLE', reason: 'AMBIGUOUS_SAME_CLOCK_REVIEW_WITNESSES'};
  assert.match(P.positionHtml(p, 'Spread'), /Ambiguous same clock review witnesses/i);
});
test('missing fee evidence never becomes zero fee or displayed net', () => {
  const p = position(); p.price_comparison.sides.NO.fee_per_unit = null;
  assert.equal(P.bestReturn(p), null);
  assert.doesNotMatch(P.positionHtml(p, 'Spread'), /\+\$0\.0900/);
  assert.match(P.positionHtml(p, 'Spread'), /explicit fee evidence are required/);
});
test('a recorded zero fee is supported; executable requires literal true', () => {
  const p = position(); p.price_comparison.sides.NO.fee_per_unit = 0;
  p.price_comparison.sides.NO.expected_net_per_unit = 0.10;
  assert.equal(P.bestReturn(p).fee, 0);
  p.price_comparison.sides.NO.executable_unit_at_observation = 1;
  assert.equal(P.bestReturn(p), null);
});
test('unqualified, missing-time or inconsistent-price records remain unavailable', () => {
  for (const mutate of [
    p => { p.market_quote_time = null; },
    p => { p.price_comparison.net_return_qualification = 'UNAVAILABLE_EXECUTABLE_PRICE_OR_FEE'; },
    p => { p.price_comparison.sides.NO.expected_net_per_unit = 0.25; },
    p => { p.price_comparison.sides.NO.executable_unit_at_observation = false; },
    p => { p.price_comparison.best_net_return_side = 'PUSH'; }
  ]) {
    const p = position(); mutate(p);
    assert.equal(P.bestReturn(p), null);
  }
});
test('negative best return remains negative in cards and ranking', () => {
  const p = position(); p.price_comparison.sides.NO.observed_ask = 0.35;
  p.price_comparison.sides.NO.expected_net_per_unit = -0.06;
  const data = payload(card(p)), board = P.returnBoard(data);
  assert.equal(board.rows.length, 1);
  assert.equal(board.rows[0].best.net, -0.06);
  assert.match(P.positionHtml(p, 'Spread'), /negative expected return/);
  assert.match(P.returnBoardHtml(board), /Negative expected return/);
  assert.equal(P.gameNetIndex(board).get('ncaam:invented-event'), -0.06);
});
test('return rankings require an exact primary contract, side, horizon and saved amount', () => {
  for (const mutate of [
    d => { d.rankings.ncaam.net_return[0].side = 'YES'; },
    d => { d.rankings.ncaam.net_return[0].contract_id = 'different'; },
    d => { d.rankings.ncaam.net_return[0].expected_net_per_unit = 0.20; },
    d => { d.games[0].preferred_spread.primary_strike = false; },
    d => { d.games[0].preferred_spread.horizon_minutes = 120; },
    d => { d.games[0].completed = true; }
  ]) {
    const data = payload(); mutate(data); const board = P.returnBoard(data);
    assert.equal(board.rows.length, 0);
    assert.equal(board.unsupportedRows, 1);
  }
});
test('men and women retain separate ranks and respect league and text filters', () => {
  const data = payload(), women = card(); women.league = 'ncaaw'; women.away_team = 'Invented Women';
  data.games.push(women);
  data.rankings.ncaaw.net_return = [structuredClone(data.rankings.ncaam.net_return[0])];
  assert.deepEqual(P.returnBoard(data).rows.map(r => [r.league, r.rank]), [['ncaam', 1], ['ncaaw', 1]]);
  assert.equal(P.returnBoard(data, {league: 'ncaaw'}).rows[0].league, 'ncaaw');
  assert.equal(P.returnBoard(data, {query: 'Invented Women'}).rows.length, 1);
});
test('empty current cards produce no synthetic selection, quote or ranking', () => {
  const data = payload(card(null)), board = P.returnBoard(data);
  assert.equal(board.rows.length, 0);
  assert.equal(P.bestReturn(null), null);
  assert.equal(P.mostLikely(null), null);
  assert.match(P.positionHtml(null, 'Spread'), /Most likely side/);
  assert.match(P.positionHtml(null, 'Spread'), /Best return at quoted prices/);
  assert.doesNotMatch(P.positionHtml(null, 'Spread'), /\$0\.0000|<strong>YES|<strong>NO/);
  assert.match(P.returnBoardHtml(board), /no qualified quoted-price and fee comparisons/);
});
test('provenance labels are readable while the original payload stays unchanged', () => {
  const data = payload(), before = JSON.stringify(data);
  P.returnBoard(data); P.positionHtml(data.games[0].preferred_spread, 'Spread'); P.cardSvg(data.games[0], data);
  assert.equal(JSON.stringify(data), before);
  assert.equal(P.label('EXPOSED_TEST_EVALUATION'), 'Previously inspected test season');
  assert.equal(P.label('REPLAY_RECONSTRUCTION_NOT_ISSUED'), 'Reconstruction · not originally issued');
  assert.equal(P.label('NEW_UNCLASSIFIED_PROVENANCE'), 'New unclassified provenance');
});
test('phone SVG preserves the two decisions, net, fee, source and quote clock', () => {
  const data = payload(), svg = P.cardSvg(data.games[0], data);
  assert.match(svg, /Most likely side: YES · 70\.0%/);
  assert.match(svg, /Best return at quoted prices: NO/);
  assert.match(svg, /\+\$0\.0900 expected net \/ contract after fees/);
  assert.match(svg, /fee \$0\.0100/);
  assert.match(svg, /2026-11-30T19:00:00Z/);
  assert.match(svg, /2026-11-30T18:00:00Z/);
  assert.match(svg, /saved-clock-evidence/);
  assert.match(svg, /Source observed: Nov 30, 2026 · 10:00 a\.m\. PT/);
  assert.match(svg, /width="1080" height="1920"/);
});
test('preferred contracts retain saved horizons, cutoffs, strike and model identities in HTML and phone exports', () => {
  const p = position();
  p.forecast_horizon = 'Recorded early issue';
  p.feature_cutoff = '2026-11-30T18:45:00Z';
  p.forecast_issued_at = '2026-11-30T18:50:00Z';
  const data = payload(card(p)), before = JSON.stringify(data);
  const html = P.positionHtml(p, 'Spread'), svg = P.cardSvg(data.games[0], data);
  assert.match(html, /saved horizon Recorded early issue/);
  assert.match(html, /Feature cutoff 2026-11-30T18:45:00Z/);
  assert.match(html, /forecast issued 2026-11-30T18:50:00Z/);
  assert.match(svg, /Strike: &gt; 7 · Saved horizon: Recorded early issue/);
  assert.match(svg, /Spread model: invented-model/);
  assert.match(svg, /invented-spread/);
  assert.equal(JSON.stringify(data), before);
  delete p.forecast_horizon;
  assert.equal(P.forecastHorizon(p), 'T−60 min (nominal)');
  p.horizon_minutes = null;
  assert.equal(P.forecastHorizon(p), 'Unavailable');
});
test('untrusted labels and propositions are escaped as text', () => {
  const p = position(); p.proposition = '<script>invented</script>';
  p.model_id = '<img src=x onerror=alert(1)>';
  const html = P.positionHtml(p, '<b>Spread</b>');
  assert.doesNotMatch(html, /<script>|<img |<b>Spread/);
  assert.match(html, /&lt;script&gt;invented&lt;\/script&gt;/);
  const data = payload(card(p)), svg = P.cardSvg(data.games[0], data);
  assert.doesNotMatch(svg, /<script>|<img |<image |<foreignObject/);
  assert.match(svg, /&lt;script&gt;invented&lt;\/script&gt;/);
});
test('exact served script keeps all current rows visible and empty return sorting unavailable', () => {
  const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
  const html = fs.readFileSync(path.join(__dirname, '../../docs/ncaa/share-cards.html'), 'utf8');
  const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(match => match[1]).filter(Boolean);
  const data = JSON.parse(fs.readFileSync(path.join(__dirname, '../../docs/ncaa/share_cards_latest.json'), 'utf8'));
  const nodes = new Map();
  const initial = {league: 'all', view: 'week', search: '', sort: 'time'};
  const document = {getElementById(id) {
    if (!nodes.has(id)) nodes.set(id, {value: initial[id] || '', innerHTML: '', textContent: '',
      addEventListener() {}, option: {}, querySelector() { return this.option; }});
    return nodes.get(id);
  }};
  const context = vm.createContext({globalThis: {NCAAShareCardPresentation: P}, document, URL, setTimeout,
    location: {origin: 'https://example.invalid', pathname: '/share-cards.html'}});
  for (const script of scripts) vm.runInContext(script, context);
  const count = () => Number(nodes.get('count').textContent.split(' ')[0]);
  assert.equal(count(), data.games.filter(c => c.this_week_pacific).length);
  assert.match(nodes.get('net-return-board').innerHTML, /no qualified quoted-price and fee comparisons/);
  assert.equal(nodes.get('sort').option.disabled, true);
  assert.match(nodes.get('cards').innerHTML, /data-download-card/);
  assert.match(nodes.get('cards').innerHTML, /Completed|Result not refreshed|Upcoming at review/);
  assert.match(nodes.get('cards').innerHTML, /At last capture: (scheduled|completed)/);
  assert.doesNotMatch(nodes.get('cards').innerHTML, /Current pregame/);
  nodes.get('league').value = 'ncaaw'; vm.runInContext('render()', context);
  assert.equal(count(), data.games.filter(c => c.this_week_pacific && c.league === 'ncaaw').length);
  nodes.get('league').value = 'all'; nodes.get('view').value = 'all'; vm.runInContext('render()', context);
  assert.equal(count(), data.games.length);
  assert.match(nodes.get('release').textContent, /^R58/);
  assert.match(nodes.get('release').textContent, /main run failed/);
  assert.doesNotMatch(nodes.get('release').textContent, /[0-9a-f]{64}|STATIC_PROJECTION/);
  assert.match(nodes.get('subtitle').textContent, /Review prepared.*PT/);
  assert.match(nodes.get('source-last-observation').textContent, /Dec 1, 2026.*11:15 a\.m\. PT/);
  assert.match(nodes.get('release-evidence').innerHTML, /Release source SHA-256/);
  assert.match(nodes.get('release-evidence').innerHTML, new RegExp(data.release_source_sha256));
  context.location.origin = new URL(data.source_projection.canonical_public_url).origin;
  context.location.pathname = '/';
  vm.runInContext(scripts[scripts.length - 1], context);
  assert.equal(nodes.get('serving-context').textContent, 'Live public board');
  context.location.pathname = '/index.html';
  vm.runInContext(scripts[scripts.length - 1], context);
  assert.equal(nodes.get('serving-context').textContent, 'Live public board');
});

test('completed cards and phone exports match every saved source score without creating predictions', () => {
  const fs = require('node:fs'), path = require('node:path'), zlib = require('node:zlib'), vm = require('node:vm');
  const folder = path.join(__dirname, '../../docs/ncaa');
  const data = JSON.parse(fs.readFileSync(path.join(folder, 'share_cards_latest.json'), 'utf8'));
  const saved = JSON.stringify(data);
  const observations = JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(folder,
    'history/share_cards_calendar_observations_bb35b9a61d504642d16c.json.gz')))).rows;
  const source = new Map(observations.map(row => [row.league + ':espn:event:' + row.event_id, row]));
  let checked = 0;
  for (const game of data.games) {
    const result = P.observedFinal(game, data);
    if (!game.completed) { assert.equal(result, null); continue; }
    const observed = source.get(game.event_id);
    assert.ok(observed, game.event_id);
    assert.equal(result.status, 'CONSISTENT_SAVED_RESULT');
    assert.equal(result.homeScore, observed.home_score);
    assert.equal(result.awayScore, observed.away_score);
    assert.equal(result.winner, observed.home_score > observed.away_score ? observed.home_team : observed.away_team);
    assert.equal(result.sourceObservedAt, observed.observed_at_utc);
    assert.equal(result.sourceSha256, observed.source_sha256);
    assert.equal(game.winner, null);
    assert.equal(game.expected_total, null);
    assert.equal(game.expected_home_minus_away_margin, null);
    checked++;
  }
  assert.equal(checked, data.completed_games);
  assert.equal(checked, 3274);
  const sample = data.games.find(game => game.completed && game.actual_outcomes.win === 0);
  const score = source.get(sample.event_id);
  const html = fs.readFileSync(path.join(folder, 'share-cards.html'), 'utf8');
  const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(match => match[1]).filter(Boolean);
  const nodes = new Map(), initial = {league: 'all', view: 'completed', search: '', sort: 'time'};
  const document = {getElementById(id) {
    if (!nodes.has(id)) nodes.set(id, {value: initial[id] || '', innerHTML: '', textContent: '',
      addEventListener() {}, option: {}, querySelector() { return this.option; }});
    return nodes.get(id);
  }};
  const context = vm.createContext({globalThis: {NCAAShareCardPresentation: P}, document, URL, setTimeout,
    sample, location: {origin: 'https://example.invalid', pathname: '/share-cards.html'}});
  for (const script of scripts) vm.runInContext(script, context);
  assert.equal(Number(nodes.get('count').textContent.split(' ')[0]), checked);
  const cardHtml = vm.runInContext('card(sample)', context), svg = P.cardSvg(sample, data);
  assert.match(cardHtml, /Observed final score/);
  assert.ok(cardHtml.includes('Observed winner: ' + score.away_team));
  assert.ok(cardHtml.includes('<strong>' + score.home_score + '</strong>'));
  assert.ok(cardHtml.includes('<strong>' + score.away_score + '</strong>'));
  assert.match(cardHtml, /Predicted winner/);
  assert.match(svg, /OBSERVED FINAL SCORE/);
  assert.match(svg, /OBSERVED WINNER/);
  assert.match(svg, /PREDICTED WINNER/);
  assert.match(svg, /Unavailable · qualified model input missing/);
  const bad = [
    {actual_outcomes: {...sample.actual_outcomes, margin: -sample.actual_outcomes.margin}},
    {actual_outcomes: {margin: 10, total: 151, win: 1}},
    {actual_outcomes: {margin: 20, total: 10, win: 1}},
    {actual_outcomes: {margin: 0, total: 150, win: 0}},
    {actual_outcomes: {margin: 1.5, total: 151, win: 1}},
    {actual_outcomes: {margin: 1, total: Number.MAX_SAFE_INTEGER, win: 1}},
    {actual_outcomes: {...sample.actual_outcomes, win: true}},
    {source_status: 'postponed'}, {source_observed_at: 'invalid'},
    {source_observed_at: '2020-01-01T00:00:00Z'}, {source_sha256: null}, {home_team: sample.away_team}
  ];
  for (const patch of bad) {
    const invalid = {...sample, ...patch};
    assert.equal(P.observedFinal(invalid, data).status, 'UNAVAILABLE');
    assert.match(P.observedResultHtml(invalid, data), /Unavailable/);
    assert.doesNotMatch(P.cardSvg(invalid, data), /OBSERVED WINNER/);
  }
  assert.equal(P.observedFinal(sample, {...data, schema: 'unknown'}).status, 'UNAVAILABLE');
  assert.equal(P.observedFinal({...sample, completed: false}, data), null);
  assert.equal(JSON.stringify(data), saved);
});
