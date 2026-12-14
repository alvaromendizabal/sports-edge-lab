'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const crypto = require('node:crypto');
const { test } = require('node:test');
// Actual public renderer programs; DOM/storage inputs are invented.
const pages=process.argv.slice(2);
if(!pages.length)pages.push('docs/fbs/v17/index.html','docs/fbs/v17/editions/v194-prepared-20261212/index.html');
function extractFixture(page){
  const html=fs.readFileSync(page,'utf8');
  const scripts=[...html.matchAll(/<script([^>]*)>(.*?)<\/script>/gs)];
  const palette=JSON.parse(scripts.find(m=>m[1].includes('id="janus-themes"'))[2]);
  const brand=scripts.find(m=>m[2].includes("const SOURCE_SHA256='"))[2];
  const theme=scripts.find(m=>m[2].includes("const KEY='janus.gamecenter.theme.v1'"))[2];
  const firstPaint=scripts.find(m=>m[1].includes('data-janus-presentation="first-paint"'))[2];
  assert.ok(html.indexOf('data-janus-presentation="first-paint"')<html.indexOf('</head>'));
  assert.ok(html.includes('<html lang="en" data-theme="porcelain">'));
  assert.ok(html.includes('Reset to Porcelain'));
  assert.ok(html.includes("if(b.id==='theme-reset'){theme.reset();themeGroup('all');return;}"));
  assert.ok(html.includes("if(theme.selected()==='porcelain')p.delete('theme');"));
  return {palettes:palette,brand,theme,firstPaint,markSha:'ffb8adef61b7465bfde5792cd8572f60edae55c8a09ec5cc3bb18f533d507e91'};
}
const fixture=extractFixture(pages[0]);
for(const page of pages.slice(1))assert.deepEqual(extractFixture(page),fixture,'Shared presentation programs and palettes must agree');
const palettes = fixture.palettes;
const KEY = 'janus.gamecenter.theme.v1';

function setup({saved,search='',storageFailure=false,body=true}={}) {
  const values = new Map([['unrelated-preference','keep-me']]);
  if(saved!==undefined) values.set(KEY,saved);
  const storage = {
    getItem(k){if(storageFailure)throw Error('blocked');return values.get(k)??null;},
    setItem(k,v){if(storageFailure)throw Error('blocked');values.set(k,v);}
  };
  const style = () => ({values:new Map(),setProperty(k,v){this.values.set(k,v);},removeProperty(k){this.values.delete(k);}});
  const element = () => ({style:style(),dataset:{},attributes:{},setAttribute(k,v){this.attributes[k]=v;}});
  const elements = Object.fromEntries(['theme-name','theme-toggle','chrome','janus-favicon','janus-apple-icon'].map(k=>[k,element()]));
  elements['janus-themes']={textContent:JSON.stringify(palettes)};
  const board=element();
  const buttons=palettes.map(p=>({...element(),dataset:{themeId:p.id}}));
  const document={documentElement:element(),getElementById:k=>elements[k]||null,
    querySelector:q=>body&&q==='.bigboard'?board:null,
    querySelectorAll:q=>body&&q==='[data-theme-id]'?buttons:[]};
  const location={href:'https://cfb.janusforecast.com/?market=spread&custom=retained'+search+'#detail',search:'?market=spread&custom=retained'+search};
  const history={state:{unrelated:'history-state'},calls:[],replaceState(state,title,url){this.calls.push({state,title,url});location.href=url;location.search=new URL(url).search;}};
  const context=vm.createContext({document,localStorage:storage,location,history,URL,URLSearchParams,console});
  vm.runInContext(fixture.brand,context,{filename:'actual-brand-runtime.js'});
  vm.runInContext(fixture.theme,context,{filename:'actual-theme-runtime.js'});
  const changes=[];
  const theme=context.JanusTheme.create(palettes,{document,storage,location,history,onChange:p=>changes.push(p)});
  return {values,elements,board,buttons,document,location,history,context,theme,changes};
}

