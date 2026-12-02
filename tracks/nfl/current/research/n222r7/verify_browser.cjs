/* Local source rendering: no network, provider refresh, fitting or hosted-proof claim. */
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
async function verify({browser,output,url=null,reportLabel="n222r7-source"}){
 const root=__dirname,destination=path.join(output,reportLabel);fs.mkdirSync(destination,{recursive:true});
 const report={status:'RUNNING',kind:url?'ANONYMOUS_DEPLOYED_VERSION95':'LOCAL_COMMITTED_SOURCE_BROWSER',viewports:[1440,390],checks:[],errors:[]};
 try{
  for(const width of report.viewports){
   const context=await browser.newContext({viewport:{width,height:900},timezoneId:'America/Los_Angeles'});
   const page=await context.newPage();page.on('pageerror',e=>report.errors.push(String(e)));
   await page.goto(url || pathToFileURL(path.join(root,'index.html')).href,{waitUntil:'load'});
   const noOverflow=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${width}: horizontal overflow`);
   assert.equal(await page.locator('.game:visible').count(),14);assert.equal(await page.locator('.game:visible .contract:not(.missing)').count(),0);
   assert.match(await page.locator('[aria-label="Next execution readiness"]').innerText(),/1,788.*nine diagnostic.*zero new real NFL/s);
   const critical=await page.locator('.game:visible').first().locator('.game-top .eyebrow,.role,.scoreline span,.scoreline small,.contract p,.contract small').evaluateAll(els=>els.map(el=>parseFloat(getComputedStyle(el).fontSize)));
   assert(critical.every(size=>size>=14),`${width}: task-critical font below14px`);await noOverflow();
   await page.screenshot({path:path.join(destination,`clinical-${width}.png`),fullPage:false});
   await page.locator('[data-lane="EXP-E"]').click();assert.equal(await page.locator('.game:visible').count(),14);assert.equal(await page.locator('.game:visible .contract:not(.missing)').count(),19);await noOverflow();
   await page.getByRole('searchbox').fill('Chiefs');assert.equal(await page.locator('.game:visible').count(),1);assert.match(await page.locator('.game:visible').innerText(),/YES LAR wins/);
   await page.locator('.game:visible').screenshot({path:path.join(destination,`native-${width}.png`)});
   await page.locator('[data-lane="V13-C"]').click();assert.equal(await page.locator('.game:visible').count(),1);
   await page.locator('.game:visible summary').click();assert.match(await page.locator('.game:visible details').innerText(),/Nov 24.*6:35 PM PT/s);await noOverflow();
   await page.getByRole('searchbox').fill('not a real matchup');assert.equal(await page.locator('.game:visible').count(),0);assert(await page.locator('.empty').isVisible());
   await page.getByRole('searchbox').fill('');assert.equal(await page.locator('.game:visible').count(),14);
   assert.equal(await page.locator('.sheets a').count(),7);
   for(const link of await page.locator('.sheets a').all()){const href=await link.getAttribute('href');const png=fs.readFileSync(path.join(root,href));assert.equal(png.readUInt32BE(16),1080);assert.equal(png.readUInt32BE(20),1920);}
   report.checks.push(`${width}: fourteen games, branch separation, nineteen contracts, source clocks, source-only readiness, search, 14px critical text, no overflow, seven phone sheets`);
   await context.close();
  }
  const context=await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});const page=await context.newPage();await page.goto(url || pathToFileURL(path.join(root,'index.html')).href);assert.equal(await page.locator('.game:visible').count(),14);await context.close();
  assert.deepEqual(report.errors,[]);report.checks.push('Script-free initial clinical view retains all14games');report.status='PASS';return report;
 }catch(error){report.status='FAIL';report.error=String(error.stack||error);throw error;}finally{fs.writeFileSync(path.join(destination,'browser-checks.json'),JSON.stringify(report,null,2)+'\n');}
}
module.exports=verify;
if(require.main===module){let browser;(async()=>{browser=await require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright').chromium.launch({headless:true});console.log(JSON.stringify(await verify({browser,output:process.env.NFL_CURRENT_EVIDENCE||path.join('/tmp','n222r7-source-browser')})));})().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close()});}
