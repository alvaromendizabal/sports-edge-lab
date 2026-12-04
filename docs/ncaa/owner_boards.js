/* NCAA public display only. Reads already published snapshots; no model,
 * provider, order, settlement, champion-selection or source-clock mutation. */
(function(root,factory){'use strict';const api=factory(root.NCAAShareCardPresentation);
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
  const digest=x=>typeof x==='string'&&/^[0-9a-f]{64}$/.test(x);
  const clock=x=>typeof x==='string'&&Number.isFinite(Date.parse(x));
  const count=x=>Number.isInteger(x)&&x>=0;
  const eventFormatter=new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',weekday:'short',month:'short',day:'numeric'});
  const timeFormatter=new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',hour:'numeric',minute:'2-digit'});
  const dateFormatter=new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',month:'short',day:'numeric',year:'numeric'});
  function eventTime(value){return clock(value)?eventFormatter.format(new Date(value))+' · '+timeFormatter.format(new Date(value))+' PT':'Time unavailable';}
  function pacificClock(value){return clock(value)?dateFormatter.format(new Date(value))+' · '+timeFormatter.format(new Date(value)).replace('AM','a.m.').replace('PM','p.m.')+' PT':'Time unavailable';}
  const releaseLabel=status=>status.release.split('_').at(-1);
  function qualificationLabel(q,release='R02'){return release+(q?.status==='PASS'?' runtime qualified':' qualification pending');}
  function displayBoard(status){return status.observed_board||status.saved_board;}
  function validateObservedPayload(payload,descriptor){
    if(payload.source_projection?.schema!=='sel.ncaa.public_observed_union.v1'||payload.official_full_census_verified!==false||payload.new_forecasts_created!==0||!Array.isArray(payload.unresolved_source_records))throw Error('Observed source-only inventory contract is unavailable');
    for(const owner of OWNERS){
      const games=scopedPayload(payload,owner).games,expected=descriptor.per_owner?.[owner],records=payload.unresolved_source_records.filter(r=>r.league===owner);
      if(!expected||games.length!==expected.games||games.filter(g=>g.completed).length!==expected.completed||games.filter(g=>g.this_week_pacific).length!==expected.captured_week||records.length!==expected.unresolved_source_records)throw Error('Observed inventory counts differ from the exact public rows');
      if(games.some(g=>g.winner!=null||g.expected_total!=null||g.expected_home_minus_away_margin!=null||g.expected_away_minus_home_margin!=null||g.predictions?.length||g.kalshi_positions?.length||g.preferred_spread!=null||g.preferred_total!=null))throw Error('Qualification forecasts cannot enter the observed source inventory');
    }
    const seen=new Set();for(const row of payload.unresolved_source_records){
      const key=row.league+':'+row.event_id;
      if(!OWNERS.has(row.league)||typeof row.event_id!=='string'||!row.event_id.startsWith(row.league+':ncaa:contest:')||seen.has(key)||row.possible_cross_source_duplicate!==true||row.not_additional_distinct_game!==true||row.forecasts_available!==false||!digest(row.source_sha256)||!clock(row.source_observed_at)||row.event_time!==null&&!clock(row.event_time))throw Error('Unresolved source inventory identity or denominator is inconsistent');
      seen.add(key);
    }
    return payload;
  }
  function validateAttempt(attempt,owner){
    if(attempt?.owner!==owner||!/^NCAA_V13_FRONTIER_R[0-9]{2}$/.test(attempt.release||'')||!['RUNNING','FAILED_RESUMABLE','PARTIAL_RESUMABLE','COMPLETED_VERIFIED','INTERRUPTED_RESUMABLE','STATUS_NOT_VERIFIED'].includes(attempt.status)||attempt.owner_main_launched!==true||
      !(digest(attempt.source_sha256)||attempt.status==='STATUS_NOT_VERIFIED'&&attempt.source_sha256===null)||!digest(attempt.evidence_sha256||attempt.recovery_evidence_sha256)||!attempt.run_id||!(clock(attempt.started_at_utc)||attempt.status==='STATUS_NOT_VERIFIED'&&attempt.started_at_utc===null)||!clock(attempt.status_observed_at_utc||attempt.completed_at_utc)||
      attempt.new_scientific_fits!==null&&!count(attempt.new_scientific_fits)||!attempt.fit_count_basis)throw Error('Owner attempt needs its exact observed-run evidence');
    if(attempt.status!=='RUNNING'&&attempt.status!=='STATUS_NOT_VERIFIED'&&(!clock(attempt.completed_at_utc)||Date.parse(attempt.completed_at_utc)<Date.parse(attempt.started_at_utc)))throw Error('Completed owner attempt needs its recorded stop clock');
    if(!Array.isArray(attempt.verified_returns)||attempt.verified_returns.length>2||attempt.both_track_returns_verified===true&&attempt.verified_returns.length!==2)throw Error('Track return evidence is inconsistent');
    const tracks=new Set();
    for(const r of attempt.verified_returns){
      if(!['canonical','exploratory'].includes(r.track)||tracks.has(r.track)||r.owner!==owner||r.run_id!==attempt.run_id||r.source_sha256!==attempt.source_sha256||
        !digest(r.sha256)||!Number.isSafeInteger(r.bytes)||r.bytes<=0||!Number.isInteger(r.parts)||r.parts<1||!clock(r.verified_at_utc)||
        r.local_integrity!=='VERIFIED_MEMBER_SHA_CRC_ORDERED_RECONSTRUCTION'||r.durable_integrity!=='ALL_PARTS_READBACK_VERIFIED')throw Error('Prior return evidence is inconsistent');
      tracks.add(r.track);
    }
  }
  function attemptLabel(a){return {RUNNING:'Running at last observation',FAILED_RESUMABLE:'Stopped · resumable',PARTIAL_RESUMABLE:'Partial · resumable',COMPLETED_VERIFIED:'Verified return available',INTERRUPTED_RESUMABLE:'Interrupted · resumable',STATUS_NOT_VERIFIED:'Completion unverified'}[a.status];}
  function attemptFits(a){return a.new_scientific_fits===null?'Fit count unavailable':a.new_scientific_fits+' observed scientific fits';}
  function campaignLabel(status,owner){const row=status.owners[owner];return row.latest_owner_attempt.release===status.release?attemptLabel(row.latest_owner_attempt):status.readiness==='WITHDRAWN_PENDING_CORRECTION'?'Corrected release pending':row.owner_command_delivered?'Owner launch prepared':'Qualification and command pending';}
  function validateCampaign(status,row){
    const campaign=row.campaign,attempt=row.latest_owner_attempt;
    if(campaign?.release!==status.release||row.forecasts?.new_forecasts!==0)throw Error('A newer owner campaign needs a new publication contract');
    if(attempt.release===status.release){
      if(attempt.source_sha256!==status.canonical_source_sha256||!Number.isInteger(campaign.main_runs)||campaign.main_runs<1||campaign.status!==attempt.status||
        campaign.run_id!==attempt.run_id||campaign.evidence_sha256!==(attempt.evidence_sha256||attempt.recovery_evidence_sha256)||
        campaign.asof_utc!==(attempt.status_observed_at_utc||attempt.completed_at_utc)||campaign.owner_scientific_fit_credit!==null&&!count(campaign.owner_scientific_fit_credit))throw Error('Current owner campaign needs the exact observed run and evidence');
    }else if(campaign.main_runs!==0||campaign.owner_scientific_fit_credit!==0||campaign.status!=='AWAITING_OWNER_LAUNCH')throw Error('A newer owner campaign needs a new publication contract');
  }
  function occupancyLabel(q){return q.three_minute_occupancy_gate==='PASS'?'Three-minute useful-fit occupancy gate passed.':q.status==='PASS'?'The full three-minute occupancy gate remains unproven.':'Occupancy evidence awaits qualification.';}
  function validateStatus(status,owner){
    requireOwner(owner);
    if(status?.schema!=='sel.ncaa.separate_owner.execution_status.v2'||status.product!=='Spread & Totals'||!/^NCAA_V13_FRONTIER_R[0-9]{2}$/.test(status.release||''))throw Error('Execution status schema does not match this board');
    if(Object.keys(status.owners||{}).sort().join(',')!=='ncaam,ncaaw')throw Error('Both independent NCAA owners are required');
    if(/s3:\/\/|\/home\/|\/workspace\/|AKIA[A-Z0-9]{16}/i.test(JSON.stringify(status)))throw Error('Private paths or credentials are prohibited in public status');
    if(!['PENDING_FINAL_QUALIFICATION','QUALIFIED_AWAITING_OWNER_LAUNCH','QUALIFIED_OWNER_EXECUTION_AVAILABLE','WITHDRAWN_PENDING_CORRECTION'].includes(status.readiness))throw Error('Unsupported successor readiness');
    const pendingSource=status.canonical_source_sha256===null&&status.canonical_source_bytes===null;
    if(!pendingSource&&(!digest(status.canonical_source_sha256)||!Number.isSafeInteger(status.canonical_source_bytes)||status.canonical_source_bytes<=0))throw Error('Canonical source identity is missing');
    const scope=status.prepared_research_scope;
    if(scope&&(scope.status!=='SEALED_SOURCE_DEFAULTS_NOT_COMPLETED_RESEARCH'||scope.source_sha256!==status.canonical_source_sha256||!digest(scope.receipt_sha256)||
      ![scope.maximum_new_fit_contexts_per_owner,scope.canonical_fit_context_budget,scope.exploratory_fit_context_budget,scope.maximum_calibration_contexts_per_track,scope.maximum_feature_candidates].every(count)||
      scope.canonical_fit_context_budget+scope.exploratory_fit_context_budget!==scope.maximum_new_fit_contexts_per_owner||scope.scientific_fit_credit!==0||scope.all_features_or_models_exhausted!==false||
      !Array.isArray(scope.registered_estimator_families)||!Array.isArray(scope.training_windows)||!Array.isArray(scope.source_dependent_branches)||!Array.isArray(scope.deferred_branches)))throw Error('Prepared research scope must retain source-bound limits and zero completion credit');
    const observed=status.observed_board;
    if(observed&&(!/^[a-z0-9_]+\.json$/.test(observed.path||'')||!digest(observed.sha256)||!Number.isSafeInteger(observed.bytes)||observed.bytes<=0||!clock(observed.capture_completed_at)||!clock(observed.review_cutoff)||observed.full_official_census_verified!==false||observed.qualification_predictions_published!==false))throw Error('Observed inventory needs its exact source-only descriptor');
    for(const key of OWNERS){
      const row=status.owners[key],q=row?.qualification;
      if(row?.owner!==key||q?.source_sha256!==status.canonical_source_sha256)throw Error('Owner or source does not match qualification evidence');
      if(!['PENDING_FINAL_RECEIPT','PASS'].includes(q.status))throw Error('Unsupported qualification state');
      if(typeof row.owner_command_delivered!=='boolean'||row.owner_command_delivered&&q.status!=='PASS')throw Error('Owner command delivery requires that owner\'s qualified receipt');
      if(q.status==='PASS'&&(pendingSource||!digest(q.receipt_sha256)||!clock(q.qualified_at_utc)||q.interruption_recovery_verified!==true||q.publication_recovery_verified!==true||
        ![q.real_data_diagnostic_fits,q.calibrations,q.exact_reuses].every(count)||!finite(q.worker_cpu_seconds)||q.worker_cpu_seconds<0||
        !Number.isInteger(q.peak_scientific_workers)||q.peak_scientific_workers<1||q.peak_scientific_workers>42||!['NOT_PROVEN','PASS'].includes(q.three_minute_occupancy_gate)))throw Error('Qualification PASS requires its exact completed receipt');
      if(q.three_minute_occupancy_gate==='PASS'&&(!finite(q.occupancy_evidence?.eligible_seconds)||q.occupancy_evidence.eligible_seconds<180||
        !finite(q.occupancy_evidence.useful_fit_fraction)||q.occupancy_evidence.useful_fit_fraction<0.75||q.occupancy_evidence.useful_fit_fraction>1||!digest(q.occupancy_evidence.receipt_sha256)))throw Error('Occupancy PASS requires measured real-work evidence');
      const preparation=q.full_main_preparation;
      if(preparation&&(![preparation.full_preparation_rows,preparation.historical_rows,preparation.current_rows,preparation.features].every(count)||preparation.features<1||
        preparation.full_preparation_rows!==preparation.historical_rows+preparation.current_rows||preparation.status!=='PASS'||preparation.full_main_code_path!==true||
        preparation.source_qualification!=='unqualified_reconstruction'||preparation.source_population_is_official_complete!==false||preparation.owner_scientific_fit_credit!==0))throw Error('Full preparation counts and source limitations must match their receipt');
      const recovery=row.predecessor_recovery;
      if(recovery&&(recovery.status!=='PASS'||recovery.owner!==key||recovery.source_sha256!==status.canonical_source_sha256||!digest(recovery.receipt_sha256)||
        ![recovery.base_model_components,recovery.calibrator_components,recovery.completed_worker_envelopes_without_parent_commit].every(count)||
        recovery.original_indexes_unchanged!==true||recovery.actual_new_fit_credit!==0||recovery.actual_calibration_credit!==0||recovery.staging_is_not_actual_reuse!==true||
        recovery.scope!=='PREDECESSOR_COMPONENT_INTEGRITY_AND_STAGING_NOT_NEWEST_ATTEMPT_FIT_COUNT'))throw Error('Predecessor recovery cannot become new owner fit or reuse credit');
      const registration=row.registered_campaign;
      if(registration&&(registration.status!=='REGISTERED_NOT_EXECUTED'||registration.owner!==key||registration.source_sha256!==status.canonical_source_sha256||
        !digest(registration.receipt_sha256)||registration.qualification_receipt_sha256!==q.receipt_sha256||!clock(registration.asof_utc)||
        ![registration.registered_contexts,registration.canonical_contexts,registration.exploratory_contexts,registration.recipe_descriptors,registration.recipes_with_contexts,registration.feature_candidates,registration.cataloged_feature_views,registration.distinct_training_contexts,registration.direct_market_contexts,registration.calibrator_task_ids_materialized].every(count)||
        registration.canonical_contexts+registration.exploratory_contexts!==registration.registered_contexts||registration.recipes_with_contexts>registration.recipe_descriptors||
        registration.new_fit_credit!==0||registration.new_calibration_credit!==0||registration.main_launch_must_refresh_and_reregister!==true||registration.all_catalog_views_claimed_in_each_track!==false||!Array.isArray(registration.source_family_gaps)))throw Error('Registration counts cannot become completed research or cross-owner evidence');
      validateAttempt(row.latest_owner_attempt,key);
      for(const prior of row.historical_owner_attempts||[])validateAttempt(prior,key);
      validateCampaign(status,row);
    }
    const ready=['QUALIFIED_AWAITING_OWNER_LAUNCH','QUALIFIED_OWNER_EXECUTION_AVAILABLE'].includes(status.readiness);
    if(ready&&(pendingSource||Object.values(status.owners).some(x=>x.qualification?.status!=='PASS')))throw Error('Ready successor requires both owner qualification receipts');
    if(status.readiness==='QUALIFIED_AWAITING_OWNER_LAUNCH'&&Object.values(status.owners).some(x=>x.latest_owner_attempt.release===status.release))throw Error('Observed current owner execution cannot remain awaiting launch');
    if(status.owner_commands_delivered===true&&(!ready||Object.values(status.owners).some(x=>x.owner_command_delivered!==true)))throw Error('Command delivery requires both qualified owner commands');
    return status.owners[owner];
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
    const inventory=options.view==='source_inventory',population=inventory?(payload.unresolved_source_records||[]).filter(r=>r.league===owner):view.games;
    let rows=population.filter(g=>(inventory||!options.view||options.view==='all'||options.view==='week'&&g.this_week_pacific||options.view==='completed'&&g.completed)&&
      (!query||(g.home_team+' '+g.away_team+' '+g.event_id).toLowerCase().includes(query)));
    const value=g=>options.sort==='winner'?g.winner?.side_probability:contractAudit(g).position(g['preferred_'+options.sort])?.selected_side_probability;
    rows.sort((a,b)=>options.sort&&options.sort!=='time'?(prob(value(b))?value(b):-1)-(prob(value(a))?value(a):-1)||String(a.event_time||'9999').localeCompare(String(b.event_time||'9999')):String(a.event_time||'9999').localeCompare(String(b.event_time||'9999')));
    return rows;
  }
  function pageRows(payload,owner,options={}){
    const rows=rowsFor(payload,owner,options),pageSize=18,pages=Math.max(1,Math.ceil(rows.length/pageSize));
    const page=Math.max(0,Math.min(Number.isInteger(options.page)?options.page:0,pages-1));
    return {rows:rows.slice(page*pageSize,(page+1)*pageSize),total:rows.length,page,pages,pageSize};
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
    if(g.possible_cross_source_duplicate===true)return '<article class="card"><div class="meta">'+esc(eventTime(g.event_time_pacific))+' · '+esc(ownerName(owner))+'</div><h3>'+esc(g.away_team)+' at '+esc(g.home_team)+'</h3><span class="badge">Unresolved NCAA source observation</span><p class="missing">Possible duplicate across sources. This record is retained separately and is not counted as an additional distinct game.</p><p class="fine">Source status: '+esc(g.source_status)+'<br>Native time precision: '+esc(g.time_precision)+'<br>Observed '+esc(pacificClock(g.source_observed_at))+'<br>'+esc(g.event_id)+'</p><p>No model forecast or market selection is attached.</p></article>';
    const audit=contractAudit(g),state=P.gameState(g,payload),w=g.winner;
    const win=w&&prob(w.side_probability)?esc(w.team)+' · '+pct(w.side_probability):'Unavailable';
    const alternatives=g.kalshi_positions||[],missing=[...(g.missing_inputs||[])];
    if(audit.issues.size)missing.push('Saved contract probabilities failed presentation checks; affected positions are unavailable.');
    return '<article class="card"><div class="meta">'+esc(eventTime(g.event_time_pacific))+' · '+esc(ownerName(owner))+'</div><h3>'+esc(g.away_team)+' at '+esc(g.home_team)+'</h3><span class="badge">'+esc(state.label)+'</span><p class="fine">'+esc(state.detail)+' · '+esc(P.evaluationLabel(g,payload))+'</p>'+P.observedResultHtml(g,payload)+
      '<div class="models"><div class="model winner"><span class="label">Predicted winner</span><div class="number">'+win+'</div><div class="fine">'+(w?.calibration_proven===true?'Saved calibrated probability':'Calibration evidence unavailable for this row')+'</div></div><div class="model"><span class="label">Expected home − away margin</span><div class="number">'+num(g.expected_home_minus_away_margin)+'</div><div class="fine">'+esc(g.margin_named_favorite||'Named favorite unavailable')+'</div></div><div class="model"><span class="label">Expected combined total</span><div class="number">'+num(g.expected_total)+'</div></div></div>'+forecastDetails(g)+
      positionHtml(g.preferred_spread,'Preferred spread',audit)+positionHtml(g.preferred_total,'Preferred total',audit)+
      '<details><summary>All observed contract alternatives ('+alternatives.length+')</summary>'+alternatives.map(p=>positionHtml(p,P.label(p.target)+' · '+P.forecastHorizon(p),audit)).join('')+'</details>'+
      '<p class="fine">Source observed '+esc(g.source_observed_at)+'<br>Winner model '+esc(w?.model_id)+'<br>Saved feature cutoff '+esc(w?.feature_cutoff)+'</p>'+
      (missing.length?'<details><summary>Missing or unavailable inputs</summary><p class="missing">'+esc(missing.join('; '))+'</p></details>':'')+
      '<div class="downloads"><button data-card="'+esc(g.event_id)+'" data-format="png">Download iPhone PNG</button><button data-card="'+esc(g.event_id)+'" data-format="svg">SVG</button></div></article>';
  }
  function gameSvg(g,payload,owner){
    if(g.league!==requireOwner(owner))throw Error('Cross-owner graphic rejected');
    if(g.possible_cross_source_duplicate===true)throw Error('Unresolved source observations are not forecast game cards');
    if(contractAudit(g).issues.size)throw Error('Cannot export unchecked contract probabilities; game remains visible with its missing inputs');
    return P.cardSvg(g,payload);
  }
  function publicationLabel(origin){return origin==='https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site'?'Public board served':'Preview / source review';}
  function executionHtml(status,owner,origin=''){
    const row=validateStatus(status,owner),q=row.qualification,a=row.latest_owner_attempt,release=releaseLabel(status);
    const withdrawn=status.readiness==='WITHDRAWN_PENDING_CORRECTION';
    const diagnostic=q.status==='PASS'?q.real_data_diagnostic_fits+' diagnostic fits · '+q.calibrations+' calibrations · '+q.exact_reuses+' exact reuses':'Final native receipt not yet attached';
    return '<div><span class="label">Replacement runtime · '+esc(release)+'</span><strong class="'+(withdrawn?'missing':q.status==='PASS'?'success':'status')+'">'+(withdrawn?'Withdrawn · correction pending':qualificationLabel(q,release))+'</strong><span class="fine">'+esc(diagnostic)+'</span></div><div><span class="label">Latest observed owner run · '+esc(a.release.split('_').at(-1))+'</span><strong>'+attemptLabel(a)+'</strong><span class="fine">'+esc(attemptFits(a))+'<br>Observed '+esc(pacificClock(a.status_observed_at_utc||a.completed_at_utc))+'</span></div><div><span class="label">New campaign · '+esc(release)+'</span><strong>'+esc(campaignLabel(status,owner))+'</strong><span class="fine">'+(withdrawn?'Owner commands withdrawn':'Main-run state is separate from qualification')+' · 0 new published forecasts</span></div><div><span class="label">Publication</span><strong>'+publicationLabel(origin)+'</strong><span class="fine">Deployment receipt recorded separately</span></div>';
  }
  function attemptHtml(a){
    const returns=a.verified_returns.map(r=>'<tr><td>'+esc(P.label(r.track))+'</td><td>'+r.bytes.toLocaleString()+'</td><td>Local and durable readback verified</td><td class="fine">'+esc(r.sha256)+'</td></tr>').join('');
    return '<h3>'+esc(a.release.split('_').at(-1))+' · '+attemptLabel(a)+'</h3><p>'+esc(a.failure_summary||a.status_summary||'Recorded owner execution status.')+'</p><p>'+esc(attemptFits(a))+'. Started '+esc(pacificClock(a.started_at_utc))+'; status observed '+esc(pacificClock(a.status_observed_at_utc||a.completed_at_utc))+'.</p>'+(returns?'<details><summary>Verified track returns</summary><div class="table-wrap"><table><thead><tr><th>Track</th><th>Bytes</th><th>Integrity</th><th>SHA-256</th></tr></thead><tbody>'+returns+'</tbody></table></div></details>':'<p class="fine">No completed verified return is attached to this observation.</p>')+'<p class="fine">Run '+esc(a.run_id)+' · source '+esc(a.source_sha256)+'<br>Observed status evidence '+esc(a.evidence_sha256||a.recovery_evidence_sha256)+'</p>';
  }
  function recoveryHtml(status,owner){
    const row=validateStatus(status,owner),q=row.qualification,preparation=q.full_main_preparation;
    const recovery=row.predecessor_recovery,scope=status.prepared_research_scope,registration=row.registered_campaign;
    const restored=recovery?'<h3>Verified predecessor components</h3><p>'+recovery.base_model_components+' base-model components and '+recovery.calibrator_components+' calibrator components passed integrity and recovery-staging checks. Original indexes remain unchanged. '+recovery.completed_worker_envelopes_without_parent_commit+' completed worker envelopes lacked their parent commit.</p><p class="fine">These retained components receive zero new fit, calibration or reuse credit during staging. They do not determine the newest attempt\'s fit count. Recovery receipt '+esc(recovery.receipt_sha256)+'.</p>':'';
    const scopeText=scope?'<details><summary>Prepared research scope</summary><p>Default ceiling per owner: '+scope.maximum_new_fit_contexts_per_owner.toLocaleString()+' new fit contexts, allocated '+scope.canonical_fit_context_budget.toLocaleString()+' canonical and '+scope.exploratory_fit_context_budget.toLocaleString()+' exploratory; up to '+scope.maximum_calibration_contexts_per_track.toLocaleString()+' calibration contexts per track. There are '+scope.registered_estimator_families.length+' registered estimator families and '+scope.training_windows.length+' historical-window choices. The feature-candidate ceiling is '+scope.maximum_feature_candidates.toLocaleString()+'.</p><p class="fine">These are prepared defaults. Resource limits, dependencies and eligible data determine actual completed work. No feature or model exhaustion is claimed.</p><ul>'+scope.source_dependent_branches.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul><p>Deferred in this tranche: '+scope.deferred_branches.map(esc).join('; ')+'.</p><p class="fine">Sealed-source scope receipt '+esc(scope.receipt_sha256)+'.</p></details>':'';
    const registeredText=registration?'<h3>Registered research tranche</h3><p>'+registration.registered_contexts.toLocaleString()+' fit contexts are registered: '+registration.canonical_contexts.toLocaleString()+' canonical and '+registration.exploratory_contexts.toLocaleString()+' exploratory. The catalog contains '+registration.recipe_descriptors.toLocaleString()+' recipe descriptors, of which '+registration.recipes_with_contexts.toLocaleString()+' have contexts in this bounded tranche; '+registration.feature_candidates.toLocaleString()+' feature candidates, '+registration.cataloged_feature_views+' cataloged views, and '+registration.distinct_training_contexts+' training contexts are recorded.</p><p class="fine">This preparation snapshot has zero new fit or calibration credit. The full catalog is not claimed to appear in each track. Launch refreshes inputs and registers the current task identities again.</p><p class="missing">Direct market contexts: '+registration.direct_market_contexts+'. '+esc(P.label(registration.direct_market_status))+'. Calibration tasks await eligible prediction dependencies. Source-family gaps: '+registration.source_family_gaps.map(esc).join(', ')+'.</p><p class="fine">Registration receipt '+esc(registration.receipt_sha256)+'.</p>':'';
    const preparationText=q.status==='PASS'&&preparation?'<p class="fine">Full preparation: '+preparation.historical_rows.toLocaleString()+' historical rows + '+preparation.current_rows.toLocaleString()+' current rows; '+preparation.features+' feature columns. This is an unqualified historical reconstruction; the official game census remains unverified.</p>':'';
    const fitCpu=finite(q.fit_cpu_seconds)?' Measured fit CPU: '+q.fit_cpu_seconds.toFixed(3)+' seconds.':'';
    const qualification=q.status==='PASS'?'<p>'+q.real_data_diagnostic_fits+' real-data diagnostic fits · '+q.calibrations+' calibrations · '+q.exact_reuses+' exact checkpoint reuses. '+q.worker_cpu_seconds.toFixed(3)+' measured worker CPU seconds; peak '+q.peak_scientific_workers+' workers.'+fitCpu+'</p><p>Interruption, checkpoint recovery and durable returns were verified for the replacement source. '+esc(occupancyLabel(q))+'</p>'+preparationText+'<p class="fine">'+(row.owner_command_delivered?'Owner command delivered. ':'Owner command delivery remains pending. ')+'Receipt verified '+esc(pacificClock(q.qualified_at_utc))+' · '+esc(q.receipt_sha256)+'</p>':'<p class="missing">The replacement is still being qualified. No ready-to-launch claim is made until the final source-bound receipt is available.</p>';
    const withdrawal=status.release_history?.find(x=>x.release==='NCAA_V13_FRONTIER_R02'&&x.disposition==='WITHDRAWN');
    return '<h2>Owner execution and recovery</h2>'+attemptHtml(row.latest_owner_attempt)+(withdrawal?'<p class="missing">R02 was withdrawn: '+esc(withdrawal.reason)+'</p>':'')+(row.historical_owner_attempts?.length?'<details><summary>Earlier owner attempts</summary>'+row.historical_owner_attempts.map(attemptHtml).join('')+'</details>':'')+restored+'<h3>'+esc(releaseLabel(status))+' replacement qualification</h3>'+(status.readiness==='WITHDRAWN_PENDING_CORRECTION'?'<p class="missing">'+esc(status.withdrawal_reason)+'</p>':'')+qualification+'<p class="fine">Engineering qualification receives no owner-research fit credit and issues no game picks.</p>'+registeredText+scopeText;
  }
  function currentSourcesHtml(status,owner){
    const row=validateStatus(status,owner),c=row.current_sources;
    if(c?.status!=='PARTIAL_CURRENT_SOURCE_QUALIFICATION_WITH_EXPLICIT_GAPS'||c.evidence_role!=='PRESERVED_PRIOR_SOURCE_SAMPLE'||c.evidence_release!=='NCAA_V13_FRONTIER_R01'||c?.source_sha256!==row.historical_qualification?.source_sha256||!c.readback_verified||!digest(c.receipt_sha256)||!clock(c.evidence_verified_at_utc)||
      ![c.sampled_games,c.feature_rows,c.missing_feature_placeholders].every(x=>Number.isInteger(x)&&x>=0)||c.feature_rows+c.missing_feature_placeholders!==c.sampled_games||
      c.eligible_current_optimizer_rows!==0||!Array.isArray(c.fatal_parser_or_integrity_failures)||c.fatal_parser_or_integrity_failures.length||
      !['NO_REVIEWED_KALSHI_CONTRACT_FOR_SAMPLED_GAMES','NO_CURRENT_AVAILABILITY_OBSERVATIONS_UNKNOWN_NOT_HEALTHY'].every(x=>c.bounded_sample_gaps?.includes(x))||
      !['availability','current_feature_preparation','kalshi_polymarket','scoreboards_summary_official','verified_historical_frame'].every(x=>c.executed_paths?.includes(x))||
      c.complete_source_coverage_claimed!==false||c.saved_public_game_payload_updated!==false||c.new_forecasts!==0)throw Error('Bounded source-diagnostic evidence is inconsistent');
    return '<h2>Preserved R01 source sample</h2><p>'+c.sampled_games+' sampled games · '+c.feature_rows+' feature rows · '+c.missing_feature_placeholders+' missing-feature placeholders retained.</p>'+
      '<p class="missing">The historical bounded sample had no reviewed Kalshi contracts and no contemporaneous availability observations. Availability remains unknown. This is partial source qualification, not complete game coverage.</p>'+
      '<p class="fine">The five source paths executed during the earlier diagnostic without parser or integrity errors. This retained sample is not a fresh '+esc(releaseLabel(status))+' collection and does not refresh the saved game board.</p>'+
      '<details><summary>Historical source evidence</summary><dl><dt>Receipt verified</dt><dd>'+esc(pacificClock(c.evidence_verified_at_utc))+'</dd><dt>Original source identity</dt><dd>'+esc(c.source_sha256)+'</dd><dt>Source diagnostic receipt</dt><dd>'+esc(c.receipt_sha256)+'</dd></dl></details>';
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
      const displayed=displayBoard(status);
      $('execution').innerHTML=executionHtml(status,owner,globalThis.location?.origin||'');$('source-cutoff').textContent=pacificClock(displayed.capture_completed_at);
      $('source-hash').textContent=displayed.sha256;$('canonical-source').textContent=status.canonical_source_sha256||'Final source identity pending';
      $('qualification-evidence').textContent=status.owners[owner].qualification.receipt_sha256||'Final receipt pending';
      $('current-source-diagnostic').innerHTML=currentSourcesHtml(status,owner);$('recovery-evidence').innerHTML=recoveryHtml(status,owner);
      payload=await verifiedPayload(await fetch(displayed.path,{cache:'no-store'}),displayed);if(status.observed_board)validateObservedPayload(payload,displayed);const scoped=scopedPayload(payload,owner);
      $('observed-count').textContent=scoped.games.length.toLocaleString();$('completed-count').textContent=scoped.games.filter(g=>g.completed).length.toLocaleString();
      $('week-count').textContent=scoped.games.filter(g=>g.this_week_pacific).length.toLocaleString();$('forecast-count').textContent=scoped.games.filter(g=>g.winner&&prob(g.winner.side_probability)).length.toLocaleString();
      $('data-state').textContent=status.observed_board?'Verified source observations loaded. Qualification predictions are withheld; the original dated board remains available.':'Verified saved source loaded. Qualification status does not refresh its game rows or forecasts.';
      const sourceEvidence=$('observed-source-evidence');if(sourceEvidence){sourceEvidence.hidden=!status.observed_board;if(status.observed_board){const e=payload.source_projection.owner_evidence[owner];sourceEvidence.innerHTML='<h2>Current source inventory</h2><p>'+scoped.games.length.toLocaleString()+' distinct source-bound game identities · '+e.unresolved_source_records.toLocaleString()+' unresolved NCAA observations retained separately.</p><p class="missing">The official game census remains unverified. Unknown status, phase and opponent-division coverage remain explicit; no qualification predictions were published.</p><p class="fine">Use the unresolved-source view to inspect possible duplicates without adding them to the game denominator. Source queries covered '+esc(e.source_query_start)+' through '+esc(e.source_query_end)+'.</p>';}}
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
      function render(){const current=pageRows(payload,owner,{view:$('view').value,sort:$('sort').value,query:$('search').value,page});page=current.page;
        $('count').textContent=current.total.toLocaleString()+($('view').value==='source_inventory'?' unresolved source observations · excluded from distinct-game counts':' games · unavailable inputs remain visible');$('cards').innerHTML=current.rows.map(g=>cardHtml(g,payload,owner)).join('')||'<p class="empty">No saved row matches this filter. This does not establish that no games are scheduled.</p>';
        $('page').textContent=(page+1)+' / '+current.pages;$('previous').disabled=page===0;$('next').disabled=page===current.pages-1;renderRanks();}
      ['view','sort','search'].forEach(id=>$(id).addEventListener('input',()=>{page=0;render();}));$('previous').onclick=()=>{page--;render();};$('next').onclick=()=>{page++;render();};
      document.querySelectorAll('[data-rank-mode]').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.rankMode;document.querySelectorAll('[data-rank-mode]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));renderRanks();}));
      $('cards').addEventListener('click',event=>{const b=event.target.closest('[data-card]');if(!b)return;const g=scoped.games.find(g=>String(g.event_id)===b.dataset.card);try{if(!g)throw Error('Saved owner/game identity unavailable');download(g,payload,owner,b.dataset.format);$('download-status').textContent='';}catch(error){$('download-status').textContent=error.message;}});render();
    }catch(error){$('data-state').textContent=error.message+'. The original saved board is retained at the link above. No substitute game rows or picks were created.';$('data-state').classList.add('missing');}
  }
  return Object.freeze({eventTime,pacificClock,requireOwner,qualificationLabel,publicationLabel,displayBoard,validateStatus,validateObservedPayload,scopedPayload,contractAudit,rowsFor,pageRows,settlementLedger,savedProbabilityBoard,cardHtml,gameSvg,executionHtml,recoveryHtml,currentSourcesHtml,verifiedPayload,start});
});
