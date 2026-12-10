'use strict';
// Exact committed public candidate, checked offline at desktop and phone widths.
// Hosted deployment observation is a separate release receipt.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
let playwright;
for(const candidate of [process.env.PLAYWRIGHT_MODULE_DIR,'playwright',process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES&&path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'playwright')].filter(Boolean)){
  try{playwright=require(candidate);break;}catch{}
}
if(!playwright)throw new Error('Install the pinned verification browser declared in the NFL workflow');
const root=path.resolve(process.env.NFL_V16_PUBLIC_ROOT||__dirname);
const evidence=path.resolve(process.env.NFL_CURRENT_EVIDENCE||path.join(os.tmpdir(),'nfl-v16-public-browser-evidence'));
fs.mkdirSync(evidence,{recursive:true});
const D=JSON.parse(fs.readFileSync(path.join(root,'data.json'),'utf8'));
assert.equal(D.meta.audience,'public');
assert.equal(D.schema,'NFL_V16_PUBLIC_DASHBOARD_R1');
const H=['T5D','T1D','T1H','T45M','T30M','T15_BEFORE','T15_EXACT','T5M'];
const labels={winner:'Winner',spread:'Spread',total:'Total'};
const publicKey=(market,cutoff,design='native')=>(market==='winner'&&design==='two_yes'?'two_yes|':'')+market+'|'+cutoff;
const proof={schema:'NFL_V16_PUBLIC_BROWSER_CHECK_V1',scope:'Exact local public candidate; hosted deployment validation remains separate',status:'RUNNING',source_production:D.meta.source_production,forecast_as_of_utc:D.meta.as_of_utc,viewports:[]};
const report=(name,record)=>fs.writeFileSync(path.join(evidence,name),JSON.stringify(record,null,2)+'\n');

