/* R9 public status checks. Engineering verification never earns NFL fit credit. */
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');

async function verify({browser,output,url=null,reportLabel='n222r9-source'}){
  const root=__dirname,destination=path.join(output,reportLabel);
  fs.mkdirSync(destination,{recursive:true});
  const report={status:'RUNNING',kind:url?'ANONYMOUS_HOSTED_STATUS_BROWSER':'LOCAL_COMMITTED_STATUS_BROWSER',
    viewports:[1440,390],checks:[],errors:[],owner_launches:0,new_real_nfl_fits:0};
  const target=url||pathToFileURL(path.join(root,'index.html')).href;
  try{
    for(const width of report.viewports){
      const context=await browser.newContext({viewport:{width,height:900},timezoneId:'America/Los_Angeles'});
      const page=await context.newPage();page.on('pageerror',error=>report.errors.push(String(error)));
      await page.goto(target,{waitUntil:'load'});
      const main=page.locator('main#r9-status');assert.equal(await main.count(),1);
      const noOverflow=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${width}: horizontal overflow`);
      const text=(await page.locator('body').innerText()).replace(/\s+/g,' ');
      for(const count of [/1,?947/,/600/,/16/,/224/,/896/])assert.match(text,count,`${width}: execution/preparation count missing`);
      assert.match(text,/R9/i);assert.match(text,/not launched|await(?:s|ing)? (?:the )?owner|owner (?:execution|launch) (?:is )?pending/i);
      assert.match(text,/diagnostic/i);assert.match(text,/planned|registered|prepared/i);
      assert.match(text,/not (?:a )?(?:Kalshi|contract)|Kalshi[^.]*ungraded|contract[^.]*grading[^.]*pending|authentic[^.]*accuracy[^.]*(?:unavailable|ungraded|not)/i);
      const canonical=page.locator('section[data-track-panel="canonical"]');
      const exploratory=page.locator('section[data-track-panel="exploratory"]');
      const canonicalButton=page.locator('button[data-track="canonical"]');
      const exploratoryButton=page.locator('button[data-track="exploratory"]');
      assert.equal(await canonical.count(),1);assert.equal(await exploratory.count(),1);
      assert(await canonical.isVisible());assert(!(await exploratory.isVisible()));
      const winner=await canonical.locator('[data-metric="winner"]').innerText();
      for(const fraction of [/191\s*\/\s*285/,/192\s*\/\s*285/,/383\s*\/\s*570/])assert.match(winner,fraction);
      assert.match(winner,/67\.19%/);
      assert.match(await canonical.innerText(),/validation|2024|2025/i);
      for(const metric of ['margin_mae','total_mae'])assert.equal(await canonical.locator(`[data-metric="${metric}"]`).count(),1);
      assert.match(await canonical.locator('[data-metric="margin_mae"]').innerText(),/10\.045/);
      assert.match(await canonical.locator('[data-metric="total_mae"]').innerText(),/10\.399/);
      await noOverflow();
      const readable=await page.locator('main#r9-status button,main#r9-status td,main#r9-status th').evaluateAll(elements=>elements.filter(el=>el.getClientRects().length).map(el=>parseFloat(getComputedStyle(el).fontSize)));
      assert(readable.length&&readable.every(size=>size>=14),`${width}: critical controls/table text below14px`);
      assert(await page.locator('body').evaluate(el=>parseFloat(getComputedStyle(el).fontSize)>=16),`${width}: body text below16px`);
      await page.screenshot({path:path.join(destination,`canonical-${width}.png`),fullPage:false});
      await exploratoryButton.click();assert(await exploratory.isVisible());assert(!(await canonical.isVisible()));
      assert.match(await exploratory.locator('[data-metric="winner"]').innerText(),/124\s*\/\s*179/);
      assert.match(await exploratory.locator('[data-metric="winner"]').innerText(),/69\.27%/);
      assert.match(await exploratory.innerText(),/selection.exposed|retrospectiv/i);
      for(const metric of ['margin_mae','total_mae'])assert.equal(await exploratory.locator(`[data-metric="${metric}"]`).count(),1);
      assert.match(await exploratory.locator('[data-metric="margin_mae"]').innerText(),/9\.403/);
      assert.match(await exploratory.locator('[data-metric="total_mae"]').innerText(),/11\.003/);
      await noOverflow();await page.screenshot({path:path.join(destination,`exploratory-${width}.png`),fullPage:false});
      await canonicalButton.focus();await page.keyboard.press('Enter');
      assert(await canonical.isVisible());assert(!(await exploratory.isVisible()));
      const savedLinks=await page.locator('a[href*="n222r7"]').all();assert(savedLinks.length>0,'Dated saved board link absent');
      assert((await Promise.all(savedLinks.map(link=>link.innerText()))).some(value=>/saved|dated|December|Dec\s*2|snapshot|Week\s*13/i.test(value)),'Saved board link must disclose its dated role');
      const hrefs=await page.locator('a[href]').evaluateAll(elements=>elements.map(el=>el.getAttribute('href')));
      assert(hrefs.every(value=>!/^s3:|sagemaker|private-research|\.pyz(?:$|[?#])|NATIVE_QUALIFICATION/i.test(value)),'Private execution link exposed');
      report.checks.push(`${width}: exact preparation/work counts, canonical and exposed denominators, interactive and keyboard tabs, dated board link, readable critical text, no overflow`);
      await context.close();
    }
    const context=await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});
    const page=await context.newPage();await page.goto(target,{waitUntil:'load'});
    assert(await page.locator('main#r9-status').isVisible());
    assert(await page.locator('section[data-track-panel="canonical"]').isVisible());
    assert.match(await page.locator('main#r9-status').innerText(),/1,?947/);
    await context.close();assert.deepEqual(report.errors,[]);
    report.checks.push('Script-free view preserves preparation status and canonical validation table');report.status='PASS';return report;
  }catch(error){report.status='FAIL';report.error=String(error.stack||error);throw error;}
  finally{fs.writeFileSync(path.join(destination,'browser-checks.json'),JSON.stringify(report,null,2)+'\n');}
}
module.exports=verify;
if(require.main===module){let browser;(async()=>{
  browser=await require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright').chromium.launch({headless:true});
  console.log(JSON.stringify(await verify({browser,output:process.env.NFL_CURRENT_EVIDENCE||path.join('/tmp','n222r9-source-browser')})));
})().catch(error=>{console.error(error);process.exitCode=1}).finally(async()=>{if(browser)await browser.close()});}
