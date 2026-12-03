'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
async function verify({browser,output,url=null,reportLabel='n222r8-season-source'}){
 const destination=path.join(output,reportLabel);fs.mkdirSync(destination,{recursive:true});
 const report={status:'RUNNING',kind:url?'ANONYMOUS_HOSTED_SEASON_BROWSER':'LOCAL_SOURCE_SEASON_BROWSER',viewports:[1440,390],checks:[],errors:[]};
 const target=url||pathToFileURL(path.join(__dirname,'index.html')).href;
 const data=JSON.parse(fs.readFileSync(path.join(__dirname,'season.json'),'utf8'));
 try{
  for(const width of report.viewports){
   const context=await browser.newContext({viewport:{width,height:900},timezoneId:'America/Los_Angeles'}),page=await context.newPage();page.on('pageerror',e=>report.errors.push(String(e)));
   await page.goto(target,{waitUntil:'load'});assert.equal(await page.locator('tr[data-game]').count(),272);assert.equal(await page.locator('tr[data-game]:visible').count(),272);
   assert.match(await page.locator('body').innerText(),/113 \/ 179/);assert.match(await page.locator('body').innerText(),/Retrospective replay/);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Page-level overflow');
   assert((await page.locator('tbody td').first().evaluate(el=>parseFloat(getComputedStyle(el).fontSize)))>=14);
   await page.screenshot({path:path.join(destination,`season-${width}.png`),fullPage:false});
   await page.locator('#status-filter').selectOption('completed');assert.equal(await page.locator('tr[data-game]:visible').count(),179);
   const car=page.locator('tr[data-game="2026_12_CAR_TB"]');assert.match(await car.innerText(),/38–20/);assert.match(await car.innerText(),/Incorrect/);
   const tie=page.locator('tr[data-game="2026_05_NYG_WAS"]');assert.match(await tie.innerText(),/tie retained/);
   await page.locator('#status-filter').selectOption('upcoming');assert.equal(await page.locator('tr[data-game]:visible').count(),93);
   await page.locator('#status-filter').selectOption('all');await page.getByRole('searchbox').fill('CAR');
   assert.equal(await page.locator('tr[data-game]:visible').count(),data.games.filter(r=>r.away==='CAR'||r.home==='CAR').length);
   await page.getByRole('searchbox').fill('not-a-team');assert.equal(await page.locator('tr[data-game]:visible').count(),0);assert(await page.locator('.empty').isVisible());
   await page.getByRole('searchbox').fill('');assert.equal(await page.locator('tr[data-game]:visible').count(),272);
   await page.locator('summary').click();assert.match(await page.locator('details').innerText(),/no correct-win credit/);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
   report.checks.push(`${width}:272 rows,179/93 filters,team search,scorejoin,tie credit,unavailablecontracts,readable typography and bounded horizontal table`);await context.close();
  }
  const context=await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false}),page=await context.newPage();await page.goto(target);assert.equal(await page.locator('tr[data-game]:visible').count(),272);await context.close();
  assert.deepEqual(report.errors,[]);report.status='PASS';return report;
 }catch(error){report.status='FAIL';report.error=String(error.stack||error);throw error;}finally{fs.writeFileSync(path.join(destination,'browser-checks.json'),JSON.stringify(report,null,2)+'\n');}
}
module.exports=verify;
if(require.main===module){let browser;(async()=>{browser=await require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright').chromium.launch({headless:true});console.log(JSON.stringify(await verify({browser,output:process.env.NFL_CURRENT_EVIDENCE||'/tmp/nfl-season-evidence'})));})().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close()});}
