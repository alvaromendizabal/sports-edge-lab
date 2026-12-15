'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const {test}=require('node:test');
const repo=path.resolve(__dirname,'../..');
const rootPage=fs.readFileSync(path.join(repo,'docs/fbs/v17/index.html'),'utf8');
const resolverSource=rootPage.match(/<script data-janus-presentation="model-input-details">([\s\S]*?)<\/script>/)[1];
const moduleContext={module:{exports:{}}};vm.runInNewContext(resolverSource,moduleContext);
const api=moduleContext.module.exports;
const clone=value=>JSON.parse(JSON.stringify(value));
const hash=letter=>letter.repeat(64);
function fixture(){
  const scope={competition:'fbs',season:2026,fixtureId:'game-a',market:'spread',source:'kalshi',contractDesign:'single_native_binary',cutoff:'T1H',track:'season_selected_replay',basis:'legacy_v16_definition'};
  const model={publicId:'policy-a',alias:'Example A',policyVersion:'policy-a-v1',headVersion:'head-a-v1',direction:'ordinary',rank:1};
  const call={...scope,modelId:model.publicId,policyVersion:model.policyVersion,headVersion:model.headVersion,direction:model.direction,pick:'Example home side',side:'yes',direct:true,fallback:false,targetId:'target-a',decisionId:'decision-a',fitVersion:'fit-a',featureSelectionSha256:hash('a'),inputSnapshotSha256:hash('b'),deadlineUtc:'2026-11-01T16:00:00Z'};
  return {edition:{competition:'fbs',sourceEdition:'V193',publicDataDigest:hash('c')},scope,model,call,fixture:{id:'game-a',season:2026},registry:{schema:'janus.fbs.model-input-details.v1',competition:'fbs',entries:[]}};
}
function entry(options){
  return {verified:true,identity:api.context(options).identity,proof:{sourceRecordSha256:hash('d'),publicProjectionSha256:hash('e')},inputs:{fittedSelectionVerified:true,snapshotAvailableByDeadline:true,featureSelectionSha256:hash('a'),inputSnapshotSha256:hash('b'),latestInputAvailableUtc:'2026-11-01T15:00:00Z',groups:['team_history','schedule_venue']}};
}
test('catalog labels cannot establish fitted inputs, even when the direct call is verified',()=>{
  const x=fixture();x.model.featureGroups=['Weather','Player availability'];
  const before=JSON.stringify(x),d=api.describe(x);
  assert.equal(d.summary,api.UNAVAILABLE);assert.equal(d.path,'direct');
  assert.equal(JSON.stringify(x),before);assert(!api.html(x).includes('Weather'));
});
test('call-to-scope binding does not depend on an intermediate model field',()=>{
  const x=fixture();assert.equal(x.model.cutoff,undefined);x.scope.cutoff='T5D';
  const d=api.describe(x);assert.equal(d.path,'unverified');assert.equal(d.summary,api.UNAVAILABLE);
  for(const [key,value]of [['competition','nfl'],['market','total'],['source','fanduel'],['contractDesign','sportsbook_two_way'],['fixtureId','game-b'],['track','independent_forward'],['basis','available_at_decision'],['season',2025],['targetId','other-target'],['decisionId','other-decision']]){
    const y=fixture();y.scope[key]=value;
    assert.equal(api.describe(y).path,'unverified','Contradictory '+key+' must reject before describing a direct path');
  }
  const y=fixture();y.call.game='other-game';assert.equal(api.describe(y).path,'unverified');
});
test('actual V193 preview records keep the ranking cohort separate from saved call evidence',()=>{
  const actual=JSON.parse(fs.readFileSync(path.join(__dirname,'fixtures/model-inputs-preview-v193.json'),'utf8'));
  for(const [i,row]of actual.models.entries()){
    const options={edition:{sourceEdition:actual.sourceEdition,publicDataDigest:actual.publicDataDigest},scope:{...actual.scope,competition:'fbs',fixtureId:actual.fixture.id},fixture:actual.fixture,model:row.model,call:row.call,registry:{schema:'janus.fbs.model-input-details.v1',competition:'fbs',entries:[]}};
    const d=api.describe(options);assert.equal(d.path,i<3?'declared_fallback':'direct');assert.equal(d.callTrack,'preview');assert.equal(d.selectionTrack,'season_selected_replay');assert.match(d.pathText,/preview/);assert.equal(d.summary,api.UNAVAILABLE);
    for(const mutate of [x=>x.call.track='verified_issue',x=>x.call.display_state='frozen',x=>x.scope.cutoff='T5D',x=>x.scope.market='spread',x=>x.scope.track='verified_issue',x=>x.edition.publicDataDigest=hash('a')]){
      const changed=clone(options);mutate(changed);assert.equal(api.describe(changed).path,'unverified');
    }
  }
});
test('a specific fitted selection and game snapshot can describe only that identity',()=>{
  const x=fixture();x.registry.entries=[entry(x)];assert.equal(api.describe(x).status,'verified');
  assert.match(api.describe(x).summary,/team scoring history and schedule and venue/);
  for(const change of [y=>{y.model.publicId='policy-b';y.call.modelId='policy-b';},y=>{y.model.policyVersion='policy-a-v2';y.call.policyVersion='policy-a-v2';},y=>{y.fixture.id='game-b';y.scope.fixtureId='game-b';y.call.fixtureId='game-b';},y=>{y.scope.cutoff='T5D';y.call.cutoff='T5D';},y=>{y.scope.market='total';y.call.market='total';}]){
    const y=clone(x);change(y);assert.equal(api.describe(y).summary,api.UNAVAILABLE);
  }
  x.model.rank=5;assert.equal(api.describe(x).status,'verified');assert.equal(api.describe(x).rank,5);
});
test('late inputs, altered selection, ambiguous entries and unknown groups withhold attribution',()=>{
  const x=fixture();x.registry.entries=[entry(x)];
  for(const mutate of [y=>y.registry.entries[0].inputs.latestInputAvailableUtc='2026-11-01T16:00:01Z',y=>y.call.featureSelectionSha256=hash('f'),y=>y.registry.entries.push(clone(y.registry.entries[0])),y=>y.registry.entries[0].inputs.groups=['private_recipe_name']]){
    const y=clone(x);mutate(y);assert.equal(api.describe(y).summary,api.UNAVAILABLE);
  }
});
test('matching market side alone cannot identify the supplying fallback or a reserve',()=>{
  const x=fixture();x.call.direct=false;x.call.fallback=true;x.call.controlPick=x.call.pick;x.call.reserveAlias='Invented reserve';
  const d=api.describe(x);assert.equal(d.path,'declared_fallback');assert.equal(d.summary,api.UNAVAILABLE);assert(!d.pathText.includes('Invented reserve'));assert(!d.pathText.includes('market control supplies'));
  x.registry.entries=[{...entry(x),decisionPath:{kind:'market_control',verified:true,source:'kalshi',targetId:'target-a',reason:'missing_inputs'}}];
  assert.equal(api.describe(x).path,'market_fallback');
  x.registry.entries[0].decisionPath.targetId='other-target';assert.equal(api.describe(x).path,'declared_fallback');
});
test('missing calls and contradictory direct/fallback flags remain explicit',()=>{
  const x=fixture();x.call.pick=null;x.call.direct=false;x.call.fallback=true;assert.equal(api.describe(x).path,'missing');
  x.call.pick='Example side';x.call.direct=true;assert.equal(api.describe(x).path,'unverified');
});
test('HTML escapes supplied public text and carries exact policy, fixture, cutoff and market attributes',()=>{
  const x=fixture();x.model.publicId='policy-<script>';x.call.modelId=x.model.publicId;
  const html=api.html(x);assert(!html.includes('<script>'));assert.match(html,/data-input-policy="policy-&lt;script&gt;"/);assert.match(html,/data-input-fixture="game-a"/);assert.match(html,/data-input-cutoff="T1H"/);assert.match(html,/data-input-market="spread"/);
});

