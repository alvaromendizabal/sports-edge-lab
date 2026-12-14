// Editorial navigation is isolated from every football selection and ledger.
const tales=storyBook.stories;
const chapterCount=t=>t.editions.reduce((n,e)=>n+e.cards.length,0);
const countLabel=(n,word)=>n+' '+word+(n===1?'':'s');
const categoryName=v=>({'game-preview':'Game previews','team-analysis':'Team analysis'})[v]||v[0].toUpperCase()+v.slice(1).replaceAll('-',' ');
const tagLine=t=>t.status==='archived-pregame'?'Archived pregame preview':categoryName(t.type);
const editionDay=(v,long=false)=>v?new Date(v+'T12:00:00Z').toLocaleDateString('en-US',{month:'short',day:'numeric',year:long?'numeric':undefined,timeZone:'America/Los_Angeles'}):'';
const stTeam=k=>A[k]?.name||k;
const stFixture=t=>t.teams.map(stTeam).join(' at ');
const storyParams=['season','week','team','type','matchup'];
function storyIndex(q={}){
 const p=new URLSearchParams({tab:'stories'});
 for(const k of storyParams)if(q[k]&&q[k]!=='all')p.set(k,q[k]);
 return '#'+p;
}
function storyLink(t,e=t.editions[0],n=1){
 if(e===t.editions[0]&&n===1)return t.route;
 return t.route+'&edition='+encodeURIComponent(e.id)+'&card='+(e.cards[n-1]?.share_id??n);
}
const storyChoices=()=>({
 season:[...new Set(tales.map(t=>String(t.season)))].sort((a,b)=>b-a),
 week:[...new Set(tales.map(t=>String(t.week)))].sort((a,b)=>b-a),
 team:[...new Set(tales.flatMap(t=>t.teams))].sort((a,b)=>stTeam(a).localeCompare(stTeam(b))),
 type:[...new Set(tales.map(t=>t.type))].sort(),
 matchup:[...new Set(tales.map(t=>t.fixture).filter(Boolean))]
});
let storyState={}, storyTrail={};
function storyParse(q){
 if(q.tab!=='stories'){storyState={};return}
 const previous=history.state?.janusStories;
 if(previous)storyTrail={...previous};
 else if(s.tab!=='stories'){
  storyTrail={};
  if(s.tab==='desk')storyTrail.desk=url();
  if(s.tab==='latest'||s.tab==='sunday')storyTrail.origin=url();
 }
 const opts=storyChoices(),filters={};
 for(const k of storyParams)if(opts[k].includes(q[k]))filters[k]=q[k];
 const t=tales.find(x=>x.slug===q.story);
 if(!t){
  storyState={filters,missing:!!q.story};
  storyTrail.index=storyIndex(filters);
  return;
 }
 const e=t.editions.find(x=>x.id===q.edition)||t.editions[0];
 const n=e.cards.find(x=>String(x.share_id??x.position)===q.card)?.position??1;
 storyState={t,e,n};
}
function storyUrl(){
 const {t,e,n,filters}=storyState;
 return t?storyLink(t,e,n):storyIndex(filters);
}
const stAnchor=(href,cl,inner,props='')=>'<a class="'+cl+'" href="'+esc(href)+'" '+props+'>'+inner+'</a>';
function storyGame(t){
 if(t.fixture&&F[t.fixture])return t.fixture;
 return ids.find(i=>i.startsWith(t.season+'_'+String(t.week).padStart(2,'0')+'_')&&t.teams.some(k=>[F[i].away,F[i].home].includes(k)));
}
function storyDesk(t){
 const id=storyGame(t);
 if(!id)return '';
 const retained=storyTrail.desk;
 if(retained&&new URLSearchParams(retained.slice(1)).get('game')===id)return retained;
 return '#tab=desk&week='+encodeURIComponent(F[id].week_key)+'&game='+encodeURIComponent(id)+'&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native&record=0';
}
function storyTeam(t){
 return stAnchor(storyIndex({team:t}),'jsClub',marks(t)+esc(stTeam(t)),'aria-label="'+esc(stTeam(t)+' stories')+'"');
}
function storyClubs(t){
 return '<div class="jsClubs">'+t.teams.map(storyTeam).join(t.fixture?'<span>at</span>':'')+'</div>';
}
function storyShortcut(p,i,k){
 const shortcut=teamHistoryShortcut(p,i,k),n=tales.filter(t=>t.teams.includes(k)).length;
 if(!n)return shortcut;
 return '<div class="jsClubActions">'+shortcut+stAnchor(storyIndex({team:k}),'jsTeamLink','Stories ('+n+')','aria-label="'+esc(stTeam(k)+' stories ('+n+')')+'"')+'</div>';
}
function storyWeekLink(tab){
 if(!['latest','sunday'].includes(tab))return '';
 const match=tab==='sunday'?tabs.sunday.match(/\d+/):null;
 const scope=match?{season:String(storyBook.season),week:match[0]}:{};
 const n=tales.filter(t=>!match||(String(t.season)===scope.season&&String(t.week)===scope.week)).length;
 return n?' '+stAnchor(storyIndex(scope),'jsToStories','Stories ('+n+')'):'';
}
function storyCover(t,cls){
 const cover=t.cover||t.editions[0].cards[t.cover_graphic-1]?.thumb||t.editions[0].cards[0].thumb;
 return '<img class="'+cls+(t.cover?'':' jsNoArt')+'" alt="" loading="lazy" decoding="async" src="'+esc(storyMedia(cover))+'">';
}
function storyRelated(id){
 const t=tales.find(x=>x.fixture===id)||tales.find(x=>!x.fixture&&storyGame(x)===id);
 if(!t)return '';
 return stAnchor(t.route,'jsRelated','<span class="jsRelatedArt" data-skin="'+esc(t.slug)+'">'+storyCover(t,'jsCover')+'</span><span><small class="jsKicker">Stories · '+esc(tagLine(t))+'</small><strong>'+esc(t.title)+'</strong><span class="jsCount">'+countLabel(chapterCount(t),'graphic')+(t.editions.length>1?' · '+countLabel(t.editions.length,'edition'):'')+'</span></span><span class="jsRead">View graphics</span>');
}
function storyHeadline(t){
 const high=storyStyle[t.slug]?.emphasis||'';
 return high&&t.title.endsWith(high)?esc(t.title.slice(0,-high.length).trim())+' <em>'+esc(high)+'</em>':esc(t.title);
}
function storyTile(t,feature){
 const n=chapterCount(t);
 return '<article class="jsTile '+(feature?'jsLead':'jsGame')+'" data-skin="'+esc(t.slug)+'">'+
 '<div class="jsTileTop">'+storyClubs(t)+(feature?'<span class="jsKicker">'+esc(tagLine(t))+' &nbsp; / &nbsp; '+esc(editionDay(t.edition_date_pt))+'</span>':'<time datetime="'+esc(t.game_date_pt||t.edition_date_pt)+'">'+esc(editionDay(t.game_date_pt||t.edition_date_pt))+'</time>')+'</div>'+
 (!feature?'<div class="jsKicker">'+esc(tagLine(t))+'</div>':'')+
 '<h'+(feature?2:3)+'>'+stAnchor(t.route,'jsOpen',storyHeadline(t))+'</h'+(feature?2:3)+'>'+
 (feature?'<p>'+esc(storyStyle[t.slug]?.summary||t.summary)+'</p>':'<p class="jsSynopsis">'+esc(t.summary)+'</p>')+
 '<div class="jsTileFoot">'+(feature?'<span class="jsRead">Read story</span>':'')+'<span>'+countLabel(n,'graphic')+(t.editions.length>1?' &nbsp;·&nbsp; '+countLabel(t.editions.length,'edition'):'')+'</span></div>'+
 storyCover(t,'jsCover')+'</article>';
}
function storyList(){
 const {filters:q,missing}=storyState,opts=storyChoices();
 const matched=tales.filter(t=>Object.entries(q).every(([k,v])=>k==='team'?t.teams.includes(v):k==='matchup'?t.fixture===v:String(t[k])===v))
 .sort((a,b)=>b.season-a.season||b.week-a.week||Number(!!b.fixture)-Number(!!a.fixture));
 const labels={season:'All seasons',week:'All weeks',team:'All teams',type:'All types',matchup:'All matchups'};
 const names={team:stTeam,season:v=>v,week:v=>'Week '+v,type:categoryName,matchup:v=>stFixture(tales.find(t=>t.fixture===v))};
 const selectors=['season','week','team','type','matchup'].map(k=>'<label><span class="jsHidden">'+(k==='type'?'Story type':k[0].toUpperCase()+k.slice(1))+'</span><select aria-label="'+(k==='type'?'Story type':k[0].toUpperCase()+k.slice(1))+'" data-story-filter="'+k+'"><option value="">'+labels[k]+'</option>'+opts[k].map(v=>'<option value="'+esc(v)+'"'+(q[k]===v?' selected':'')+'>'+esc(names[k](v))+'</option>').join('')+'</select></label>').join('');
 const count=countLabel(matched.length,'story').replace('storys','stories')+' · '+countLabel(matched.reduce((sum,t)=>sum+chapterCount(t),0),'graphic');
 let result='<main id="main" tabindex="-1" class="jsShelf"><div class="jsShelfTop"><div><h1>Stories</h1><span aria-live="polite">'+esc(count)+'</span></div><div class="jsFilters">'+selectors+'</div></div>';
 if(missing)result+='<p role="status">That story could not be found. Browse the collection below.</p>';
 const back=storyBack();
 if(Object.keys(q).length||back)result+='<div class="jsShelfClear">'+(Object.keys(q).length?stAnchor(storyIndex(),'','Clear filters'):'')+back+'</div>';
 const groups=[...new Set(matched.map(x=>x.season+' · Week '+x.week))];
 for(const group of groups){
  const items=matched.filter(t=>t.season+' · Week '+t.week===group);
  const features=items.filter(t=>t.type==='team-analysis');
  if(groups.length>1)result+='<h2 class="jsGroup">'+esc(group)+'</h2>';
  for(const f of features)result+=storyTile(f,true);
  for(const cat of new Set(items.filter(x=>!features.includes(x)).map(x=>x.type))){
   result+='<div class="jsGroup"><h2>'+esc(categoryName(cat))+'</h2>'+(groups.length===1?'<span>'+esc(group)+'</span>':'')+'</div><div class="jsTwo">'+items.filter(t=>t.type===cat).map(t=>storyTile(t,false)).join('')+'</div>';
  }
  if(features.length&&items.length===features.length&&groups.length===1)result+='<p class="jsCount">'+esc(group)+'</p>';
 }
 if(!matched.length)result+='<div class="jsEmpty"><h2>No stories match these filters.</h2><p>Try another team, matchup or week.</p>'+stAnchor(storyIndex(),'jsRead','Show all stories')+'</div>';
 return result+'</main>';
}
function storyBack(){
 if(storyTrail.desk)return stAnchor(storyTrail.desk,'jsBack','Back to game desk');
 if(storyTrail.origin)return stAnchor(storyTrail.origin,'jsBack',storyTrail.origin.startsWith('#tab=latest')?'Back to Latest':'Back to week');
 return '';
}
function storyRefs(t,c){
 const links=new Map([...(c.sources||[]),...(t.sources||[])].map(([label,href])=>[href,label]));
 return Array.from(links,([href,label])=>'<li>'+stAnchor(href,'',esc(label),'target="_blank" rel="noopener noreferrer"')+'</li>').join('');
}
function storyReader(){
 const {t,e,n}=storyState,card=e.cards[n-1],size=e.cards.length;
 const page=(i,txt,cls,props='')=>stAnchor(storyLink(t,e,i),cls,txt,'data-folio="'+i+'" '+props);
 const step=(i,txt)=>i<1||i>size?'<button type="button" class="jsBtn" disabled>'+txt+'</button>':page(i,txt,'jsBtn');
 const pick=(ed)=>stAnchor(storyLink(t,ed),'jsBtn',esc(ed.label)+' · '+ed.cards.length,'data-edition="'+esc(ed.id)+'"'+(e===ed?' aria-current="true"':''));
 const strip=e.cards.map(x=>page(x.position,'<img loading="lazy" decoding="async" alt="" src="'+esc(storyMedia(x.thumb))+'">'+x.position,'jsThumb','title="'+esc(x.title)+'" aria-label="'+esc('Graphic '+x.position+' · '+x.title)+'"'+(n===x.position?' aria-current="page"':''))).join('');
 const desk=storyDesk(t),back=storyBack(),club=t.teams.map(storyTeam).join('');
 const sourceList=storyRefs(t,card);
 return '<main id="main" tabindex="-1" class="jsShelf jsArticle">'+
 '<div class="jsCrumbs">'+stAnchor(storyTrail.index||storyIndex(),'jsBack','Stories')+back+(desk&&desk!==storyTrail.desk?stAnchor(desk,'jsBack',esc(gameName(storyGame(t)))+' · Game desk'):'')+'</div>'+
 '<article class="jsReader"><div class="jsStoryHdr"><div class="jsKicker">'+esc(tagLine(t))+' · '+t.season+' · Week '+t.week+'</div><h1>'+esc(t.title)+'</h1>'+
 storyClubs(t)+'<div class="jsSub">Edition '+esc(editionDay(t.edition_date_pt,true))+(t.fixture?' · Game '+esc(editionDay(t.game_date_pt,true)):' · Through Week '+t.coverage_through_week)+'</div></div>'+
 '<div class="jsPaging">'+(t.editions.length>1?'<div class="jsEditions" role="group" aria-label="Choose edition">'+t.editions.map(pick).join('')+'</div>':'')+
 '<div class="jsStep"><strong aria-live="polite">Graphic '+n+' of '+size+'</strong><div>'+step(n-1,'Prev')+step(n+1,'Next')+'</div></div></div>'+
 '<div class="jsPrint"><button type="button" id="jsImage" aria-label="Enlarge graphic '+n+'"><img alt="'+esc(card.alt)+'" width="'+card.width+'" height="'+card.height+'" src="'+esc(storyMedia(card.path))+'" decoding="async"></button><span class="jsSub">Tap to enlarge · Swipe or use the arrow keys</span></div>'+
 '<div class="jsStoryDetail"><div class="jsFilm" aria-label="Graphics">'+strip+'</div>'+
 '<div class="jsActions"><button type="button" class="jsRead" id="jsSave">Save PNG</button><button class="jsBtn" type="button" id="jsCopy">Copy link</button><button class="jsBtn" type="button" id="jsShare">Share</button></div><div id="jsMsg" aria-live="polite"></div>'+
 '<section class="jsText"><h2>'+esc(card.title)+'</h2><p>'+esc(card.alt)+'</p><p>'+esc(e.note)+'</p>'+
 (card.context&&card.context!==card.alt?'<p>'+esc(card.context)+'</p>':'')+
 '<p class="jsSub">Published '+esc(editionDay(t.published_date_pt,true))+' · '+(t.fixture?'Archived pregame material. Quotes and calculations retain their original times.':'Retrospective team analysis.')+' These graphics carry no verified forward grades.</p>'+
 (sourceList?'<details><summary>Sources and methodology</summary><ul>'+sourceList+'</ul><p>Dates follow Pacific time. The edition date identifies the original material. Publication records when it joined Stories. '+esc(e.note)+'</p></details>':'')+'</section>'+
 '<div class="jsTail">'+stAnchor(storyIndex({season:t.season,week:t.week}),'','Week '+t.week+' stories')+stAnchor(storyIndex(),'','All stories')+'</div></div></article>'+
 '<dialog id="jsZoom" aria-label="Enlarged graphic"><div><button type="button" class="jsBtn" id="jsZoomScale">Actual size</button><button type="button" class="jsBtn" id="jsClose">Close</button></div><img alt="'+esc(card.alt)+'"></dialog></main>';
}
function storyPage(){return storyState.t?storyReader():storyList()}
function storyAfter(){
 if(s.tab!=='stories')return;
 if(!storyState.t)return;
 document.title=storyState.t.title+' · '+storyState.e.label+' · Janus Forecast NFL';
 const film=document.querySelector('.jsFilm'),active=film?.querySelector?.('[aria-current]');
 if(active)film.scrollLeft=Math.max(0,active.offsetLeft-(film.clientWidth-active.offsetWidth)/2);
}
function storyTurn(i,edition){
 const {t,e}=storyState;
 if(!t)return;
 const ed=edition?t.editions.find(u=>u.id===edition):e;
 if(!ed||!Number.isInteger(i)||i<1||i>ed.cards.length)return;
 const reading=$('jsImage'),y=reading?.getBoundingClientRect?.().top;
 const focus=document.activeElement,sel=focus?.classList?.contains('jsThumb')?'.jsThumb[aria-current]':focus?.dataset?.edition?'[data-edition][aria-current]':focus?.closest?.('.jsStep')?'.jsStep strong':null;
 storyState={t,e:ed,n:i};render();
 if(sel){const a=document.querySelector(sel);if(a){a.tabIndex=0;a.focus({preventScroll:true})}}
 if(y!=null&&y<0)window.scrollBy(0,$('jsImage').getBoundingClientRect().top-y);
}
function storyShareHref(){return 'https://nfl.janusforecast.com/'+storyUrl()}
async function copyStory(){
 const link=storyShareHref(),msg=$('jsMsg');
 try{await navigator.clipboard.writeText(link);msg.textContent='Link copied.'}
 catch{msg.innerHTML='<label>Copy this link <input id="jsManual" readonly value="'+esc(link)+'"></label>';$('jsManual')?.select()}
}
document.addEventListener('change',ev=>{
 if(s.tab!=='stories')return;
 const k=ev.target.dataset?.storyFilter;
 if(!storyParams.includes(k))return;
 const q={...storyState.filters,[k]:ev.target.value};
 location.hash=storyIndex(q);
});
document.addEventListener('click',async ev=>{
 if(s.tab!=='stories'||ev.ctrlKey||ev.metaKey||ev.shiftKey||ev.altKey)return;
 const el=ev.target.closest('[data-folio],[data-edition],#jsSave,#jsCopy,#jsShare,#jsImage,#jsClose,#jsZoomScale');
 if(!el)return;ev.preventDefault();
 const {t,e,n}=storyState,card=e.cards[n-1],dlg=$('jsZoom');
 if(el.dataset.folio)return storyTurn(Number(el.dataset.folio));
 if(el.dataset.edition)return storyTurn(1,el.dataset.edition);
 if(el.id==='jsImage'){dlg.classList.remove('jsNative');$('jsZoomScale').textContent='Actual size';const img=dlg.querySelector('img');img.src=storyMedia(card.path);dlg.showModal();dlg.scrollTop=0;dlg.scrollLeft=0;return}
 if(el.id==='jsClose')return dlg.close();
 if(el.id==='jsZoomScale'){const on=dlg.classList.toggle('jsNative');el.textContent=on?'Fit to width':'Actual size';return}
 if(el.id==='jsCopy')return copyStory();
 if(el.id==='jsShare'){
  if(navigator.share)try{await navigator.share({title:t.title+' · '+n,url:storyShareHref()});return}catch(err){if(err.name==='AbortError')return}
  return copyStory();
 }
 if(el.id==='jsSave')try{await saveStoryGraphic(card,t.slug,e.id)}catch{$('jsMsg').textContent='Unable to save the graphic. Retry from the full offline edition or the live site.'}
});
document.addEventListener('keydown',ev=>{
 if(s.tab!=='stories'||!storyState.t||ev.altKey||ev.ctrlKey||ev.metaKey||ev.shiftKey||ev.target.closest('input,select,textarea')||document.querySelector('dialog[open]'))return;
 if(ev.key==='ArrowLeft'||ev.key==='ArrowRight'){
  ev.preventDefault();storyTurn(storyState.n+(ev.key==='ArrowLeft'?-1:1));
 }
});
let storyTouch;
document.addEventListener('touchstart',ev=>{
 storyTouch=ev.touches.length===1&&ev.target.closest('#jsImage')?ev.touches[0]:null;
},{passive:true});
document.addEventListener('touchend',ev=>{
 const t=storyTouch;storyTouch=null;
 if(!t||!ev.changedTouches.length||ev.touches.length)return;
 const dx=ev.changedTouches[0].clientX-t.clientX,dy=ev.changedTouches[0].clientY-t.clientY;
 if(Math.abs(dx)>42&&Math.abs(dx)>1.4*Math.abs(dy))storyTurn(storyState.n+(dx<0?1:-1));
},{passive:true});
