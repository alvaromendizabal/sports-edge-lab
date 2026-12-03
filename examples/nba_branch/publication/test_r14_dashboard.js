/* Bounded DOM-facing smoke test; no network, browser, inference or fitting. */
'use strict';
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict'), path=require('node:path');
const base=__dirname;
const input=process.argv[2];
if(!input)throw new Error('Compact normalized public input is required');
const data=JSON.parse(fs.readFileSync(input,'utf8'));
const template=fs.readFileSync(path.join(base,'r14_dashboard_template.html.in'),'utf8');
const code=fs.readFileSync(path.join(base,'r14_dashboard_client.js'),'utf8');
function harness(d){
  const ids=[...template.matchAll(/\bid="([^"]+)"/g)].map(v=>v[1]);
  class Element{
    constructor(id){this.id=id;this._html='';this.textContent='';this.value='';this.hidden=false;this.listeners={};this.dataset={};this.attrs={};}
    set innerHTML(v){this._html=String(v);}get innerHTML(){return this._html;}
    get options(){return [...this._html.matchAll(/<option value="([^"]*)"/g)].map(m=>({value:m[1]}));}
    addEventListener(name,fn){this.listeners[name]=fn;}
    setAttribute(name,value){this.attrs[name]=value;}
    dispatch(name){if(this.listeners[name])this.listeners[name]();}
  }
  const map=new Map(ids.map(id=>[id,new Element(id)]));
  map.get('nba-data').textContent=JSON.stringify(d);map.get('horizon').value='60';
  const tabs=['upcoming','completed','season'].map(v=>{const e=new Element(v);e.dataset.view=v;return e;});
  const document={
    getElementById(id){assert(map.has(id),'Unknown HTML ID '+id);return map.get(id);},
    querySelector(s){assert(s.startsWith('#'),'Unmodeled selector '+s);return this.getElementById(s.slice(1));},
    querySelectorAll(s){assert.equal(s,'[data-view]');return tabs;}
  };
  vm.runInNewContext(code+'\ndashboardClient();',{document,window:{print(){}},Date,Number,String,Map,Set,Object,Math},{timeout:15000});
  return {map,tabs};
}
const {map,tabs}=harness(data);
assert.match(map.get('result-count').textContent,/20 games/);
assert.match(map.get('games').innerHTML,/0022601229/);
assert.match(map.get('games').innerHTML,/Tipoff TBD/);
assert.match(map.get('metrics').innerHTML,/209 \/ 321/);
assert.match(map.get('metrics').innerHTML,/Missing-coverage bounds/);
assert(!map.get('games').innerHTML.includes('NaN'));
tabs[1].dispatch('click');
assert.match(map.get('result-count').textContent,/321 games/);
while(!map.get('more').hidden)map.get('more').dispatch('click');
assert.equal((map.get('games').innerHTML.match(/class="game" data-game=/g)||[]).length,321);
map.get('horizon').value='120';map.get('horizon').dispatch('change');
assert.match(map.get('metrics').innerHTML,/208 \/ 321/);
assert.match(map.get('issued').textContent,/0\/321/);
tabs[2].dispatch('click');
assert.match(map.get('result-count').textContent,/1228 games/);
map.get('search').value='impossible-search-token';map.get('search').dispatch('input');
assert.match(map.get('result-count').textContent,/0 games/);
map.get('search').value='';map.get('search').dispatch('input');
tabs[0].dispatch('click');
map.get('date').value='2026-12-08';map.get('date').dispatch('change');
assert.match(map.get('result-count').textContent,/2 games/);
const injected=JSON.parse(JSON.stringify(data));
const future=injected.games.find(g=>!g.completed&&g.forecasts['60']);
future.forecasts['60'].display.away_score='<img src=x onerror=alert(1)>';
future.forecasts['60'].display.winner_probability='<svg onload=alert(1)>';
future.source_url='javascript:alert(1)';
const evil=harness(injected).map.get('games').innerHTML;
assert(!evil.includes('<img src=x'));
assert(!evil.includes('<svg onload'));
assert(!evil.includes('href="javascript:'));
assert(evil.includes('&lt;img'));
console.log(JSON.stringify({status:'PASS_DOM_FACING_SMOKE',completed:321,manifest:1226,calendar_only:2,rendered_all_completed:321,nominal_horizons:[60,120],filters:['population','team','date','horizon','pagination'],injection_checks_passed:true,browser_visual_qa_performed:false}));

