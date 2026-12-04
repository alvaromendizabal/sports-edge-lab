'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');

// Exact aggregate bindings from the final verified public READY evidence.
const FINAL_READY = Object.freeze({
  executable_sha256: '1550976bfdff7ee975d31573165ad8529968f2a5635a14320531d24e5e0396ae',
  native_checks_total: 2336,
  evidence_as_of_utc: '2026-12-04T05:04:27.754018+00:00',
  status: 'VERIFIED_READY_OWNER_LAUNCH_PENDING'
});
const ROUTE = '/research/n222r14/';
const WEEK_ROUTE = '/research/week13-20261203/';
const ISSUE = '2026-12-04T03:59:30.098761+00:00';
const SOURCE_PINS = Object.freeze({
  'index.html.txt': '7f05532c50017dd64399d7ccfa7ac8c11cdb91e91ec654cc3b213f02b3b51c4c',
  'evidence.json': 'aebea1515dae72af927e397485231de4f661f8bfb76b806d75ee215b67c9fac7'
});

function verifySources() {
  for (const [name, expected] of Object.entries(SOURCE_PINS)) {
    assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(__dirname,name))).digest('hex'),
      expected, 'Frozen R14 source bytes changed: ' + name);
  }
}

function verifyEvidence(evidence) {
  assert.equal(typeof FINAL_READY.executable_sha256, 'string', 'FINAL_READY build binding is pending');
  assert.match(FINAL_READY.executable_sha256, /^[0-9a-f]{64}$/);
  assert(Number.isInteger(FINAL_READY.native_checks_total) && FINAL_READY.native_checks_total >= 2279,
    'FINAL_READY native count binding is pending');
  assert.equal(typeof FINAL_READY.evidence_as_of_utc, 'string', 'FINAL_READY evidence time binding is pending');
  assert(Number.isFinite(Date.parse(FINAL_READY.evidence_as_of_utc)));
  assert.equal(typeof FINAL_READY.status, 'string', 'FINAL_READY status binding is pending');
  assert.equal(FINAL_READY.status, 'VERIFIED_READY_OWNER_LAUNCH_PENDING');
  assert.equal(evidence.schema, 'nfl.public.readiness/3');
  assert.equal(evidence.release, 'N222R14');
  for (const field of ['executable_sha256', 'evidence_as_of_utc', 'status']) {
    assert.equal(evidence[field], FINAL_READY[field], 'Exact final readiness identity: ' + field);
  }
  const q = evidence.qualification;
  assert.equal(q.status, 'PASS');
  assert.deepEqual([q.native_checks_passed, q.native_checks_total],
    [FINAL_READY.native_checks_total, FINAL_READY.native_checks_total]);
  assert.equal(q.artifact_full_readback_verified, true);
  assert.equal(q.launcher_check_only_passed, true);
  const owner = evidence.owner_execution;
  assert.equal(owner.assistant_launched_main_research, false);
  assert.equal(owner.existing_owner_execution_not_terminated, true);
  assert.equal(owner.latest_verified_checkpoint_resolved_at_owner_launch, true);
  const runtime = evidence.prepared_runtime;
  assert.equal(runtime.stages, 14);
  assert.equal(runtime.scientific_worker_hard_ceiling, 42);
  assert.equal(runtime.compute_cost_guard_usd, 200);
  assert.equal(runtime.resource_admission, 'DYNAMIC_CPU_MEMORY_WITH_USER_HARD_CEILINGS');
  const snapshot = evidence.forecast_snapshot;
  assert.equal(snapshot.release, 'N222R13');
  assert.equal(snapshot.issued_utc, ISSUE);
  assert.equal(snapshot.issued_pacific, 'December 3, 2026, 7:59:30 p.m. PST');
  assert.equal(snapshot.scope, 'RETAINED_N231_SCOPED_2024_2025_RAW_CRPS_VALIDATION_NOT_GLOBAL_CHAMPIONS');
  assert.deepEqual([snapshot.games, snapshot.upcoming_point_forecasts, snapshot.all_native_market_games], [14, 13, 4]);
  assert.deepEqual([snapshot.winner_contracts, snapshot.spread_contracts, snapshot.total_contracts], [4, 7, 7]);
  assert.equal(snapshot.final_pregame_market, false);
  assert.equal(snapshot.prices_live, false);
  assert(Date.parse(ISSUE) <= Date.parse(evidence.evidence_as_of_utc));
  const science = evidence.scientific_status;
  assert.equal(science.V13, 'INCOMPLETE');
  assert.equal(science.canonical_and_exploratory_registries_separate, true);
  assert.equal(science.new_R14_owner_research_results, false);
  assert.equal(science.new_accuracy_claim, false);
  const recovery = evidence.recovery_diagnosis;
  assert.equal(recovery.predecessor_release, 'N222R11');
  assert.equal(recovery.initiating_signal, 'SIGTERM 15');
  assert.equal(recovery.signal_origin, 'UNKNOWN');
  assert.equal(recovery.masked_by_io_finalization, true);
  assert.equal(recovery.reused_completed_artifacts, 198);
  assert.doesNotMatch(JSON.stringify(evidence), /s3:\/\/|arn:aws:|\/home\/sagemaker-user|AWS_SECRET_ACCESS_KEY|appgprj_|\.pyz\b/);
  return evidence;
}

