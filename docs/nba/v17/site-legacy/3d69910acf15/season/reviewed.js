'use strict';

const reviewedResearch = 'https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/';
const liveSite = 'https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/';
const marketLabels = {winner:'Winner', spread:'Spread', total:'Total'};
function reviewModels(market) {
  return (data.review?.models || []).filter(model => model.market === market)
    .sort((a,b) => a.display_order - b.display_order);
}
function issuingModel(market) {
  return reviewModels(market).find(row => row.chosen === true || row.chosen === 1);
}
function reviewedGame(g, market) {
  return g?.review?.[market] || null;
}
function percentage(correct, graded) {
  return graded ? (100 * correct / graded).toFixed(2) + '%' : '—';
}
function rankLink(market) {
  return '#models?clock=season&market=' + encodeURIComponent(market);
}
function tally(rows, market) {
  let c=0, k=0, n=0;
  for(const g of rows){
    const x=reviewedGame(g,market), old=g.m[market];
    if(x && Number.isInteger(x.correct) && Number.isInteger(old?.kc)){
      c+=x.correct; k+=old.kc; n++;
    }
  }
  return {c,k,n};
}
function accuracyCard(market) {
  const lead=issuingModel(market);
  if(!lead)return '';
  const advantage=100*(lead.correct-lead.kalshi_correct)/lead.graded;
  return '<a class="accuracyCard '+market+'" href="'+rankLink(market)+'"><div class="cardTop"><b>'+marketLabels[market]+'</b><span class="edge">'+(advantage>=0?'+':'')+advantage.toFixed(2)+' pp</span></div><strong class="stat">'+percentage(lead.correct,lead.graded)+'</strong><div class="miniTrack"><i style="width:'+Math.min(100,100*lead.correct/lead.graded)+'%"></i><b style="left:70%"></b></div><div class="statFoot"><span>Model <b>'+lead.correct+'/'+lead.graded+'</b></span><span>Kalshi <b>'+lead.kalshi_correct+'/'+lead.graded+'</b></span></div><div class="leaderName">'+e(lead.name)+'</div></a>';
}
function teamBadge(name) {
  const [abbr,colour]=team(name);
  return '<span class="clubBadge" style="--club:'+e(colour)+'">'+e(abbr)+'</span>';
}
function forecastedScore(g) {
  const p=g.reviewedScore;
  if(p && Number.isFinite(p.a) && Number.isFinite(p.h))return {...p,source:'Reviewed spread and total models'};
  return p && Number.isFinite(p.winnerA) && Number.isFinite(p.winnerH) ? {a:p.winnerA,h:p.winnerH,source:'Winner-model score estimate'} : null;
}
function isReviewedPick(x) {
  return Boolean(x && x.pick && x.modelId && x.issue && !x.retained && !['missing_contract','retained_prior_issue'].includes(x.branch) && !/previous pregame issue|last.known/i.test(x.state||''));
}
function projectedDirection(g,m) {
  const x=g.m[m]||{}, model=issuingModel(m);
  if(isReviewedPick(x))return {side:x.pick,caption:x.branch||model?.name||'Reviewed model',type:'issued'};
  const cond=g.reviewConditional?.[m];
  if(cond?.tie)return {side:'50% / 50%',caption:'Signed contract required',type:'tie'};
  if(cond?.pick)return {side:cond.pick,caption:cond.earlier?'Earlier quote':'Conditional forecast',type:cond.earlier?'earlier':'conditional'};
  return {side:'Awaiting input',caption:x.gap||cond?.reason||'Two-sided quote required',type:'missing'};
}
function fixtureCard(g) {
  const fin=g.s==='final', score=forecastedScore(g);
  const awayScore=fin?g.af:score?.a, homeScore=fin?g.hf:score?.h;
  const sideRow=(name,points)=>'<div class="clubLine">'+teamBadge(name)+'<strong>'+e(name||'To be assigned')+'</strong><b>'+((points==null||points==='')?'':fin?e(points):Number(points).toFixed(1))+'</b></div>';
  return '<article class="scoreCard"><div class="cardTime">'+(fin?'Final':e(shortclock(g.tip)+' PT'))+'<a href="#game/'+e(g.id)+'">Game details</a></div>'+sideRow(g.a,awayScore)+sideRow(g.h,homeScore)+(score&&!fin?'<span class="scoreCaption">'+e(score.source||'Reviewed score projection')+'</span>':'')+'<div class="directions">'+markets.map(m=>{
    const hist=reviewedGame(g,m), v=fin?{side:hist?.pick||'Ungraded',type:hist?.correct?'correct':'wrong'}:projectedDirection(g,m);
    return '<div><small>'+marketLabels[m]+'</small><b>'+e(compact(v.side))+'</b><span>'+e(fin?(hist?(hist.correct?'Correct':'Wrong'):'—'):v.type==='issued'?'Issued':v.type==='conditional'?'Conditional':v.type==='earlier'?'Earlier quote':v.type==='tie'?'Unpriced tie':'Missing')+'</span></div>';
  }).join('')+'</div></article>';
}
function gameCenter(){
  const all=data.games, completed=finals(), today=all.filter(g=>g.date===data.day), lastWeek=weeks().indexOf(monday(data.day))+1;
  const listed=all.filter(g=>g.events?.some(Boolean)).length;const graded=issuingModel('winner')?.graded||0;
  return '<section class="arenaHero"><div class="arenaCopy"><div class="kicker">2026–27 NBA season</div><h1>NBA Game Center</h1><p>'+e(dayName(data.day))+' <span>·</span> Week '+lastWeek+' <span>·</span> Pacific time</p><div class="heroActions">'+link('#games?week='+monday(data.day),'Open this week')+link('#slate','Eight-day picks')+'</div></div><div class="arenaStats"><div><b>'+fmt(all.length)+'</b><span>Season fixtures</span></div><div><b>'+fmt(completed.length)+'</b><span>Games graded</span></div><div><b>'+fmt(listed)+'</b><span>Kalshi-listed games</span></div></div></section>'+
    '<div class="sectionHead"><div><h2>Best reviewed models</h2><p>Reviewed validation on '+fmt(graded)+' of '+fmt(completed.length)+' completed games as of the model review. Identical contracts for Kalshi. The marker is the 70% target.</p></div>'+link('#models','Top five by market')+'</div><div class="accuracyGrid">'+markets.map(accuracyCard).join('')+'</div>'+
    clockGuide()+'<div class="sectionHead"><div><h2>'+e(dayName(data.day))+' scoreboard</h2><p>Latest board issued '+e(when(data.board))+'.</p></div>'+link('#games','All 25 weeks')+'</div><div class="scoreGrid">'+(today.map(fixtureCard).join('')||'<p>No fixtures scheduled today.</p>')+'</div>'+
    '<div class="sectionHead"><h2>Season performance</h2>'+link('#performance','Compare evidence and weeks')+'</div><div class="trendPanel"><div><h3>Cumulative accuracy</h3><p>Each point includes all graded games through that week.</p><div class="chartKey">'+markets.map((m,i)=>'<span style="--key:'+['#a9edaf','#ff9f67','#a6c6f0'][i]+'">'+marketLabels[m]+'</span>').join('')+'</div></div><canvas id="trend" role="img" aria-label="Cumulative accuracy of the three reviewed policies by week"></canvas></div>'+meta();
}
function modelText(s){return e(Array.isArray(s)?s.join(', '):s||'See the source record.')}
function modelComparison(query) {
  const m=markets.includes(query.get('market'))?query.get('market'):'winner', rows=reviewModels(m), lead=issuingModel(m);
  if(!lead)return pageHead('Season validation','Model leaderboard','The verified model table is unavailable.');
  const showAll=query.get('ties')==='all', shown=showAll?rows:rows.slice(0,5);
  const nav=markets.map(k=>'<a '+(k===m?'aria-current="page" ':'')+'href="'+rankLink(k)+'">'+marketLabels[k]+'</a>').join('');
  const cards=shown.map((row,i)=>{
    const direct=row.direct, fb=row.fallback, info=[];
    if(direct!=null && direct!=='')info.push('<span><b>'+e(direct)+'</b> direct model calls</span>');
    if(fb!=null && fb!=='')info.push('<span><b>'+e(fb)+'</b> fallback calls</span>');
    const rate=100*row.correct/row.graded;
    return '<article class="rankEntry"><div class="rankValue">'+e(row.rank)+'</div><div class="rankBody"><div class="rankTitle"><h3>'+e(row.name)+'</h3>'+(row===lead?'<span class="activeModel">Selected for projections</span>':'')+'</div><div class="rankMeta">'+e(row.correct+'/'+row.graded)+' correct · Kalshi '+e(row.kalshi_correct+'/'+row.graded)+'</div><div class="rankBar"><i style="width:'+rate.toFixed(2)+'%"></i></div><details '+(i===0?'open':'')+'><summary>Model record and uncertainty</summary><p><b>Features</b> '+'Broad model family retained in the historical record'+'</p><p><b>Decision rule</b> '+'Exact recipe retained privately'+'</p><div class="rankSupport">'+info.join('')+'</div><code>'+e(row.model_id)+'</code></details></div><strong class="rankPct">'+rate.toFixed(2)+'%</strong></article>';
  }).join('');
  return pageHead('2026–27 NBA · Model comparison','Model leaderboard','Choose a market to see the five highest-ranked reviewed policies, their features and the decisions they made against Kalshi.')+
    '<div class="marketNav" aria-label="Choose a market">'+nav+'</div><section class="rankList"><div class="rankListHead"><h2>'+marketLabels[m]+' models</h2><span>'+e(lead.graded)+' matched games · 70% target</span></div>'+cards+'</section>'+
    (rows.length>5?'<p class="tieNote">'+e(rows.length)+' reviewed entries reach the fifth-place score. '+link(rankLink(m)+(showAll?'':'&ties=all'),showAll?'Show five':'Show all tied entries')+'</p>':'')+
    headToHead(m,rows)+'<section class="panel methodPanel"><h2>How to read the ranks</h2><p>The table uses decisions reconstructed from information available before the prediction cutoff. Current-season results were used to choose the issuing policies. Future issues retain their model, contract, quote and issue time.</p><p>'+e(data.review.tieRule||'Equal correct counts share a rank. The selected policy has a fixed tie-break recorded in its model card.')+'</p><div class="links">'+link(data.review.report,'Full model records')+link(reviewedResearch+'research/2026-12-08-reviewed-rankings/serving-parity.md','Timing checks for all 1,020 picks')+link(reviewedResearch+'research/2026-12-08-reviewed-rankings/five-distinct-ballots-and-ties.csv','Five distinct sets of game decisions')+link('#performance','Weeks, exact prices and proof')+link('#coverage','Every coverage gap')+'</div></section>';
}
function reviewedWeekRow(g) {
  const fin=g.s==='final',reviewScore=forecastedScore(g);
  const status=fin?'Final':shortclock(g.tip)+' PT';
  const pickCells=markets.map(m=>{
    const row=reviewedGame(g,m),p=fin?{side:row?.pick||'Ungraded',type:row?(row.correct?'correct':'wrong'):'missing'}:projectedDirection(g,m);
    return '<span class="weekMarket"><small>'+marketLabels[m]+'</small><b>'+e(compact(p.side))+'</b><em class="'+p.type+'">'+e(fin?(row?(row.correct?'Correct':'Wrong'):'Ungraded'):p.type==='issued'?'Issued':p.type==='conditional'?'Conditional':p.type==='earlier'?'Earlier quote':p.type==='tie'?'Unpriced tie':'Missing')+'</em></span>';
  }).join('');
  return '<a class="weekFixture" href="#game/'+e(g.id)+'"><span class="fixtureTime">'+e(status)+'</span><span class="weekTeams">'+[g.a,g.h].map((t,i)=>'<span>'+teamBadge(t)+'<b>'+e(t||'To be assigned')+'</b><strong>'+e(fin?(i?g.hf:g.af):reviewScore?(i?reviewScore.h:reviewScore.a).toFixed(1):'')+'</strong></span>').join('')+'</span>'+pickCells+'</a>';
}
function reviewedDetail(g){
  if(!g)return pageHead('Game lookup','Fixture unavailable','Open Weekly games to search the season ledger.');
  const fin=g.s==='final',p=forecastedScore(g),legacy=g.p;
  const headline=fin?'Final score':p?(p.source||'Reviewed score projection'):'Scheduled matchup';
  const result=(v)=> v==null?'':Number(v).toFixed(fin?0:1);
  const teamLines=[[g.a,fin?g.af:p?.a],[g.h,fin?g.hf:p?.h]].map(([t,points])=>'<div class="clubLine">'+teamBadge(t)+'<strong>'+e(t||'To be assigned')+'</strong><b>'+e(result(points))+'</b></div>').join('');
  const panels=markets.map(m=>{
    const mod=issuingModel(m), z=reviewedGame(g,m),x=g.m[m]||{}, current=isReviewedPick(x), cond=g.reviewConditional?.[m];
    const direction=fin?z?.pick:current?x.pick:cond?.pick, pairs=[];
    function line(label,v){if(v!=null&&v!=='')pairs.push('<dt>'+e(label)+'</dt><dd>'+e(v)+'</dd>')}
    line('Reviewed model',fin?(z?.name||mod?.name):current?x.modelName||mod?.name:mod?.name);
    if(fin && !z){line('Reviewed grade','Awaiting review of this new or revised season contract.');line('Contract evidence',x.proof||x.state);line('Kalshi pick',x.k);line('Settled side',x.settle)}
    if(fin && z){line('Model grade',z.correct?'Correct':'Wrong');line('Kalshi pick',x.k);line('Kalshi grade',x.kc?'Correct':'Wrong');line('Settled side',x.settle);line('Decision source',z.branch);line('Contract evidence',x.proof||x.state);line('Snapshot',x.snap?when(x.snap):null);}
    if(!fin&&Array.isArray(x.issueHistory)){for(const old of x.issueHistory){line('Previously issued',old.pick+' · '+when(old.issue)+(old.q?' · quoted '+when(old.q):''));}}
    if(!fin){line(cond?.tie&&!current?'Probability per team':'Selected-side probability',current&&x.prob!=null?pct(x.prob):cond?.prob!=null?pct(cond.prob):null);line('Decision source',current?x.branch:cond?.branch);line('Data through',x.inputThrough?when(x.inputThrough):null);line('Model inputs',x.inputDetail);line('Priced pick issued',current?when(x.issue):null);line('Conditional forecast issued',!current&&cond?.issued?when(cond.issued):null);line('Earlier quote used conditionally',cond?.quote?when(cond.quote):null);if(!current)line('Missing input',x.gap||cond?.reason||(!g.h?'Official matchup has unassigned participants.':g.events?.some(Boolean)?'No eligible paired subscription quote in the latest issue for this fixture.':'No event in the checked Kalshi season calendars.'));if(!current&&x.pick){line('Earlier issued pick',x.pick);line('Earlier model',x.legacyModel||'Previous registered board');line('Earlier issue time',x.issue?when(x.issue):null)}line('Kalshi pick',x.k);line('Opposing sides',x.yes&&x.no?x.yes+' / '+x.no:null);line('Gross payouts',x.yesGross&&x.noGross?x.yesGross.toFixed(2)+'× / '+x.noGross.toFixed(2)+'×':null);}
    line('Quote time',x.q?when(x.q):null);line('Contract',x.tick);
    return '<article class="evidence reviewedEvidence"><div class="caps">'+marketLabels[m]+'</div><h3>'+e(direction||(cond?.tie?'50% / 50%':'Awaiting input'))+'</h3>'+pill(fin?'Validation replay':current?'Reviewed issue':cond?.pick?'Conditional forecast':'Missing input',fin||(!current&&!cond?.pick)?'':'positive')+'<dl>'+pairs.join('')+'</dl>'+link(rankLink(m),'Compare '+m+' models')+'</article>';
  }).join('');
  return link('#games?week='+g.week,'Week of '+dayName(g.week,true))+pageHead(fin?'Final · '+g.date:'Scheduled · '+g.date,(g.a||'Team TBD')+' at '+(g.h||'Team TBD'),when(g.tip,false)+' tip · NBA '+g.id)+'<section class="detailLead"><article class="scoreCard"><div class="cardTime">'+e(headline)+'</div>'+teamLines+'</article><div class="detailInfo"><p>'+e(g.listing)+' · '+fmt(g.contracts)+' archived individual contracts.</p>'+
    (!fin&&!p?'<p>'+e(g.reviewedScore?.reason||'The reviewed models select market sides. A team-score projection requires numerical estimates of both margin and total from those models.')+'</p>':'')+
    (!fin&&g.reviewedScore?.margin!=null?'<p><b>Spread model margin</b> '+e(compact(g.h))+' '+(g.reviewedScore.margin>=0?'+':'')+e(g.reviewedScore.margin.toFixed(1))+' points.'+(g.reviewedScore.spreadA!=null&&g.reviewedScore.spreadH!=null?' Its scoring component projects '+e(g.reviewedScore.spreadA.toFixed(1)+' – '+g.reviewedScore.spreadH.toFixed(1))+' in away–home order.':'')+'</p>':'')+(!fin&&g.reviewedScore?.total!=null?'<p><b>Totals model projection</b> '+e(g.reviewedScore.total.toFixed(1))+' combined points.</p>':'')+(!fin&&g.reviewedScore?.total==null&&g.reviewedScore?.totalDetail?'<p class="fine">'+e(g.reviewedScore.totalDetail)+'</p>':'')+(!fin&&g.reviewedScore?.winnerA!=null&&g.reviewedScore?.winnerH!=null?'<p class="fine">Winner-model score estimate · '+e(g.reviewedScore.winnerA.toFixed(1)+' – '+g.reviewedScore.winnerH.toFixed(1))+' · '+e(when(g.reviewedScore.issued))+'</p>':'')+(g.finalTime?'<p>'+e(g.finalTime.evidence)+' · '+e(when(g.finalTime.clock))+' · '+link('https://www.nba.com/game/'+g.id,'NBA game record')+'</p>':'')+
    (legacy?'<details><summary>Earlier score forecast</summary><p>'+e(compact(g.a)+' '+Number(legacy.a).toFixed(1)+' · '+compact(g.h)+' '+Number(legacy.h).toFixed(1))+'</p><p>'+e(legacy.mode==='chronological_archive_reconstruction'?'Reconstructed using archived inputs through '+when(legacy.input):'Earlier projection issued '+when(legacy.t))+'.</p></details>':'')+'</div></section><div class="sectionHead"><div><h2>'+ (fin?'Matched market grades':'Market projections')+'</h2><p>'+e(fin?'Both the model and Kalshi were graded on the same pregame contract and settlement.':'Quote and issue clocks are displayed in Pacific time.')+'</p></div></div><div class="evidenceGrid">'+panels+'</div>'+rankFixture(g)+'<div class="sourceMeta">Historical cutoff · '+e(when(g.cut))+' · '+link(dated+'all-games-and-results.csv','Complete game ledger')+'</div>';
}
function headToHead(market, models) {
  if(models.length<2)return '';
  return '<section class="panel heads"><h2>Head-to-head comparison</h2><div class="controls">'+
    select('headA','First model',models.map(r=>[String(r.display_order),r.name]),String(models[0].display_order))+
    select('headB','Second model',models.map(r=>[String(r.display_order),r.name]),String(models[1].display_order))+
    select('headWeek','Game window',[['all','Full season'],...weekOpts().filter(([w])=>finals().some(g=>g.week===w))],'all')+
    '</div><div id="headResult" aria-live="polite"></div></section>';
}
function mountModelComparison(query){
  const m=markets.includes(query.get('market'))?query.get('market'):'winner',models=reviewModels(m);
  const a=document.getElementById('headA'), b=document.getElementById('headB'),wk=document.getElementById('headWeek');
  if(!a||!b||!wk)return;
  const renderPairs=()=>{
    const left=models.find(r=>r.display_order===+a.value),right=models.find(r=>r.display_order===+b.value);
    if(!left||!right)return;
    const c={both:0,first:0,second:0,wrong:0,k:0,n:0},diff=[];
    for(const g of finals()){
      if(wk.value!=='all'&&g.week!==wk.value)continue;
      const votes=g.rankGrades?.[m];if(!votes)continue;
      const lg=votes[left.display_order-1],rg=votes[right.display_order-1];
      if(!['0','1'].includes(lg)||!['0','1'].includes(rg))continue;
      if(lg!==rg)diff.push([g,lg==='1'?'First only':'Second only']);
      c.n++;c.k+=g.m[m].kc;if(lg==='1'&&rg==='1')c.both++;else if(lg==='1')c.first++;else if(rg==='1')c.second++;else c.wrong++;
    }
    const cells=[['Matched games',c.n],['Both correct',c.both],['Only first correct',c.first],['Only second correct',c.second],['Both wrong',c.wrong]];
    document.getElementById('headResult').innerHTML='<div class="pairCounts">'+cells.map(([label,n])=>'<div><strong>'+n+'</strong><span>'+label+'</span></div>').join('')+'</div><p class="fine">'+e(left.name)+' · '+value(c.both+c.first,c.n)+'<br>'+e(right.name)+' · '+value(c.both+c.second,c.n)+'<br>Kalshi · '+value(c.k,c.n)+'</p>'+(diff.length?'<details><summary>View '+diff.length+' games where the picks differed</summary>'+table(['Date','Game','Correct decision'],diff.map(([g,label])=>[e(dayName(g.date)),link('#game/'+g.id,compact(g.a)+' at '+compact(g.h)),label]))+'</details>':'<p class="fine">Both models chose the same side in every matched game in this window.</p>');
  };
  for(const control of [a,b,wk])control.onchange=renderPairs;
  renderPairs();
}
function prospectivePanel() {
  const status=data.reviewStatus;
  const stats=status?.prospective_latest_pregame;
  if(!stats)return '';
  const details=markets.map(m=>{
    const row=stats[m]||{}, n=row.graded_on_same_season_contract||0, k=row.same_contract_issued_by_cutoff||0;
    return [marketLabels[m],(row.correct_on_same_season_contract||0)+' / '+n,(row.kalshi_correct_on_same_season_contract||0)+' / '+n,(row.correct_by_cutoff||0)+' / '+k];
  });
  return '<section class="panel"><h2>Pregame issues from the reviewed policies</h2><p>Each settled pick needs a recorded issue time and the same contract as the validation board. The last column also requires the issue and its saved record by T−15.</p>'+
    table(['Market','Reviewed correct / graded','Kalshi correct / graded','Reviewed by T−15'],details)+(status.current_additions_or_revisions?.length?'<p>'+e(status.current_additions_or_revisions.length)+' new or revised fixture-markets fall outside the dated ranking. '+link(base+'owner-runs/current-season.json','Current owner return')+'</p>':'')+'</section>';
}
function rankFixture(g){
  if(g.s!=='final'||!g.rankGrades)return '';
  return '<details class="panel rankedFixture"><summary>All top-five model picks for this game</summary>'+markets.map(m=>{
    const v=g.m[m],bits=g.rankGrades[m]||'';
    const alt=v.settle===v.yes?v.no:v.settle===v.no?v.yes:null;
    const rows=reviewModels(m).slice(0,5).map(r=>{
      const bit=bits[r.display_order-1];
      return [e(r.rank),e(r.name),e(bit==='1'?v.settle:alt||'—'),bit==='1'?'Correct':bit==='0'?'Wrong':'Ungraded'];
    });
    return '<h3>'+marketLabels[m]+'</h3>'+table(['Rank','Model','Selected side','Grade'],rows);
  }).join('')+'</details>';
}

