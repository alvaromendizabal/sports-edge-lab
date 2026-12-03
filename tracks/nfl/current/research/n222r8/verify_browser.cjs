'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');const{pathToFileURL}=require('node:url');
async function verify({browser,output,url=null,reportLabel='n222r8-recovered-source'}){
 const root=__dirname,b=JSON.parse(fs.readFileSync(path.join(root,'board.json'),'utf8')),destination=path.join(output,reportLabel);fs.mkdirSync(destination,{recursive:true});
 const report={status:'RUNNING',kind:url?'HOSTED_SAVED_RECONSTRUCTION':'LOCAL_SAVED_RECONSTRUCTION',viewports:[1440,390],checks:[],errors:[]};
 try{
  for(const width of report.viewports){
   const context=await browser.newContext({viewport:{width,height:900},timezoneId:'America/Los_Angeles'});const page=await context.newPage();page.on('pageerror',e=>report.errors.push(String(e)));
   await page.goto(url||pathToFileURL(path.join(root,'index.html')).href,{waitUntil:'load'});
   const noOverflow=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${width}: overflow`);
   assert.equal(await page.locator('.game:visible').count(),14);assert.equal(await page.locator('.game:visible .market').count(),42);
   assert.match(await page.locator('.notice').innerText(),/not an original issued forecast/);assert.match(await page.locator('.notice').innerText(),/Nov 24 · 6:39 PM PT/);assert.match(await page.locator('.notice').innerText(),/Dec 2 · 3:51 PM PT/);
   for(const g of b.games){
    const card=page.locator(`[data-game="${g.game_id}"]`);assert.equal(await card.count(),1);
    assert.equal(await card.locator('[data-value="winner"]').innerText(),g.winner_display);
    assert.equal(await card.locator('[data-value="probability"]').innerText(),`${g.selected_win_probability_pct.toFixed(1)}% win marginal`);
    assert.equal(await card.locator('[data-value="margin"]').innerText(),`${g.margin_favorite} by ${g.margin_favorite_points.toFixed(1)}`);
    assert.equal(await card.locator('[data-value="total"]').innerText(),g.combined_total.toFixed(1));
    assert((await card.innerText()).toUpperCase().includes(g.kickoff_pacific.toUpperCase()), 'Rendered kickoff must match the saved clock after CSS uppercase presentation');assert.equal(await card.getByText('Unavailable',{exact:true}).count(),3);
   }
   const sizes=await page.locator('.game .forecast span,.game .forecast small,.game .market strong,.clock-line').evaluateAll(elements=>elements.map(el=>parseFloat(getComputedStyle(el).fontSize)));assert(sizes.every(s=>s>=14));await noOverflow();
   await page.screenshot({path:path.join(destination,`board-${width}.png`),fullPage:false});
   await page.getByRole('searchbox').fill('Chiefs');assert.equal(await page.locator('.game:visible').count(),1);assert.equal(await page.locator('.game:visible').getAttribute('data-game'),'2026_13_KC_LA');
   await page.locator('.game:visible summary').click();assert.match(await page.locator('.game:visible details').innerText(),/No fallback used/);await noOverflow();
   await page.locator('.game:visible').screenshot({path:path.join(destination,`selected-${width}.png`)});
   await page.getByRole('searchbox').fill('unmatched football fixture');assert.equal(await page.locator('.game:visible').count(),0);assert(await page.locator('.empty').isVisible());
   await page.getByRole('searchbox').fill('');assert.equal(await page.locator('.game:visible').count(),14);assert.equal(await page.locator('#print .sheets a').count(),7);
   await page.evaluate(()=>{window.__printCalled=0;window.print=()=>window.__printCalled++;});await page.locator('#print-board').click();assert.equal(await page.evaluate(()=>window.__printCalled),1);
   await page.emulateMedia({media:'print'});assert.equal(await page.locator('.game:visible').count(),14);assert(!(await page.locator('.toolbar').isVisible()));await page.emulateMedia({media:'screen'});
   report.checks.push(`${width}:14 identities and exact displayed values,42 missing native targets,source clocks,search,details,print action,seven sheets,readable text,no overflow`);await context.close();
  }
  const context=await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});const page=await context.newPage();await page.goto(url||pathToFileURL(path.join(root,'index.html')).href);assert.equal(await page.locator('.game:visible').count(),14);await context.close();
  assert.deepEqual(report.errors,[]);report.checks.push('All14 cards available without JavaScript');report.status='PASS';return report;
 }catch(error){report.status='FAIL';report.error=String(error.stack||error);throw error;}finally{fs.writeFileSync(path.join(destination,'browser-checks.json'),JSON.stringify(report,null,2)+'\n');}
}
module.exports=verify;
if(require.main===module){let browser;(async()=>{browser=await require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright').chromium.launch({headless:true});console.log(JSON.stringify(await verify({browser,output:process.env.NFL_CURRENT_EVIDENCE||'/tmp/n222r8-recovered-browser'})));})().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close()});}
