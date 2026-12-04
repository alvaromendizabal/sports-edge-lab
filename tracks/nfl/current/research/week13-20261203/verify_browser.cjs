'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');

const ROUTE = '/research/week13-20261203/';
const SOURCE_SHA256 = Object.freeze({
  'board.json': 'eefb8d4a74d49b4244e4ccbe241b24f446439449502f0b1fe03774334190431a',
  'index.html': 'fedf66f072467af3e52524a84e546539ef3019b22a8b67b5a63a2e17d7e40f07',
  'cards/week13-01.png': '021f6996dd94cf193f3c978d50f5ff027aadae964374f99952def75f637e9732',
  'cards/week13-02.png': 'b9b8eb6af8737d8b2070264a38571977c6ce7e34049454a0e1def925339ce063',
  'cards/week13-03.png': '3c72de928399fbb47bb9db9b0451319ba6342d694c117bce9e00b4d6f6d6e9f0',
  'cards/week13-04.png': '06f542bb6d9ba47b978b57ad95b3c679a7f7893fab6587cc1f794a706e1759b8',
  'cards/week13-05.png': '6711afa40bd6eb6f56537b2952638c822325b9705f15c2a9dc5752acb4f39919',
  'cards/week13-06.png': 'adbd35744915b0eb4787d88548c49d81c621be271672f87abe6ac34ec49fb6da',
  'cards/week13-07.png': '366eda0b6076c5c202208ce4dc58e3b79d2c34d1ab6029316f34294f4b062d3e',
});
const IDS = Object.freeze(['2026_13_KC_LA','2026_13_CIN_CLE','2026_13_DET_ATL','2026_13_GB_NO','2026_13_JAX_CHI','2026_13_LAC_TB','2026_13_SF_NYG','2026_13_WAS_TEN','2026_13_MIA_DEN','2026_13_PHI_ARI','2026_13_BUF_NE','2026_13_CAR_MIN','2026_13_HOU_PIT','2026_13_DAL_SEA']);
const ISSUE = '2026-12-04T03:59:11.590102+00:00';
const CUTOFF = '2026-12-04T03:58:25.972897+00:00';
const SNAPSHOT = '2026-12-04T03:59:30.098761+00:00';
const TARGETS = Object.freeze({winner:'Winner',margin:'Spread',total:'Total'});
const POINTS = ['expected_away_minus_home_margin','expected_combined_total','predicted_away_score','predicted_home_score'];
const TEAM_PROBABILITIES = ['p_away_win','p_home_win','internal_tie_mass','predicted_winner_probability'];
const CONTRACT_PROBABILITIES = ['p_yes','p_no','chosen_probability','exceptional_score_mass'];
const QUOTES = ['yes_bid_usd','yes_ask_usd','no_bid_usd','no_ask_usd'];
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const normalizedText = text => text.replace(/\s+/g,' ').trim();

function rounded(value, decimals, label) {
  assert.equal(typeof value, 'number', label);
  assert(Number.isFinite(value), label);
  assert(Math.abs(value * 10 ** decimals - Math.round(value * 10 ** decimals)) < 1e-7, label + ': unrounded public value');
}
function probability(value, label) { rounded(value,4,label); assert(value >= 0 && value <= 1,label); }
function displayedProbability(text, label, value) {
  const prefix = label + ' · ';
  assert(text.startsWith(prefix),'Displayed probability label differs');
  const number = text.slice(prefix.length);
  assert.match(number,/^\d{1,3}\.\d%$/);
  // One-decimal percent displays and four-decimal JSON probabilities are
  // independently rounded from the frozen source; never rescore either.
  assert(Math.abs(parseFloat(number) / 100 - value) <= 0.000551,'Displayed probability differs beyond its rounding interval');
}
function privateContent(value, pointer = '') {
  if (Array.isArray(value)) {
    assert.equal(pointer,'/rows','Undeclared array/candidate grid: ' + pointer);
    value.forEach((row,index) => privateContent(row,pointer + '/' + index));
  } else if (value && typeof value === 'object') {
    for (const [key, child] of Object.entries(value)) {
      assert(!/(?:model_id|recipe(?:_id)?|selected_features|feature_columns|calibration_parameters|candidate_grid|candidate_forecasts|raw_response|raw_arrays|order_book|candles|ticks|weights)$/i.test(key),'Private field: ' + key);
      privateContent(child,pointer + '/' + key);
    }
  } else if (typeof value === 'string') {
    assert.doesNotMatch(value,/N231\/|s3:\/\/|arn:aws:|\/home\/sagemaker-user|AWS_SECRET_ACCESS_KEY|appgprj_/);
  }
}

