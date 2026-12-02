'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const root=__dirname;
const hash=raw=>crypto.createHash('sha256').update(raw).digest('hex');
function validateSaved(){
  const raw=fs.readFileSync(path.join(root,'board.json'));
  const data=JSON.parse(raw),html=fs.readFileSync(path.join(root,'index.html'),'utf8');
  assert.equal(data.owner,'NFL');assert.equal(data.product,'Spread & Totals');
  assert.equal(data.saved_game_count,14);assert.equal(data.saved_forecast_rows,56);assert.equal(data.games.length,14);
  assert.equal(new Set(data.games.map(g=>g.id)).size,14);
  assert.equal(data.nominal_horizon_qualified_issues,0);assert.equal(data.current_native_kalshi_positions,0);
  assert.deepEqual([data.new_fit_units,data.reused_fit_units,data.optimizer_calls],[0,112,0]);
  assert.equal(data.current_champion_claim,false);assert.equal(data.provider_quotes_refreshed,false);
  assert.equal(data.all_legacy_inputs_fresh,false);
  assert.equal(data.winner_probability_kind,'UNCALIBRATED_SCORE_LAW_TEAM_WIN_MARGINAL');
  assert.match(data.selection_basis,/EXPOSED_2026/);
  const embedded=html.match(/<script type="application\/json" id="board-data">([\s\S]*?)<\/script>/);
  assert(embedded);assert.deepEqual(JSON.parse(embedded[1]),data);
  const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];assert.equal(scripts.length,1);
  new (require('node:vm').Script)(scripts[0][1]);
  assert.equal((html.split('<script type="application/json"')[0].match(/<article class="game"/g)||[]).length,14);
  for(const g of data.games){
    assert.deepEqual(Object.keys(g.horizons).sort(),['T24H','T90M']);
    for(const [h,f] of Object.entries(g.horizons)){
      assert.equal(f.issued_utc,data.forecast_issue_utc);assert.equal(f.effective_cutoff_utc,f.issued_utc);
      assert(Date.parse(f.issued_utc)<Date.parse(f.nominal_cutoff_utc));
      assert.equal(Date.parse(g.kickoff_utc)-Date.parse(f.nominal_cutoff_utc),h==='T24H'?86400000:5400000);
      assert.equal(f.provisional,true);assert.equal(f.status,'PROVISIONAL_BEFORE_NOMINAL_HORIZON');
      assert.equal(f.native_market_position,null);assert.equal(f.native_market_price,null);assert.equal(f.all_legacy_inputs_fresh,false);
      const m=f.margin,t=f.total;
      for(const v of [m,t])for(const k of ['mean','q10','q50','q90'])assert(Number.isFinite(v[k]));
      const [a,b,e]=[m.away_win_percent,m.home_win_percent,m.equal_score_percent];
      assert([a,b,e].every(x=>x>=0&&x<=100));assert(Math.abs(a+b+e-100)<=.151);
      assert.equal(m.team_win_marginal.percent,m.team_win_marginal.team===g.away?a:b);
      assert.equal(m.team_win_marginal.percent,Math.max(a,b));
      assert.equal(m.expected_favorite,m.mean>0?g.away:g.home);
      assert.equal(m.mean_orientation,'AWAY_MINUS_HOME');
      assert.match(m.model_role,/^CL(24|90)-M$/);assert.match(t.model_role,/^CL(24|90)-T$/);
    }
  }
  for(const forbidden of ['/home/','s3://','arn:aws:','N222/T24H/','N222/T90M/','source_sha256','fit_key','secret_access_key']){
    assert(!raw.toString().includes(forbidden));assert(!html.includes(forbidden));
  }
  assert(!/\b[a-f0-9]{64}\b/.test(raw.toString()));
  assert.match(html,/These are early model outlooks/);assert.match(html,/Some inherited inputs are stale/);
  assert.match(html,/UNCALIBRATED/);assert.match(html,/public host remains at version 94/);
  const manifest=JSON.parse(fs.readFileSync(path.join(root,'phone_manifest.json'),'utf8'));
  assert.equal(manifest.source_sha256,hash(raw));assert.equal(manifest.forecast_issue_utc,data.forecast_issue_utc);
  assert.equal(manifest.sheets.length,7);assert.deepEqual(manifest.sheets.flatMap(s=>s.game_ids).sort(),data.games.map(g=>g.id).sort());
  for(const s of manifest.sheets){
    const image=fs.readFileSync(path.join(root,s.file));assert.equal(hash(image),s.sha256);assert.equal(image.length,s.bytes);
    assert.equal(image.readUInt32BE(16),1080);assert.equal(image.readUInt32BE(20),1920);
    assert.deepEqual(s.horizons,['T24H','T90M']);
  }
  return data;
}
async function verifySavedBrowser(page,origin,{output}={}){
  const data=validateSaved();
  const url=new URL('research/n222r6/',origin).href;
  const response=await page.goto(url,{waitUntil:'domcontentloaded'});assert.equal(response.status(),200);
  await page.locator('.game').first().waitFor();assert.equal(await page.locator('.game').count(),14);
  assert.equal(await page.locator('button[data-horizon="T24H"]').getAttribute('aria-pressed'),'true');
  assert.equal(await page.locator('.game[data-horizon="T24H"]').count(),14);
  await page.locator('button[data-horizon="T90M"]').click();assert.equal(await page.locator('.game[data-horizon="T90M"]').count(),14);
  await page.locator('#search').fill('Minnesota');assert.equal(await page.locator('.game').count(),1);
  assert.equal(await page.locator('.game').getAttribute('data-game'),'2026_13_CAR_MIN');
  assert.match(await page.locator('.metrics').innerText(),/CAR\s+by\s+0\.1/);
  await page.locator('button[data-horizon="T24H"]').click();assert.match(await page.locator('.metrics').innerText(),/MIN\s+by\s+2\.0/);
  await page.locator('#search').fill('');assert.equal(await page.locator('.game').count(),14);
  await page.locator('#sort').selectOption('total');
  assert.equal(await page.locator('.game').first().getAttribute('data-game'),'2026_13_MIA_DEN');
  await page.locator('button[data-horizon="T90M"]').click();
  assert.equal(await page.locator('.game').first().getAttribute('data-game'),'2026_13_LAC_TB');
  await page.locator('.gdetails summary').first().click();assert.match(await page.locator('.gdetails[open]').innerText(),/Nominal cutoff · not reached at issue/);
  await page.locator('#search').fill('no-such-team');assert.equal(await page.locator('.game').count(),0);assert.match(await page.locator('.empty').innerText(),/Clear the field/);
  await page.locator('#search').fill('');await page.locator('#sort').selectOption('kickoff');
  await page.locator('button[data-horizon="T24H"]').click();
  assert.equal(await page.locator('.sheet').count(),7);
  const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);assert.equal(overflow,false,'Horizontal page overflow');
  if(output){fs.mkdirSync(output,{recursive:true});await page.screenshot({path:path.join(output,'n222r6-saved-'+page.viewportSize().width+'.png'),fullPage:true});}
  return {games:data.games.length,rows:data.saved_forecast_rows,horizons:2,phone_sheets:7};
}
module.exports={validateSaved,verifySavedBrowser};
if(require.main===module){
  const http=require('node:http');
  const {chromium}=require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright');
  (async()=>{
    validateSaved();const base=path.resolve(root,'../..');
    const server=http.createServer((req,res)=>{
      let name=decodeURIComponent(new URL(req.url,'http://local').pathname);if(name.endsWith('/'))name+='index.html';
      const file=path.resolve(base,'.'+name);
      if(!file.startsWith(base+path.sep)){res.writeHead(403);return res.end();}
      try{res.setHeader('Content-Type',file.endsWith('.html')?'text/html; charset=utf-8':file.endsWith('.json')?'application/json':file.endsWith('.png')?'image/png':'text/plain');res.end(fs.readFileSync(file));}catch(e){res.writeHead(404);res.end('Unavailable');}
    });
    await new Promise(r=>server.listen(0,'127.0.0.1',r));const origin='http://127.0.0.1:'+server.address().port+'/';
    let browser;const errors=[];
    try{browser=await chromium.launch({headless:true,...(process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE?{executablePath:process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE}:{})});for(const width of [1440,390]){const page=await browser.newPage({viewport:{width,height:1000}});page.on('pageerror',e=>errors.push(e.message));await verifySavedBrowser(page,origin,{output:process.env.NFL_CURRENT_EVIDENCE});await page.close();}assert.deepEqual(errors,[]);console.log('PASS: saved clinical data, exact phone assets, desktop/mobile filters and horizon-specific values');}
    finally{if(browser)await browser.close();server.close();}
  })().catch(e=>{console.error(e);process.exitCode=1;});
}
