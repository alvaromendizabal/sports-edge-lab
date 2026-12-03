'use strict';
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {pathToFileURL}=require('url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright');
const root=path.resolve(__dirname,'../../..');
const folder=path.join(root,'docs/nba/frontier/r14');
const D=JSON.parse(fs.readFileSync(path.join(folder,'frontier.json'),'utf8'));
const output=process.env.NBA_MONITOR_SCREENSHOTS||'/tmp/nba-r13-browser';
fs.mkdirSync(output,{recursive:true});
(async()=>{
 const browser=await chromium.launch({headless:true,
  ...(process.env.NBA_BROWSER_EXECUTABLE?{executablePath:process.env.NBA_BROWSER_EXECUTABLE}:{}),
 });
 try {
  for(const [name,viewport] of [['desktop',{width:1440,height:1000}],['mobile',{width:390,height:844}]]){
   const page=await browser.newPage({viewport});
   const errors=[];page.on('pageerror',e=>errors.push(String(e)));
   const requests=[];page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
   await page.goto(pathToFileURL(path.join(folder,'index.html')).href);
   await page.waitForSelector('.game');
   await page.screenshot({path:path.join(output,`r14-${name}-overview.png`)});
   assert.equal(await page.locator('.game').count(),20);
   assert.match(await page.locator('#result-count').innerText(),/20 games/);
   assert.equal(await page.locator('.game[data-game="0022601229"]').count(),1);
   assert.equal(await page.locator('.game[data-game="0022601230"]').count(),1);
   assert.equal(await page.locator('#more').isVisible(),false);
   await page.locator('.game').first().screenshot({path:path.join(output,`r14-${name}-game.png`)});
   await page.locator('[data-view="completed"]').click();
   assert.match(await page.locator('#result-count').innerText(),/321 games/);
   assert.equal(await page.locator('.game').count(),24);
   await page.locator('#more').click();
   assert.equal(await page.locator('.game').count(),48);
   for(const h of ['60','120']){
    await page.locator('#horizon').selectOption(h);
    const metric=D.performance.find(x=>x.horizon_minutes===+h&&x.lane==='ALL_AVAILABLE_LOCKED_FORECASTS_REPLAY_INCLUDED');
    assert.match(await page.locator('#metrics').innerText(),new RegExp(metric.correct+' / 321'));
    assert.match(await page.locator('.game').first().innerText(),/Actual/);
   }
   await page.locator('[data-view="season"]').click();
   assert.match(await page.locator('#result-count').innerText(),/1228 games/);
   await page.locator('#search').fill('no-such-team');
   assert.equal(await page.locator('.game').count(),0);
   assert.equal(await page.locator('#more').isVisible(),false);
   await page.locator('#search').fill('0022600337');
   assert.equal(await page.locator('.game').count(),1);
   assert.match(await page.locator('.game').innerText(),/Miami Heat/);
   await page.locator('#search').fill('');
   await page.locator('[data-view="upcoming"]').click();
   await page.locator('#horizon').selectOption('60');
   await page.locator('#date').selectOption('2026-12-03');
   const expected=D.games.filter(g=>!g.completed&&g.date==='2026-12-03').length;
   assert.equal(await page.locator('.game').count(),expected);
   await page.locator('.game').first().locator('.current-market-box > summary').click();
   assert.match(await page.locator('.game').first().innerText(),/Later context only/);
   await page.locator('.game').first().locator('details:not(.current-market-box) > summary').click();
   assert.match(await page.locator('.game').first().innerText(),/Current availability context only/);
   await page.locator('.game').first().screenshot({path:path.join(output,`r14-${name}-context.png`)});
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,`${name} horizontal overflow`);
   assert.deepEqual(errors,[]);
   assert.deepEqual(requests,[],'The standalone board must not request external scripts or data');
   await page.close();
  }
  console.log('PASS: R14 desktop/mobile rendering, both horizons, population filters, later context, empty state, preserved clocks and offline transport');
 } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
