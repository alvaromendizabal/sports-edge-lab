(function () {
  'use strict';
  const input = window.FIXTURE_REVIEW;
  const gameNames = {ARI:'Arizona Cardinals',ATL:'Atlanta Falcons',BAL:'Baltimore Ravens',BUF:'Buffalo Bills',CAR:'Carolina Panthers',CHI:'Chicago Bears',CIN:'Cincinnati Bengals',CLE:'Cleveland Browns',DAL:'Dallas Cowboys',DEN:'Denver Broncos',DET:'Detroit Lions',GB:'Green Bay Packers',HOU:'Houston Texans',IND:'Indianapolis Colts',JAX:'Jacksonville Jaguars',KC:'Kansas City Chiefs',LA:'Los Angeles Rams',LAR:'Los Angeles Rams',LAC:'Los Angeles Chargers',LV:'Las Vegas Raiders',MIA:'Miami Dolphins',MIN:'Minnesota Vikings',NE:'New England Patriots',NO:'New Orleans Saints',NYG:'New York Giants',NYJ:'New York Jets',PHI:'Philadelphia Eagles',PIT:'Pittsburgh Steelers',SEA:'Seattle Seahawks',SF:'San Francisco 49ers',TB:'Tampa Bay Buccaneers',TEN:'Tennessee Titans',WAS:'Washington Commanders'};
  const find = id => document.getElementById(id);
  const name = text => ({winner:'Winner',spread:'Spread',total:'Total'})[text] || text;
  const esc = s => String(s || '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const rows = input.rows.map(r=>Object.fromEntries(input.columns.map((k,i)=>[k,input.words[r[i]]])));
  const index = new Map();
  rows.forEach(r=>{
    const key=[r.view,r.horizon,r.game_id].join('|');if(!index.has(key))index.set(key,[]);index.get(key).push(r);
  });
  const sports = new Map(input.sports.map(row=>{const x=Object.fromEntries(input.sportcols.map((k,i)=>[k,input.words[row[i]]]));return [[x.game_id,x.horizon,x.candidate].join('|'),x];}));
  const formatTime = s => {
    if(!s)return '—';
    return new Intl.DateTimeFormat('en-US',{month:'short',day:'numeric',hour:'numeric',minute:'2-digit',second:'2-digit',hour12:true,timeZone:'America/Los_Angeles'}).format(new Date(s))+' PT';
  };
  function delta(raw) {
    if(raw==='')return '';
    const n=Number(raw),v=Math.abs(n);
    if(v<1)return 'exactly on target';
    const days=Math.floor(v/86400), hours=Math.floor(v%86400/3600), mins=Math.floor(v%3600/60), secs=Math.floor(v%60);
    const dist=days?days+'d '+hours+'h':hours?hours+'h '+mins+'m':mins?mins+'m '+secs+'s':secs+'s';
    return dist+(n>0?' after target':' before target');
  }
  function marker(r) {
    if(r.status==='gap')return '<span class="cv-tag gap">No pair</span>';
    if(r.status==='tie')return '<span class="cv-tag">Tie · void</span>';
    return '<span class="cv-tag '+(Number(r.seconds_from_target)>0?'late':'ok')+'">'+(Number(r.seconds_from_target)>0?'Later':(Number(r.seconds_from_target)===0?'Exact':'By target'))+'</span>';
  }
  function detail(r) {
    const note = [...new Set([r.source,r.reason,r.menu_evidence].filter(Boolean))].join(' · ');
    const priceSource=r.price_source==='native bid/ask period-close'?'Archived native bid/ask close':r.price_source;
    return '<section class="cv-leg"><header><b>'+esc(name(r.market))+'</b>'+marker(r)+'</header>'+
      (r.status==='gap'?'<p>'+esc(r.reason || 'This archive contains no verified pair at or before the target.')+'</p><small>Target '+esc(formatTime(r.target_utc))+'</small>':
        '<dl><dt>Model</dt><dd>'+esc(r.model_pick || (r.status==='tie'?'No binary grade':'See policy decisions'))+'</dd><dt>Fixed control</dt><dd>'+esc(r.control_pick || '—')+'</dd><dt>Settled</dt><dd>'+esc(r.result || (r.status==='tie'?'Tied':'—'))+'</dd><dt>Model grade</dt><dd>'+esc(r.model_correct==='True'?'Correct':r.model_correct==='False'?'Miss':r.status==='tie'?'Ungraded':'—')+'</dd></dl><small>'+esc(r.contract_design==='Two team YES offers'||r.view.startsWith('teams')?'Team YES offers':'YES / NO')+' · '+esc(r.yes_label)+(r.gross_yes?' '+esc(r.gross_yes)+'×':'')+' / '+esc(r.no_label)+(r.gross_no?' '+esc(r.gross_no)+'×':'')+'</small>'+(priceSource?'<small>Price source · '+esc(priceSource)+'</small>':'')+(r.bookmaker_update_utc?'<small>Market update / native close '+esc(formatTime(r.bookmaker_update_utc))+'</small>':'')+'<small>Target '+esc(formatTime(r.target_utc))+'</small><small>Quote '+esc(formatTime(r.quote_utc))+' · '+esc(delta(r.seconds_from_target))+'</small><small class="cv-ticker">'+esc(r.ticker)+'</small>'+(r.model?'<small>Model setting · '+esc(r.model)+'</small>':'')+(r.original_issue_utc?'<small>Original source-side issue '+esc(formatTime(r.original_issue_utc))+'</small>':'')+(r.purchased_ticker?'<small>Purchased '+esc(r.purchased_side)+' on '+esc(r.purchased_ticker)+'</small><small>Control '+esc(r.control_purchase_side)+' on '+esc(r.control_ticker)+'</small>':'')+(note?'<p>'+esc(note)+'</p>':''))+'</section>';
  }
  function render() {
    const mode=find('cv-view').value, horizon=find('cv-time'),status=find('cv-status').value;
    [...horizon.options].forEach(o=>{o.disabled=['closest','ontime','teamsclosest','teamsontime'].includes(mode)&&o.value==='exact'||mode==='teams'&&['exact','15m'].includes(o.value);});
    if(horizon.selectedOptions[0].disabled)horizon.value=mode==='teams'?'1h':'15m';
    const chosen=horizon.value, query=find('cv-search').value.toLowerCase().trim(),week=find('cv-week').value;
    find('cv-explain').textContent=mode==='teamsontime'?'Two independent team YES purchases. Use by-deadline matched offers first; if unavailable, use the earliest later two-team pair that still precedes kickoff.':mode==='teamsclosest'?'Two independent team YES purchases, observed together on the closest eligible snapshot before kickoff. Signed offsets label dates after the nominal target.':mode==='ontime'?'Uses the latest qualifying purchase pair at or before the target. Where that was unavailable, the earliest verified later pregame pair fills the gap. Later calls use their actual decision time.':mode==='closest'?'Closest documented native pair before kickoff. A later quote uses information available at its actual time. The signed distance shows how long after or before the requested cutoff it was.':
        mode==='teams'?'Straight-up winner comparison from two separately purchased team YES contracts. Each game needs a verified price for both teams at the same snapshot.':
        chosen==='exact'?'Exact T−15 requires a verified native pair at the scheduled target. A complete-menu certificate also checks every eligible alternative.':
        'The quote and historical model inputs must have been available by this cutoff. An absent native pair stays visible as a gap.';
    const markets=mode.startsWith('teams')?['winner']:['winner','spread','total'];
    const counts=Object.fromEntries(markets.map(k=>[k,[0,0,0,0]]));let matching=0,seasonGames=0;
    const cards=[];
    for(const g of input.games){
      if(week && String(g[1])!==week)continue;
      if(query && ![g[0],g[2],g[3],gameNames[g[2]],gameNames[g[3]]].join(' ').toLowerCase().includes(query))continue;
      const legs=index.get([mode,chosen,g[0]].join('|'))||[];seasonGames++;
      if(!legs.length)continue;
      for(const r of legs){let c=counts[r.market];if(!c)continue;c[0]+=r.status!=='gap';c[1]+=r.status==='paired';c[2]+=r.status==='tie';c[3]+=r.status!=='gap'&&Number(r.seconds_from_target)>0;}
      if(status==='missing'&&legs.every(r=>r.status!=='gap') ||status==='late'&&legs.every(r=>!(Number(r.seconds_from_target)>0))||status==='tie'&&legs.every(r=>r.status!=='tie'))continue;
      matching++;
      const sport=find('cv-sport')?.value, timeKey=({'15m':'T-15m',exact:'T-15m','1h':'T-1h','1d':'T-1d','5d':'T-5d'})[chosen], sr=sports.get([g[0],timeKey,sport].join('|'));
      const overlay=sr?'<aside class="cv-pricefree"><b>Price-free projection · '+esc(sr.candidate)+'</b><span>Winner '+esc(sr.winner_pick)+' · '+esc(g[2])+' '+(sr.away_points?Number(sr.away_points).toFixed(1):'—')+' / '+esc(g[3])+' '+(sr.home_points?Number(sr.home_points).toFixed(1):'—')+'</span><small>'+esc(sr.clock_role)+' · Latest source '+esc(formatTime(sr.latest_source_utc))+'</small></aside>':'';
      cards.push('<details class="cv-game"><summary><span class="cv-week">WK '+esc(g[1])+'</span><span class="cv-teams">'+esc(g[2])+' <small>at</small> '+esc(g[3])+'<small>'+esc(g[4])+'–'+esc(g[5])+' final</small></span><span class="cv-markets">'+legs.map(r=>'<span>'+esc(name(r.market))+' '+marker(r)+'</span>').join('')+'</span></summary><div class="cv-legs">'+legs.map(detail).join('')+'</div>'+overlay+'</details>');
    }
    const rule={ontime:'ontime-first',strict:'strict',closest:'nearest'}[mode], timeKey={'5d':'T-5d','1d':'T-1d','1h':'T-1h','15m':'T-15m'}[chosen];
    const purchased=(input.ticket_census||[]).find(r=>r.rule===rule&&r.horizon===timeKey);
    const tip=find('cv-tickets');tip.hidden=!purchased;
    if(purchased)tip.innerHTML='<b>Winner tickets · '+esc(purchased.priced)+' of '+esc(purchased.fixtures)+' fixtures priced</b><p>'+esc(purchased.two_team)+' paired team YES markets and '+esc(purchased.native)+' single-ticker YES/NO markets. '+esc(purchased.on_time)+' on time, '+esc(purchased.later_pregame)+' later before kickoff, '+esc(purchased.unpriced)+' unavailable. '+esc(purchased.ties)+' tied result.</p><a href="model-review.html?horizon='+esc(timeKey)+'">Compare the top five across all three markets</a>';
    const rankRows=input.ranks.filter(r=>r[0]===mode&&r[1]===chosen);
    const byMarket=markets.map(m=>{const subset=rankRows.filter(r=>r[2]===m).sort((a,b)=>a[3]-b[3]);if(!subset.length)return '<h3>'+name(m)+'</h3><p>No historically graded contracts under these horizon and purchase rules.</p>';return '<h3>'+name(m)+'</h3><div class="table-wrap"><table><thead><tr><th>Rank &amp; model</th><th>Correct / graded</th><th>Matched control</th><th>Direct / fallback</th></tr></thead><tbody>'+subset.map(r=>'<tr><td><b>'+r[3]+'. '+esc(r[4])+'</b><details><summary>Features and eligibility</summary><p>'+esc(r[10])+'</p><small>Independently graded issued calls · '+esc(r[11])+'</small></details></td><td>'+esc(r[5])+'/'+esc(r[6])+' · '+(100*Number(r[5])/Number(r[6])).toFixed(1)+'%</td><td>'+esc(r[7])+'/'+esc(r[6])+'</td><td>'+esc(r[8])+' / '+esc(r[9])+'</td></tr>').join('')+'</tbody></table></div>';}).join('');
    const locked=input.weekly.filter(r=>r[0]===mode && r[1]===chosen && Number(r[4])>0);
    const lockedTable=locked.length?'<h3>Earlier-settled weekly selection</h3><p>Each week chooses using earlier settled contracts. Correct / graded, followed by the fixed control.</p><div class="table-wrap"><table><thead><tr><th>Market</th><th>Weekly policy</th><th>Fixed control</th></tr></thead><tbody>'+locked.map(r=>'<tr><td>'+esc(name(r[2]))+'</td><td>'+esc(r[3])+'/'+esc(r[4])+'</td><td>'+esc(r[5])+'/'+esc(r[4])+'</td></tr>').join('')+'</tbody></table></div>':'';
    find('cv-ranks').innerHTML='<details class="cv-rank"><summary>Top model records for this view</summary><p>Season-wide validation, ranked after the games. The fixed control uses the shorter payout on each identical pair. Distinct ballots can tie. Use the earlier-settled weekly scorecard to follow the locked policy.</p>'+byMarket+lockedTable+'</details>';
    find('cv-results').innerHTML=cards.join('')||'<p class="block">No fixtures match these filters.</p>';
    find('cv-count').textContent=matching+' / '+seasonGames+' games';
    find('cv-totals').innerHTML=markets.map(m=>{
      const [paired,graded,ties,later]=counts[m], best=rankRows.find(r=>r[2]===m&&r[3]===1);
      const comparison=best?'<div class="cv-leading"><small>Season leader</small><b>'+esc(best[5])+'/'+esc(best[6])+' · '+(100*Number(best[5])/Number(best[6])).toFixed(1)+'%</b><small>'+esc(best[4])+'</small><small>Direct '+esc(best[8])+' · Fallback '+esc(best[9])+'</small><small>Fixed control '+esc(best[7])+'/'+esc(best[6])+'</small></div>':'<div class="cv-leading"><small>Season leader</small><b>Ungraded</b></div>';
      return '<article><span>'+name(m)+'</span><strong>'+paired+' / '+seasonGames+' <small>paired</small></strong><p>'+graded+' binary grades'+(ties?' · '+ties+' tie':'')+(['closest','ontime','teamsclosest','teamsontime'].includes(mode)?' · '+(paired-later)+' on time · '+later+' later':'')+'</p>'+comparison+'</article>';
    }).join('');
  }
  ['cv-time','cv-view','cv-week','cv-status'].forEach(id=>find(id).addEventListener('change',render));find('cv-sport')?.addEventListener('change',render);find('cv-search').addEventListener('input',render);render();
}());
