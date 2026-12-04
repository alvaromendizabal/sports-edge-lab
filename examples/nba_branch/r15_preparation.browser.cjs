'use strict';
const fs = require('fs'), path = require('path'), assert = require('node:assert/strict');
const {pathToFileURL} = require('url');
const {chromium} = require(process.env.PLAYWRIGHT_MODULE_DIR || 'playwright');
const folder = path.resolve(__dirname, '../../docs/nba/frontier/r15');
const evidence = JSON.parse(fs.readFileSync(path.join(folder, 'status.json'), 'utf8'));
const output = process.env.NBA_MONITOR_SCREENSHOTS || '/tmp/nba-r15-publication-browser';
fs.mkdirSync(output, {recursive: true});
(async () => {
  const browser = await chromium.launch({headless: true,
    ...(process.env.NBA_BROWSER_EXECUTABLE ? {executablePath: process.env.NBA_BROWSER_EXECUTABLE} : {}),
  });
  try {
    for (const [name, viewport] of [['desktop', {width: 1440, height: 1000}], ['mobile', {width: 390, height: 844}]]) {
      const page = await browser.newPage({viewport});
      const errors = [], requests = [];
      page.on('pageerror', e => errors.push(String(e)));
      page.on('request', r => { if (/^https?:/.test(r.url())) requests.push(r.url()); });
      await page.goto(pathToFileURL(path.join(folder, 'index.html')).href);
      assert.equal(await page.locator('.stage').count(), 12);
      assert.equal(await page.locator('[data-substage]').count(), 62);
      assert.match(await page.locator('.hero').innerText(), /No main launch by preparer/);
      assert.match(await page.locator('.hero').innerText(), /owner activity after delivery is not observed here/);
      assert.match(await page.locator('.clock').innerText(), /Release qualification:.*6:10 p\.m\./);
      assert.match(await page.locator('.clock').innerText(), /after 6:34 p\.m\./);
      assert.deepEqual(await page.locator('#r15-status').evaluate(el => JSON.parse(el.textContent)), evidence);
      await page.screenshot({path: path.join(output, `r15-${name}-overview.png`)});
      for (const stage of evidence.campaign.stages) {
        const detail = page.locator(`#stage-${stage.ordinal}`);
        await detail.locator('summary').click();
        assert.equal(await detail.getAttribute('open'), '');
        assert.equal(await detail.locator('li').count(), stage.substage_count);
        for (const substage of stage.substages)
          assert.equal(await detail.locator(`[data-substage="${substage.ordinal}"]`).innerText(), substage.label);
      }
      await page.locator('#campaign').screenshot({path: path.join(output, `r15-${name}-stages.png`)});
      const sizes = await page.evaluate(() => ({
        body: parseFloat(getComputedStyle(document.body).fontSize),
        regular: [...document.querySelectorAll('nav a,.chip,.clock,.metric span,.status-row,.stage summary,.stage ol,.source p,.links a')]
          .map(el => parseFloat(getComputedStyle(el).fontSize)),
        overflow: document.documentElement.scrollWidth > innerWidth,
      }));
      assert.ok(sizes.body >= 16);
      assert.ok(sizes.regular.every(n => n >= 14));
      assert.equal(sizes.overflow, false, `${name} horizontal overflow`);
      assert.deepEqual(errors, []);
      assert.deepEqual(requests, [], 'Status report must work without external scripts or data');
      await page.close();
    }
    console.log('PASS: R15 desktop/mobile clocks, 12 stages, 62 substages, readable labels and offline rendering');
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exitCode = 1; });
