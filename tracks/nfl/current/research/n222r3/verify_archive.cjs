'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const http=require('node:http');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright');
const root=__dirname;
function validateArchive(){
 const d=JSON.parse(fs.readFileSync(path.join(root,'week13.json'),'utf8'));
 const e=JSON.parse(fs.readFileSync(path.join(root,'evidence.json'),'utf8'));
 assert.equal(d.games.length,14);assert.equal(new Set(d.games.map(g=>g.game_id)).size,14);
 assert.equal(d.saved_game_target_count,28);assert.equal(d.missing_saved_week13_game_targets,0);
 assert.equal(d.current_qualified_forecasts,0);assert.equal(d.current_qualified_kalshi_contracts,0);
 assert.deepEqual(d.saved_missing_later_game_targets_by_week,{'14':30,'15':32,'16':32,'17':32,'18':32});
 assert.equal(e.saved_current_week_games,14);assert.equal(e.missing_saved_current_week_game_targets,0);
 assert(!Object.hasOwn(e,'legacy_forecast_identity_conflict'));
 assert(!Object.hasOwn(e,'source_return_sha256'));
 for(const g of d.games){
  assert.equal(g.qualification,'LEGACY_TARGET_ENVIRONMENT_NOT_RECERTIFIED');assert.equal(g.current_qualified,false);
  assert.equal(g.forecast_issued_utc,'2026-12-01T11:35:06.576117+00:00');
  assert(Date.parse(g.feature_clock_utc)<=Date.parse(g.forecast_issued_utc));assert(Date.parse(g.forecast_issued_utc)<Date.parse(g.kickoff_utc));
  assert.equal(g.raw_selected_heads.margin_model,'R3-M1');assert.equal(g.raw_selected_heads.total_model,'R3-T1');
  assert.equal(g.point_display_layer.margin_model,'R3-PM1');assert.equal(g.point_display_layer.total_model,'R3-PT1');
  for(const layer of [g.raw_selected_heads,g.point_display_layer]){
   const p=layer.winner_marginal;assert([g.home,g.away].includes(p.team));
   assert(Math.abs(p.away_percentage+p.home_percentage+p.unallocated_tie_percentage-100)<=.16);
  }
 }
 const ne=d.games.find(g=>g.game_id==='2026_13_BUF_NE');
 assert.equal(ne.raw_selected_heads.margin_away_minus_home,-40.7);
 assert.equal(ne.point_display_layer.margin_away_minus_home,5.7);
 assert.equal(ne.raw_selected_heads.winner_marginal.team,'NE');assert.equal(ne.point_display_layer.winner_marginal.team,'BUF');
 assert.equal(d.games.filter(g=>g.winner_direction_disagrees).length,6);
 assert.doesNotMatch(JSON.stringify({d,e}),/s3:\/\/|\/home\/sagemaker|conditional_cdf|expanded_balanced|_sha256|[a-f0-9]{64}/);
 return d;
}
async function verifyArchiveBrowser(page,base,options={}){
 const d=validateArchive();
 const p=new URL('research/n222r3/week13.html',base).href;
 const response=await page.goto(p);assert.equal(response.status(),200);
 assert.equal(await page.locator('[data-saved-game]').count(),14);
 assert.match(await page.locator('.saved-stats').innerText(),/0 currently qualified forecasts/);
 assert.match(await page.locator('.saved-warning').innerText(),/disagree on the preferred winner in 6 of 14/);
 assert.equal(await page.locator('[data-saved-game] details[open]').count(),0);
 await page.getByRole('searchbox',{name:'Find a team'}).fill('BUF');
 assert.equal(await page.locator('[data-saved-game]:visible').count(),1);
 const card=page.locator('[data-saved-game]:visible');
 assert.match(await card.locator('.raw-row').innerText(),/NE · 96\.9%/);
 assert.match(await card.locator('.point-row').innerText(),/BUF · 63\.3%/);
 await card.locator('summary').click();
 assert.match(await card.innerText(),/LEGACY_TARGET_ENVIRONMENT_NOT_RECERTIFIED/);
 assert.match(await card.innerText(),/2026-12-01T11:35:06\.576117/);
 assert.match(await card.innerText(),/not complementary YES\/NO/);
 await page.getByRole('searchbox',{name:'Find a team'}).fill('unmatched team');
 assert.equal(await page.locator('[data-saved-game]:visible').count(),0);
 assert.equal(await page.locator('[data-saved-count]').innerText(),'0 of 14 saved games · chronological order');
 await page.getByRole('searchbox',{name:'Find a team'}).fill('');
 assert.equal(await page.locator('[data-saved-game]:visible').count(),14);
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 if(options.output){fs.mkdirSync(options.output,{recursive:true});await page.screenshot({path:path.join(options.output,`n222r3-saved-board-${page.viewportSize().width}.png`),fullPage:true});}
 return d;
}
module.exports={validateArchive,verifyArchiveBrowser};
if(require.main===module){
 (async()=>{
  const output=process.env.NFL_ARCHIVE_RENDER_DIR||path.join(root,'render-review');fs.mkdirSync(output,{recursive:true});
  const current=path.resolve(root,'../..');
  const server=http.createServer((req,res)=>{let file=path.resolve(current,'.'+decodeURIComponent(req.url.split('?')[0]));if(!file.startsWith(current+path.sep)){res.writeHead(403);return res.end();}if(file.endsWith(path.sep))file+='index.html';fs.readFile(file,(err,b)=>{if(err){res.writeHead(404);return res.end();}res.setHeader('Content-Type',path.extname(file)==='.png'?'image/png':path.extname(file)==='.json'?'application/json':'text/html;charset=utf-8');res.end(b);});});
  await new Promise(r=>server.listen(0,'127.0.0.1',r));const base=`http://127.0.0.1:${server.address().port}/`;
  let browser;try{browser=await chromium.launch({headless:true,executablePath:process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH||undefined});}catch(e){server.close();throw e;}const errors=[];
  try{
   for(const width of [1440,390]){const p=await browser.newPage({viewport:{width,height:1000}});p.on('pageerror',e=>errors.push(e.message));await verifyArchiveBrowser(p,base,{output});await p.goto(new URL('research/n222r3/index.html',base).href);assert.equal(await p.locator('[data-saved-game]').count(),14);assert.equal(await p.locator('#legacy-audit').getAttribute('open'),null);assert.match(await p.locator('h1').innerText(),/Binary 2026 evaluation/);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));await p.screenshot({path:path.join(output,`n222r3-report-${width}.png`),fullPage:true});await p.close();}
   const nojs=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844}});const plain=await nojs.newPage();await plain.goto(new URL('research/n222r3/week13.html',base).href);assert.equal(await plain.locator('[data-saved-game]').count(),14);await nojs.close();
   const context=await browser.newContext({viewport:{width:540,height:960},deviceScaleFactor:2});const p=await context.newPage();await p.goto(new URL('research/n222r3/phone-cards.html',base).href);assert.equal(await p.locator('.phone-sheet').count(),7);
   for(let i=1;i<=7;i++){
    const sheet=p.locator(`#sheet-${String(i).padStart(2,'0')}`);assert.equal(await sheet.locator('img').count(),1);
    const dimensions=await sheet.locator('img').evaluate(async e=>{await e.decode();return[e.naturalWidth,e.naturalHeight];});assert.deepEqual(dimensions,[1080,1920]);
    await sheet.screenshot({path:path.join(output,`week13-research-${String(i).padStart(2,'0')}.png`)});
   }
   await context.close();assert.deepEqual(errors,[]);
   fs.writeFileSync(path.join(output,'RENDER_REVIEW.json'),JSON.stringify({status:'PASS',saved_games:14,current_qualified_forecasts:0,viewports:[1440,390],script_free_games:14,phone_sheets:7,phone_dimensions:[1080,1920],deployment_tested:false},null,2)+'\n');
   console.log('PASS 14 dated forecasts, identity separation, source clocks, filters, 390/1440 layouts, script-free fallback, seven 1080x1920 sheets');
  }finally{await browser.close();server.close();}
 })().catch(e=>{console.error(e);process.exitCode=1;});
}