function extract(source,name){
  let start=source.indexOf('function '+name+'(');assert(start>=0,'Actual function '+name+' exists');
  if(source.slice(Math.max(0,start-6),start)==='async ')start-=6;
  const rest=source.slice(start),next=rest.slice(1).search(/\n\s*(?:async )?function /);assert(next>=0);return rest.slice(0,next+1);
}
function environment(source){
  const elements=new Map(),get=id=>{if(!elements.has(id))elements.set(id,{hidden:false,innerHTML:'',textContent:'',dataset:{}});return elements.get(id);};
  get('janus-model-input-details-registry').textContent=source.match(/<script[^>]+id="janus-model-input-details-registry"[^>]*>([\s\S]*?)<\/script>/)[1];
  const buttons=['five','pinned','split'].map(mode=>({dataset:{mode},setAttribute(k,v){this[k]=v;}}));
  const models=Array.from({length:5},(_,i)=>({publicId:'policy-'+i,alias:'Example '+i,policyVersion:'pv-'+i,headVersion:'hv-'+i,direction:'ordinary',rank:i+1,ownCall:{fixtureId:'game-a',modelId:'policy-'+i,pick:'Own pick '+i,direct:i!==4,fallback:i===4,state:'Example record',track:'season_selected_replay',basis:'legacy_v16_definition'},stats:{correct:1,graded:2}}));
  const context={
    $:get,document:{querySelectorAll:()=>buttons,querySelector:()=>null},state:{season:2026,game:'game-a',market:'spread',source:'kalshi',product:'single_native_binary',cutoff:'T1H',track:'season_selected_replay',mode:'five',pinned:null,compare:[]},
    view:{models,scope:{season:2026},fixture:{id:'game-a',season:2026,away:'Away',home:'Home'}},
    provider:{sources:[{id:'kalshi',label:'Kalshi'}],cutoffs:[{id:'T1H',label:'1 hour'}],tracks:[{id:'season_selected_replay',label:'Saved replay',basis:'legacy_v16_definition'}],meta:{competition:'fbs',sourceEdition:'V193',publicDataDigest:hash('c'),registryDigest:hash('d')}},
    root:{JanusProvider:{contractProvenance:()=>null,stamp:x=>x?Date.parse(x):null},JanusModelInputDetails:api},title:{spread:'Spread'},H:x=>String(x??''),N:x=>x===undefined||x===null?null:Number(x),ratio:(a,b)=>a+'/'+b,pct:()=>'',when:String,signed:String,utc:String,count:String,
    gradeLabel:()=>['ungraded','Example'],evidenceLabel:r=>r.state,observationLabel:()=>'',quoteAgeLabel:()=>'',continuityLabel:()=>'',badges:()=>'',mark:()=>'',team:(id,name)=>({name:name||id}),receipt:()=>'',scoreHTML:()=>'',theme:{boardSkin(){}},bindImages(){},saveURL(){},CSS:{escape:String},historyState:{open:false,pin:null},historyEpoch:0,historyReturnFocus:null,epoch:1
  };
  vm.createContext(context);
  const immutable=source.match(/^\s*const immutableKey=q=>[^\n]+/m);assert(immutable);
  context.fixtureAt=id=>({id,season:2026,away:'Away',home:'Home'});
  context.histQuery=()=>context.historyQuery;
  const functions=['baseScope','currentModels','inputDetails','inputDetailHTML','inputDetailCSV','historyInputModel','historyInputScope','ownCallCounts','chosenModel','cardPin','cardHTML','renderModels','editionMeta','activeHistoryScope','ledgerRow','renderTopGames',...['observationOffset','quoteAge'].filter(name=>source.includes('function '+name+'('))].map(name=>extract(source,name)).join('\n');
  const controls=['mode','pinModel','splitModel'].map(name=>source.split('\n').find(x=>x.trimStart().startsWith('if(d.'+name+')'))).join('\n');
  vm.runInContext(immutable[0]+'\nroot.JanusProvider.immutableKey=immutableKey;\n'+functions+'\nfunction click(d){'+controls+'\n}',context);
  return {context,get,models,run:code=>vm.runInContext(code,context)};
}
const pages=[['index.html','docs/fbs/v17/index.html'],['prepared edition','docs/fbs/v17/editions/v194-prepared-20261212/index.html']];
for(const [rel,file] of pages){
  test('actual '+rel+' renderer follows five ranks, pin and comparisons without changing picks',()=>{
    const source=fs.readFileSync(path.join(repo,file),'utf8');
    const embedded=source.match(/<script data-janus-presentation="model-input-details">([\s\S]*?)<\/script>/)[1];
    assert.equal(embedded,resolverSource,'The shipped page must use the exact reviewed resolver');
    for(const match of source.matchAll(/<script([^>]*)>([\s\S]*?)<\/script>/g))if(!/type="application\//.test(match[1]))new vm.Script(match[2]);
    const e=environment(source),before=JSON.stringify(e.models);e.run('renderModels();');
    assert.equal((e.get('model-cards').innerHTML.match(/What this model uses/g)||[]).length,5);
    for(let i=0;i<5;i++){e.context.pickId='policy-'+i;e.run('click({pinModel:pickId});');const html=e.get('model-comparison').innerHTML;assert.match(html,new RegExp('data-input-policy="policy-'+i+'"'));assert.match(html,new RegExp('Own pick '+i));assert.equal((html.match(/What this model uses/g)||[]).length,1);}
    e.run("click({splitModel:'policy-2'});");const compare=e.get('model-comparison').innerHTML;assert.equal((compare.match(/What this model uses/g)||[]).length,2);assert.match(compare,/data-input-policy="policy-2"/);assert.equal(JSON.stringify(e.models),before);
  });
  test('actual '+rel+' history and top-game rows keep the selected policy and their own game scope',async()=>{
    const source=fs.readFileSync(path.join(repo,file),'utf8'),e=environment(source),m=e.models[2];
    e.context.historyState={pin:m,market:'spread',track:'season_selected_replay',basis:'legacy_v16_definition',teamId:'away'};
    e.context.historyQuery={...e.run('baseScope()'),modelId:m.publicId,publicId:m.publicId,policyVersion:m.policyVersion,headVersion:m.headVersion,direction:m.direction};
    e.context.row={...e.context.historyQuery,fixtureId:'game-b',pick:'Own historical side',direct:true,fallback:false};
    let html=e.run('ledgerRow(row)');assert.match(html,/data-input-policy="policy-2"/);assert.match(html,/data-input-fixture="game-b"/);assert.match(html,/data-input-path="direct"/);
    e.context.historyQuery.cutoff='T5D';html=e.run('ledgerRow(row)');assert.match(html,/data-input-path="unverified"/,'A row cannot overwrite the selected history cutoff');
    const topFixture={id:'game-c',season:2026,away:'Away',home:'Home'},topCall={...e.models[0].ownCall,fixtureId:'game-c'};
    e.context.provider.topGames=async()=>({groups:[{eligible:1,shortfall:4,scope:'Example',rankable:true,rows:[{fixture:topFixture,call:topCall}]}]});
    await e.run('renderTopGames()');html=e.get('top-games-content').innerHTML;assert.match(html,/data-input-fixture="game-c"/);assert.match(html,/data-input-path="direct"/,'A top-game row is bound to its own displayed fixture');
  });
}
