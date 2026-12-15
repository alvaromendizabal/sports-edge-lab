'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { webcrypto } = require('node:crypto');
const { test } = require('node:test');
const build=path.resolve(__dirname,'../../docs/fbs/v17');
const directory=path.join(build,'offline/model-inputs-20261214');
function resource(relativePath){
  const name=relativePath.replace(/^\//,'');
  const local=path.join(build,name);
  if(fs.existsSync(local))return fs.readFileSync(local);
  // Optional read-only local cache for a sparse checkout; CI uses repository bytes.
  if(process.env.FBS_TEST_RESOURCE_ROOT)return fs.readFileSync(path.join(process.env.FBS_TEST_RESOURCE_ROOT,name));
  throw new Error('Missing retained public resource: '+name);
}
const page=fs.readFileSync(directory+'/index.html','utf8');
const manifestBlock=page.match(/<script type="application\/json" id="archive-manifest" data-sha256="([a-f0-9]{64})">(.*?)<\/script>/s);
const manifest=JSON.parse(manifestBlock[2]);
const program=[...page.matchAll(/<script([^>]*)>(.*?)<\/script>/gs)].find(m=>!m[1].includes('application/json'))[2];
const apiProgram=program.slice(0,program.indexOf("(function(){\n  'use strict';\n  const api=JanusVerifiedDelta"));
assert.ok(apiProgram.length>5000);
const context=vm.createContext({URL,URLSearchParams,Uint8Array,ArrayBuffer,DataView,TextDecoder,TextEncoder,
  crypto:webcrypto,DOMException,console});
vm.runInContext(apiProgram,context,{filename:'actual-offline-downloader.js'});
const api=context.JanusVerifiedDelta;
const base=new Uint8Array(Buffer.concat(manifest.base.parts.map(part=>resource(new URL(part.url).pathname))));
const patch=new Uint8Array(fs.readFileSync(directory+'/'+path.basename(manifest.patch.url)));

function changedRecipe(fn){
  const size=new DataView(patch.buffer,patch.byteOffset,patch.byteLength).getUint32(8,true);
  const header=JSON.parse(new TextDecoder().decode(patch.subarray(12,12+size)));
  fn(header);
  const encoded=new TextEncoder().encode(JSON.stringify(header));
  const result=new Uint8Array(12+encoded.length+patch.length-12-size);
  result.set(patch.subarray(0,8));new DataView(result.buffer).setUint32(8,encoded.length,true);
  result.set(encoded,12);result.set(patch.subarray(12+size),12+encoded.length);
  const m=structuredClone(manifest);m.patch.bytes=result.length;
  return {result,manifest:m};
}

test('embedded manifest digest and exact destination are pinned',async()=>{
  assert.equal(await api.hash(new TextEncoder().encode(manifestBlock[2])),manifestBlock[1]);
  assert.equal(api.checked(manifest),manifest);
  assert.equal(manifest.themeCount,63);assert.equal(manifest.defaultBackground,'#F2F6FE');
  const foreign=structuredClone(manifest);foreign.patch.url=foreign.patch.url.replace('cfb.janusforecast.com','other.invalid');
  assert.throws(()=>api.checked(foreign),/exact FBS location/);
});
test('data-only delta reconstructs exact standard ZIP with bounded patch',async()=>{
  assert.ok(patch.length<3*1024*1024);
  const result=await api.apply(base,patch,manifest);
  assert.equal(result.length,manifest.archive.bytes);assert.equal(await api.hash(result),manifest.archive.sha256);
});
test('tampered base is rejected before an archive is offered',async()=>{
  const bad=base.slice();bad[100]^=1;
  await assert.rejects(api.apply(bad,patch,manifest),/base archive failed SHA-256/);
});
test('tampered patch is rejected before an archive is offered',async()=>{
  const bad=patch.slice();bad[bad.length-1]^=1;
  await assert.rejects(api.apply(base,bad,manifest),/update failed SHA-256/);
});
test('invalid recipe operation and out-of-bounds copy are rejected',()=>{
  let x=changedRecipe(h=>h.operations[0][0]=2);
  assert.throws(()=>api.parse(x.result,x.manifest),/copy\/insert operation/);
  x=changedRecipe(h=>{const op=h.operations.find(x=>x[0]===0);op[1]=manifest.base.archive.bytes;});
  assert.throws(()=>api.parse(x.result,x.manifest),/outside the verified base/);
});
test('unknown recipe header and mismatched target identity are rejected',()=>{
  let x=changedRecipe(h=>h.extra='forbidden');
  assert.throws(()=>api.parse(x.result,x.manifest),/Unexpected update header/);
  x=changedRecipe(h=>h.target.sha256='0'.repeat(64));
  assert.throws(()=>api.parse(x.result,x.manifest),/archive identity differs/);
});
test('actual streaming assembler verifies all five preserved parts and the new patch using local injected transport',async()=>{
  const requests=[];
  const fetcher=async(url,options)=>{
    assert.equal(options.credentials,'omit');assert.equal(options.redirect,'error');
    const parsed=new URL(url);assert.equal(parsed.origin,'https://cfb.janusforecast.com');
    requests.push(parsed.pathname);
    const bytes=resource(parsed.pathname);let cursor=0;
    return {ok:true,status:200,body:{getReader(){return {
      async read(){if(cursor===bytes.length)return {done:true};const end=Math.min(bytes.length,cursor+65536);const value=new Uint8Array(bytes.subarray(cursor,end));cursor=end;return {done:false,value};},
      async cancel(){},releaseLock(){}
    };}}};
  };
  const result=await api.assemble(manifest,{fetcher,cryptoProvider:webcrypto});
  assert.equal(await api.hash(result),manifest.archive.sha256);assert.equal(requests.length,6);
  assert.equal(requests.filter(p=>p.includes('/parts/part-')).length,5);
});
