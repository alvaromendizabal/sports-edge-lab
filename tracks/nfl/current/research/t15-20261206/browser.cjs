const { chromium } = require(process.env.PLAYWRIGHT_MODULE_DIR || 'playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
(async () => {
  const browser = await chromium.launch({headless:true});
  try {
    for (const width of [390, 1280]) {
      const page = await browser.newPage({viewport:{width,height:900}});
      const errors=[];
      page.on('pageerror', error => errors.push(error.message));
      await page.goto(pathToFileURL(path.join(__dirname,'index.html')).href);
      assert.equal(await page.locator('#ledger tbody tr').count(),816);
      assert.equal(await page.locator('#week tbody tr').count(),27);
      assert.equal(await page.locator('.cards .card').count(),3);
      await page.locator('#search').fill('Seahawks');
      const n=await page.locator('#ledger tbody tr:visible').count();
      assert(n>0 && n<816);
      await page.locator('#reset').click();
      assert.equal(await page.locator('#ledger tbody tr:visible').count(),816);
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      assert.deepEqual(errors,[]);
      await page.close();
    }
    console.log('PASS: mobile and desktop rendering, fixture counts, search/reset, no script errors');
  } finally { await browser.close(); }
})().catch(error=>{console.error(error);process.exitCode=1;});