function verifyBoard(board) {
  privateContent(board);
  assert.equal(board.schema,'nfl.public.retained-week-board/1');
  assert.equal(board.issued_utc,SNAPSHOT);
  assert.deepEqual([board.games,board.upcoming_games],[14,13]);
  assert.equal(board.prices_live,false);
  assert.equal(board.new_R14_results,false);
  assert.equal(board.selection_scope,'RETAINED_N231_SCOPED_VALIDATION_SELECTION; GLOBAL_CHAMPIONS_UNCHANGED');
  assert.deepEqual(board.rows.map(row => row.game_id),IDS);
  const counts = {winner:0,margin:0,total:0};
  let closed = 0, upcoming = 0, allMarkets = 0, sourceAudits = 0;
  for (const row of board.rows) {
    const closedGame = row.game_id === '2026_13_KC_LA';
    assert.deepEqual(Object.keys(row.kalshi).sort(),Object.keys(TARGETS).sort());
    assert.equal(row.selection_role,'2024_2025_EQUAL_WEIGHT_RAW_CRPS_SCOPED_RESEARCH_NOT_GLOBAL_CHAMPION');
    sourceAudits += Object.keys(row.source_coverage).length;
    for (const source of Object.values(row.source_coverage)) assert.equal(source.applied_to_selected_model,'NOT_ESTABLISHED_BY_CAPTURE_AUDIT');
    if (closedGame) {
      closed++;
      assert.equal(row.status,'CLOSED_GAME_PRESERVED_NO_NEW_PREGAME_FORECAST');
      assert(Date.parse(row.kickoff_utc) < Date.parse(SNAPSHOT));
      for (const key of [...POINTS,...TEAM_PROBABILITIES,'predicted_winner','margin_model_role','total_model_role']) assert.equal(row[key],null,key);
    } else {
      upcoming++;
      assert.equal(row.status,'UNPRICED_MODEL_FORECAST');
      assert(Date.parse(row.kickoff_utc) > Date.parse(SNAPSHOT));
      assert.equal(row.margin_model_role,'RETAINED_N231_SCOPED_MARGIN_LAW');
      assert.equal(row.total_model_role,'RETAINED_N231_SCOPED_TOTAL_LAW');
      assert.deepEqual([row.margin_issued_utc,row.total_issued_utc],[ISSUE,ISSUE]);
      assert.deepEqual([row.margin_feature_cutoff_utc,row.total_feature_cutoff_utc],[CUTOFF,CUTOFF]);
      assert(Date.parse(CUTOFF) <= Date.parse(ISSUE));
      POINTS.forEach(key => rounded(row[key],1,row.game_id + '.' + key));
      TEAM_PROBABILITIES.forEach(key => probability(row[key],row.game_id + '.' + key));
      assert(Math.abs(row.p_away_win + row.p_home_win + row.internal_tie_mass - 1) <= 0.000151,'Unconditional team/tie mass');
      const winner = row.p_away_win >= row.p_home_win ? row.away : row.home;
      assert.equal(row.predicted_winner,winner);
      assert.equal(row.predicted_winner_probability,Math.max(row.p_away_win,row.p_home_win));
      assert.equal(row.winner_probability_basis,'UNCONDITIONAL_TEAM_WIN_PROBABILITY_FROM_MARGIN_PMF');
      assert.equal(row.team_score_basis,'ALGEBRAIC_EXPECTATIONS_FROM_SEPARATELY_SELECTED_MARGIN_AND_TOTAL_PMFS');
      assert(Math.abs(row.predicted_away_score - row.predicted_home_score - row.expected_away_minus_home_margin) <= 0.151,'Rounded score/margin identity');
      assert(Math.abs(row.predicted_away_score + row.predicted_home_score - row.expected_combined_total) <= 0.151,'Rounded score/total identity');
    }
    let available = 0;
    for (const target of Object.keys(TARGETS)) {
      const market = row.kalshi[target];
      if (closedGame || market.status !== 'FROZEN_MODEL_PRICED') {
        assert.equal(market.status,closedGame ? 'CLOSED_NO_NEW_PREGAME_FORECAST' : 'MISSING_CURRENT_AUTHENTIC_PRIMARY_CONTRACT');
        for (const key of [...CONTRACT_PROBABILITIES,...QUOTES,'chosen_side','ticker','quote_seen_utc']) assert.equal(market[key],null,key + ': missing must remain missing');
        continue;
      }
      counts[target]++; available++;
      CONTRACT_PROBABILITIES.forEach(key => probability(market[key],row.game_id + '.' + target + '.' + key));
      assert(Math.abs(market.p_yes + market.p_no - 1) <= 0.000101,'Binary complements');
      assert(['YES','NO'].includes(market.chosen_side));
      assert.equal(market.chosen_probability,market.chosen_side === 'YES' ? market.p_yes : market.p_no);
      assert(market.chosen_probability >= 0.5,'Selected most-probable binary side');
      assert.equal(market.probability_basis,'CONDITIONAL_ON_NORMAL_BINARY_SETTLEMENT');
      assert.equal(market.model_issue_utc,ISSUE);
      assert(Date.parse(ISSUE) <= Date.parse(market.quote_seen_utc) && Date.parse(market.quote_seen_utc) <= Date.parse(SNAPSHOT));
      assert(Date.parse(market.quote_seen_utc) < Date.parse(row.kickoff_utc));
      assert.match(market.ticker,/^KXNFL(?:GAME|SPREAD|TOTAL)-/);
      assert.equal(typeof market.yes_terms,'string'); assert(market.yes_terms.length > 0);
      assert.equal(market.price_status,'OBSERVED_API_TOP_OF_BOOK_FILL_NOT_GUARANTEED');
      assert.equal(market.net_return_status,'UNAVAILABLE_UNQUALIFIED_FEES');
      for (const key of QUOTES) { rounded(market[key],2,key); assert(market[key] >= 0 && market[key] <= 1,key); }
      assert(market.yes_bid_usd <= market.yes_ask_usd && market.no_bid_usd <= market.no_ask_usd);
      assert.equal(market.tie_exception,target === 'winner');
      if (target === 'winner') {
        assert(Math.abs(market.exceptional_score_mass - row.internal_tie_mass) <= 0.000101,'Winner tie settlement mass');
        const normalized = [row.p_away_win,row.p_home_win].map(p => p / (1 - row.internal_tie_mass)).sort((a,b) => a-b);
        const conditional = [market.p_yes,market.p_no].sort((a,b) => a-b);
        assert(normalized.every((p,i) => Math.abs(p - conditional[i]) <= 0.00021),'Conditional contract probability is not unconditional team win');
      } else assert.equal(market.exceptional_score_mass,0,'Spread/total binary contracts have no sportsbook push category');
    }
    if (available === 3) allMarkets++;
  }
  assert.deepEqual({closed,upcoming,allMarkets,sourceAudits},{closed:1,upcoming:13,allMarkets:4,sourceAudits:154});
  assert.deepEqual(counts,{winner:4,margin:7,total:7});
  return {games:14,upcoming:13,closed:1,available:18,missing:21,counts};
}

