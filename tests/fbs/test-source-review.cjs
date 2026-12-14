'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const {createHash}=require('node:crypto'),{test}=require('node:test');
const directory=path.resolve(__dirname,'../../docs/fbs/v17/reviews/20261214-source-and-issues');
const data=JSON.parse(fs.readFileSync(directory+'/data.json','utf8'));
const page=fs.readFileSync(directory+'/index.html','utf8');
test('dated coverage retains every exact panel and keeps the three fallback losses separate from model qualification',()=>{
  assert.equal(data.nativeAdmission,'PENDING');assert.equal(data.modelGradesAssessed,false);
  assert.deepEqual(data.schedule,{fixtureIds:949,finals:902,futureOrBracketSlots:47,preservedKickoffRevisions:28,january2027Fixtures:11,preparedModelCohortFinalsUnchanged:901});
  assert.equal(data.cellAccounting.coreScopeCells,949*3*10*4*2);assert.equal(data.cellAccounting.finalGamePanelCells,902*3*10*4*2);
  const panels=data.coveragePanels;assert.equal(panels.length,240);
  assert.equal(new Set(panels.map(r=>[r.timing_view,r.venue,r.market,r.cutoff].join('|'))).size,240);
  for(const r of panels){assert.equal(r.eligible_finals,902);assert.equal(r.model_grades_assessed,false);assert.equal(Object.values(r.status_counts).reduce((a,b)=>a+b,0),902);}
  const csv=fs.readFileSync(directory+'/panels.csv');assert.equal(createHash('sha256').update(csv).digest('hex'),'4db009efbda198d44870edd130be8b753c2ec5a2f0725e433da47bd542921aa6');
  const issue=data.asIssuedControlSettlement;assert.equal(issue.strict_model_forward_qualified,false);assert.equal(issue.new_issues_or_model_fits,0);
  assert.deepEqual(issue.rows.map(r=>[r.issued_pick,r.result,r.direct,r.fallback]),[['Navy Midshipmen','LOSS',false,true],['Navy Midshipmen -2.5','LOSS',false,true],['Under 37.5','LOSS',false,true]]);
  assert.equal(issue.comparison.correct_decision_gain,0);
  assert.match(page,/Original issue-time possession of the exact native rule version remains unverified/);
  assert.match(page,/Original model issue verification remains incomplete/);
  assert.match(page,/December 11 at 2:26 PM PST/);
  assert.match(page,/December 12 one-hour deadline at 11:00 AM PST/);
  assert.match(page,/December 14 at 2:09 PM PST/);
  assert.match(page,/2:48:58 to 2:49:08 PM PST/);
  assert.doesNotMatch(page,/December\d|observedDecember|\dUTC/);
  assert.equal(issue.original_public_issue_utc,'2026-12-11T22:26:46.152974+00:00');
});
test('the actual source-review filters show exact questions without dropping hidden panels or changing saved counts',()=>{
  const rows=[...page.matchAll(/<tr data-view="([^"]+)" data-venue="([^"]+)" data-market="([^"]+)" data-cutoff="([^"]+)">/g)].map(m=>({dataset:{view:m[1],venue:m[2],market:m[3],cutoff:m[4]},hidden:false}));
  assert.equal(rows.length,240);
  const elements=Object.fromEntries(['view','venue','market','cutoff','panel-count'].map(k=>[k,{value:'',textContent:'',addEventListener(name,fn){this.change=fn;}}]));
  const context={document:{querySelectorAll:()=>rows,getElementById:k=>elements[k]}};
  vm.runInNewContext(page.match(/<script>(.*?)<\/script>/s)[1],context);
  Object.assign(elements.view,{value:'available_at_decision'});elements.venue.value='kalshi';elements.market.value='total';elements.cutoff.value='T1H';elements.cutoff.change();
  assert.equal(rows.filter(r=>!r.hidden).length,1);assert.match(elements['panel-count'].textContent,/1 of 240 panels/);
  for(const k of ['view','venue','market','cutoff'])elements[k].value='';elements.view.change();assert.equal(rows.filter(r=>!r.hidden).length,240);
  assert.match(page,/background:var\(--bg\)/);assert.match(page,/--bg:#F2F6FE/);assert.match(page,/--accent:#183FAD/);assert.match(page,/data-janus-logo="cutback-53"/);
});
