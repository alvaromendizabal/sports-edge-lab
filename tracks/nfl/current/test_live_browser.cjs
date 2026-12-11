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
if (D.observed_weekly_source) {
  assert.equal(D.observed_weekly_source, 'panel.weekly');
  for (const panel of Object.values(D.panels)) panel.populations.observed.weekly = panel.weekly;
  delete D.observed_weekly_source;
}
if (D.public_supplements_gzip) {
  const packed = Buffer.from(D.public_supplements_gzip, 'base64');
  Object.assign(D, JSON.parse(require('node:zlib').gunzipSync(packed).toString('utf8')));
}
assert.equal(D.meta.audience,'public');
assert.equal(D.schema,'NFL_V16_PUBLIC_DASHBOARD_R1');
const H=['T5D','T1D','T1H','T45M','T30M','T15_BEFORE','T15_EXACT','T15_PREFERRED','T5M'];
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
      assert.equal(await item.locator('.rank-number').innerText(),String(i+1));
      assert.ok(!Object.hasOwn(pick,'probability') && !Object.hasOwn(pick,'gross_payout'));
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
    await page.waitForFunction(([m,n])=>document.querySelectorAll('#game-panels .comparison[data-market="'+m+'"]').length===n,[market,H.length]);
    assert.deepEqual(await page.locator('#game-panels .comparison').evaluateAll(nodes=>nodes.map(x=>x.dataset.cutoff)),H);
    for(const cutoff of H){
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
    await page.locator('#game-cutoff').selectOption('T15_PREFERRED');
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
      const key=publicKey(market,'T15_PREFERRED');
      const approved=D.cleared_issue_index?.[key]?.[pick.game_id]?.[record.model];
      const fixture=D.fixtures.find(g=>g.game_id===pick.game_id);
      const roles=D.selected_roles?.panels[key];
      const selected=fixture.status!=='final' && roles?.roles.includes(record.model) ? roles.games[pick.game_id] : null;
      const projected=selected?.deadline_issues?.[record.model] || selected?.picks?.[record.model];
      const expected=approved?.issue_utc ? approved.pick : (projected?.pick || approved?.pick);
      assert.equal(await row.locator('.own-pick').innerText(),expected||'Owner comparison','Public ballot must exactly match the authorized game, design, cutoff and alias');
      if(!expected)assert.equal(await row.locator('a').filter({hasText:'View this model’s pick'}).count(),1,'Missing owner comparison link');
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
async function checkInputCompanions(browser,viewport,reportURL){
  const companion=await browser.newPage({viewport:{width:viewport.width,height:viewport.height}});
    try {
      await companion.goto(reportURL);
      await companion.locator('#market').selectOption('total');
      await companion.locator('#cut').selectOption('T1H');
      const ranks=D.selected_roles.panels['total|T1H'].roles;
      const values=await companion.locator('#model option').evaluateAll(options=>options.map(o=>o.value));
      assert.deepEqual(values,ranks,'Clock report must follow the same five-model roster');
      await companion.locator('#model').selectOption(ranks[4]);
      await companion.locator('#game').fill('2026_14_MIN_NE');
      await companion.waitForFunction(()=>document.querySelectorAll('#body tr').length===1);
      assert.match(await companion.locator('#body tr').innerText(),/MIN at NE/);
      assert.ok((await companion.locator('#heading').innerText()).includes(ranks[4]));
      const scoreReport=path.join(root,'outright-winners.html');
      if(fs.existsSync(scoreReport)){
        await companion.goto(pathToFileURL(scoreReport).href+'#T1H');
        assert.equal(await companion.locator('#cut').inputValue(),'T1H');
        assert.equal(await companion.locator('article[data-cut]:visible').count(),1);
        await companion.locator('#cut').selectOption('T5D');
        const card=companion.locator('article[data-cut="T5D"]:visible');
        await card.waitFor({state:'visible'});
        await card.scrollIntoViewIfNeeded();
        assert.match(await card.textContent(),/Current 194 finals/);
        const link=new URL(await card.locator('a').getAttribute('href'),companion.url());
        assert.equal(link.pathname,new URL(pathToFileURL(path.join(root,'index.html')).href).pathname);
        assert.equal(new URLSearchParams(link.hash.slice(1)).get('evidence'),'original');
        assert.equal(new URLSearchParams(link.hash.slice(1)).get('game'),'2026_14_MIN_NE');
      }
    } finally { await companion.close(); }
}
async function checkPublicPickDesk(page){
  await page.locator('#desk-week').waitFor();
  assert.equal(await page.locator('#desk-week option').count(),D.weeks.length);
  const panel=D.selected_roles.panels['total|T1H'];
  const possible=D.fixtures.filter(g=>{
    const picks=panel.roles.map(alias=>panel.games[g.game_id]?.picks?.[alias]?.pick);
    return picks.length===5 && picks.every(Boolean) && new Set(picks).size>1;
  });
  const g=possible.find(game=>game.status==='scheduled') || possible[0];
  assert.ok(g,'The verified public fixture ledger includes a five-role disagreement');
  const fixture=g.game_id;
  const intent='#picks='+g.week_key+'&market=total&cutoff=T1H&design=native&model=top&game='+fixture;
  await page.evaluate(hash=>{location.hash=hash;},intent);
  const expected=panel.roles.map(alias=>[alias,panel.games[fixture].picks[alias]?.pick]);
  const rows=page.locator('.ds-model-row');
  await page.waitForFunction(values=>JSON.stringify([...document.querySelectorAll('.ds-model-row')].map(n=>[n.dataset.alias,n.querySelector('.ds-decision strong').textContent]))===JSON.stringify(values),expected);
  assert.equal(await page.locator('.ds-feature img').count(),2);
  await noOverflow(page,'public five model comparison');
  for(const [i,[alias,pick]] of expected.entries()){
    await page.locator('#desk-rank').selectOption('rank-'+(i+1));
    assert.equal(await rows.count(),1);
    assert.equal(await rows.getAttribute('data-alias'),alias);
    assert.equal(await rows.locator('.ds-decision strong').innerText(),pick);
  }
  await page.locator('#desk-rank').selectOption('top');
  const labels=await page.locator('#desk-rank option').allTextContents();
  for (const [i,alias] of panel.roles.entries()) {
    assert.ok(labels[i+1].includes(alias),'Rank selector names its own model');
    const r=D.repricing.panels['total|T1H'].records.observed[i];
    assert.ok(labels[i+1].includes(r.correct+'/'+r.graded),'Rank selector shows its matched record');
  }
  assert.equal(await rows.locator('.r7-evidence').count(),expected.length);
  const comparison = page.locator('details.ds-cross');
  await comparison.locator('summary').click();
  const crossRows = comparison.locator('tbody tr');
  await crossRows.first().waitFor({state: 'visible'});
  assert.equal(await crossRows.count(), H.length);
  for (const rank of [1, 5]) {
    await comparison.locator('#cross-cutoff-rank').selectOption(String(rank));
    const rowLinks = crossRows.locator('th a');
    for (const [i, cutoff] of H.entries()) {
      const row = crossRows.nth(i);
      const link = new URLSearchParams((await rowLinks.nth(i).getAttribute('href')).slice(1));
      assert.equal(link.get('cutoff'), cutoff);
      assert.equal(link.get('model'), 'rank-' + rank);
      const alias = D.selected_roles.panels['total|' + cutoff].roles[rank - 1];
      assert.ok((await row.innerText()).includes(alias));
    }
  }
  await checkLaterComparison(page);
}
async function checkLaterComparison(page){
  const laterKeys=Object.keys(D.selected_waited);
  const key=laterKeys.find(k=>k==='total|T1H' && Object.keys(D.selected_waited[k]).length)
    || laterKeys.find(k=>Object.keys(D.selected_waited[k]).length);
  assert.ok(key,'The public board includes a verified later-pair example');
  const [market,cutoff]=key.split('|');
  const [gid,record]=Object.entries(D.selected_waited[key])[0];
  const fixture=D.fixtures.find(g=>g.game_id===gid);
  const panel=D.selected_roles.panels[key];
  const hash='#'+new URLSearchParams({picks:fixture.week_key,market,cutoff,design:'native',model:'top',game:gid,evidence:'waited'});
  await page.evaluate(value=>{location.hash=value;},hash);
  await page.waitForFunction(()=>document.querySelector('#desk-evidence')?.value==='waited');
  const rows=page.locator('.ds-model-row');
  assert.equal(await rows.count(),panel.roles.length);
  for(const alias of panel.roles){
    const source=record.picks[alias],score=D.selected_later_records[key][alias];
    const row=rows.filter({has:page.getByText(alias,{exact:true})});
    assert.equal(await row.locator('.ds-decision strong').innerText(),source.pick);
    assert.ok((await row.innerText()).includes(score.correct+'/'+score.graded),'Own later score uses the same cohort');
    assert.ok((await row.innerText()).includes('Matched Kalshi '+score.control_correct+'/'+score.graded));
    assert.match(await row.locator('.r7-evidence').innerText(),/after cutoff/i);
  }
  await page.locator('#desk-evidence').selectOption('reviewed');
  const missing=panel.roles.filter(alias=>!panel.games[gid].picks[alias]);
  if(missing.length){
    assert.equal(await rows.locator('.r7-later-link').count(),missing.length);
    const target=await rows.locator('.r7-later-link').first().getAttribute('href');
    assert.equal(new URLSearchParams(target.slice(1)).get('game'),gid);
    assert.equal(new URLSearchParams(target.slice(1)).get('evidence'),'waited');
  }
}
async function checkWeeklyModelSwitch(page){
  if(!D.time_window_replay)return;
  await page.getByRole('button',{name:'Weekly model picks',exact:true}).click();
  const select=name=>page.getByRole('combobox',{name,exact:true});
  const week=D.weeks.find(w=>w.key==='REG-14')||D.weeks[0];
  await select('Week').selectOption({label:week.label});
  const expectedGames=D.fixtures.filter(f=>f.week_key===week.key).length;
  for(const market of Object.keys(labels)){
    await select('Market').selectOption({label:labels[market]});
    for(const cutoff of ['T1H','T5M']){
      await select('Cutoff').selectOption(cutoff);
      await select('Models').selectOption('top');
      const records=D.repricing.panels[publicKey(market,cutoff)].records.observed;
      const table=page.locator('#view table');
      assert.equal(await table.locator('tbody tr').count(),expectedGames);
      const options=await page.locator('#wm-rank option').allTextContents();
      assert.deepEqual(await page.locator('#wm-evidence option').evaluateAll(nodes=>nodes.map(n=>n.value)),['reviewed','waited','original','latest']);
      for(const [i,entry] of records.entries()){
        assert.ok(options[i+1].includes(entry.alias));
        assert.ok(options[i+1].includes(entry.correct+'/'+entry.graded));
      }
      const aliases=await table.locator('thead th small').allTextContents();
      for(const r of records)assert.ok(aliases.includes(r.alias),'Missing ranked alias in weekly comparison');
      await select('Models').selectOption('rank-3');
      assert.equal(await table.locator('thead th').count(),2);
      const isolated=await table.locator('tbody td a[data-alias]').evaluateAll(nodes=>nodes.map(n=>n.dataset.alias));
      assert.equal(isolated.length,expectedGames);
      assert.ok(isolated.every(alias=>alias===records[2].alias),'A weekly model selector mixed different ballots');
    }
  }
  await select('Models').selectOption('top');
  await noOverflow(page,'weekly model comparison');
}
async function checkPerformance(page){
  await nav(page,'performance');let populations=0;
  for(const market of Object.keys(labels)){
    await page.locator('#performance-market').selectOption(market);
    for(const design of market==='winner'?['native','two_yes']:['native']){
      if(market==='winner')await page.locator('#performance-design').selectOption(design);
      for(const cutoff of H){
        await page.locator('#performance-cutoff').selectOption(cutoff);
        for(const population of ['observed','exact','certified','all_three']){
          await page.locator('#performance-population').selectOption(population);
          const panel=D.panels[publicKey(market,cutoff,design)],view=panel.populations[population],first=view.records[0]?.record;
          const archiveSummary='Original publication, weekly locks and forward issues';
          const evidence=await page.locator('#view').evaluate((root,summary)=>{
            const archives=[...root.querySelectorAll('details')];
            const archive=archives.find(d=>d.querySelector(':scope > summary')?.textContent===summary);
            const resolved=archive||root;
            const findTable=(scope,name)=>[...scope.querySelectorAll('table')].find(t=>[...t.querySelectorAll('thead th')].some(h=>h.textContent===name));
            const read=t=>t?[...t.tBodies[0].rows].map(row=>[...row.cells].map(cell=>cell.textContent)):[];
            return {archived:!!archive,stats:[...resolved.querySelectorAll('.stats .stat strong')].map(n=>n.textContent),
              original:read(findTable(resolved,'Season rank')),current:read(findTable(root,'Correct / graded'))};
          },archiveSummary);
          if(evidence.archived){
            const current=D.repricing.panels[publicKey(market,cutoff,design)].records[population];
            assert.equal(evidence.current.length,current.length);
            for(let i=0;i<current.length;i++){
              const cells=evidence.current[i];
              assert.equal(cells[2],current[i].alias);
              assert.equal(cells[3],current[i].correct+'/'+current[i].graded);
              assert.equal(cells[5],current[i].control_correct+'/'+current[i].graded);
            }
            if(cutoff==='T1H' && population==='observed'){
              await page.getByText(archiveSummary,{exact:true}).click();
              assert.equal(await page.locator('#view .stats .stat strong').first().innerText(),evidence.stats[0]);
            }
          }
          assert.equal(evidence.stats[0],first?first.correct+'/'+first.graded:'Not graded');
          assert.equal(evidence.stats[1],first?first.control_correct+'/'+first.graded:'Not graded');
          assert.equal(evidence.original.length,view.records.length);
          if(first){
            assert.ok(evidence.original[0].includes(first.correct+'/'+first.graded));
            assert.ok(evidence.original[0].includes(first.control_correct+'/'+first.graded));
          }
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
      await page.goto(pathToFileURL(path.join(root,'index.html')).href,{waitUntil:'load'});
      let reportURL;
      if(D.selected_roles){
        if(D.meta.model_input_lookup){
          const href=await page.locator('a[href="input-clocks.html"]').first().getAttribute('href');
          reportURL=new URL(href,page.url()).href;
        }
        await checkPublicPickDesk(page);await nav(page,'board');
      }
      await page.locator('#rank-week').waitFor();
      assert.equal(await page.locator('#audience').innerText(),'PUBLIC RESEARCH EDITION');
      await page.getByRole('button',{name:'All weeks + postseason',exact:true}).click();
      assert.equal(await page.locator('#fixture-cards > article.card').count(),D.fixtures.length);
      await noOverflow(page,'full fixture ledger');
      const weeklyPicks=await checkWeekly(page);await noOverflow(page,'weekly ranking controls');
      await page.screenshot({path:path.join(evidence,viewport.name+'-weekly.png'),fullPage:false});
      const game=await checkGame(page),matchedPopulations=await checkPerformance(page);
      await checkWeeklyModelSwitch(page);
      await nav(page,'coverage');
      const tableWith=header=>page.locator('#view table').filter({has:page.getByRole('columnheader',{name:header,exact:true})});
      if(D.repricing)assert.equal(await tableWith('Matched finals').locator('tbody tr').count(),Object.keys(D.repricing.panels).length);
      const coveragePanels=Object.values(D.panels);
      assert.equal(await tableWith('Certified').locator('tbody tr').count(),coveragePanels.filter(panel=>panel.design==='native').length);
      assert.equal(await tableWith('Design').locator('tbody tr').count(),coveragePanels.filter(panel=>panel.design==='two_yes').length);
      if(D.time_window_replay){
        const delayed=tableWith('Combined');
        assert.equal(await delayed.locator('tbody tr').count(),Object.keys(D.time_window_replay.views).length);
      }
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
      await context.close();
      if(reportURL)await checkInputCompanions(browser,viewport,reportURL);
      console.log(JSON.stringify(proof.viewports.at(-1)));
    }
    proof.status='PASS';report('v16-public-browser.json',proof);console.log(JSON.stringify({status:'PASS',viewports:proof.viewports.length,scope:proof.scope}));
  }catch(error){proof.status='FAIL';proof.error=String(error);report('v16-public-browser.json',proof);throw error;}finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
