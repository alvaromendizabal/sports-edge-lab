// Full downloads carry byte-exact art. The static companion includes a compact reader.
const embeddedStories=window.janusStoryFiles, storyBlobs=new Map();
function storyEmbedded(path){
 const src=embeddedStories?.[path];
 if(!src)return '';
 if(!storyBlobs.has(path)){
  const [head,b64]=src.split(',');
  const bytes=Uint8Array.from(atob(b64),x=>x.charCodeAt(0));
  storyBlobs.set(path,URL.createObjectURL(new Blob([bytes],{type:head.slice(5,-7)})));
 }
 return storyBlobs.get(path);
}
function storyMedia(path){
 if(!path)return '';
 if(embeddedStories&&(location.protocol==='file:'||embeddedStories.full===true))return storyEmbedded(path);
 return 'stories/'+path;
}
if(embeddedStories){
 document.addEventListener('error',ev=>{
  const img=ev.target;
  if(img?.tagName!=='IMG')return;
  const src=img.getAttribute('src')||'';
  if(!src.startsWith('stories/'))return;
  const backup=storyEmbedded(src.slice(8));
  if(backup)img.src=backup;
 },true);
}
function storyDownload(href,name){
 const a=document.createElement('a');
 a.href=href;a.download=name;
 document.body.appendChild(a);a.click();a.remove();
}
function storySaveBlob(blob,name){
 const href=URL.createObjectURL(blob);
 storyDownload(href,name);
 setTimeout(()=>URL.revokeObjectURL(href),60000);
}
async function storyCheck(path,sha){
 const response=await fetch('stories/'+path,{mode:'same-origin',redirect:'error'});
 if(!response.ok)throw Error('Story file unavailable');
 const data=await response.arrayBuffer();
 const actual=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)),n=>n.toString(16).padStart(2,'0')).join('');
 if(actual!==sha)throw Error('Story integrity check failed');
 return new Blob([data],{type:path.endsWith('.png')?'image/png':'image/webp'});
}
async function saveStoryGraphic(card,slug,edition){
 const name=[slug,edition.id||edition,String(card.position).padStart(2,'0')].join('-')+'.png';
 try{
  if(embeddedStories?.full){storyDownload(storyEmbedded(card.path),name);return}
  if(location.protocol!=='file:'){
   try{storySaveBlob(await storyCheck(card.path,card.sha256),name);return}
   catch(failed){if(!embeddedStories)throw failed}
  }else{
   // Adjacent originals remain downloadable in a local checkout.
   const file=new Image();file.src='stories/'+card.path;
   if(await file.decode().then(()=>true,()=>false)){storyDownload(file.src,name);return}
  }
  const photo=new Image();photo.src=storyEmbedded(card.path);await photo.decode();
  const canvas=document.createElement('canvas');canvas.width=photo.naturalWidth;canvas.height=photo.naturalHeight;
  canvas.getContext('2d').drawImage(photo,0,0);
  const copy=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));
  if(!copy)throw Error('PNG export unavailable');
  storySaveBlob(copy,name.replace(/\.png$/,'-compact.png'));
  say('Saved the compact PNG. Use Offline on the live site for the original graphics.');
 }catch{say('Could not save this graphic. Reopen the published story and try again.')}
}
function storyAssets(){
 const files=new Map();
 for(const item of storyBook.stories){
  if(item.cover)files.set(item.cover,item.cover_sha256);
  for(const edition of item.editions)for(const card of edition.cards){
   files.set(card.path,card.sha256);
   files.set(card.thumb,card.thumb_sha256);
  }
 }
 return [...files];
}
function storyAsData(blob){
 return new Promise((resolve,reject)=>{
  const reader=new FileReader();reader.onload=()=>resolve(reader.result);reader.onerror=()=>reject(reader.error);
  reader.readAsDataURL(blob);
 });
}
async function storyBundle(update){
 const files=storyAssets(),parts=new Array(files.length);
 let next=0,count=0,failed;
 async function load(){
  while(next<files.length&&!failed){
   const i=next++,[path,sha]=files[i];
   try{
    const data=await storyAsData(await storyCheck(path,sha));
    parts[i]=JSON.stringify(path)+':'+JSON.stringify(data);
    update(++count,files.length);
   }catch(e){failed=e}
  }
 }
 await Promise.all(Array.from({length:Math.min(4,files.length)},load));
 if(failed)throw failed;
 return 'window.janusStoryFiles={"full":true,\n'+parts.join(',\n')+'};';
}
if(!window.offlineTemplate){$('download').outerHTML='<span class="badge gray">Offline edition</span>'}
else $('download').onclick=async()=>{
 const button=$('download');
 if(button.disabled)return;
 const label=button.innerHTML;
 button.disabled=true;
 button.setAttribute('aria-busy','true');
 try{
  button.textContent='Preparing…';
  say('Preparing the offline edition with full-size story graphics.');
  const t=await zipRead(window.offlineTemplate),tag=part=>'<scr'+'ipt>'+part+'\n</scr'+'ipt>';
  const media=await storyBundle((n,total)=>{button.textContent='Offline '+n+'/'+total});
  const chunks=window.nfl17.map(x=>tag('window.nfl17.push("'+x+'");')).join('')+tag('window.logos='+JSON.stringify(window.logos)+';')+tag(media);
  const text=t.replace('##CHU'+'NKS##',()=>chunks);
  storySaveBlob(new Blob([text],{type:'text/html;charset=utf-8'}),'Janus-NFL-V17.html');
  say('Offline edition prepared with all story graphics.');
 }catch{say('Could not verify every file. Refresh the page and retry Offline.')}
 finally{button.disabled=false;button.removeAttribute('aria-busy');button.innerHTML=label}
};
