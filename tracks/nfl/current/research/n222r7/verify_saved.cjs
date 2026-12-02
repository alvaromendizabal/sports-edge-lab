/* Static output/interaction verification, explicitly not a browser layout check. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=__dirname,html=fs.readFileSync(path.join(root,'index.html'),'utf8'),data=JSON.parse(fs.readFileSync(path.join(root,'board.json'),'utf8'));
assert.equal(data.next_execution.status,'PREPARED_QUALIFIED_NOT_LAUNCHED');assert.equal(data.next_execution.tests_passed,1788);assert.equal(data.next_execution.diagnostic_fit_units,9);assert.equal(data.next_execution.new_real_nfl_research_fits,0);assert.equal(data.next_execution.main_research_launched,false);assert.equal(data.games.length,14);assert.equal(new Set(data.games.map(g=>g.game_id)).size,14);
assert.equal(data.contracts.length,19);assert.equal(data.unique_observed_contracts,305);assert.equal(data.observed_model_contract_rows,1220);
for(const c of data.contracts){assert.equal(c.model,'EXP-E');assert.equal(c.primary_strike,true);assert.ok(Math.abs(c.p_yes+c.p_no-1)<.00021);assert.ok(c.chosen_probability>=.4999);assert.ok(data.games.some(g=>g.game_id===c.game_id));assert.ok(new Date(c.model_issue_utc)<=new Date(c.quote_seen_utc));assert.ok(new Date(c.quote_seen_utc)<new Date(c.kickoff_utc));}
for(const g of data.games){assert.equal(g.clinical_forecasts.length,2);assert.deepEqual(g.clinical_forecasts.map(r=>r.target).sort(),['margin','total']);for(const r of g.clinical_forecasts)assert.ok(Number.isFinite(r.mean));}
const cards=[...html.matchAll(/<article class="game" data-search="([^"]*)" data-model="([^"]*)"[^>]*>/g)].map(m=>({dataset:{search:m[1],model:m[2]},hidden:false}));assert.equal(cards.length,28);
const buttons=['V13-C','EXP-E'].map(lane=>({dataset:{lane},attributes:{},setAttribute(k,v){this.attributes[k]=v},addEventListener(k,f){this[k]=f}}));
const search={value:'',addEventListener(k,f){this[k]=f}},count={textContent:''},empty={hidden:false};
const document={querySelector(s){return {'input':search,'.count':count,'.empty':empty}[s]},querySelectorAll(s){return s==='.game'?cards:s==='[data-lane]'?buttons:[]}};
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];assert.equal(scripts.length,1);vm.runInNewContext(scripts[0][1],{document});
assert.equal(cards.filter(c=>!c.hidden).length,14);assert.ok(cards.filter(c=>!c.hidden).every(c=>c.dataset.model==='V13-C'));
buttons[1].click();assert.equal(cards.filter(c=>!c.hidden).length,14);assert.ok(cards.filter(c=>!c.hidden).every(c=>c.dataset.model==='EXP-E'));
search.value='Chiefs';search.input();assert.equal(cards.filter(c=>!c.hidden).length,1);
search.value='definitely absent';search.input();assert.equal(cards.filter(c=>!c.hidden).length,0);assert.equal(empty.hidden,false);
search.value='';search.input();buttons[0].click();assert.equal(cards.filter(c=>!c.hidden).length,14);
for(const match of html.matchAll(/href="(phone\/[^"]+)"/g))assert.ok(fs.existsSync(path.join(root,match[1])));
for(const bad of ['s3://','/home/sagemaker-user','arn:aws:','fit_key','reference_pmf'])assert.ok(!JSON.stringify(data).includes(bad),bad);
assert.ok(html.includes('118 / 179'));assert.ok(html.includes('23/42'));assert.ok(html.includes('November 24 at 6:35'));
assert.ok(html.includes('@media(max-width:760px)'));assert.ok(!html.includes('<script src='));
const result={status:'PASS',next_execution:'N222R8_PREPARED_QUALIFIED_NOT_LAUNCHED',native_checks:1788,diagnostic_fit_units:9,new_real_nfl_research_fits:0,game_count:14,selected_native_game_target_cases:19,missing_native_game_target_cases:23,branch_and_search_logic:'PASS_STATIC_DOM_FIXTURE',linked_phone_artifacts:'PASS',public_data_boundary:'PASS_ALLOWLIST_AND_SCAN',browser_layout:'NOT_RUN_CHROMIUM_EXECUTABLE_ABSENT'};
fs.writeFileSync(path.join(root,'STATIC_CHECKS.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result));