test('63 unique palettes preserve all 62 prior palettes; exact Porcelain colors',()=>{
  assert.equal(palettes.length,63);assert.equal(new Set(palettes.map(p=>p.id)).size,63);
  assert.equal(crypto.createHash('sha256').update(JSON.stringify(palettes.slice(0,62))).digest('hex'),'2fee1140b7b866ad35e362c64eec74074863812cb66ae6e4f18b899eab345e38');
  assert.equal(palettes.filter(p=>p.collection==='modern2026').length,12);
  const p=palettes.at(-1);assert.equal(p.id,'porcelain');assert.equal(p.name,'Porcelain');
  assert.equal(p.bg,'#F2F6FE');assert.equal(p.accent,'#183FAD');assert.ok(p.min>=4.5);
});
test('no preference starts Porcelain with matching root, meta, icons and label',()=>{
  const x=setup();assert.equal(x.theme.initial(''),'porcelain');
  assert.equal(x.document.documentElement.dataset.theme,'porcelain');
  assert.equal(x.document.documentElement.style.values.get('--bg'),'#F2F6FE');
  assert.equal(x.document.documentElement.style.values.get('color-scheme'),'light');
  assert.equal(x.elements.chrome.content,'#F2F6FE');assert.equal(x.elements['theme-name'].textContent,' · Porcelain');
  const svg=decodeURIComponent(x.elements['janus-favicon'].attributes.href.split(',')[1]);
  assert.ok(svg.includes('fill="#183FAD"'));assert.ok(svg.includes('fill="#F2F6FE"'));
});
test('valid explicit URL beats a valid saved choice and becomes the saved choice',()=>{
  const x=setup({saved:'gold'});assert.equal(x.theme.initial('?theme=blue'),'blue');assert.equal(x.values.get(KEY),'blue');
});
test('invalid URL uses valid saved choice',()=>{
  const x=setup({saved:'gold'});assert.equal(x.theme.initial('?theme=unknown'),'gold');assert.equal(x.values.get(KEY),'gold');
});
test('invalid saved choice falls back to Porcelain',()=>{
  assert.equal(setup({saved:'missing'}).theme.initial(''),'porcelain');
  assert.equal(setup({saved:'missing'}).theme.initial('?theme=missing'),'porcelain');
});
test('unavailable preference storage keeps default and explicit choice functional',()=>{
  const x=setup({storageFailure:true});assert.equal(x.theme.initial(''),'porcelain');
  assert.equal(x.theme.initial('?theme=gold'),'gold');assert.equal(x.changes.at(-1).persistent,false);
});
test('reset removes every theme override and preserves unrelated query/hash/history/storage',()=>{
  const x=setup({saved:'gold',search:'&theme=gold&theme=blue&other=two'});x.theme.initial(x.location.search);
  const before=new URL(x.location.href);before.searchParams.delete('theme');const state=x.history.state;
  assert.equal(x.theme.reset(),'porcelain');assert.equal(x.location.href,before.href);
  assert.equal(new URL(x.location.href).searchParams.has('theme'),false);
  assert.equal(new URL(x.location.href).hash,'#detail');assert.equal(x.history.calls.at(-1).state,state);
  assert.equal(x.values.get('unrelated-preference'),'keep-me');assert.equal(x.values.get(KEY),'porcelain');
  assert.equal(x.buttons.filter(b=>b.attributes['aria-pressed']==='true').length,1);
  assert.equal(x.buttons.find(b=>b.attributes['aria-pressed']==='true').dataset.themeId,'porcelain');
});
test('every palette uses the exact canonical Cutback53 path and transform geometry',()=>{
  const x=setup();assert.equal(x.context.JanusBrand.SOURCE_SHA256,fixture.markSha);
  assert.equal(crypto.createHash('sha256').update(x.context.JanusBrand.SOURCE).digest('hex'),fixture.markSha);
  for(const p of palettes){
    x.theme.apply(p.id);
    const actual=decodeURIComponent(x.elements['janus-favicon'].attributes.href.split(',')[1]);
    assert.equal(actual,x.context.JanusBrand.faviconSVG(p.bg,p.accent));
    assert.equal((actual.match(/M7 49L61 16H124L34 69L45 76L7 68Z/g)||[]).length,2);
    assert.ok(actual.includes('translate(64 64) scale(0.950000) translate(-64.00000 -64.00000)'));
    assert.ok(actual.includes('rotate(180 64 64)'));
  }
});
test('switching from a two-tone palette clears inherited board overrides',()=>{
  const x=setup();const duo=palettes.find(p=>p.board);assert.ok(duo);x.theme.apply(duo.id);
  assert.ok(x.board.style.values.size>0);x.theme.apply('porcelain');assert.equal(x.board.style.values.size,0);
});
test('invalid direct selection uses Porcelain fallback',()=>{
  const x=setup();assert.equal(x.theme.apply('missing'),'porcelain');
});
test('incomplete and duplicate inventories fail closed',()=>{
  const x=setup();assert.throws(()=>x.context.JanusTheme.create(palettes.slice(0,62)),/complete Janus/);
  assert.throws(()=>x.context.JanusTheme.create([...palettes.slice(0,62),palettes[0]]),/complete Janus/);
});
test('actual head first-paint script runs without body and uses valid URL before saved choice',()=>{
  const x=setup({saved:'gold',search:'&theme=modern-cloud',body:false});
  vm.runInContext(fixture.firstPaint,x.context,{filename:'actual-first-paint.js'});
  assert.equal(x.document.documentElement.dataset.theme,'modern-cloud');
  assert.equal(x.elements.chrome.content,palettes.find(p=>p.id==='modern-cloud').bg);
});
test('first-paint default and unavailable storage use Porcelain',()=>{
  const x=setup({storageFailure:true,body:false});vm.runInContext(fixture.firstPaint,x.context);
  assert.equal(x.document.documentElement.dataset.theme,'porcelain');assert.equal(x.elements.chrome.content,'#F2F6FE');
});