function sourceFile(name, root = __dirname) {
  const direct = path.join(root,name);
  return !fs.existsSync(direct) && name.endsWith('.html') && fs.existsSync(direct + '.txt') ? direct + '.txt' : direct;
}
function verifySources(root = __dirname) {
  for (const [name,expected] of Object.entries(SOURCE_SHA256)) assert.equal(digest(fs.readFileSync(sourceFile(name,root))),expected,'Final sanitized source differs: ' + name);
  const html = fs.readFileSync(sourceFile('index.html',root),'utf8');
  assert.doesNotMatch(html,/N231\/|margin_model_id|total_model_id|s3:\/\//);
  const board = JSON.parse(fs.readFileSync(path.join(root,'board.json'),'utf8'));
  verifyBoard(board);
  return board;
}
async function localOrigin() {
  const root = path.resolve(__dirname,'../..');
  const server = http.createServer((request,response) => {
    try {
      let filename = path.resolve(root,'.' + decodeURIComponent(new URL(request.url,'http://localhost').pathname));
      assert(filename === root || filename.startsWith(root + path.sep));
      if (fs.existsSync(filename) && fs.statSync(filename).isDirectory()) filename = path.join(filename,'index.html');
      if (!fs.existsSync(filename) && filename.endsWith('.html') && fs.existsSync(filename + '.txt')) filename += '.txt';
      const extension = filename.endsWith('.html.txt') ? '.html' : path.extname(filename);
      response.setHeader('Content-Type',{'.html':'text/html; charset=utf-8','.json':'application/json','.png':'image/png'}[extension] || 'application/octet-stream');
      response.writeHead(200); response.end(fs.readFileSync(filename));
    } catch (_) { response.writeHead(404); response.end('Not found'); }
  });
  await new Promise((resolve,reject) => { server.once('error',reject); server.listen(0,'127.0.0.1',resolve); });
  return {server,origin:'http://127.0.0.1:' + server.address().port};
}

async function verify({browser,output,url = null,reportLabel = 'week13-20261203-source'}) {
  const destination = path.join(output,reportLabel); fs.mkdirSync(destination,{recursive:true});
  const report = {status:'RUNNING',viewports:[1440,390,375],checks:[],errors:[],kind:url ? 'HOSTED_RETAINED_R13_SNAPSHOT' : 'LOCAL_COMMITTED_RETAINED_R13_SNAPSHOT'};
  let server;
  try {
    const expected = verifySources();
    let target = url;
    if (!target) { const local = await localOrigin(); server = local.server; target = local.origin + ROUTE; }
    const origin = new URL(target).origin;
    for (const width of report.viewports) {
      const context = await browser.newContext({viewport:{width,height:900},timezoneId:'America/Los_Angeles'});
      try {
        const page = await context.newPage(); page.on('pageerror',error => report.errors.push({width,error:String(error)}));
        const response = await page.goto(target,{waitUntil:'load'});
        assert.equal(response.status(),200); assert.equal(new URL(page.url()).origin,origin);
        const dataResponse = await context.request.get(new URL(ROUTE + 'board.json',target).href);
        assert.equal(dataResponse.status(),200); assert.equal(new URL(dataResponse.url()).origin,origin);
        const bytes = await dataResponse.body(); assert.equal(digest(bytes),SOURCE_SHA256['board.json']);
        const board = JSON.parse(bytes); verifyBoard(board); assert.deepEqual(board,expected);
        assert.deepEqual(await page.locator('article.game').evaluateAll(es => es.map(e => e.dataset.gameId)),IDS);
        assert.equal(await page.locator('article.game .score').count(),13);
        assert.equal(await page.locator('article.game .closed-body').count(),1);
        for (const row of board.rows) {
          const card = page.locator(`article.game[data-game-id="${row.game_id}"]`);
          assert.equal(await card.count(),1);
          assert.equal(normalizedText(await card.locator('h3').innerText()),row.away + ' at ' + row.home);
          if (row.game_id === IDS[0]) {
            const badge = card.locator('.badge.closed');
            assert.equal(await badge.count(),1);
            assert.equal(normalizedText(await badge.textContent()),'Pregame window closed');
            assert.match(await card.innerText(),/No new pregame forecast or final result/);
            assert.equal(await card.locator('.market,.score').count(),0); continue;
          }
          assert.equal(normalizedText(await card.locator('.score-number').innerText()),`${row.predicted_away_score.toFixed(1)} – ${row.predicted_home_score.toFixed(1)}`);
          displayedProbability(normalizedText(await card.locator('.winner b').innerText()),row.predicted_winner,row.predicted_winner_probability);
          const metrics = (await card.locator('.metrics b').allInnerTexts()).map(normalizedText);
          const margin = row.expected_away_minus_home_margin;
          assert.equal(metrics[0],`${margin >= 0 ? '+' : ''}${margin.toFixed(1)}`);
          assert.equal(metrics[1],row.expected_combined_total.toFixed(1));
          displayedProbability('Tie · ' + metrics[2],'Tie',row.internal_tie_mass);
          for (const [key,label] of Object.entries(TARGETS)) {
            const contract = row.kalshi[key], market = card.locator(`.market[data-market="${label}"]`);
            assert.equal(await market.count(),1);
            const available = contract.status === 'FROZEN_MODEL_PRICED';
            assert.equal(await market.getAttribute('data-state'),available ? 'available' : 'missing');
            if (!available) { assert.match(await market.innerText(),/Authentic primary contract missing/); assert.equal(await market.locator('.pick').count(),0); continue; }
            assert.equal(await market.getAttribute('data-ticker'),contract.ticker);
            displayedProbability(normalizedText(await market.locator('.pick').innerText()),contract.chosen_side,contract.chosen_probability);
            assert.equal(normalizedText(await market.locator('.terms').innerText()),'YES means: ' + contract.yes_terms);
            const side = contract.chosen_side.toLowerCase();
            assert((await market.locator('.price').innerText()).includes(`$${contract[side + '_bid_usd'].toFixed(2)} / $${contract[side + '_ask_usd'].toFixed(2)}`));
          }
        }
        assert.equal(await page.locator('.market[data-state="available"]').count(),18);
        assert.equal(await page.locator('.market[data-state="missing"]').count(),21);
        for (const [key,label] of Object.entries(TARGETS)) assert.equal(await page.locator(`.market[data-market="${label}"][data-state="available"]`).count(),{winner:4,margin:7,total:7}[key]);
        const text = normalizedText(await page.locator('body').innerText());
        for (const phrase of ['14/14','13/13','18/39','21/39','154/154','not a live forecast board','not global champions, new R14 results','No final pre-kickoff price claim','7:59:11 PM PST','7:58:25 PM PST','7:49:50 PM PST','No new fits or optimizer calls','do not establish predictive accuracy','No qualifying Circa selections']) assert(text.includes(phrase),`${width}: ${phrase}`);
        assert.match(text,/conditional on normal binary settlement/);
        assert.match(text,/\$0\.50 tie-settlement rule/);
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1),`${width}: horizontal overflow`);
        assert(await page.locator('body').evaluate(e => parseFloat(getComputedStyle(e).fontSize) >= 16));
        await page.screenshot({path:path.join(destination,`overview-${width}.png`),fullPage:false});
        const link = page.locator(`header nav a[href="${ROUTE}board.json"]`);
        await link.focus(); assert(await link.evaluate(e => document.activeElement === e)); await page.keyboard.press('Enter');
        await page.waitForURL(new URL(ROUTE + 'board.json',target).href);
        await page.goto(target,{waitUntil:'load'});
        assert.equal(await page.locator('#cards img').count(),7);
        for (let i = 1; i <= 7; i++) {
          const name = `cards/week13-${String(i).padStart(2,'0')}.png`;
          const img = page.locator(`#cards img[src="${ROUTE}${name}"]`);
          assert.equal(await img.count(),1); await img.scrollIntoViewIfNeeded(); await img.evaluate(e => e.decode());
          assert.deepEqual(await img.evaluate(e => [e.naturalWidth,e.naturalHeight]),[1080,1600]);
          const pair = board.rows.slice((i-1)*2,i*2).map(r => r.away + ' at ' + r.home);
          for (const teams of pair) assert((await img.getAttribute('alt')).includes(teams),'Card pair differs');
          assert(await page.locator(`#cards a[href="${ROUTE}${name}"]`).count() >= 1);
          const png = await context.request.get(new URL(ROUTE + name,target).href); assert.equal(png.status(),200);
          assert.equal(digest(await png.body()),SOURCE_SHA256[name]);
        }
        await page.locator('#coverage').scrollIntoViewIfNeeded();
        await page.screenshot({path:path.join(destination,`coverage-${width}.png`),fullPage:false});
        report.checks.push(`${width}: 14 games, 13 retained forecasts, 18/39 contracts, original clocks, seven pinned cards, keyboard data link and no overflow`);
      } finally { await context.close(); }
    }
    const context = await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});
    try {
      const page = await context.newPage(); assert.equal((await page.goto(target,{waitUntil:'load'})).status(),200);
      assert.equal(await page.locator('article.game').count(),14);
      assert.equal(await page.locator('.market[data-state="available"]').count(),18);
      assert.equal(await page.locator('.market[data-state="missing"]').count(),21);
      assert.match(await page.locator('.notice').innerText(),/not global champions, new R14 results/);
      const image = page.locator('#cards img').first(); await image.scrollIntoViewIfNeeded();
      await image.evaluate(e => e.decode());
      assert(await image.evaluate(e => e.complete && e.naturalWidth === 1080));
      report.checks.push('390: script-free manifest, forecasts, missing markets, caveats and cards');
    } finally { await context.close(); }
    assert.deepEqual(report.errors,[]); report.status = 'PASS';
  } catch (error) { report.status = 'FAIL'; report.error = String(error.stack || error); throw error; }
  finally {
    if (server) await new Promise(resolve => server.close(resolve));
    fs.writeFileSync(path.join(destination,'browser-report.json'),JSON.stringify(report,null,2) + '\n');
  }
  return report;
}
module.exports = verify;
module.exports.verifyBoard = verifyBoard;
module.exports.verifySources = verifySources;
module.exports.SOURCE_SHA256 = SOURCE_SHA256;