'use strict';

const clockOptions = [
  ['T5D', '5 days'], ['T1D', '1 day'], ['T1H', '1 hour'],
  ['T15N', 'Just before 15 min'], ['T15E', 'Exact 15 min'],
  ['T15P', 'Proven exact lines'], ['season', 'Full-season leaders']
];
const clockCopy = {
  T5D:'Latest archived Kalshi subscription snapshot at or before five days before the scheduled tip.',
  T1D:'Latest archived Kalshi subscription snapshot at or before one day before the scheduled tip.',
  T1H:'Latest archived Kalshi subscription snapshot at or before one hour before the scheduled tip.',
  T15N:'Closest archived subscription snapshot strictly before the 15-minute cutoff. Its snapshot preceded the cutoff by 4 minutes 23–24 seconds on the graded games.',
  T15E:'Native paired asks verified at exactly 15 minutes before the scheduled tip. The selected spread and total had the highest smaller gross payout among observed pairs.',
  T15P:'Exact 15-minute prices with enough evidence to establish the best-paying weaker side across the entire market. Winners use the verified team-winner pair.'
};
function clockLink(clock, market) {
  return '#models?clock='+encodeURIComponent(clock)+'&market='+encodeURIComponent(market);
}
function clockChooser(current, market) {
  return '<div class="clockTabs" aria-label="Forecast cutoff">'+clockOptions.map(([key, label]) =>
    '<a href="'+e(clockLink(key,market))+'"'+(key===current?' aria-current="page"':'')+'>'+e(label)+'</a>'
  ).join('')+'</div>';
}
function clockMarketLinks(id, current) {
  return '<div class="marketNav" aria-label="Select market">'+markets.map(m =>
    '<a href="'+e(clockLink(id,m))+'"'+(m===current?' aria-current="page"':'')+'>'+e(cap(m))+'</a>'
  ).join('')+'</div>';
}
function clockGuide() {
  return '<div class="sectionHead"><div><h2>Forecast accuracy by cutoff</h2><p>Compare the five leading methods at each decision time on matched Kalshi contracts.</p></div></div>'+
    '<div class="clockShortcuts">'+clockOptions.slice(0,5).map(([k,v])=>
      '<a href="'+e(clockLink(k,'winner'))+'"><b>'+e(v)+'</b><span>Winner · spread · total</span></a>'
    ).join('')+'</div>';
}
function clockModels(query) {
  const m=markets.includes(query.get('market'))?query.get('market'):'winner';
  const id=clockOptions.some(([k])=>k===query.get('clock'))?query.get('clock'):'T15E';
  if(id==='season'){
    return modelComparison(query).replace('<div class="marketNav"',clockChooser('season',m)+'<div class="marketNav"');
  }
  const panel=data.clockReview?.horizons?.find(x=>x.id===id), card=panel?.markets?.[m];
  const header=pageHead('NBA · 2026–27 validation','Model leaderboard',clockCopy[id]);
  const nav=clockChooser(id,m)+clockMarketLinks(id,m);
  if(!card)return header+nav+'<section class="panel"><h2>Awaiting the cutoff replay</h2><p>The season ledger is available. This cutoff needs its own paired prices and dated predictions before a ranking can be published.</p></section>';
  const distinct=query.get('ballots')==='distinct'&&Array.isArray(card.distinct_top_five);
  const ranks=(distinct?card.distinct_top_five:card.top_five)||[];
  const count=Number(card.completed),n=Number(card.graded), missing=count-n;
  const control=ranks.length?Number(ranks[0].kalshi_correct):null;
  const summary='<div class="clockStats">'+[
    ['Graded',fmt(n)+' / '+fmt(count)],['Missing',fmt(missing)],['Kalshi correct',control==null?'—':fmt(control)+' / '+fmt(n)]
  ].map(([label,v])=>'<div><small>'+label+'</small><strong>'+e(v)+'</strong></div>').join('')+'</div>';
  const confidence=r=>Number.isFinite(r.wilson_low)&&Number.isFinite(r.wilson_high)?pct(r.wilson_low,1)+' – '+pct(r.wilson_high,1):wilson(r.correct,r.graded);
  const rows=ranks.map((r,i)=>{
    const delta=Number(r.correct)-Number(r.kalshi_correct);
    const glossary={};
    const details=['Exact recipe retained privately',r.feature_horizon_minutes?'Feature horizon '+r.feature_horizon_minutes+' minutes.':''].filter(Boolean);
    return '<article class="rankEntry"><div class="rankValue">'+e(r.rank??i+1)+'</div><div class="rankBody"><h3>'+e(r.name||r.model_id)+'</h3><div class="rankMeta">'+e(r.correct)+' / '+e(r.graded)+' correct · '+(delta>0?'+':'')+e(delta)+' versus Kalshi</div><div class="rankBar"><i style="width:'+Math.max(0,Math.min(100,100*r.correct/r.graded)).toFixed(2)+'%"></i></div><details'+(i===0?' open':'')+'><summary>Model record and uncertainty</summary>'+details.map(v=>'<p>'+e(v)+'</p>').join('')+'<p>95% Wilson interval '+e(confidence(r))+'. '+(r.direct==null?'':e(r.direct)+' direct model calls and '+e(r.fallback)+' fallback calls.')+'</p><code>'+e(r.model_id)+'</code></details></div><strong class="rankPct">'+percentage(r.correct,r.graded)+'</strong></article>';
  }).join('');
  const candidateCount=card.eligible_candidates??card.eligible_settings??card.candidate_count;
  const groups=panel.fixtureStatus?.[m]||{},missingList=Object.entries(groups);
  const indexes=Object.fromEntries(data.games.map(g=>[g.id,g]));
  const missingGames=missingList.map(([gid,reason])=>{
    const g=indexes[gid];return g?[e(dayName(g.date)),link('#game/'+gid,compact(g.a)+' at '+compact(g.h)),e(reason)]:[e(gid),'',e(reason)];
  });
  const stages=Object.entries(card.lifecycle||{}).filter(([k])=>!k.startsWith('Graded'));
  const lifecycle=stages.length?'<h3>Why games were missing</h3>'+table(['Market or schedule evidence','Games'],stages.map(([k,n])=>[e(k),e(n)]))+link('https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/research/2026-12-08-forecast-cutoffs/cutoff-market-lifecycle.csv.gz','Download contract opening times'):'';
  const common=card.common_three_market_score;
  const commonText=common?.graded?'<p>Across the '+fmt(common.graded)+' games with all three graded markets, this model scored '+e(common.correct)+' / '+e(common.graded)+' against Kalshi’s '+e(common.kalshi_correct)+' / '+e(common.graded)+'.</p>':'';
  const distinctLink=card.distinct_top_five?.length?'<p>'+link(clockLink(id,m)+(distinct?'':'&ballots=distinct'),distinct?'Show five highest-scoring recipes':'Compare five distinct sets of picks')+' · '+fmt(card.distinct_ballots)+' distinct ballots.</p>':'';
  const links=panel.sourceUrl?'<div class="links">'+link(panel.sourceUrl,'Download fixture evidence')+'</div>':'';
  return header+nav+summary+'<section class="rankList"><div class="rankListHead"><h2>'+e(cap(m))+' · '+e(clockOptions.find(x=>x[0]===id)[1])+'</h2><span>'+e(n)+' matched games'+(candidateCount!=null?' · '+fmt(candidateCount)+' eligible recipes':'')+'</span></div>'+
    (rows||'<div class="empty"><strong>No graded contracts for this market and cutoff.</strong><p>See the fixture list below for the missing inputs.</p></div>')+'</section>'+distinctLink+
    '<section class="panel"><h2>Evidence and coverage</h2><p>'+e(panel.asOf||data.clockReview?.asOf||'December 8, 2026')+' · Current-season results informed these rankings. Each candidate and Kalshi use identical games and contracts within this market and cutoff. Independent superiority has yet to be demonstrated.</p>'+
    commonText+lifecycle+(card.fifth_ties>1?'<p>'+fmt(card.fifth_ties)+' recipes share the fifth displayed score. Equal scores share a rank. The five shown use deterministic ordering.</p>':'')+
    (missingGames.length?'<details><summary>Inspect all '+e(missingGames.length)+' missing games</summary>'+table(['Date','Matchup','Missing input'],missingGames)+'</details>':'')+links+'</section>';
}
function eightDayView() {
  const start=data.day;const end=new Date(start+'T12:00:00Z');end.setUTCDate(end.getUTCDate()+7);const last=end.toISOString().slice(0,10);
  const list=data.games.filter(g=>g.date>=start&&g.date<=last);
  const outstanding=list.filter(g=>g.s!=='final');
  const fresh=outstanding.reduce((n,g)=>n+markets.filter(m=>isReviewedPick(g.m?.[m])).length,0);
  let sections='';
  for(let i=0;i<8;i++){
    const day=new Date(start+'T12:00:00Z');day.setUTCDate(day.getUTCDate()+i);
    const d=day.toISOString().slice(0,10);const onDay=list.filter(g=>g.date===d).sort((a,b)=>a.tip.localeCompare(b.tip));
    sections+='<div class="sectionHead"><h2>'+e(dayName(d))+'</h2><span>'+onDay.length+' '+(onDay.length===1?'fixture':'fixtures')+'</span></div>'+
      (onDay.length?'<div class="scoreGrid">'+onDay.map(fixtureCard).join('')+'</div>':'<p class="empty">No NBA fixture scheduled.</p>');
  }
  return pageHead('NBA · Pregame projections',dayName(start,true)+' – '+dayName(last,true),'Latest board issued '+when(data.board)+'. Open any game for the quote time, issue time, payout, model branch and missing inputs.')+
    '<div class="clockStats">'+[[list.length,'Fixtures'],[fresh,'Priced reviewed picks'],[outstanding.length*3-fresh,'Market slots awaiting an input']].map(([n,k])=>'<div><small>'+e(k)+'</small><strong>'+e(n)+'</strong></div>').join('')+'</div>'+sections;
}

function clockGamePanel(game) {
  if(!game||game.s!=='final')return '';
  const review=data.clockReview;
  if(!review?.horizons?.length)return '';
  const values=review.gameResults?.[game.id]||{};
  const rows=[];
  for(const p of review.horizons){
    const label=clockOptions.find(r=>r[0]===p.id)?.[1]||p.id;
    for(const m of markets){
      const x=values[p.id]?.[m],gap=p.fixtureStatus?.[m]?.[game.id];
      if(!x&&!gap)continue;
      rows.push([link(clockLink(p.id,m),label),cap(m),e(x?.[0]||gap||'Awaiting evidence'),e(x?.[1]||'—'),x?(x[2]?'Correct':'Wrong'):'Ungraded',x?e(when(x[3])):'—',x?e(when(x[4])):'—']);
    }
  }
  if(!rows.length)return '';
  return '<section class="panel"><h2>Decisions by forecast cutoff</h2><p>Each market uses its highest-ranked reviewed model for that cutoff. Click the cutoff to inspect the features and coverage.</p>'+table(['Cutoff','Market','Model pick or missing input','Kalshi','Grade','Quote','Snapshot'],rows)+'</section>';
}