async function localOrigin() {
  const root = path.resolve(__dirname, '../..');
  const server = http.createServer((request, response) => {
    try {
      const pathname = decodeURIComponent(new URL(request.url, 'http://localhost').pathname);
      let filename = path.resolve(root, '.' + pathname);
      assert(filename === root || filename.startsWith(root + path.sep));
      if (fs.existsSync(filename) && fs.statSync(filename).isDirectory()) filename = path.join(filename, 'index.html');
      if (!fs.existsSync(filename) && filename.endsWith('.html') && fs.existsSync(filename + '.txt')) filename += '.txt';
      const bytes = fs.readFileSync(filename);
      const extension = filename.endsWith('.html.txt') ? '.html' : path.extname(filename);
      response.setHeader('Content-Type', {'.html':'text/html; charset=utf-8', '.json':'application/json', '.png':'image/png'}[extension] || 'application/octet-stream');
      response.writeHead(200); response.end(bytes);
    } catch (_) { response.writeHead(404); response.end('Not found'); }
  });
  await new Promise((resolve, reject) => { server.once('error', reject); server.listen(0, '127.0.0.1', resolve); });
  return {server, origin:'http://127.0.0.1:' + server.address().port};
}

async function verify({browser, output, url = null, reportLabel = 'n222r14-source'}) {
  const destination = path.join(output, reportLabel);
  fs.mkdirSync(destination, {recursive:true});
  const report = {status:'RUNNING', kind:url ? 'ANONYMOUS_HOSTED_R14' : 'LOCAL_COMMITTED_R14',
    viewports:[1440,390,375], checks:[], errors:[]};
  let server;
  try {
    verifySources();
    const expected = verifyEvidence(JSON.parse(fs.readFileSync(path.join(__dirname, 'evidence.json'), 'utf8')));
    const board = JSON.parse(fs.readFileSync(path.join(__dirname, '../week13-20261203/board.json'), 'utf8'));
    assert.equal(board.issued_utc, expected.forecast_snapshot.issued_utc);
    assert.equal(board.games, 14); assert.equal(board.rows.length, 14);
    assert.equal(board.upcoming_games, 13); assert.equal(board.new_R14_results, false);
    let target = url;
    if (!target) { const local = await localOrigin(); server = local.server; target = local.origin + ROUTE; }
    const origin = new URL(target).origin;
    const counts = FINAL_READY.native_checks_total.toLocaleString('en-US');
    for (const width of report.viewports) {
      const context = await browser.newContext({viewport:{width,height:900}, timezoneId:'America/Los_Angeles'});
      try {
        const page = await context.newPage();
        page.on('pageerror', error => report.errors.push({width,error:String(error)}));
        const response = await page.goto(target, {waitUntil:'load'});
        assert.equal(response.status(), 200);
        assert.equal(new URL(page.url()).origin, origin);
        const evidenceResponse = await context.request.get(new URL(ROUTE + 'evidence.json', target).href);
        assert.equal(evidenceResponse.status(), 200);
        assert.equal(new URL(evidenceResponse.url()).origin, origin);
        assert.deepEqual(verifyEvidence(await evidenceResponse.json()), expected);
        const text = (await page.locator('body').innerText()).replace(/\s+/g, ' ');
        for (const phrase of [FINAL_READY.executable_sha256, counts, '14 / 14', '13 / 13',
          '4 / 13', 'December 3, 2026, 7:59 p.m. Pacific', 'not a live price feed',
          'selection-exposed', 'V13 is incomplete', 'USD 200', '42-worker maximum']) {
          assert(text.includes(phrase), `${width}: missing readiness fact ${phrase}`);
        }
        assert.doesNotMatch(await page.locator('#readiness').innerText(), /qualification pending|result pending|undergoing qualification|Not yet supplied/i);
        const keyline = async (label, expectedValue) => {
          const row = page.locator('#readiness .keyline').filter({hasText:label});
          assert.equal(await row.count(), 1, label + ': unique keyline');
          const value = (await row.locator('strong').innerText()).trim();
          if (expectedValue instanceof RegExp) assert.match(value, expectedValue, label);
          else assert.equal(value, expectedValue, label);
        };
        await keyline('Native qualification', /^Passed$/);
        await keyline('Checks', counts + ' / ' + counts);
        await keyline('Artifact complete readback', 'Verified');
        await keyline('Launcher check-only', 'Passed');
        await keyline('Main research launched by assistant', 'No');
        await keyline('New R14 scientific results', 'None claimed');
        assert.match(await page.locator('#week').innerText(), /18 of 39/);
        assert.match(await page.locator('#week').innerText(), /21 remain explicitly missing/);
        assert.match(await page.locator('#week').innerText(), /154 game-family audit rows/);
        assert.match(await page.locator('#science').innerText(), /2024 and 2025/);
        assert.match(await page.locator('#science').innerText(), /no new accuracy or return improvement/);
        assert.match(text, /not .*a new R14 result/);
        for (const href of ['/research/n222r13/','/research/n222r11/','/research/n222r8/','/research/n222r8-season/']) {
          assert.equal(await page.locator(`#archives a[href="${href}"]`).count(), 1, 'Frozen archive link: ' + href);
        }
        assert((await page.locator(`a[href="${WEEK_ROUTE}"]`).count()) >= 1);
        const links = await page.locator('a[href]').evaluateAll(es => es.map(e => e.getAttribute('href')));
        assert(links.every(h => !/s3:|sagemaker|\.pyz\b/.test(h)), 'Private operational link exposed');
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `${width}: horizontal overflow`);
        assert(await page.locator('body').evaluate(e => parseFloat(getComputedStyle(e).fontSize) >= 16));
        assert((await page.locator('a').evaluateAll(es => es.map(e => parseFloat(getComputedStyle(e).fontSize)))).every(n => n >= 14));
        const navigation = page.locator('header a[href="#readiness"]');
        await navigation.focus();
        assert(await navigation.evaluate(e => document.activeElement === e));
        await page.keyboard.press('Enter');
        await page.waitForFunction(() => location.hash === '#readiness');
        assert(await page.locator('#readiness').isVisible());
        await page.locator('header a[href="#archives"]').click();
        await page.waitForFunction(() => location.hash === '#archives');
        await page.screenshot({path:path.join(destination, `readiness-${width}.png`), fullPage:false});
        report.checks.push(`${width}: exact final R14 evidence, retained R13 clocks, full game coverage, frozen archive links, keyboard navigation and no overflow`);
      } finally { await context.close(); }
    }
    const context = await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});
    try {
      const page = await context.newPage();
      const response = await page.goto(target, {waitUntil:'load'});
      assert.equal(response.status(), 200);
      assert(await page.locator('#readiness').isVisible());
      assert((await page.locator('body').innerText()).includes(FINAL_READY.executable_sha256));
      assert.match(await page.locator('#archives').innerText(), /historical observations/);
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      report.checks.push('390: script-free final readiness and archive qualifications remain available');
    } finally { await context.close(); }
    assert.deepEqual(report.errors, []);
    report.status = 'PASS';
  } catch (error) { report.status = 'FAIL'; report.error = String(error.stack || error); throw error; }
  finally {
    if (server) await new Promise(resolve => server.close(resolve));
    fs.writeFileSync(path.join(destination, 'browser-report.json'), JSON.stringify(report,null,2) + '\n');
  }
  return report;
}
module.exports = verify;
module.exports.verifyEvidence = verifyEvidence;
module.exports.FINAL_READY = FINAL_READY;
module.exports.verifySources = verifySources;
