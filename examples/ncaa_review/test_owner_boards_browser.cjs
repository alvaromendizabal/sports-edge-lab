/* Current owner pages: bounded real Chromium coverage, never an all-card render. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {createHash}=require('node:crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright');
const root=path.resolve(__dirname,'../..'),docs=path.join(root,'docs/ncaa');
const status=JSON.parse(fs.readFileSync(path.join(docs,'owner_execution_status.json')));
const board=status.observed_board||status.saved_board;
const raw=fs.readFileSync(path.join(docs,board.path));
assert.equal(raw.length,board.bytes);assert.equal(createHash('sha256').update(raw).digest('hex'),board.sha256);
const data=JSON.parse(board.encoding==='gzip'?require('node:zlib').gunzipSync(raw):raw);
const output=process.env.DASHBOARD_SCREENSHOTS||path.join(root,'.qa/owner-browser');fs.mkdirSync(output,{recursive:true});
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png'};
const server=http.createServer((req,res)=>{
 const name=new URL(req.url,'http://localhost').pathname.slice(1)||'index.html';
 if(!/^[a-z0-9_.-]+$/.test(name)){res.writeHead(404);res.end();return;}
 const file=path.join(docs,name);if(!fs.existsSync(file)){res.writeHead(404);res.end();return;}
 res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');fs.createReadStream(file).pipe(res);
});
(async()=>{
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));let browser;
 const origin='http://127.0.0.1:'+server.address().port;
 const receipt={status:'PASS',scope:'EXACT_SOURCE_OWNER_BROWSER_REVIEW_NOT_SCIENCE_OR_DEPLOYMENT',release:status.release,
  source_sha256:status.canonical_source_sha256,displayed_board_sha256:board.sha256,card_page_limit:18,views:[],errors:[]};
 try{
  browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE}:{})});
  const page=await browser.newPage({locale:'en-US'});page.on('pageerror',error=>receipt.errors.push(error.message));
  for(const [owner,route] of [['ncaam','men'],['ncaaw','women']]){
   const rows=data.games.filter(g=>g.league===owner),inventory=(data.unresolved_source_records||[]).filter(g=>g.league===owner);
   assert.equal(status.owners[owner].qualification.status,'PASS');assert.equal(status.owners[owner].owner_command_delivered,true);
   for(const width of [390,1440]){
    await page.setViewportSize({width,height:900});await page.goto(origin+'/'+route+'.html');
    await page.waitForFunction(()=>document.querySelector('#observed-count').textContent!=='—');
    assert.equal(await page.locator('#observed-count').innerText(),rows.length.toLocaleString('en-US'));
    assert.match(await page.locator('#execution').innerText(),new RegExp(status.release.split('_').at(-1)+' runtime qualified'));
    await page.getByText('Execution identity, source cutoff and publication',{exact:true}).click();
    assert.equal(await page.locator('#canonical-source').innerText(),status.canonical_source_sha256);
    assert.equal(await page.locator('#qualification-evidence').innerText(),status.owners[owner].qualification.receipt_sha256);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1),true);
    await page.getByText('Execution identity, source cutoff and publication',{exact:true}).click();
    await page.locator('#view').selectOption('all');
    assert.match(await page.locator('#count').innerText(),new RegExp(rows.length.toLocaleString('en-US')+' games'));
    assert.equal(await page.locator('#cards > article.card').count(),Math.min(18,rows.length));
    if(rows.length>18){const first=await page.locator('#cards > article.card').first().innerText();await page.locator('#next').click();
     assert.equal(await page.locator('#page').innerText(),'2 / '+Math.ceil(rows.length/18));
     assert.notEqual(await page.locator('#cards > article.card').first().innerText(),first);}
    const last=rows.at(-1);await page.locator('#search').fill(String(last.event_id));
    assert.equal(await page.locator('#cards > article.card').count(),1);
    assert.equal(await page.locator('#cards [data-card]').first().getAttribute('data-card'),String(last.event_id));
    await page.locator('#search').fill('');
    if(data.research_summary){
     await page.locator('#view').selectOption('replays');
     const r=rows.filter(x=>x.research_context?.r04_replay);
     assert.equal(await page.locator('#cards > article.card').count(),Math.min(18,r.length));
     if(r.length)assert.match(await page.locator('#cards').innerText(),/R04 completed-game replay/);
     const withConference=r.find(x=>x.research_context?.home_conference);if(withConference){
      const value=withConference.research_context.home_conference;await page.locator('#conference').selectOption(value);
      const subset=r.filter(g=>[g.research_context?.home_conference,g.research_context?.away_conference].includes(value));
      assert.match(await page.locator('#count').innerText(),new RegExp(subset.length.toLocaleString('en-US')+' games'));
      await page.locator('#conference').selectOption('');
     }
     await page.locator('#view').selectOption('issued');
     const issued=rows.filter(x=>x.research_context?.pregame_issue?.as_issued);
     assert.equal(await page.locator('#forecast-count').innerText(),issued.length.toLocaleString('en-US'));
     if(issued.length)assert.match(await page.locator('#cards').innerText(),/pregame research issue/i);
     if(status.weekly_point_updates){
       await page.locator('#view').selectOption('latest_points');
       const later=status.weekly_point_updates.owners[owner];
       assert.ok((await page.locator('#latest-points').innerText()).includes(later.issued+' of '+later.registered_games));
       const card=await page.locator('#cards > article.card').first().innerText();
       assert.match(card,/Latest point forecast/);assert.match(card,/Original pregame research issue/);
     }
     assert.match(await page.locator('#owner-research-summary').innerText(),/2026–27 replay/);
    }
    if(status.observed_board){await page.locator('#view').selectOption('source_inventory');
     assert.match(await page.locator('#count').innerText(),new RegExp(inventory.length.toLocaleString('en-US')+' unresolved source observations'));
     assert.equal(await page.locator('#cards > article.card').count(),Math.min(18,inventory.length));
     assert.equal(await page.locator('#cards [data-card]').count(),0);}
    await page.locator('#view').selectOption('week');
    assert((await page.locator('#cards > article.card').count())<=18);
    await page.screenshot({path:path.join(output,'NCAA_OWNER_'+owner+'_'+width+'.png'),fullPage:false});
    if(width===390&&await page.locator('#cards > article.card').count())await page.locator('#cards > article.card').first().screenshot({path:path.join(output,'NCAA_OWNER_'+owner+'_first_game_390.png')});
    receipt.views.push({owner,width,retained_rows:rows.length,unresolved_records:inventory.length,maximum_cards:18,last_identity_search_verified:true,horizontal_overflow:false});
   }
  }
  assert.deepEqual(receipt.errors,[]);
  fs.writeFileSync(path.join(output,'NCAA_OWNER_BROWSER_RECEIPT.json'),JSON.stringify(receipt,null,2)+'\n');
  console.log(JSON.stringify(receipt));
 }finally{if(browser)await browser.close();await new Promise(resolve=>server.close(resolve));}
})().catch(error=>{console.error(error.stack);server.close();process.exitCode=1;});
