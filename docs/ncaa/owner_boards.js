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
      const issues=games.filter(g=>g.research_context?.pregame_issue);
      if(issues.length!==(expected.winner_forecasts||0))throw Error('Issued forecast count differs from exact game records');
      for(const g of games){
        const c=g.research_context;if(!c)continue;
        if(c.r04_replay&&(!g.completed||c.r04_replay.as_issued!==false||c.r04_replay.issue_time!=null))throw Error('Replay requires a completed source game and no issue claim');
        const i=c.pregame_issue;
        if(i&&(!['home','away'].includes(i.winner_side)||!prob(i.win_probability)||i.as_issued!==true||i.qualified_for_production!==false||
          ![i.issue_time,i.durable_by,i.source_cutoff,g.event_time].every(clock)||Date.parse(i.source_cutoff)>Date.parse(i.issue_time)||
          Date.parse(i.issue_time)>Date.parse(i.durable_by)+1000||Date.parse(i.durable_by)>=Date.parse(g.event_time)))throw Error('Original prospective issue lacks its pregame evidence');
      }
      const primary=games.flatMap(g=>Object.entries(g.research_context?.primary_market_selections||{}).map(([target,m])=>[g,target,m]));
      if(primary.length!==(expected.contract_positions||0))throw Error('Primary selection count differs from the restored game inventory');
      for(const [g,target,m] of primary){const i=g.research_context.pregame_issue;if(!i||!['winner','spread','total'].includes(target)||!['YES','NO'].includes(m.side)||!prob(m.estimated_side_probability)||!m.proposition||!clock(m.market_observed_at)||!clock(m.issued_at)||!(Date.parse(m.market_observed_at)<=Date.parse(m.issued_at)&&Date.parse(i.issue_time)<=Date.parse(m.issued_at)&&Date.parse(m.issued_at)<Date.parse(g.event_time))||m.settled!==false)throw Error('Supplementary market selection lacks original pregame evidence');}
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
    if(observed&&(!/^[a-z0-9_]+\.json(?:\.gz)?$/.test(observed.path||'')||!digest(observed.sha256)||!Number.isSafeInteger(observed.bytes)||observed.bytes<=0||!clock(observed.capture_completed_at)||!clock(observed.review_cutoff)||observed.full_official_census_verified!==false||observed.qualification_predictions_published!==false))throw Error('Observed inventory needs its exact source-only descriptor');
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
  const pacificDayFormatter=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Los_Angeles',year:'numeric',month:'2-digit',day:'2-digit'});
  function scheduleTime(game){return game.schedule_revision?.current_tipoff||game.event_time||game.event_time_pacific;}
  function pacificDay(game){const value=scheduleTime(game);return clock(value)?pacificDayFormatter.format(new Date(value)):'';}
  function inScheduleWeek(game){return game.schedule_revision?.in_source_week??game.this_week_pacific;}
  function withScheduleRevisions(payload,revisions,boardDigest){
    if(!revisions)return payload;
    if(revisions.board_sha256!==boardDigest||!digest(boardDigest)||!revisions.owners)throw Error('Schedule updates do not identify this source board');
    const verified=new Map();
    const originals=new Map(payload.games.map(g=>[g.event_id,g]));
    const start=Date.parse(payload.week?.start_utc),end=Date.parse(payload.week?.end_utc);
    if(!Number.isFinite(start)||!Number.isFinite(end)||end<=start)throw Error('Schedule update review window is unavailable');
    for(const [owner,rows] of Object.entries(revisions.owners)){
      requireOwner(owner);if(!Array.isArray(rows))throw Error('Invalid owner schedule changes');
      for(const update of rows){
        const g=originals.get(update.event_id);
        if(!g||verified.has(g.event_id)||g.completed||g.league!==owner||g.away_team!==update.away_team||g.home_team!==update.home_team||
          ![update.issued_tipoff,update.current_tipoff,update.source_observed_at].every(v=>clock(v)&&/(?:Z|[+-]\d\d:\d\d)$/.test(v))||
          Date.parse(update.issued_tipoff)!==Date.parse(g.event_time)||Date.parse(update.issued_tipoff)===Date.parse(update.current_tipoff)||
          Date.parse(update.source_observed_at)<=Date.parse(g.source_observed_at)||Date.parse(update.source_observed_at)>=Date.parse(update.current_tipoff)||
          !digest(update.source_sha256)||update.source!=='ESPN schedule')throw Error('Schedule update identity, clocks or source could not be verified');
        const extra=update.winner_supplement;
        if(extra){
          const issue=g.research_context?.pregame_issue,m=extra.selection;
          if(!issue?.as_issued||g.research_context.primary_market_selections?.winner||!digest(extra.decision_sha256)||
            extra.reviewed_team_contracts!==2||extra.earlier_source_games!==payload.research_summary?.[owner]?.weekly_winner_markets?.source_games||
            Date.parse(extra.frozen_forecast_at)!==Date.parse(issue.issue_time)||!m||m.side!==(issue.winner_side==='away'?'YES':'NO')||
            m.estimated_side_probability!==issue.win_probability||m.proposition!==g.away_team+' wins'||!m.contract||
            !prob(m.baseline_yes_midpoint)||!prob(m.selected_side_snapshot_ask)||!finite(m.model_minus_yes_midpoint)||m.settled!==false||
            ![m.issued_at,m.market_observed_at,m.terms_observed_at].every(clock)||
            Date.parse(m.market_observed_at)>Date.parse(m.issued_at)||Date.parse(m.terms_observed_at)>Date.parse(m.issued_at)||
            Date.parse(m.issued_at)<Math.max(Date.parse(issue.issue_time),Date.parse(update.source_observed_at))||
            Date.parse(m.issued_at)>=Date.parse(update.current_tipoff)-3600000)throw Error('Revised-schedule market decision has inconsistent scope, probability or issue clocks');
        }
        const revised=Date.parse(update.current_tipoff);
        verified.set(g.event_id,{...update,in_source_week:start<=revised&&revised<end});
      }
    }
    return {...payload,games:payload.games.map(g=>verified.has(g.event_id)?{...g,schedule_revision:verified.get(g.event_id)}:g)};
  }
  function marketSelection(game,target){
    return game.research_context?.primary_market_selections?.[target]||(target==='winner'?game.schedule_revision?.winner_supplement?.selection:null);
  }
  function withWeeklyMarkets(payload, updates, boardHash) {
    if(!updates)return payload;
    if(updates.board_sha256!==boardHash||!digest(boardHash))throw Error('Later markets reference a different game board');
    const originals=new Map(payload.games.map(g=>[g.event_id,g])), changed=new Map();
    function game(id, owner){
      const g=changed.get(id)||originals.get(id);
      if(!g||g.league!==owner||g.completed||!g.research_context?.pregame_issue?.as_issued)throw Error('Later market requires its original owner forecast');
      return g;
    }
    function attach(g,target,selection){
      const context=g.research_context;
      changed.set(g.event_id,{...g,research_context:{...context,primary_market_selections:{...context.primary_market_selections,[target]:selection}}});
    }
    for(const [owner,update] of Object.entries(updates.owners)){
      requireOwner(owner);
      if(!digest(update.decision_archive_sha256)||!digest(update.verified_receipt_sha256)||!digest(update.winner_receipt_sha256))throw Error('Missing verified market issue evidence');
      const counts={winner:0,spread:0,total:0};
      for(const row of update.new_selections){
        const g=game(row.event_id,owner),m=row.selection,issued=Date.parse(m.issued_at),tip=Date.parse(scheduleTime(g));
        if(!Object.hasOwn(counts,row.target)||marketSelection(g,row.target)||!SIDES.has(m.side)||!prob(m.estimated_side_probability)||!m.contract||
          ![row.forecast_issued_at,row.tipoff,m.issued_at,m.market_observed_at,m.terms_observed_at].every(clock)||
          Date.parse(row.tipoff)!==tip||Date.parse(row.forecast_issued_at)!==Date.parse(g.research_context.pregame_issue.issue_time)||
          issued<Math.max(...[row.forecast_issued_at,m.market_observed_at,m.terms_observed_at].map(Date.parse))||issued>=tip-3600000||
          m.settled!==false||m.fee_adjusted_return!==null)throw Error('Later market conflicts with the saved decision or its pregame cutoff');
        attach(g,row.target,{...m,additional_issue:true});counts[row.target]++;
      }
      for(const target of Object.keys(counts))if(counts[target]!==update.new_games[target])throw Error('Later market count does not match the saved issues');
      for(const q of update.previous_week_market_snapshots){
        const g=game(q.event_id,owner),m=marketSelection(g,q.target),seen=Date.parse(q.observed_at);
        if(!m||m.later_quote||m.contract!==q.contract||![q.observed_at,q.issued_at].every(clock)||seen<Date.parse(q.issued_at)||
          Date.parse(q.issued_at)!==Date.parse(m.issued_at)||seen>=Date.parse(scheduleTime(g))-3600000||
          !prob(q.selected_side_ask)||!prob(q.yes_midpoint)||!finite(q.model_minus_yes_midpoint))throw Error('Later quote has inconsistent issue identity or clock');
        attach(g,q.target,{...m,later_quote:q});
      }
      const covered=payload.games.filter(g=>g.league===owner).map(g=>changed.get(g.event_id)||g);
      for(const target of Object.keys(counts))if(covered.filter(g=>marketSelection(g,target)).length!==update.combined_games[target])throw Error('Cumulative game denominator differs');
    }
    return {...payload,games:payload.games.map(g=>changed.get(g.event_id)||g),weekly_market_updates:updates};
  }
  function withPointIssues(payload, supplement, boardHash) {
    if(!supplement)return payload;
    if(supplement.frozen_game_board_sha256!==boardHash||!digest(boardHash))throw Error('Later point issues reference a different game board');
    const updates=new Map(), games=new Map(payload.games.map(g=>[g.event_id,g]));
    for(const owner of OWNERS){
      const {summary,rows}=supplement.owners[owner];
      const ids=new Set(rows.map(r=>r.event_id));
      if(!digest(summary.verification_sha256)||!digest(summary.snapshot_board_sha256)||ids.size!==rows.length||ids.size!==summary.registered_games)throw Error('Later point issue population is inconsistent');
      const states={};
      for(const r of rows){
        const g=games.get(r.event_id);
        if(!g||g.league!==owner||g.completed||updates.has(r.event_id)||!Object.hasOwn(summary.states,r.status))throw Error('Later point issue owner or event differs');
        states[r.status]=(states[r.status]||0)+1;
        if(r.status==='ISSUED_FROZEN_CANONICAL_CANDIDATE'){
          const original=g.research_context?.pregame_issue;
          if(!original?.as_issued||!['away','home'].includes(r.winner_side)||!prob(r.win_probability)||!prob(r.winner_accuracy_head_probability)||
            ![r.away_score,r.home_score,r.total,r.home_minus_away_margin].every(finite)||Math.abs(r.away_score+r.home_score-r.total)>.151||
            Math.abs(r.home_score-r.away_score-r.home_minus_away_margin)>.151||
            ![r.issued_at,r.original_issue_at,r.input_cutoff,r.latest_tipoff,r.last_schedule_observation].every(clock)||
            Date.parse(r.original_issue_at)!==Date.parse(original.issue_time)||Date.parse(r.issued_at)!==Date.parse(summary.issue_time)||
            Date.parse(r.latest_tipoff)!==Date.parse(scheduleTime(g))||Date.parse(r.issued_at)<=Date.parse(r.original_issue_at)||
            Date.parse(r.issued_at)<Math.max(Date.parse(r.input_cutoff),Date.parse(r.last_schedule_observation))||
            Date.parse(r.issued_at)>=Date.parse(r.latest_tipoff)-3600000)throw Error('Later point issue failed event or forecast-clock verification');
        } else if(Object.hasOwn(r,'issued_at')||Object.hasOwn(r,'win_probability'))throw Error('An excluded game has a later point issue');
        updates.set(r.event_id,r);
      }
      for(const [key,value] of Object.entries(summary.states))if(states[key]!==value)throw Error('Later point issue count differs');
      if((states.ISSUED_FROZEN_CANONICAL_CANDIDATE||0)!==summary.issued)throw Error('Issued point count differs');
    }
    return {...payload,games:payload.games.map(g=>updates.has(g.event_id)?{...g,later_point_review:updates.get(g.event_id)}:g)};
  }
  function latestPoint(g){return g.later_point_review?.issued_at?g.later_point_review:null;}
  function latestPointHtml(g){
    const r=g.later_point_review;
    if(!r)return '';
    if(!r.issued_at)return '<p class="fine">Later point review · '+esc(P.label(r.status))+'</p>';
    return '<section class="research-outlook"><div class="research-caption">Latest point forecast</div><strong>'+esc(r.winner_side==='away'?g.away_team:g.home_team)+' · '+pct(r.win_probability)+'</strong>'+
      '<div class="score-pair"><span>'+esc(g.away_team)+'<b>'+num(r.away_score)+'</b></span><span>'+esc(g.home_team)+'<b>'+num(r.home_score)+'</b></span></div>'+
      '<p>Home margin '+num(r.home_minus_away_margin)+' · Total '+num(r.total)+'</p><p class="fine">Issued '+esc(pacificClock(r.issued_at))+' · feature cutoff '+esc(pacificClock(r.input_cutoff))+'. Earlier market decisions retain their original issue clocks.</p></section>';
  }
  function scheduleNote(game){
    const r=game.schedule_revision;
    return r?'<p class="fine">Tipoff revised. The issued forecast used '+esc(eventTime(r.issued_tipoff))+'. '+esc(r.source)+' observed '+esc(pacificClock(r.source_observed_at))+'.</p>':'';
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
    let rows=population.filter(g=>(inventory||!options.view||options.view==='all'||options.view==='week'&&inScheduleWeek(g)||options.view==='completed'&&g.completed||options.view==='replays'&&g.research_context?.r04_replay||options.view==='issued'&&g.research_context?.pregame_issue||options.view==='latest_points'&&latestPoint(g))&&
      (!options.date||pacificDay(g)===options.date)&&
      (!options.conference||[g.research_context?.home_conference,g.research_context?.away_conference].includes(options.conference))&&
      (!query||(g.home_team+' '+g.away_team+' '+g.event_id).toLowerCase().includes(query)));
    const value=g=>options.sort==='winner'?(latestPoint(g)?.win_probability??g.research_context?.pregame_issue?.win_probability??g.research_context?.r04_replay?.win_probability??g.winner?.side_probability):(g.research_context?.primary_market_selections?.[options.sort]?.estimated_side_probability??contractAudit(g).position(g['preferred_'+options.sort])?.selected_side_probability);
    const timestamp=g=>clock(scheduleTime(g))?Date.parse(scheduleTime(g)):Infinity;
    rows.sort((a,b)=>(options.sort&&options.sort!=='time'?(prob(value(b))?value(b):-1)-(prob(value(a))?value(a):-1):0)||timestamp(a)-timestamp(b));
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
  function researchPanel(payload,owner) {
    const s=payload.research_summary?.[owner];if(!s)return '';
    const metrics={win:'Winner accuracy',margin:'Margin error',total:'Total error',away_score:'Away score error',home_score:'Home score error',probability_quality:'Probability quality',calibrated_win_probability:'Calibrated winner'};
    const measure=(role,value)=>{
      if(!value)return 'Unavailable';
      if(role==='probability_quality'||role==='calibrated_win_probability')return finite(value.brier)?value.brier.toFixed(3)+' Brier':'Unavailable';
      if(finite(value.mae))return value.mae.toFixed(2)+' pts';
      return prob(value.accuracy)?pct(value.accuracy)+' · '+value.correct+'/'+value.settled:'Unavailable';
    };
    const table=Object.entries(metrics).filter(([role])=>s.roles?.[role]).map(([role,label])=>{
      const info=s.roles[role];return '<tr><th scope="row">'+esc(label)+'</th><td>'+esc(measure(role,info.annual['2025']))+'</td><td>'+esc(measure(role,info.annual['2026']))+'</td><td>'+esc(measure(role,info.replay))+'</td></tr>';
    }).join('');
    const strata=Object.entries(s.conference_strata||{}).map(([group,x])=>'<tr><th scope="row">'+esc(group)+'</th><td>'+x.games+'</td><td>'+x.correct+' / '+x.games+'</td><td>'+num(x.margin_mae)+'</td><td>'+num(x.total_mae)+'</td></tr>').join('');
    const w=s.weekly_issue;
    const weekly=w?'<h2>Pregame research issues</h2><p><strong>'+w.issued_winner_games+' of '+w.known_upcoming_games+' observed games</strong> received frozen-candidate forecasts at '+esc(pacificClock(w.issued_at))+'.</p><p class="fine">The selected winner and its calibrated probability come from separate validation-selected models. Training history is reconstructed. Independent exploratory spread and total policies remain unavailable.</p>':'';
    const m=s.weekly_markets;
    const markets=m?'<h3>Kalshi pregame research selections</h3><p>'+m.primary_games_by_target.spread+' primary spread and '+m.primary_games_by_target.total+' primary total selections across '+m.games+' games. Issued '+esc(pacificClock(m.issued_at))+'.</p><p class="fine">'+m.spread_contracts+' spread and '+m.total_contracts+' total contracts were reviewed. Each game shows the predeclared primary strike for its available targets. '+esc(m.policy)+'. Prospective accuracy and fee-adjusted returns await evidence.</p>':'';
    const h=s.historical_source_acquisition;
    const history=h?'<details><summary>Historical player, roster and possession data</summary><p>'+h.assets+' private SportsDataverse exports derived from ESPN. '+h.families.player_boxscores.rows.toLocaleString()+' player-game rows, '+h.families.pbp.rows.toLocaleString()+' play-by-play rows and '+h.families.shots.rows.toLocaleString()+' shot rows. These overlap across games.</p><p>'+h.continuity_links.toLocaleString()+' adjacent-season player links. In the partial 2026–27 season, '+h.current_partial_season.same_team.toLocaleString()+' observed players continued at their prior school and '+h.current_partial_season.changed_team.toLocaleString()+' appeared at a different school. Transfer-portal confirmation and historical pregame availability remain unverified.</p></details>':'';
    const st=s.player_study,study=st?'<details><summary>Player and roster ablation · two validation seasons</summary><p>'+st.fits+' scientific fits compared identical games with opponent and schedule features, then added recent rotation or prior-player history. Preprocessing used earlier training rows. The original player-data vintage is reconstructed.</p><div class="table-wrap"><table><thead><tr><th>Season ending</th><th>Common games</th><th>Extra correct winners</th><th>Accuracy change</th><th>Margin MAE · base / added</th><th>Total MAE · base / added</th></tr></thead><tbody>'+Object.entries(st.season).map(([y,v])=>'<tr><th>'+esc(y)+'</th><td>'+v.common_games+'</td><td>'+v.extra_correct+'</td><td>'+num(v.delta_pp)+' pp</td><td>'+num(v.baseline_margin_mae)+' / '+num(v.both_margin_mae)+'</td><td>'+num(v.baseline_total_mae)+' / '+num(v.both_total_mae)+'</td></tr>').join('')+'</tbody></table></div><p class="fine">The added arm combined player rotation and prior-school continuity. Missing history stayed in the evaluation.</p></details>':'';
    const winnerMarket=s.weekly_winner_markets;
    const extras=payload.games.filter(g=>g.league===owner&&g.schedule_revision?.winner_supplement).map(g=>g.schedule_revision.winner_supplement);
    const later=extras.length?' The schedule-revision issue added '+extras.length+' game and '+extras.reduce((n,x)=>n+x.reviewed_team_contracts,0)+' team propositions after a verified schedule change. At that issue, coverage was '+(winnerMarket.primary_games+extras.length)+' of '+winnerMarket.source_games+' games and '+(winnerMarket.eligible_contracts+extras.reduce((n,x)=>n+x.reviewed_team_contracts,0))+' propositions.':'';
    const moneyline=winnerMarket?'<p>'+winnerMarket.primary_games+' games have a binary winner selection across '+winnerMarket.issues.length+' pregame issues. The cards show the decision time for each game. Across both issues, '+winnerMarket.eligible_contracts+' team propositions were reviewed.'+later+'</p>':'';
    return weekly+markets+moneyline+history+study+'<h2>R04 owner research</h2><p>'+s.owner_new_fits.toLocaleString()+' new base fits and '+s.owner_calibrations.toLocaleString()+' calibrations across both tracks.</p>'+
      '<div class="table-wrap"><table><thead><tr><th>Selected objective</th><th>2024–25 validation</th><th>2025–26 validation</th><th>2026–27 replay</th></tr></thead><tbody>'+table+'</tbody></table></div>'+
      '<p class="fine">The two validation seasons had equal selection weights. The 2026–27 outcomes were previously exposed. Point errors are mean absolute errors. The probability-quality row shows the saved Brier score for that selected role. Production promotion remains unverified.</p>'+
      (strata?'<details><summary>Conference matchups on the original replay cohort</summary><div class="table-wrap"><table><thead><tr><th>Observed relationship</th><th>Games</th><th>Winner correct</th><th>Margin MAE</th><th>Total MAE</th></tr></thead><tbody>'+strata+'</tbody></table></div><p class="fine">Both team labels must be known for conference classification. Unknowns remain in the denominator.</p></details>':'')+
      '<details><summary>Evidence and source coverage</summary><p>'+s.replay_rows.toLocaleString()+' completed-game estimates are shown as replays. The R04 archive proves a private return by '+esc(pacificClock(s.durable_by))+'. It contains no original issue journal.</p>'+
      '<p>Observed source games '+s.source_games.toLocaleString()+' · team and player boxes '+s.coverage.player_box.toLocaleString()+' · play-by-play '+s.coverage.play_by_play.toLocaleString()+' · availability observations bound to teams '+s.availability_observations+'.</p>'+
      '<p>'+s.direct_quotes+' games have a matched DraftKings comparison. The R04 model selection had zero admitted, settled Kalshi spread or total contracts. No spread or total accuracy is available for that run.</p></details>';
  }
  function marketHtml(target,market) {
    return '<div class="research-outlook"><span class="research-caption">Kalshi · '+esc(target==='spread'?'Primary spread':target==='winner'?'Primary winner':'Primary total')+'</span><strong>'+esc(market.side)+' · '+pct(market.estimated_side_probability)+'</strong><p>'+esc(market.proposition)+'</p><p class="fine">Snapshot ask for '+esc(market.side)+' '+(prob(market.selected_side_snapshot_ask)?num(100*market.selected_side_snapshot_ask)+'¢':'Unavailable')+' · YES midpoint '+pct(market.baseline_yes_midpoint)+' · model minus YES midpoint '+(finite(market.model_minus_yes_midpoint)?num(100*market.model_minus_yes_midpoint)+' pp':'Unavailable')+'<br>Quote '+esc(pacificClock(market.market_observed_at))+' · decision '+esc(pacificClock(market.issued_at))+'<br>'+market.other_reviewed_strikes+(target==='winner'?' other team proposition.':' additional reviewed strikes.')+' Pending result. Depth and fee-adjusted return unverified.</p>'+(market.later_quote?'<p class="fine">Later comparison at '+esc(pacificClock(market.later_quote.observed_at))+' · selected-side ask '+num(100*market.later_quote.selected_side_ask)+'¢ · model minus YES midpoint '+num(100*market.later_quote.model_minus_yes_midpoint)+' pp.</p>':'')+(market.quote_quality==='boundary_or_one_sided_metadata'?'<p class="fine">A two-sided interior price was unavailable at this decision.</p>':'')+'</div>';
  }
  function weeklyRanks(payload,owner,target,query,date) {
    const needle=(query||'').trim().toLowerCase();
    return scopedPayload(payload,owner).games.filter(g=>marketSelection(g,target)&&(!date||pacificDay(g)===date)&&(!needle||[g.home_team,g.away_team,g.event_id].some(v=>String(v).toLowerCase().includes(needle)))).sort((a,b)=>marketSelection(b,target).estimated_side_probability-marketSelection(a,target).estimated_side_probability||String(a.event_id).localeCompare(String(b.event_id)));
  }
  function researchCard(g) {
    const c=g.research_context;if(!c)return '';
    const p=c.pregame_issue||c.r04_replay, parts=[];
    if(c.home_conference||c.away_conference)parts.push([c.away_conference||'Conference unavailable',c.home_conference||'Conference unavailable'].map(esc).join(' at '));
    if(c.venue)parts.push(esc([c.venue,c.venue_city,c.venue_state].filter(Boolean).join(', ')));
    let html=parts.length?'<p class="game-location">'+parts.join('<br>')+'</p>':'';
    html+=latestPointHtml(g);
    if(p){
      const issued=p.as_issued===true,winner=p.winner_side==='away'?g.away_team:g.home_team;
      html+='<section class="research-outlook"><div class="research-caption">'+(issued?'Original pregame research issue':'R04 completed-game replay')+'</div><strong>'+esc(winner)+' · '+pct(p.win_probability)+'</strong>'+
        '<div class="score-pair"><span>'+esc(g.away_team)+'<b>'+num(p.away_score)+'</b></span><span>'+esc(g.home_team)+'<b>'+num(p.home_score)+'</b></span></div>'+
        '<div class="research-line">Home margin '+num(p.home_minus_away_margin)+' · Total '+num(p.total)+'</div>'+
        (issued?'<p class="fine">Calibrated probability for the chosen side. Winner-accuracy head '+pct(p.winner_accuracy_head_probability)+'.<br>Issued '+esc(pacificClock(p.issue_time))+' · '+esc(p.model_role||'Frozen research model')+'</p>':'<p class="fine">'+(p.correct?'Winner matched the result.':'Winner missed the result.')+' This reconstructed estimate has no original issue timestamp.</p>')+
        '<details><summary>Forecast clocks</summary><p class="fine">Data snapshot '+esc(pacificClock(p.source_cutoff))+'<br>Feature cutoff '+esc(pacificClock(p.feature_cutoff))+'<br>'+(issued?'Pregame research issue '+esc(pacificClock(p.issue_time)):'Private return verified by '+esc(pacificClock(p.private_return_verified_by)))+'</p></details></section>';
    }
    if(c.issue_gap)html+='<p class="missing">Pregame issue unavailable · '+esc(P.label(c.issue_gap))+'</p>';
    for(const target of ['winner','spread','total']){const selection=marketSelection(g,target);if(selection)html+=marketHtml(target,selection);}
    const dk=c.draftkings;if(dk){
      const show=(name,key,fmt)=>dk[key]?'<div>'+name+' <strong>'+fmt(dk[key].value)+'</strong> · '+esc(pacificClock(dk[key].quoted_at))+'</div>':'';
      html+='<details><summary>DraftKings pregame comparison</summary>'+show('Home spread','home_spread',num)+show('Combined total','total',num)+show('Home no-vig probability','home_implied_probability',pct)+'<p class="fine">Source snapshot. Settlement, fees and executable prices were unverified.</p></details>';
    }
    if(c.availability?.length)html+='<details><summary>Reported availability</summary>'+c.availability.map(a=>'<p>'+esc(a.player)+' · '+esc(a.team==='home'?g.home_team:g.away_team)+' · '+esc(a.scope)+'<br><span class="fine">Report date '+esc(a.date_reported)+' · acquired '+esc(pacificClock(a.source_clock))+'</span></p>').join('')+'<p class="fine">Remaining availability is unknown.</p></details>';
    return html;
  }
  function researchSvg(g,owner) {
    const c=g.research_context||{},later=latestPoint(g),p=later?{...later,as_issued:true,issue_time:later.issued_at}:c.pregame_issue||c.r04_replay;
    const title=later?'Latest point forecast':p?.as_issued?'Pregame research issue':p?'Completed-game replay':'Upcoming game';
    const label=owner==='ncaam'?"Men’s college basketball":"Women’s college basketball";
    const lines=[];
    const text=(y,value,size=32,color='#d4e5ee',weight=500)=>lines.push('<text x="84" y="'+y+'" font-size="'+size+'" font-weight="'+weight+'" fill="'+color+'">'+esc(value)+'</text>');
    function team(y,name,score){const words=String(name).split(' '),rows=[''];for(const word of words){const i=rows.length-1;if((rows[i]+' '+word).trim().length>27)rows.push(word);else rows[i]=(rows[i]+' '+word).trim();}rows.forEach((r,i)=>text(y+i*55,r,49,'#ffffff',700));if(finite(score))text(y+140,num(score)+' estimated points',35,'#60eacb',700);}
    text(116,'SPORTS EDGE LAB',32,'#60eacb',700);text(193,label,45,'#ffffff',700);text(263,title,34,'#f3bf7a',650);
    text(358,pacificClock(scheduleTime(g)),36);
    if(g.schedule_revision)text(408,'Tipoff at issue '+pacificClock(g.event_time),24,'#92abc0');
    team(488,g.away_team,p?.away_score);text(772,'AT',26,'#92abc0',700);team(894,g.home_team,p?.home_score);
    text(1180,p?'Home margin '+num(p.home_minus_away_margin)+'   ·   Total '+num(p.total):'Point projections unavailable',38,'#ffffff',700);
    if(p){text(1250,'Selected winner · '+pct(p.win_probability),32,'#60eacb',700);text(1310,String(p.winner_side==='away'?g.away_team:g.home_team).slice(0,45),35,'#ffffff',700);}
    text(1410,c.venue?String(c.venue).slice(0,46):'Venue unavailable',31);text(1470,[c.venue_city,c.venue_state].filter(Boolean).join(', '),31);
    text(1540,'KALSHI PRIMARY SELECTIONS',28,'#f3bf7a',700);
    ['spread','total'].forEach((target,i)=>{const m=c.primary_market_selections?.[target];text(1600+i*61,m?m.side+' · '+pct(m.estimated_side_probability)+' · '+String(m.proposition).slice(0,45):target.toUpperCase()+' · no eligible selection',m?26:28);});
    text(1710,p?.as_issued?'Point issue '+pacificClock(p.issue_time):p?'Retrospective · original issue time unavailable':'Original issue unavailable',26);
    const marketClock=c.primary_market_selections?.spread?.issued_at||c.primary_market_selections?.total?.issued_at;
    if(marketClock)text(1750,'Market decisions '+pacificClock(marketClock),26);
    text(1820,'Sports Edge Lab · Share cards',28,'#92abc0',700);
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" role="img"><title>'+esc(label+' · '+title)+'</title><rect width="1080" height="1920" fill="#091326"/><rect x="36" y="36" width="1008" height="1848" rx="30" fill="#111f37" stroke="#294261"/><g font-family="Arial,Helvetica,sans-serif">'+lines.join('')+'</g></svg>';
  }

  function cardHtml(g,payload,owner){
    if(g.league!==requireOwner(owner))throw Error('Cross-owner card rejected');
    if(g.possible_cross_source_duplicate===true)return '<article class="card"><div class="meta">'+esc(eventTime(scheduleTime(g)))+' · '+esc(ownerName(owner))+'</div><h3>'+esc(g.away_team)+' at '+esc(g.home_team)+'</h3><span class="badge">Unresolved NCAA source observation</span><p class="missing">Possible duplicate across sources. This record is retained separately and is not counted as an additional distinct game.</p><p class="fine">Source status: '+esc(g.source_status)+'<br>Native time precision: '+esc(g.time_precision)+'<br>Observed '+esc(pacificClock(g.source_observed_at))+'<br>'+esc(g.event_id)+'</p><p>No model forecast or market selection is attached.</p></article>';
    if(g.research_context){
      const c=g.research_context,ms=c.primary_market_selections||{};
      const gaps=[!c.pregame_issue&&!c.r04_replay?'Winner and point forecast unavailable':null,
        !marketSelection(g,'winner')?'Kalshi binary winner market unavailable':null,!ms.spread?'Kalshi primary spread unavailable':null,!ms.total?'Kalshi primary total unavailable':null,
        !c.availability?.length?'Player availability unknown':null].filter(Boolean);
      return '<article class="card"><div class="meta">'+esc(eventTime(scheduleTime(g)))+' · '+esc(ownerName(owner))+'</div>'+scheduleNote(g)+'<h3>'+esc(g.away_team)+' at '+esc(g.home_team)+'</h3><span class="badge">'+(g.completed?'Completed in source':inScheduleWeek(g)?'Upcoming at source cutoff':'Observed schedule')+'</span>'+P.observedResultHtml(g,payload)+researchCard(g)+
        (gaps.length?'<details><summary>Coverage gaps</summary><p class="missing">'+gaps.map(esc).join('<br>')+'</p></details>':'')+
        '<p class="fine">Source observed '+esc(pacificClock(g.source_observed_at))+'</p><div class="downloads"><button data-card="'+esc(g.event_id)+'" data-format="png">Download iPhone PNG</button><button data-card="'+esc(g.event_id)+'" data-format="svg">SVG</button></div></article>';
    }
    const audit=contractAudit(g),state=P.gameState(g,payload),w=g.winner;
    const win=w&&prob(w.side_probability)?esc(w.team)+' · '+pct(w.side_probability):'Unavailable';
    const alternatives=g.kalshi_positions||[],missing=[...(g.missing_inputs||[])];
    if(audit.issues.size)missing.push('Saved contract probabilities failed presentation checks; affected positions are unavailable.');
    return '<article class="card"><div class="meta">'+esc(eventTime(scheduleTime(g)))+' · '+esc(ownerName(owner))+'</div>'+scheduleNote(g)+'<h3>'+esc(g.away_team)+' at '+esc(g.home_team)+'</h3><span class="badge">'+esc(state.label)+'</span><p class="fine">'+esc(state.detail)+' · '+esc(P.evaluationLabel(g,payload))+'</p>'+P.observedResultHtml(g,payload)+researchCard(g)+
      (g.research_context&&(g.research_context.r04_replay||g.research_context.pregame_issue)?'':'<div class="models"><div class="model winner"><span class="label">Predicted winner</span><div class="number">'+win+'</div><div class="fine">'+(w?.calibration_proven===true?'Saved calibrated probability':'Calibration evidence unavailable for this row')+'</div></div><div class="model"><span class="label">Expected home − away margin</span><div class="number">'+num(g.expected_home_minus_away_margin)+'</div><div class="fine">'+esc(g.margin_named_favorite||'Named favorite unavailable')+'</div></div><div class="model"><span class="label">Expected combined total</span><div class="number">'+num(g.expected_total)+'</div></div></div>'+forecastDetails(g))+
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
    return g.research_context?researchSvg(g,owner):P.cardSvg(g,payload);
  }
  function publicationLabel(origin){return origin==='https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site'?'Public board served':'Preview / source review';}
  function executionHtml(status,owner,origin=''){
    const row=validateStatus(status,owner),q=row.qualification,a=row.latest_owner_attempt,release=releaseLabel(status);
    const withdrawn=status.readiness==='WITHDRAWN_PENDING_CORRECTION';
    const diagnostic=q.status==='PASS'?q.real_data_diagnostic_fits+' diagnostic fits · '+q.calibrations+' calibrations · '+q.exact_reuses+' exact reuses':'Final native receipt not yet attached';
    return '<div><span class="label">Replacement runtime · '+esc(release)+'</span><strong class="'+(withdrawn?'missing':q.status==='PASS'?'success':'status')+'">'+(withdrawn?'Withdrawn · correction pending':qualificationLabel(q,release))+'</strong><span class="fine">'+esc(diagnostic)+'</span></div><div><span class="label">Latest observed owner run · '+esc(a.release.split('_').at(-1))+'</span><strong>'+attemptLabel(a)+'</strong><span class="fine">'+esc(attemptFits(a))+'<br>Observed '+esc(pacificClock(a.status_observed_at_utc||a.completed_at_utc))+'</span></div><div><span class="label">New campaign · '+esc(release)+'</span><strong>'+esc(campaignLabel(status,owner))+'</strong><span class="fine">'+(withdrawn?'Owner commands withdrawn':'Main-run state is separate from qualification')+' · issued game research shown below</span></div><div><span class="label">Publication</span><strong>'+publicationLabel(origin)+'</strong><span class="fine">Deployment receipt recorded separately</span></div>';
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
    const bytes=await response.arrayBuffer();
    async function verify(buffer,pin){
      if(buffer.byteLength!==pin.bytes)throw Error('Saved game file size differs from the pinned snapshot');
      const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',buffer)),b=>b.toString(16).padStart(2,'0')).join('');
      if(hash!==pin.sha256)throw Error('Saved game file hash differs from the pinned snapshot');
    }
    let content=bytes;
    if(expected.encoding==='gzip'){
      if(!digest(expected.decoded?.sha256)||!Number.isSafeInteger(expected.decoded.bytes)||expected.decoded.bytes<=0)throw Error('Decoded game snapshot pin unavailable');
      if(bytes.byteLength!==expected.decoded.bytes){
        await verify(bytes,expected);
        const decompressed=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
        content=await new Response(decompressed).arrayBuffer();
      }
      await verify(content,expected.decoded);
    }else await verify(bytes,expected);
    return JSON.parse(new TextDecoder().decode(content));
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
      payload=await verifiedPayload(await fetch(displayed.path,{cache:'no-store'}),displayed);if(status.observed_board)validateObservedPayload(payload,displayed);payload=withScheduleRevisions(payload,status.schedule_revisions,displayed.sha256);payload=withWeeklyMarkets(payload,status.weekly_market_updates,displayed.sha256);
      if(status.weekly_point_updates){const later=status.weekly_point_updates;payload=withPointIssues(payload,await verifiedPayload(await fetch(later.path,{cache:'no-store'}),later),displayed.sha256);}
      const scoped=scopedPayload(payload,owner);
      $('observed-count').textContent=scoped.games.length.toLocaleString();$('completed-count').textContent=scoped.games.filter(g=>g.completed).length.toLocaleString();
      $('week-count').textContent=scoped.games.filter(inScheduleWeek).length.toLocaleString();$('forecast-count').textContent=scoped.games.filter(g=>g.research_context?.pregame_issue?.as_issued||g.winner&&prob(g.winner.side_probability)).length.toLocaleString();
      $('data-state').textContent=payload.research_summary?'Verified schedule, source comparisons and saved research loaded. Replays and time-stamped pregame issues have separate labels.':status.observed_board?'Verified source observations loaded. Qualification predictions are withheld; the original dated board remains available.':'Verified saved source loaded. Qualification status does not refresh its game rows or forecasts.';
      const summary=$('owner-research-summary');if(summary){summary.innerHTML=researchPanel(payload,owner);summary.hidden=!summary.innerHTML;}
      const conference=$('conference');if(conference){const names=new Set(scoped.games.flatMap(g=>[g.research_context?.away_conference,g.research_context?.home_conference]).filter(Boolean));for(const name of [...names].sort()){const option=document.createElement('option');option.value=name;option.textContent=name;conference.appendChild(option);}}
      const sourceEvidence=$('observed-source-evidence');if(sourceEvidence){sourceEvidence.hidden=!status.observed_board;if(status.observed_board){const e=payload.source_projection.owner_evidence[owner];sourceEvidence.innerHTML='<h2>Current source inventory</h2><p>'+scoped.games.length.toLocaleString()+' distinct source-bound game identities · '+e.unresolved_source_records.toLocaleString()+' unresolved NCAA observations retained separately.</p><p class="missing">The official game census remains unverified. Unknown status, phase and opponent-division coverage remain explicit; no qualification predictions were published.</p><p class="fine">Use the unresolved-source view to inspect possible duplicates without adding them to the game denominator. Source queries covered '+esc(e.source_query_start)+' through '+esc(e.source_query_end)+'.</p>';}}
      $('coverage').innerHTML='<div class="table-wrap"><table><thead><tr><th>Season ending</th><th>Winner correct / settled</th><th>Accuracy</th><th>Completed manifest</th><th>Missing winner</th></tr></thead><tbody>'+scoped.coverage.map(c=>'<tr><td>'+esc(c.season_end_year)+'</td><td>'+esc(c.winner_correct)+' / '+esc(c.winner_settled)+'</td><td>'+pct(c.winner_accuracy)+'</td><td>'+esc(c.completed_games)+'</td><td>'+esc(c.winner_missing_games?.length)+'</td></tr>').join('')+'</tbody></table></div>';
      const freshMarkets=payload.research_summary?.[owner]?.weekly_markets;const ledger=settlementLedger(payload,owner);$('settlement-ledger').innerHTML=ledger.length?'<div class="table-wrap"><table><thead><tr><th>Target</th><th>Saved status</th><th>Contract records</th><th>Correct / settled</th></tr></thead><tbody>'+ledger.map(r=>'<tr><td>'+esc(P.label(r.target))+'</td><td>'+esc(r.status)+'</td><td>'+r.records+'</td><td>'+(r.settled?r.correct+' / '+r.settled:'Not a normal resolved grade')+'</td></tr>').join('')+'</tbody></table></div>':(freshMarkets?'<p>'+freshMarkets.reviewed_contracts+' prospective reviewed contracts across '+freshMarkets.games+' games. No resolved outcomes were observed at the original issuance cutoff.</p>':'<p class="empty">No observed contract records are available in this saved owner snapshot.</p>');
      function renderRanks(){
        for(const target of ['spread','total']){
          const week=weeklyRanks(payload,owner,target,$('search').value,$('game-date')?.value);
          if(week.length){
            $(target+'-ranks').innerHTML=mode==='net'?'<p class="empty">Fee-adjusted rankings require verified executable prices, depth and fees.</p>':'<p class="fine">Highest estimated side probabilities among '+week.length+' primary selections. All eligible games are in the game board.</p>'+week.slice(0,4).map(g=>'<article class="rank-row"><strong>'+esc(g.away_team)+' at '+esc(g.home_team)+'</strong>'+marketHtml(target,g.research_context.primary_market_selections[target])+'</article>').join('');
            continue;
          }
          const board=savedProbabilityBoard(payload,owner,target,$('search').value),net=P.returnBoard(payload,{league:owner,query:$('search').value});
          let html='',shown=0;
          if(mode==='probability')for(const {saved,game,position}of board.rows){const best=P.bestReturn(position);shown++;html+='<article class="rank-row"><span class="label">Saved probability rank #'+saved.rank+'</span><strong>'+esc(game.away_team)+' at '+esc(game.home_team)+'</strong><div class="choices"><div><span class="label">Most probable side</span>'+esc(saved.side)+' · '+pct(saved.probability)+'</div><div><span class="label">Best priced return</span>'+(best?esc(best.side)+' · $'+best.net.toFixed(4)+' after fees':'Unavailable · price/fee evidence missing')+'</div></div><p class="fine">'+esc(position.proposition)+'<br>'+esc(P.forecastHorizon(position))+' · '+esc(position.model_id)+'</p></article>';}
          else for(const row of net.rows.filter(r=>r.target===(target==='spread'?'Spread':'Total'))){const game=scoped.games.find(g=>String(g.event_id)===String(row.eventId)),p=game?.['preferred_'+target];if(!game||!contractAudit(game).position(p))continue;shown++;html+='<article class="rank-row"><span class="label">Saved net-return rank #'+row.rank+'</span><strong>'+esc(row.game)+'</strong><div class="choices"><div><span class="label">Most probable side</span>'+(row.most?esc(row.most.side)+' · '+pct(row.most.probability):'Unavailable')+'</div><div><span class="label">Best quoted side</span>'+esc(row.best.side)+' · $'+row.best.net.toFixed(4)+' after fees</div></div><p class="fine">Ask $'+row.best.ask.toFixed(4)+' · fee $'+row.best.fee.toFixed(4)+'<br>Quote observed '+esc(row.best.quoteTime)+'</p></article>';}
          const sourceCount=mode==='probability'?(payload.rankings?.[owner]?.[target]||[]).length:(payload.rankings?.[owner]?.net_return||[]).filter(r=>r.target===(target==='spread'?'margin':'total')).length;
          $(target+'-ranks').innerHTML='<p class="fine">'+shown+' supported rows in this view · '+sourceCount+' saved owner rank rows. Other observed games and unavailable inputs remain in the all-game board.</p>'+(html||'<p class="empty">No supported saved '+(mode==='probability'?'probability rankings':'price-and-fee rankings')+' for this owner and filter. All game rows remain below.</p>');
        }
      }
      function render(){const current=pageRows(payload,owner,{view:$('view').value,sort:$('sort').value,query:$('search').value,conference:$('conference')?.value,date:$('game-date')?.value,page});page=current.page;
        $('count').textContent=current.total.toLocaleString()+($('view').value==='source_inventory'?' unresolved source observations · excluded from distinct-game counts':' games · unavailable inputs remain visible');$('cards').innerHTML=current.rows.map(g=>cardHtml(g,payload,owner)).join('')||'<p class="empty">No saved row matches this filter. This does not establish that no games are scheduled.</p>';
        $('page').textContent=(page+1)+' / '+current.pages;$('previous').disabled=page===0;$('next').disabled=page===current.pages-1;renderRanks();}
      ['view','sort','search','conference','game-date'].forEach(id=>$(id)?.addEventListener('input',()=>{page=0;render();}));$('previous').onclick=()=>{page--;render();};$('next').onclick=()=>{page++;render();};
      document.querySelectorAll('[data-rank-mode]').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.rankMode;document.querySelectorAll('[data-rank-mode]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));renderRanks();}));
      $('cards').addEventListener('click',event=>{const b=event.target.closest('[data-card]');if(!b)return;const g=scoped.games.find(g=>String(g.event_id)===b.dataset.card);try{if(!g)throw Error('Saved owner/game identity unavailable');download(g,payload,owner,b.dataset.format);$('download-status').textContent='';}catch(error){$('download-status').textContent=error.message;}});render();
    }catch(error){$('data-state').textContent=error.message+'. The original saved board is retained at the link above. No substitute game rows or picks were created.';$('data-state').classList.add('missing');}
  }
  return Object.freeze({eventTime,pacificClock,pacificDay,scheduleTime,withScheduleRevisions,withWeeklyMarkets,withPointIssues,requireOwner,qualificationLabel,publicationLabel,displayBoard,validateStatus,validateObservedPayload,scopedPayload,contractAudit,rowsFor,pageRows,settlementLedger,savedProbabilityBoard,cardHtml,gameSvg,researchPanel,weeklyRanks,executionHtml,recoveryHtml,currentSourcesHtml,verifiedPayload,start});
});
