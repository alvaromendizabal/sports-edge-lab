'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');

const BUILD = '4e8e4e7d58aa';
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const route = '/research/n222r13/';

function verifyEvidence(evidence) {
  assert.equal(evidence.schema, 'nfl.public.readiness/2');
  assert.equal(evidence.release, 'N222R13');
  assert.equal(evidence.executable_build_id, BUILD);
  assert.equal(evidence.status, 'NATIVE_QUALIFIED_UPLOADED_OWNER_LAUNCH_PENDING');
  const q = evidence.qualification;
  assert.deepEqual([q.native_checks_passed, q.native_checks_total], [2279, 2279]);
  assert.deepEqual([q.synthetic_diagnostic_fit_units, q.diagnostic_optimizer_calls], [578, 543]);
  assert.deepEqual([q.new_real_nfl_fits, q.owner_launches], [0, 0]);
  assert.equal(q.upload_full_readback_verified, true);
  assert.equal(q.launcher_check_only_passed, true);
  const observed = evidence.latest_observed_owner_execution;
  assert.equal(observed.release, 'N222R11');
  assert.equal(observed.status, 'CONTINUING');
  assert.equal(observed.existing_execution_left_running, true);
  assert.equal(observed.observed_at_utc, '2026-12-04T02:33:51.620048Z');
  assert.deepEqual([observed.stage_number, observed.stage_total], [5, 14]);
  assert.deepEqual([observed.committed_models, observed.queued_models, observed.active_workers], [187, 2474, 3]);
  assert.equal(observed.failures_reported, 5);
  assert.match(observed.count_note, /not assumed disjoint/);
  const campaign = evidence.prepared_campaign;
  assert.deepEqual([campaign.stages, campaign.operation_groups], [14, 43]);
  assert.deepEqual([campaign.base_model_slots, campaign.eligible_model_slots, campaign.source_blocked_model_slots], [3552, 2664, 888]);
  assert.equal(campaign.eligible_model_slots + campaign.source_blocked_model_slots, campaign.base_model_slots);
  assert.equal(campaign.scientific_worker_hard_ceiling, 42);
  const fresh = evidence.forecast_freshness;
  assert.equal(fresh.current_predictions_refreshed, false);
  assert.equal(fresh.prices_live, false);
  assert.deepEqual([fresh.new_forecast_count, fresh.new_Shareable_game_picks, fresh.new_circa_recommendations], [0, 0, 0]);
  assert.equal(fresh.linked_boards, 'ARCHIVED_R8_REPLAYS_ORIGINAL_CLOCKS');
  const science = evidence.scientific_status;
  assert.equal(science.new_R13_owner_results, false);
  assert.equal(science.new_accuracy_claim, false);
  assert.equal(science.canonical_selection_changed, false);
  assert.equal(science.canonical_and_exploratory_registries_separate, true);
  assert.equal(science.V13, 'INCOMPLETE');
  assert.doesNotMatch(JSON.stringify(evidence), /s3:\/\/|arn:aws:|\/home\/sagemaker-user|AWS_SECRET_ACCESS_KEY|appgprj_/);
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

async function verify({browser, output, url = null, reportLabel = 'n222r13-source'}) {
  const destination = path.join(output, reportLabel);
  fs.mkdirSync(destination, {recursive:true});
  const report = {status:'RUNNING', kind:url ? 'ANONYMOUS_HOSTED_R13' : 'LOCAL_COMMITTED_R13', viewports:[1440,390,375], checks:[], errors:[]};
  let server;
  try {
    const expected = verifyEvidence(JSON.parse(fs.readFileSync(path.join(__dirname, 'evidence.json'), 'utf8')));
    let target = url;
    if (!target) { const local = await localOrigin(); server = local.server; target = local.origin + route; }
    const origin = new URL(target).origin;
    for (const width of report.viewports) {
      const context = await browser.newContext({viewport:{width,height:900}, timezoneId:'America/Los_Angeles'});
      try {
        const page = await context.newPage();
        page.on('pageerror', error => report.errors.push({width,error:String(error)}));
        const response = await page.goto(target, {waitUntil:'load'});
        assert.equal(response.status(), 200, `${width}: readiness page HTTP status`);
        assert.equal(new URL(page.url()).origin, origin);
        // Retry only connection resets on these idempotent reads. HTTP failures
        // and every origin, content, and hash assertion below remain fatal.
        const evidenceResponse = await context.request.get(new URL(route + 'evidence.json', target).href, {maxRetries:2});
        assert.equal(evidenceResponse.status(), 200);
        assert.equal(new URL(evidenceResponse.url()).origin, origin);
        const evidence = verifyEvidence(await evidenceResponse.json());
        assert.deepEqual(evidence, expected, 'Hosted evidence differs from committed readiness record');
        const text = (await page.locator('body').innerText()).replace(/\s+/g, ' ');
        for (const phrase of ['2,279 / 2,279','14 stages','43 operation groups',BUILD,'187','2,474','6:33 p.m. Pacific','not a live feed','No fresh R13 forecasts','selection-exposed','V13 is incomplete']) {
          assert(text.includes(phrase), `${width}: missing ${phrase}`);
        }
        const keyline = async (section, label, value) => {
          const row = page.locator(section + ' .keyline').filter({hasText:label});
          assert.equal(await row.count(), 1, `${label}: unique keyline`);
          assert.equal((await row.locator('strong').innerText()).trim(), value, label);
        };
        await keyline('#execution', 'Models committed', '187');
        await keyline('#execution', 'Models queued', '2,474');
        await keyline('#execution', 'Active workers', '3');
        await keyline('#execution', 'Failures reported separately', '5');
        await keyline('#readiness', 'Verified executable build', BUILD);
        await keyline('#readiness', 'Fresh game forecasts issued', '0');
        assert.match((await page.locator('#execution .stage').innerText()).replace(/\s+/g,' '), /^5 \/ 14 stages$/);
        const stats = await page.locator('.stats > div').allInnerTexts();
        assert(stats.some(t => /^0\s+R13 owner launches$/.test(t)), 'Zero owner launches must remain explicit');
        assert.match(await page.locator('#execution').innerText(), /not added to the queue as an independent population/);
        assert.match(await page.locator('#readiness').innerText(), /Zero new real NFL fits/);
        assert.match(await page.locator('#archives').innerText(), /original denominators/);
        for (const href of ['/research/n222r8/','/research/n222r8-season/','/research/n222r10/','/research/n222r11/']) {
          assert.equal(await page.locator(`#archives a[href="${href}"]`).count(), 1, 'Frozen archive link: ' + href);
        }
        const links = await page.locator('a[href]').evaluateAll(elements => elements.map(e => e.getAttribute('href')));
        assert(links.every(h => !/s3:|sagemaker|\.pyz\b/.test(h)), 'Private operational link exposed');
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `${width}: horizontal overflow`);
        assert(await page.locator('body').evaluate(e => parseFloat(getComputedStyle(e).fontSize) >= 16));
        assert((await page.locator('a').evaluateAll(es => es.map(e => parseFloat(getComputedStyle(e).fontSize)))).every(n => n >= 14));
        await page.screenshot({path:path.join(destination, `overview-${width}.png`), fullPage:false});
        const navigation = page.locator('header a[href="#readiness"]');
        await navigation.focus();
        assert(await navigation.evaluate(e => document.activeElement === e), 'Readiness link must receive keyboard focus');
        await page.keyboard.press('Enter');
        await page.waitForFunction(() => location.hash === '#readiness');
        assert(await page.locator('#readiness').isVisible());
        for (const anchor of ['execution','archives']) {
          await page.locator(`header a[href="#${anchor}"]`).click();
          await page.waitForFunction(id => location.hash === '#' + id, anchor);
          assert(await page.locator('#' + anchor).isVisible());
        }
        const image = page.locator('#share img');
        assert.equal(await image.count(), 1);
        await image.scrollIntoViewIfNeeded();
        await image.evaluate(e => e.decode());
        assert.deepEqual(await image.evaluate(e => [e.naturalWidth,e.naturalHeight]), [1080,1600]);
        const imageResponse = await context.request.get(new URL(route + 'status-card.png', target).href, {maxRetries:2});
        assert.equal(imageResponse.status(), 200);
        assert.equal(new URL(imageResponse.url()).origin, origin);
        assert.equal(digest(await imageResponse.body()), digest(fs.readFileSync(path.join(__dirname,'status-card.png'))));
        await page.screenshot({path:path.join(destination, `status-card-${width}.png`), fullPage:false});
        report.checks.push(`${width}: exact readiness evidence, dated progress, zero new forecasts, frozen links, keyboard navigation, loaded status graphic and no overflow`);
      } finally { await context.close(); }
    }
    const context = await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});
    try {
      const page = await context.newPage();
      const response = await page.goto(target, {waitUntil:'load'});
      assert.equal(response.status(), 200);
      assert(await page.locator('#readiness').isVisible());
      assert.match(await page.locator('body').innerText(), /4e8e4e7d58aa/);
      assert.match(await page.locator('#archives').innerText(), /No fresh R13 forecasts/);
      assert(await page.locator('#share img').evaluate(e => e.complete && e.naturalWidth === 1080));
      report.checks.push('390: script-free readiness, archival caveats and status graphic remain available');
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