async function noOverflow(page,label){
  const dimensions=await page.evaluate(()=>({width:innerWidth,body:document.documentElement.scrollWidth}));
  assert.ok(dimensions.body<=dimensions.width+2,label+' overflows the page horizontally: '+JSON.stringify(dimensions));
}
async function nav(page,view){await page.locator('.nav button[data-view="'+view+'"]').click();await page.waitForFunction(v=>document.querySelector('.nav button[data-view="'+v+'"]').getAttribute('aria-pressed')==='true',view);}
async function checkWeekly(page){
  let checked=0;
  for(const group of D.weekly_rankings){
    await page.locator('#rank-week').selectOption(group.week_key);
    await page.locator('#rank-market').selectOption(group.market);
    await page.locator('#rank-design').selectOption(group.design);
    const card=page.locator('#weekly-rankings > .card').nth(group.cutoff==='T5D'?0:1);
    const items=card.locator('.rank-list li');assert.equal(await items.count(),group.picks.length);
    for(let i=0;i<group.picks.length;i++){
      const pick=group.picks[i],item=items.nth(i);
      assert.equal(await item.locator('button.link').innerText(),pick.pick);
      assert.equal(await item.locator('strong').innerText(),(100*pick.probability).toFixed(1)+'%');
      assert.ok((await item.innerText()).includes(pick.state),'Weekly preview/deadline state disappeared');
      const utc=new Date(pick.issue_utc).toISOString().replace('T',' ').replace('.000Z',' UTC').replace('Z',' UTC');
      assert.ok((await item.innerText()).includes(utc),'Original issue clock disappeared from its weekly pick');
      checked++;
    }
    const text=await card.innerText();assert.ok(text.includes(group.eligible_slate.toLocaleString('en-US')+' eligible games'));
    assert.ok(text.includes('shortfall '+group.shortfall));
  }
  return checked;
}
async function checkGame(page){
  const group=D.weekly_rankings.find(g=>g.market==='spread'&&g.design==='native');
  await page.locator('#rank-week').selectOption(group.week_key);await page.locator('#rank-market').selectOption(group.market);await page.locator('#rank-design').selectOption('native');
  const pick=group.picks[0];await page.locator('#weekly-rankings > .card').nth(group.cutoff==='T5D'?0:1).locator('.rank-list li').first().locator('button.link').click();
  await page.locator('#game-cutoff').waitFor();assert.equal(new URLSearchParams(new URL(page.url()).hash.slice(1)).get('game'),pick.game_id);
  if(D.repricing){
    assert.equal(await page.locator('#issue-view').inputValue(),'research');
    await page.locator('.market-tabs button').filter({hasText:'Total'}).click();
    await page.locator('#game-cutoff').selectOption('T1H');
    const ranked=D.repricing.panels['total|T1H'].records.observed;
    for(const item of ranked){
      await page.locator('#game-model').selectOption('rank-'+item.rank);
      const row=page.locator('#game-panels .ballot');
      assert.equal(await row.count(),1);
      assert.equal(await row.getAttribute('data-model'),item.alias);
      assert.ok((await row.innerText()).includes(item.correct+'/'+item.graded));
      assert.ok((await row.innerText()).includes('Matched Kalshi '+item.control_correct+'/'+item.graded));
    }
    await page.locator('#issue-view').selectOption('cutoffs');
  }
  let comparisons=0,modelSwitches=0;
  for(const market of Object.keys(labels)){
    await page.locator('.market-tabs button').filter({hasText:new RegExp('^'+labels[market]+'$')}).click();
    await page.locator('#game-cutoff').selectOption('all');
    await page.waitForFunction(m=>document.querySelectorAll('#game-panels .comparison[data-market="'+m+'"]').length===8,market);
    assert.deepEqual(await page.locator('#game-panels .comparison').evaluateAll(nodes=>nodes.map(x=>x.dataset.cutoff)),H);
    for(const cutoff of [...H,'T15_PREFERRED']){
      await page.locator('#game-cutoff').selectOption(cutoff);
      await page.waitForFunction(([m,h])=>{const a=document.querySelectorAll('#game-panels .comparison');return a.length===1&&a[0].dataset.market===m&&a[0].dataset.cutoff===h;},[market,cutoff]);
      assert.ok((await page.locator('#game-panels').innerText()).includes('Native same-ticker YES / NO pair'));comparisons++;
    }
    if(market==='winner'){
      await page.locator('#game-design').selectOption('two_yes');
      await page.waitForFunction(()=>document.querySelector('#game-panels .comparison')?.dataset.design==='two_yes');
      assert.ok((await page.locator('#game-panels').innerText()).includes('Two independently purchased team YES contracts'));
      await page.locator('#game-design').selectOption('native');
      await page.waitForFunction(()=>document.querySelector('#game-panels .comparison')?.dataset.design==='native');
    }
    const ranked=D.panels[publicKey(market,'T15_PREFERRED')].populations.observed.records;
    await page.locator('#game-model').selectOption('top');
    await page.waitForFunction(n=>document.querySelectorAll('#game-panels .ballot').length===n,ranked.length);
    assert.deepEqual(await page.locator('#game-panels .ballot').evaluateAll(nodes=>nodes.map(x=>x.dataset.model)),ranked.map(r=>r.model));
    for(const record of ranked){
      await page.locator('#game-panels .ballot[data-model="'+record.model+'"]').getByRole('button',{name:'Isolate this model',exact:true}).click();
      await page.waitForFunction(id=>document.querySelector('#game-model')?.value===id&&document.querySelectorAll('#game-panels .ballot').length===1,record.model);
      const row=page.locator('#game-panels .ballot');assert.equal(await row.getAttribute('data-model'),record.model);
      assert.ok((await row.locator('.metric').innerText()).startsWith(record.record.correct+'/'+record.record.graded));
      assert.ok((await row.innerText()).includes('Matched Kalshi '+record.record.control_correct+'/'+record.record.graded));
      const approved=D.cleared_issue_index?.[publicKey(market,'T15_PREFERRED')]?.[pick.game_id]?.[record.model];
      assert.equal(await row.locator('.own-pick').innerText(),approved?.pick||'Owner comparison','Public ballot must exactly match the authorized game, design, cutoff and alias');
      if(!approved)assert.equal(await row.locator('a').filter({hasText:'View this model’s pick'}).count(),1,'Missing owner comparison link');
      await page.locator('#game-model').selectOption('top');
      await page.waitForFunction(n=>document.querySelectorAll('#game-panels .ballot').length===n,ranked.length);modelSwitches++;
    }
    await page.locator('#game-model').selectOption('all');
    await page.waitForFunction(n=>document.querySelectorAll('#game-panels .ballot').length===n,ranked.length);
    assert.deepEqual(await page.locator('#game-panels .ballot').evaluateAll(nodes=>nodes.map(x=>x.dataset.model)),ranked.map(r=>r.model),'The public all-model filter exposed a candidate grid');
    const aliases=await page.locator('#game-model option').evaluateAll(options=>options.map(x=>x.value).filter(v=>!['top','all'].includes(v)&&!/^rank-[1-5]$/.test(v)));
    assert.deepEqual([...aliases].sort(),ranked.map(r=>r.model).sort(),'Model picker must contain exactly the five reviewed aliases for this cutoff');
    for(const record of ranked){
      await page.locator('#game-model').selectOption('rank-'+record.rank);
      await page.waitForFunction(id=>document.querySelectorAll('#game-panels .ballot').length===1&&document.querySelector('#game-panels .ballot').dataset.model===id,record.model);
      modelSwitches++;
    }
    await page.locator('#game-model').selectOption('top');modelSwitches+=2;
    await page.locator('#issue-view').selectOption('latest');
    const issue=D.current_issues[pick.game_id]?.[market];
    if(issue?.pick){
      const text=await page.locator('#game-panels').innerText();assert.ok(text.includes(issue.pick));
      for(const [key,label]of [['quote_utc','Quote'],['source_observation_utc','Book observed'],['issue_utc','Issued']]){
        const utc=new Date(issue[key]).toISOString().replace('T',' ').replace('.000Z',' UTC').replace('Z',' UTC');
        assert.ok(text.includes(label+' ·')&&text.includes(utc),'Current own issue lost its '+key);
      }
      assert.ok(text.includes(issue.state));
    }else assert.ok((await page.locator('#game-panels').innerText()).trim().length>0,'Unavailable current issue is hidden');
    await page.locator('#issue-view').selectOption('cutoffs');
  }
  await noOverflow(page,'game controls');return {comparisons,modelSwitches};
}
async function checkPerformance(page){
  await nav(page,'performance');let populations=0;
  for(const market of Object.keys(labels)){
    await page.locator('#performance-market').selectOption(market);
    for(const design of market==='winner'?['native','two_yes']:['native']){
      if(market==='winner')await page.locator('#performance-design').selectOption(design);
      for(const cutoff of [...H,'T15_PREFERRED']){
        await page.locator('#performance-cutoff').selectOption(cutoff);
        for(const population of ['observed','exact','certified','all_three']){
          await page.locator('#performance-population').selectOption(population);
          const panel=D.panels[publicKey(market,cutoff,design)],view=panel.populations[population],first=view.records[0]?.record;
          const stats=page.locator('#view .stats .stat strong');
          assert.equal(await stats.nth(0).innerText(),first?first.correct+'/'+first.graded:'Not graded');
          assert.equal(await stats.nth(1).innerText(),first?first.control_correct+'/'+first.graded:'Not graded');
          const table=page.locator('#view table').filter({has:page.locator('th', {hasText:'Season rank'})});
          assert.equal(await table.locator('tbody tr').count(),view.records.length);
          if(first){const row=await table.locator('tbody tr').first().innerText();assert.ok(row.includes(first.correct+'/'+first.graded));assert.ok(row.includes(first.control_correct+'/'+first.graded));}
          populations++;
        }
      }
    }
  }
  await noOverflow(page,'model records');return populations;
}

