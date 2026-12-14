// Usage: node portable-test.cjs /path/to/docs/nfl/v17
// Exercise the actual generated download handler with a strictly local media store.
// No browser, network, host-side download, credentials or mutable project input.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const path=require('node:path'),{createHash,webcrypto}=require('node:crypto');
const {resolveObjectURL}=require('node:buffer');
const root=path.resolve(process.argv[2]),bytes=file=>fs.readFileSync(path.join(root,file));
const text=file=>bytes(file).toString('utf8');
const sha=b=>createHash('sha256').update(b).digest('hex');
const book=JSON.parse(text('stories/catalog.json'));
const no=()=>{},promised=async b=>Buffer.from(await b.arrayBuffer());
const cards=book.stories.flatMap(s=>s.editions.flatMap(e=>e.cards.map(card=>[card,s.slug,e.id])));
const expected=new Map();
for(const s of book.stories)if(s.cover)expected.set(s.cover,s.cover_sha256);
for(const [c]of cards){expected.set(c.path,c.sha256);expected.set(c.thumb,c.thumb_sha256)}
function validateCompact(name,b){
 assert.equal(b.subarray(0,4).toString(),'RIFF',name);
 assert.equal(b.subarray(8,12).toString(),'WEBP',name);
 assert.equal(b.readUInt32LE(4)+8,b.length);
}
const html=text('index.html'),companion=text('Janus-NFL-V17.html');
const partial=companion.match(/<script>window\.janusStoryFiles=(\{[\s\S]*?\});\n<\/script>/);
assert(partial);
const compact=JSON.parse(partial[1]);
assert.equal(compact.full,false);
assert.equal(Object.keys(compact).length,expected.size+1);
assert.equal(companion.replace(partial[0],''),html.replace('<script>'+text('nfl17-offline.js')+'</script>',''));
assert(!html.includes('"data:image/png;base64,'+bytes('stories/'+cards[0][0].path).toString('base64').slice(0,30)));
for(const [file]of expected){
 assert(compact[file].startsWith('data:image/webp;base64,'),file);
 validateCompact(file,Buffer.from(compact[file].split(',')[1],'base64'));
}
class Reader{
 async readAsDataURL(blob){this.result='data:'+blob.type+';base64,'+(await promised(blob)).toString('base64');this.onload()}
}
async function run(src,scheme='https://nfl.janusforecast.com/'){
 let damaged=false;
 const elements={},actions=[],calls=[],errors=[];
 const element=id=>({id,innerHTML:'',textContent:'',dataset:{},style:{setProperty:no},setAttribute:no,getAttribute:no,removeAttribute:no,appendChild:no,
  addEventListener:no,querySelector:()=>null,querySelectorAll:()=>[],classList:{add:no,remove:no,toggle:no},focus:no,scrollIntoView:no,remove:no,getContext:()=>null,
  click(){actions.push({name:this.download,blob:resolveObjectURL(this.href)})}});
 const doc={getElementById:id=>elements[id]??=element(id),title:'',addEventListener:no,createElement:element,documentElement:element('html'),body:element('body'),activeElement:null,querySelector:()=>null,querySelectorAll:()=>[]};
 const scope={crypto:webcrypto,document:doc,location:new URL(scheme),navigator:{},console:{...console,error:e=>errors.push(e)},localStorage:{getItem:()=>null,setItem:no},history:{replaceState:no},setInterval:no,setTimeout:no,clearTimeout:no,clearInterval:no,addEventListener:no,scrollTo:no,scrollY:0,URL,URLSearchParams,Response,Blob,DecompressionStream,TextEncoder,TextDecoder,atob,btoa,structuredClone,performance,FileReader:Reader,fetch:async url=>{
     calls.push(url);
     assert(url.startsWith('stories/')&&expected.has(url.slice(8)));
     return new Response(damaged?Buffer.from('invalid'):bytes(url));
 }};
 scope.self=scope.top=scope.window=scope;
 vm.createContext(scope);
 for(const m of src.matchAll(/<script>([\s\S]*?)<\/script>/ig)){
  await vm.runInContext(m[1].replace('function storyMedia(path){','window.testStory={storyMedia,storyAssets,saveStoryGraphic};function storyMedia(path){'),scope);
 }
 if(errors.length)throw errors[0];
 assert.equal(calls.length,0,'Initial game page fetched story assets');
 assert.deepEqual([...scope.testStory.storyAssets()].map(x=>[...x]).sort(),[...expected].sort());
 return {scope,elements,calls,actions,damage:b=>damaged=b};
}
(async()=>{
 const online=await run(html),btn=online.elements.download;
 assert.equal(online.scope.testStory.storyMedia(cards[0][0].path),'stories/'+cards[0][0].path);
 online.damage(true);
 await btn.onclick();
 assert.equal(online.actions.length,0);
 assert.equal(btn.disabled,false);
 online.damage(false);online.calls.length=0;
 await btn.onclick();
 assert.equal(online.calls.length,expected.size);
 assert.equal(new Set(online.calls).size,expected.size);
 assert.equal(online.actions.length,1);
 const file=online.actions[0];assert.equal(file.name,'Janus-NFL-V17.html');
 const code=await file.blob.text();
 assert(!code.includes('##CHUNKS##'));
 assert(code.replace(/<script>window\.janusStoryFiles=\{[\s\S]*?\};\n<\/script>/,'')===companion.replace(partial[0],''));
 const full=await run(code,'file:///Janus-NFL-V17.html');
 assert.equal(full.scope.janusStoryFiles.full,true);
 for(const [p,h]of expected){
  const blob=resolveObjectURL(full.scope.testStory.storyMedia(p));
  assert.equal(blob.type,p.endsWith('.png')?'image/png':'image/webp');
  assert.equal(sha(await promised(blob)),h,p);
 }
 const names=new Set();
 for(const bundle of [online,full])for(const [c,slug,edition]of cards){
  await bundle.scope.testStory.saveStoryGraphic(c,slug,edition);
  const action=bundle.actions.at(-1);
  assert(action.name.endsWith('.png'));
  assert.equal(action.blob.type,'image/png');
  assert.equal(sha(await promised(action.blob)),c.sha256);
  names.add(action.name);
 }
 assert.equal(names.size,cards.length);assert.equal(full.calls.length,0);
 const local=await run(companion,'file:///Janus-NFL-V17.html');
 for(const [p]of expected)validateCompact(p,await promised(resolveObjectURL(local.scope.testStory.storyMedia(p))));
 assert.equal(local.calls.length,0);
 console.log(JSON.stringify({stories:book.stories.length,cards:cards.length,assets:expected.size,exactPNGExports:2*cards.length,corruptRejected:true,initialMediaRequests:0,localRequests:0,compactBytes:Buffer.byteLength(companion),fullBytes:file.blob.size,fullSHA256:sha(await promised(file.blob))}));
})().catch(e=>{console.error(e);process.exitCode=1});
