/* NCAA public display only. Reads already published snapshots; no model,
 * provider, order, settlement, champion-selection or source-clock mutation. */
(function(root,factory){'use strict';const api=factory(root.NCAAJmacPresentation);
  if(typeof module==='object'&&module.exports)module.exports=api;root.NCAAOwnerBoards=api;
  if(typeof document!=='undefined'&&document.body?.dataset.ncaaOwner)api.start(document.body.dataset.ncaaOwner);
})(typeof globalThis==='object'?globalThis:this,function(P){
  'use strict';
  const OWNERS=new Set(['ncaam','ncaaw']),SIDES=new Set(['YES','NO']);
  const finite=x=>typeof x==='number'&&Number.isFinite(x),prob=x=>finite(x)&&x>=0&&x<=1;
  const esc=x=>String(x??'Unavailable').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const pct=x=>prob(x)?(100*x).toFixed(1)+'%':'Unavailable',num=x=>finite(x)?x.toFixed(2):'Unavailable';
  const op=x=>({'>' : 'gt','>=':'ge','<':'lt','<=':'le',gt:'gt',ge:'ge',lt:'lt',le:'le'})[x];
  const ownerName=x=>x==='ncaam'?'NCAA men':'NCAA women';
  function requireOwner(owner){if(!OWNERS.has(owner))throw Error('An exact NCAA men or women owner is required');return owner;}
  function qualificationLabel(q){return q?.status==='PASS'?'Runtime qualified':'Qualification evidence pending';}
  function validateStatus(status,owner){
    requireOwner(owner);
    if(status?.schema!=='sel.ncaa.separate_owner.execution_status.v1'||status.product!=='Spread & Totals')throw Error('Execution status schema does not match this board');
    if(!/^[0-9a-f]{64}$/.test(status.canonical_source_sha256||''))throw Error('Canonical source identity is missing');
    const row=status.owners?.[owner],q=row?.qualification;
    if(row?.owner!==owner||q?.source_sha256!==status.canonical_source_sha256)throw Error('Owner or source does not match qualification evidence');
    if(!['PENDING_FINAL_RECEIPT','PASS'].includes(q.status))throw Error('Unsupported qualification state');
    if(q.status==='PASS'&&(!/^[0-9a-f]{64}$/.test(q.receipt_sha256||'')||!Number.isFinite(Date.parse(q.qualified_at_utc||''))||q.interruption_recovery_verified!==true||
      ![q.real_data_diagnostic_fits,q.calibrations,q.exact_reuses].every(x=>Number.isInteger(x)&&x>=0)||!finite(q.worker_cpu_seconds)||q.worker_cpu_seconds<0||
      !Number.isInteger(q.peak_scientific_workers)||q.peak_scientific_workers<1||q.three_minute_occupancy_gate!=='NOT_EXERCISED_SHORT_QUEUE'))throw Error('Qualification PASS requires its exact completed receipt');
    if(row.campaign?.main_runs!==0||row.campaign?.owner_scientific_fit_credit!==0||row.campaign?.status!=='AWAITING_OWNER_LAUNCH'||row.forecasts?.new_forecasts!==0)throw Error('A newer owner campaign needs a new publication contract');
    return row;
  }
  function scopedPayload(payload,owner){
    requireOwner(owner);
    if(payload?.schema!=='sel.ncaa.r58.all_game_cards.v1'||payload.product!=='Spread & Totals'||!Array.isArray(payload.games))throw Error('Verified saved NCAA game payload unavailable');
    const seen=new Set();
    for(const game of payload.games){
      if(!OWNERS.has(game.league)||game.event_id==null)throw Error('Saved game has an unsupported owner or missing identity');
      const key=game.league+':'+game.event_id;if(seen.has(key))throw Error('Duplicate owner/game identity in the saved board');seen.add(key);
    }
    return {...payload,games:payload.games.filter(g=>g.league===owner),coverage:(payload.coverage||[]).filter(c=>c.league===owner),rankings:{[owner]:payload.rankings?.[owner]||{spread:[],total:[],net_return:[]}}};
  }
  function contractAudit(game){
    const rows=[...(game.kalshi_positions||[])];
    for(const p of [game.preferred_spread,game.preferred_total])if(p&&!rows.includes(p))rows.push(p);
    const bad=new Map(),flag=(p,why)=>bad.set(p,[...(bad.get(p)||[]),why]);
    for(const p of rows){
      if(!SIDES.has(p?.selected_side))flag(p,'Offered side must be YES or NO');
      if(!prob(p?.yes_probability)||!prob(p?.no_probability)||Math.abs(p.yes_probability+p.no_probability-1)>1e-9)flag(p,'YES/NO complement evidence is missing or inconsistent');
      if(!prob(p?.selected_side_probability)||Math.abs(p.selected_side_probability-(p.selected_side==='YES'?p.yes_probability:p.no_probability))>1e-9)flag(p,'Saved selected-side probability is inconsistent');
      if(prob(p?.selected_side_probability)&&p.selected_side_probability<.5)flag(p,'Saved most-probable choice has probability below one half');
      if(!op(p?.operator)||!finite(p?.strike)||!['margin','total'].includes(p?.target)||(p.target==='total'?p.coordinate!=='total':!['home_minus_away','away_minus_home'].includes(p.coordinate)))flag(p,'Exact threshold orientation is unavailable');
    }
    const context=p=>JSON.stringify([p.target,p.model_id,p.horizon_minutes,p.feature_cutoff,p.forecast_issued_at,p.contract_terms?.period,p.contract_terms?.includes_overtime,p.contract_terms?.settlement_scope_id]);
    for(let i=0;i<rows.length;i++)for(let j=i+1;j<rows.length;j++){
      const a=rows[i],b=rows[j];if(bad.has(a)||bad.has(b)||context(a)!==context(b))continue;
      const oa=op(a.operator),ob=op(b.operator);
      const greater=['gt','ge'].includes(oa),sameDirection=greater===['gt','ge'].includes(ob);
      if(a.coordinate===b.coordinate&&sameDirection){
        const low=a.strike<=b.strike?a:b,high=low===a?b:a;
        let invalid=low.strike<high.strike&&(greater?low.yes_probability+1e-9<high.yes_probability:low.yes_probability>high.yes_probability+1e-9);
        if(a.strike===b.strike){
          if(oa===ob)invalid=Math.abs(a.yes_probability-b.yes_probability)>1e-9;
          else{const inclusive=['ge','le'].includes(oa)?a:b,strict=inclusive===a?b:a;invalid=inclusive.yes_probability+1e-9<strict.yes_probability;}
        }
        if(invalid){
          flag(a,'Comparable saved strikes fail probability monotonicity');flag(b,'Comparable saved strikes fail probability monotonicity');
        }
      }
      const opposite=a.target==='margin'&&a.coordinate!==b.coordinate&&a.strike===-b.strike&&({gt:'ge',ge:'gt',lt:'le',le:'lt'})[oa]===ob;
      if(opposite&&Math.abs(a.yes_probability+b.yes_probability-1)>1e-9){flag(a,'Opposite margin orientations fail complement checks');flag(b,'Opposite margin orientations fail complement checks');}
    }
    return {issues:bad,position:p=>p&&!bad.has(p)?p:null};
  }
  function rowsFor(payload,owner,options={}){
    const view=scopedPayload(payload,owner),query=String(options.query||'').trim().toLowerCase();
    let rows=view.games.filter(g=>(!options.view||options.view==='all'||options.view==='week'&&g.this_week_pacific||options.view==='completed'&&g.completed)&&
      (!query||(g.home_team+' '+g.away_team+' '+g.event_id).toLowerCase().includes(query)));
    const value=g=>options.sort==='winner'?g.winner?.side_probability:contractAudit(g).position(g['preferred_'+options.sort])?.selected_side_probability;
    rows.sort((a,b)=>options.sort&&options.sort!=='time'?(prob(value(b))?value(b):-1)-(prob(value(a))?value(a):-1)||String(a.event_time||'9999').localeCompare(String(b.event_time||'9999')):String(a.event_time||'9999').localeCompare(String(b.event_time||'9999')));
    return rows;
  }
  function settlementLedger(payload,owner){
    const rows=new Map(),seen=new Set();
    for(const game of scopedPayload(payload,owner).games)for(const p of game.kalshi_positions||[]){
      const identity=JSON.stringify([game.event_id,p.contract_id,p.horizon_minutes]);if(seen.has(identity))continue;seen.add(identity);
      const recorded=String(p.status||'unavailable').toLowerCase();
      const normal=['resolved','settled'].includes(recorded)&&SIDES.has(p.selected_side)&&typeof p.selection_correct==='boolean';
      const state=normal?'normal resolved':recorded==='resolved'||recorded==='settled'?'unavailable resolved grading':recorded;
      const key=String(p.target)+'|'+state,row=rows.get(key)||{target:p.target,status:state,records:0,correct:0,settled:0};
      row.records++;if(normal){row.settled++;if(p.selection_correct===true)row.correct++;}rows.set(key,row);
    }
    return [...rows.values()].sort((a,b)=>String(a.target).localeCompare(String(b.target))||a.status.localeCompare(b.status));
  }
  function savedProbabilityBoard(payload,owner,target,query=''){
    const scoped=scopedPayload(payload,owner),games=new Map(scoped.games.map(g=>[String(g.event_id),g])),rows=[],seen=new Set();let unsupported=0;
    for(const saved of scoped.rankings?.[owner]?.[target]||[]){
      const game=games.get(String(saved.event_id)),p=game?.['preferred_'+target],safe=game&&contractAudit(game).position(p);
      if(game&&query&&!(game.home_team+' '+game.away_team+' '+game.event_id).toLowerCase().includes(query.toLowerCase()))continue;
      const key=String(saved.event_id)+':'+saved.contract_id;
      if(!game||!game.this_week_pacific||P.gameState(game,payload).code!=='UPCOMING_AT_REVIEW'||!safe||p.primary_strike!==true||
        p.contract_id!==saved.contract_id||p.selected_side!==saved.side||!prob(saved.probability)||Math.abs(saved.probability-p.selected_side_probability)>1e-9||
        !Number.isInteger(saved.rank)||saved.rank<1||seen.has(key)){unsupported++;continue;}
      seen.add(key);rows.push({saved,game,position:p});
    }
    rows.sort((a,b)=>a.saved.rank-b.saved.rank);return {rows,unsupported};
  }
  function positionHtml(p,title,audit){
    if(p&&audit.issues.has(p))return '<div class="contract"><span class="label">'+esc(title)+'</span><strong class="missing">Unavailable</strong><p>'+esc(p.proposition)+'</p><div class="missing">'+esc(audit.issues.get(p).join('; '))+'</div></div>';
    return P.positionHtml(p,title);
  }
  function forecastDetails(g){return '<details><summary>Saved model identity, horizon and source clocks</summary>'+([...(g.predictions||[]),...(g.final_pretest_research_forecasts||[])].map(p=>
    '<p class="fine"><strong>'+esc(p.target)+' · '+esc(P.label(p.qualification_status))+'</strong><br>Model '+esc(p.model_id)+'<br>Source '+esc(p.source)+' · '+esc(p.source_observed_at)+
    '<br>Forecast as of '+esc(p.forecast_asof)+' · feature cutoff '+esc(p.feature_snapshot_cutoff_time)+'<br>Saved horizon '+esc(p.horizon_minutes)+' minutes · '+esc(P.label(p.historical_prediction_role))+'</p>').join('')||'<p class="missing">Qualified model, forecast issue and horizon inputs are unavailable.</p>')+'</details>';}
  function cardHtml(g,payload,owner){
    if(g.league!==requireOwner(owner))throw Error('Cross-owner card rejected');
    const audit=contractAudit(g),state=P.gameState(g,payload),w=g.winner;
    const win=w&&prob(w.side_probability)?esc(w.team)+' · '+pct(w.side_probability):'Unavailable';
    const alternatives=g.kalshi_positions||[],missing=[...(g.missing_inputs||[])];
    if(audit.issues.size)missing.push('Saved contract probabilities failed presentation checks; affected positions are unavailable.');
    return '<article class="card"><div class="meta">'+esc(P.eventTime(g.event_time_pacific))+' · '+esc(ownerName(owner))+'</div><h3>'+esc(g.away_team)+' at '+esc(g.home_team)+'</h3><span class="badge">'+esc(state.label)+'</span><p class="fine">'+esc(state.detail)+' · '+esc(P.evaluationLabel(g,payload))+'</p>'+P.observedResultHtml(g,payload)+
      '<div class="models"><div class="model winner"><span class="label">Predicted winner</span><div class="number">'+win+'</div><div class="fine">'+(w?.calibration_proven===true?'Saved calibrated probability':'Calibration evidence unavailable for this row')+'</div></div><div class="model"><span class="label">Expected home − away margin</span><div class="number">'+num(g.expected_home_minus_away_margin)+'</div><div class="fine">'+esc(g.margin_named_favorite||'Named favorite unavailable')+'</div></div><div class="model"><span class="label">Expected combined total</span><div class="number">'+num(g.expected_total)+'</div></div></div>'+forecastDetails(g)+
      positionHtml(g.preferred_spread,'Preferred spread',audit)+positionHtml(g.preferred_total,'Preferred total',audit)+
      '<details><summary>All observed contract alternatives ('+alternatives.length+')</summary>'+alternatives.map(p=>positionHtml(p,P.label(p.target)+' · '+P.forecastHorizon(p),audit)).join('')+'</details>'+
      '<p class="fine">Source observed '+esc(g.source_observed_at)+'<br>Winner model '+esc(w?.model_id)+'<br>Saved feature cutoff '+esc(w?.feature_cutoff)+'</p>'+
      (missing.length?'<details><summary>Missing or unavailable inputs</summary><p class="missing">'+esc(missing.join('; '))+'</p></details>':'')+
      '<div class="downloads"><button data-card="'+esc(g.event_id)+'" data-format="png">Download iPhone PNG</button><button data-card="'+esc(g.event_id)+'" data-format="svg">SVG</button></div></article>';
  }
  function gameSvg(g,payload,owner){
    if(g.league!==requireOwner(owner))throw Error('Cross-owner graphic rejected');
    if(contractAudit(g).issues.size)throw Error('Cannot export unchecked contract probabilities; game remains visible with its missing inputs');
    return P.cardSvg(g,payload);
  }
  function publicationLabel(origin){return origin==='https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site'?'Public board served':'Preview / source review';}
  function executionHtml(status,owner,origin=''){
    const row=validateStatus(status,owner),q=row.qualification;
    const diagnostic=q.status==='PASS'?q.real_data_diagnostic_fits+' diagnostic fits · '+q.calibrations+' calibrations · '+q.exact_reuses+' exact reuses':'Final native receipt not yet attached';
    return '<div><span class="label">Runtime qualification</span><strong class="'+(q.status==='PASS'?'success':'status')+'">'+qualificationLabel(q)+'</strong><span class="fine">'+esc(diagnostic)+'</span></div><div><span class="label">Owner research campaign</span><strong>Owner-run result pending</strong><span class="fine">0 main runs · 0 owner research fits at qualification</span></div><div><span class="label">Fresh game forecasts</span><strong>Pending the owner run</strong><span class="fine">Diagnostic fits do not issue game picks</span></div><div><span class="label">Publication</span><strong>'+publicationLabel(origin)+'</strong><span class="fine">Deployment receipt recorded separately</span></div>';
  }
  function currentSourcesHtml(status,owner){
    const row=validateStatus(status,owner),c=row.current_sources,q=row.qualification;
    if(c?.status==='QUALIFICATION_IN_PROGRESS')return '<p class="status">Current-source diagnostic receipt pending.</p>';
    if(c?.status!=='PARTIAL_CURRENT_SOURCE_QUALIFICATION_WITH_EXPLICIT_GAPS'||c?.source_sha256!==status.canonical_source_sha256||!c.readback_verified||!/^([0-9a-f]{64})$/.test(c.receipt_sha256||'')||
      ![c.sampled_games,c.feature_rows,c.missing_feature_placeholders].every(x=>Number.isInteger(x)&&x>=0)||c.feature_rows+c.missing_feature_placeholders!==c.sampled_games||
      c.eligible_current_optimizer_rows!==0||!Array.isArray(c.fatal_parser_or_integrity_failures)||c.fatal_parser_or_integrity_failures.length||
      !['NO_REVIEWED_KALSHI_CONTRACT_FOR_SAMPLED_GAMES','NO_CURRENT_AVAILABILITY_OBSERVATIONS_UNKNOWN_NOT_HEALTHY'].every(x=>c.bounded_sample_gaps?.includes(x))||
      !['availability','current_feature_preparation','kalshi_polymarket','scoreboards_summary_official','verified_historical_frame'].every(x=>c.executed_paths?.includes(x))||
      c.complete_source_coverage_claimed!==false||c.saved_public_game_payload_updated!==false||c.new_forecasts!==0)throw Error('Bounded source-diagnostic evidence is inconsistent');
    return '<h2>Current-source diagnostic sample</h2><p>'+c.sampled_games+' sampled games · '+c.feature_rows+' feature rows · '+c.missing_feature_placeholders+' missing-feature placeholders retained.</p>'+
      '<p class="missing">The bounded sample had no reviewed Kalshi contracts and no contemporaneous availability observations. Availability remains unknown. This is partial source qualification, not complete game coverage.</p>'+
      '<p class="fine">All five recorded source paths executed without parser or integrity errors. Diagnostic feature rows did not become current-season optimizer rows or new forecasts.</p>'+
      '<details><summary>Native diagnostic evidence</summary><dl><dt>Receipt verified</dt><dd>'+esc(P.pacificClock(status.evidence_verified_at_utc))+'</dd><dt>Scientific worker CPU</dt><dd>'+q.worker_cpu_seconds.toFixed(6)+' seconds · peak '+q.peak_scientific_workers+' workers</dd><dt>Recovery</dt><dd>Interruption and exact-checkpoint recovery verified.</dd><dt>Occupancy</dt><dd>Short diagnostic queue. The full three-minute occupancy gate was not exercised.</dd><dt>Qualification receipt</dt><dd>'+esc(q.receipt_sha256)+'</dd><dt>Source diagnostic receipt</dt><dd>'+esc(c.receipt_sha256)+'</dd></dl></details>';
  }
  async function verifiedPayload(response,expected){
    if(!response.ok)throw Error('Saved game file is unavailable (HTTP '+response.status+')');
    const bytes=await response.arrayBuffer();if(bytes.byteLength!==expected.bytes)throw Error('Saved game file size differs from the pinned snapshot');
    const digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),b=>b.toString(16).padStart(2,'0')).join('');
    if(digest!==expected.sha256)throw Error('Saved game file hash differs from the pinned snapshot');
    return JSON.parse(new TextDecoder().decode(bytes));
  }
  function download(g,payload,owner,format){
    const svg=gameSvg(g,payload,owner),name=owner+'-'+String(g.event_id).replace(/[^a-z0-9_-]/gi,'-');
    function save(blob,suffix){const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name+suffix;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
    if(format==='svg')return save(new Blob([svg],{type:'image/svg+xml'}),'.svg');
    const img=new Image();img.onload=()=>{const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=1920;canvas.getContext('2d').drawImage(img,0,0);canvas.toBlob(blob=>blob&&save(blob,'.png'),'image/png');};
    img.onerror=()=>{document.getElementById('download-status').textContent='PNG rendering failed. The SVG download remains available.';};img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
  }
  async function start(owner){
    const $=id=>document.getElementById(id);let payload,status,page=0,mode='probability';const pageSize=18;
    try{
      if(!P)throw Error('Saved presentation asset unavailable');
      const r=await fetch('owner_execution_status.json',{cache:'no-store'});if(!r.ok)throw Error('Execution status file unavailable');status=await r.json();validateStatus(status,owner);
      $('execution').innerHTML=executionHtml(status,owner,globalThis.location?.origin||'');$('source-cutoff').textContent=P.pacificClock(status.saved_board.capture_completed_at);
      $('source-hash').textContent=status.saved_board.sha256;$('canonical-source').textContent=status.canonical_source_sha256;
      $('qualification-evidence').textContent=status.owners[owner].qualification.receipt_sha256||'Final receipt pending';
      $('current-source-diagnostic').innerHTML=currentSourcesHtml(status,owner);
      payload=await verifiedPayload(await fetch(status.saved_board.path,{cache:'no-store'}),status.saved_board);const scoped=scopedPayload(payload,owner);
      $('observed-count').textContent=scoped.games.length.toLocaleString();$('completed-count').textContent=scoped.games.filter(g=>g.completed).length.toLocaleString();
      $('week-count').textContent=scoped.games.filter(g=>g.this_week_pacific).length.toLocaleString();$('forecast-count').textContent=scoped.games.filter(g=>g.winner&&prob(g.winner.side_probability)).length.toLocaleString();
      $('data-state').textContent='Verified saved source loaded. Qualification status does not refresh its game rows or forecasts.';
      $('coverage').innerHTML='<div class="table-wrap"><table><thead><tr><th>Season ending</th><th>Winner correct / settled</th><th>Accuracy</th><th>Completed manifest</th><th>Missing winner</th></tr></thead><tbody>'+scoped.coverage.map(c=>'<tr><td>'+esc(c.season_end_year)+'</td><td>'+esc(c.winner_correct)+' / '+esc(c.winner_settled)+'</td><td>'+pct(c.winner_accuracy)+'</td><td>'+esc(c.completed_games)+'</td><td>'+esc(c.winner_missing_games?.length)+'</td></tr>').join('')+'</tbody></table></div>';
      const ledger=settlementLedger(payload,owner);$('settlement-ledger').innerHTML=ledger.length?'<div class="table-wrap"><table><thead><tr><th>Target</th><th>Saved status</th><th>Contract records</th><th>Correct / settled</th></tr></thead><tbody>'+ledger.map(r=>'<tr><td>'+esc(P.label(r.target))+'</td><td>'+esc(r.status)+'</td><td>'+r.records+'</td><td>'+(r.settled?r.correct+' / '+r.settled:'Not a normal resolved grade')+'</td></tr>').join('')+'</tbody></table></div>':'<p class="empty">No observed contract records are available in this saved owner snapshot.</p>';
      function renderRanks(){
        for(const target of ['spread','total']){
          const board=savedProbabilityBoard(payload,owner,target,$('search').value),net=P.returnBoard(payload,{league:owner,query:$('search').value});
          let html='',shown=0;
          if(mode==='probability')for(const {saved,game,position}of board.rows){const best=P.bestReturn(position);shown++;html+='<article class="rank-row"><span class="label">Saved probability rank #'+saved.rank+'</span><strong>'+esc(game.away_team)+' at '+esc(game.home_team)+'</strong><div class="choices"><div><span class="label">Most probable side</span>'+esc(saved.side)+' · '+pct(saved.probability)+'</div><div><span class="label">Best priced return</span>'+(best?esc(best.side)+' · $'+best.net.toFixed(4)+' after fees':'Unavailable · price/fee evidence missing')+'</div></div><p class="fine">'+esc(position.proposition)+'<br>'+esc(P.forecastHorizon(position))+' · '+esc(position.model_id)+'</p></article>';}
          else for(const row of net.rows.filter(r=>r.target===(target==='spread'?'Spread':'Total'))){const game=scoped.games.find(g=>String(g.event_id)===String(row.eventId)),p=game?.['preferred_'+target];if(!game||!contractAudit(game).position(p))continue;shown++;html+='<article class="rank-row"><span class="label">Saved net-return rank #'+row.rank+'</span><strong>'+esc(row.game)+'</strong><div class="choices"><div><span class="label">Most probable side</span>'+(row.most?esc(row.most.side)+' · '+pct(row.most.probability):'Unavailable')+'</div><div><span class="label">Best quoted side</span>'+esc(row.best.side)+' · $'+row.best.net.toFixed(4)+' after fees</div></div><p class="fine">Ask $'+row.best.ask.toFixed(4)+' · fee $'+row.best.fee.toFixed(4)+'<br>Quote observed '+esc(row.best.quoteTime)+'</p></article>';}
          const sourceCount=mode==='probability'?(payload.rankings?.[owner]?.[target]||[]).length:(payload.rankings?.[owner]?.net_return||[]).filter(r=>r.target===(target==='spread'?'margin':'total')).length;
          $(target+'-ranks').innerHTML='<p class="fine">'+shown+' supported rows in this view · '+sourceCount+' saved owner rank rows. Other observed games and unavailable inputs remain in the all-game board.</p>'+(html||'<p class="empty">No supported saved '+(mode==='probability'?'probability rankings':'price-and-fee rankings')+' for this owner and filter. All game rows remain below.</p>');
        }
      }
      function render(){const rows=rowsFor(payload,owner,{view:$('view').value,sort:$('sort').value,query:$('search').value}),pages=Math.max(1,Math.ceil(rows.length/pageSize));page=Math.max(0,Math.min(page,pages-1));
        $('count').textContent=rows.length.toLocaleString()+' games · unavailable inputs remain visible';$('cards').innerHTML=rows.slice(page*pageSize,(page+1)*pageSize).map(g=>cardHtml(g,payload,owner)).join('')||'<p class="empty">No saved game matches this filter. This does not establish that no games are scheduled.</p>';
        $('page').textContent=(page+1)+' / '+pages;$('previous').disabled=page===0;$('next').disabled=page===pages-1;renderRanks();}
      ['view','sort','search'].forEach(id=>$(id).addEventListener('input',()=>{page=0;render();}));$('previous').onclick=()=>{page--;render();};$('next').onclick=()=>{page++;render();};
      document.querySelectorAll('[data-rank-mode]').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.rankMode;document.querySelectorAll('[data-rank-mode]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));renderRanks();}));
      $('cards').addEventListener('click',event=>{const b=event.target.closest('[data-card]');if(!b)return;const g=scoped.games.find(g=>String(g.event_id)===b.dataset.card);try{if(!g)throw Error('Saved owner/game identity unavailable');download(g,payload,owner,b.dataset.format);$('download-status').textContent='';}catch(error){$('download-status').textContent=error.message;}});render();
    }catch(error){$('data-state').textContent=error.message+'. The original saved board is retained at the link above. No substitute game rows or picks were created.';$('data-state').classList.add('missing');}
  }
  return Object.freeze({requireOwner,qualificationLabel,publicationLabel,validateStatus,scopedPayload,contractAudit,rowsFor,settlementLedger,savedProbabilityBoard,cardHtml,gameSvg,executionHtml,currentSourcesHtml,verifiedPayload,start});
});