(async()=>{
  const browser=await playwright.chromium.launch({headless:true,...(process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE?{executablePath:process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE}:{})});
  try{
    for(const viewport of [{name:'desktop',width:1440,height:1000},{name:'phone',width:390,height:844}]){
      const context=await browser.newContext({viewport:{width:viewport.width,height:viewport.height}}),page=await context.newPage(),errors=[],external=[];
      page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url());});
      await page.goto(pathToFileURL(path.join(root,'index.html')).href,{waitUntil:'load'});await page.locator('#rank-week').waitFor();
      assert.equal(await page.locator('#audience').innerText(),'PUBLIC RESEARCH EDITION');
      await page.getByRole('button',{name:'All weeks + postseason',exact:true}).click();
      assert.equal(await page.locator('#fixture-cards > article.card').count(),D.fixtures.length);
      await noOverflow(page,'full fixture ledger');
      const weeklyPicks=await checkWeekly(page);await noOverflow(page,'weekly ranking controls');
      await page.screenshot({path:path.join(evidence,viewport.name+'-weekly.png'),fullPage:false});
      const game=await checkGame(page),matchedPopulations=await checkPerformance(page);
      await nav(page,'coverage');const tables=page.locator('#view table');const offset=D.repricing?1:0;
      if(D.repricing)assert.equal(await tables.nth(0).locator('tbody tr').count(),32);
      assert.equal(await tables.nth(offset).locator('tbody tr').count(),24);assert.equal(await tables.nth(offset+1).locator('tbody tr').count(),8);
      assert.ok((await page.locator('#view').innerText()).includes('Separate two-team-YES winner population'));
      await noOverflow(page,'coverage');
      await nav(page,'circa');assert.ok((await page.locator('#view').innerText()).includes(D.circa.summary));assert.ok((await page.locator('#view').innerText()).includes('cover-plus-half-push'));
      await nav(page,'operations');const operations=await page.locator('#view').innerText();
      assert.ok(operations.includes(D.operations.current_operation.status));assert.ok(operations.includes(D.operations.production.summary));
      assert.equal(await page.locator('#view pre').count(),0,'Public progress exposes a private launch command');
      await noOverflow(page,'completed operations');await page.screenshot({path:path.join(evidence,viewport.name+'-operations.png'),fullPage:false});
      const downloads=await page.locator('a[download]').evaluateAll(nodes=>nodes.map(x=>x.getAttribute('href')).sort());assert.deepEqual(downloads,['coverage.csv','selected-issues.csv']);
      assert.deepEqual(errors,[],'Uncaught public browser errors');assert.deepEqual(external,[],'Offline public snapshot requested an external feed or private asset');
      proof.viewports.push({name:viewport.name,width:viewport.width,fixture_cards:D.fixtures.length,weekly_picks_checked:weeklyPicks,game_cutoff_switches:game.comparisons,model_filter_checks:game.modelSwitches,matched_population_views:matchedPopulations,private_downloads:0,external_requests:0,uncaught_errors:0});
      await context.close();console.log(JSON.stringify(proof.viewports.at(-1)));
    }
    proof.status='PASS';report('v16-public-browser.json',proof);console.log(JSON.stringify({status:'PASS',viewports:proof.viewports.length,scope:proof.scope}));
  }catch(error){proof.status='FAIL';proof.error=String(error);report('v16-public-browser.json',proof);throw error;}finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
