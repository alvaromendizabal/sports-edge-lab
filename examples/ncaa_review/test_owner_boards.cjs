/* Invented display fixtures plus the pinned, already-public saved game payload.
 * No fits, provider retrievals, trading or outcome updates. */
'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
global.NCAAShareCardPresentation=require('../../docs/ncaa/share_cards_presentation.js');
const B=require('../../docs/ncaa/owner_boards.js');
function position(extra={}){return {contract_id:'SYNTHETIC-CONTRACT',target:'margin',coordinate:'home_minus_away',operator:'gt',strike:7,model_id:'SYNTHETIC-MODEL',horizon_minutes:60,feature_cutoff:'2026-12-01T17:00:00Z',forecast_issued_at:'2026-12-01T18:00:00Z',primary_strike:true,selected_side:'YES',selected_side_probability:.7,yes_probability:.7,no_probability:.3,proposition:'Invented Home wins by more than 7',candidate_status:'POINT_SIDE_BASELINE',status:'pending',...extra};}
function game(owner='ncaam',id='SYNTHETIC-SHARED-ID',p=null){return {league:owner,event_id:id,home_team:owner==='ncaam'?'Invented Men Home':'Invented Women Home',away_team:'Invented Away',event_time:'2026-12-03T20:00:00Z',event_time_pacific:'2026-12-03T12:00:00-08:00',source_observed_at:'2026-12-01T19:15:30.818881Z',source_sha256:'1'.repeat(64),source_status:'scheduled',completed:false,this_week_pacific:true,winner:null,expected_home_minus_away_margin:null,expected_total:null,kalshi_positions:p?[p]:[],preferred_spread:p,preferred_total:null,missing_inputs:['Qualified forecast unavailable'],predictions:[],evaluation_role:'CURRENT_PREGAME'};}
function payload(games=[game(),game('ncaaw')]){return {schema:'sel.ncaa.r58.all_game_cards.v1',product:'Spread & Totals',games,asof_utc:'2026-12-01T19:15:30.850792Z',presentation_review_prepared_at:'2026-12-01T19:34:32.637098Z',release_source_sha256:'2'.repeat(64),source_projection:{release_label:'Invented source fixture'},coverage:[{league:'ncaam',season_end_year:2027},{league:'ncaaw',season_end_year:2027}],rankings:{ncaam:{spread:[],total:[],net_return:[]},ncaaw:{spread:[],total:[],net_return:[]}}};}
function status(){
 const s=JSON.parse(fs.readFileSync(path.join(__dirname,'../../docs/ncaa/owner_execution_status.json'),'utf8'));
 Object.assign(s,{schema:'sel.ncaa.separate_owner.execution_status.v2',release:'NCAA_V13_FRONTIER_R03',canonical_source_sha256:'6'.repeat(64),canonical_source_bytes:1234,readiness:'PENDING_FINAL_QUALIFICATION',owner_commands_delivered:false});
 delete s.observed_board;delete s.prepared_research_scope;
 for(const [owner,row] of Object.entries(s.owners)){
  delete row.predecessor_recovery;delete row.registered_campaign;
  row.campaign={release:s.release,status:'AWAITING_OWNER_LAUNCH',main_runs:0,owner_scientific_fit_credit:0};
  row.owner_command_delivered=false;row.historical_qualification={source_sha256:'2'.repeat(64)};
  Object.assign(row.current_sources,{source_sha256:'2'.repeat(64),evidence_release:'NCAA_V13_FRONTIER_R01',evidence_role:'PRESERVED_PRIOR_SOURCE_SAMPLE'});
  row.latest_owner_attempt={owner,release:'NCAA_V13_FRONTIER_R02',status:'RUNNING',run_id:'INVENTED_OWNER_RUN',source_sha256:'3'.repeat(64),evidence_sha256:'4'.repeat(64),owner_main_launched:true,started_at_utc:'2026-12-03T19:55:00Z',status_observed_at_utc:'2026-12-03T20:05:00Z',completed_at_utc:null,new_scientific_fits:55,fit_count_basis:'INVENTED_FIXTURE_ARTIFACT_COUNT',status_summary:'Invented observed main execution',verified_returns:[]};
  row.historical_owner_attempts=[];
  row.qualification={status:'PENDING_FINAL_RECEIPT',source_sha256:s.canonical_source_sha256,receipt_sha256:null,qualified_at_utc:null,three_minute_occupancy_gate:'NOT_RUN'};
 }
 return s;
}
function qualify(s,owner){Object.assign(s.owners[owner].qualification,{status:'PASS',receipt_sha256:'4'.repeat(64),qualified_at_utc:'2026-12-03T21:00:00Z',real_data_diagnostic_fits:10,calibrations:4,exact_reuses:2,interruption_recovery_verified:true,publication_recovery_verified:true,worker_cpu_seconds:25.6,peak_scientific_workers:4,three_minute_occupancy_gate:'NOT_PROVEN'});}

test('separate owner membership preserves shared event IDs and every original record',()=>{
 const data=payload(),original=JSON.stringify(data),men=B.scopedPayload(data,'ncaam'),women=B.scopedPayload(data,'ncaaw');
 assert.equal(men.games.length,1);assert.equal(women.games.length,1);assert.strictEqual(men.games[0],data.games[0]);assert.strictEqual(women.games[0],data.games[1]);
 assert.deepEqual(Object.keys(men.rankings),['ncaam']);assert.equal(women.coverage[0].league,'ncaaw');assert.equal(JSON.stringify(data),original);
});
test('all-game views retain missing forecasts, unknown event clocks and completed rows',()=>{
 const missing=game('ncaam','SYNTHETIC-MISSING');missing.event_time=null;missing.this_week_pacific=false;
 const completed=game('ncaam','SYNTHETIC-COMPLETED');completed.completed=true;
 const data=payload([game(),missing,completed,game('ncaaw')]);
 assert.equal(B.rowsFor(data,'ncaam',{view:'all'}).length,3);assert.equal(B.rowsFor(data,'ncaam',{view:'completed'}).length,1);assert.equal(B.rowsFor(data,'ncaaw',{view:'all'}).length,1);
 assert.equal(B.rowsFor(data,'ncaam',{view:'all',query:'SYNTHETIC-MISSING'})[0],missing);
});
test('foreign owners and within-owner duplicate identities are rejected',()=>{
 assert.throws(()=>B.scopedPayload(payload(),'nba'));assert.throws(()=>B.scopedPayload(payload([game(),game()]),'ncaam'));
 assert.throws(()=>B.scopedPayload(payload([game('nba')]),'ncaam'));
});
test('pagination renders bounded owner pages while retaining every filtered identity',()=>{
 const games=Array.from({length:37},(_,i)=>game('ncaam','INVENTED-'+String(i).padStart(2,'0'))),data=payload([...games,game('ncaaw')]),seen=[];
 for(let page=0;page<3;page++){
  const current=B.pageRows(data,'ncaam',{view:'all',page});assert.equal(current.total,37);assert.equal(current.pages,3);assert(current.rows.length<=18);
  const html=current.rows.map(g=>B.cardHtml(g,data,'ncaam')).join('');assert((html.match(/<article class="card">/g)||[]).length<=18);seen.push(...current.rows.map(g=>g.event_id));
 }
 assert.deepEqual(new Set(seen),new Set(games.map(g=>g.event_id)));assert.equal(seen.length,37);
 assert.equal(B.pageRows(data,'ncaam',{view:'all',page:99}).page,2);assert.equal(B.pageRows(data,'ncaam',{view:'all',query:'INVENTED-36'}).rows.length,1);
});
test('unresolved source observations do not inflate the distinct-game denominator',()=>{
 const data=payload();data.source_projection.schema='sel.ncaa.public_observed_union.v1';data.official_full_census_verified=false;data.new_forecasts_created=0;
 const row={league:'ncaam',event_id:'ncaam:ncaa:contest:999',home_team:'Invented Home',away_team:'Invented Away',event_time:null,event_time_pacific:null,source_observed_at:'2026-12-03T20:00:00Z',source_sha256:'8'.repeat(64),source_status:'scheduled',time_precision:'unknown',possible_cross_source_duplicate:true,not_additional_distinct_game:true,forecasts_available:false};
 data.unresolved_source_records=[row];const descriptor={per_owner:{ncaam:{games:1,completed:0,captured_week:1,unresolved_source_records:1},ncaaw:{games:1,completed:0,captured_week:1,unresolved_source_records:0}}};B.validateObservedPayload(data,descriptor);
 assert.equal(B.rowsFor(data,'ncaam',{view:'all'}).length,1);assert.equal(B.pageRows(data,'ncaam',{view:'source_inventory'}).rows[0],row);assert.equal(B.rowsFor(data,'ncaaw',{view:'source_inventory'}).length,0);
 assert.match(B.cardHtml(row,data,'ncaam'),/Time unavailable/);assert.throws(()=>B.gameSvg(row,data,'ncaam'),/not forecast game cards/);
 row.not_additional_distinct_game=false;assert.throws(()=>B.validateObservedPayload(data,descriptor),/denominator/);row.not_additional_distinct_game=true;
 data.games[0].expected_total=145;assert.throws(()=>B.validateObservedPayload(data,descriptor),/Qualification forecasts/);
});
test('empty forecast fields remain unavailable and do not become default picks or zeros',()=>{
 const g=game(),data=payload([g]),before=JSON.stringify(data),html=B.cardHtml(g,data,'ncaam');
 assert.match(html,/Predicted winner/);assert.match(html,/Expected combined total/);assert.match(html,/Unavailable/);assert.doesNotMatch(html,/0\.00|50\.0%|YES ·/);
 assert.equal(JSON.stringify(data),before);assert.throws(()=>B.cardHtml(g,data,'ncaaw'),/Cross-owner/);
});
test('invalid offered sides and complementary probabilities stay unavailable',()=>{
 for(const patch of [{selected_side:'PUSH'},{no_probability:.4},{selected_side_probability:.8},{coordinate:'unverified'},{selected_side:'NO',selected_side_probability:.3}]){
  const p=position(patch),g=game('ncaam','SYNTHETIC',p),data=payload([g]),audit=B.contractAudit(g);
  assert(audit.issues.has(p));assert.equal(audit.position(p),null);assert.throws(()=>B.gameSvg(g,data,'ncaam'),/unchecked/);
  assert.doesNotMatch(B.cardHtml(g,data,'ncaam'),/PUSH ·|80\.0%/);
 }
});
test('comparable strike ladders are monotone and exact opposite orientations complement',()=>{
 const low=position(),high=position({contract_id:'SYNTHETIC-HIGH',strike:9,yes_probability:.8,no_probability:.2,selected_side_probability:.8});
 const g=game('ncaam','SYNTHETIC',low);g.kalshi_positions.push(high);assert.equal(B.contractAudit(g).issues.size,2);
 const away=position({contract_id:'SYNTHETIC-AWAY',coordinate:'away_minus_home',operator:'ge',strike:-7,yes_probability:.3,no_probability:.7,selected_side:'NO',selected_side_probability:.7});
 g.kalshi_positions=[low,away];assert.equal(B.contractAudit(g).issues.size,0);
 away.yes_probability=.4;away.no_probability=.6;away.selected_side_probability=.6;assert.equal(B.contractAudit(g).issues.size,2);
 const inclusive=position({contract_id:'SYNTHETIC-INCLUSIVE',operator:'ge',yes_probability:.6,no_probability:.4,selected_side_probability:.6});
 g.kalshi_positions=[low,inclusive];assert.equal(B.contractAudit(g).issues.size,2);
});
test('different fitted models and horizons do not create false comparable-strike claims',()=>{
 const a=position(),b=position({contract_id:'SYNTHETIC-OTHER',model_id:'SYNTHETIC-OTHER-MODEL',strike:9,yes_probability:.9,no_probability:.1,selected_side_probability:.9});
 const g=game('ncaam','SYNTHETIC',a);g.kalshi_positions.push(b);assert.equal(B.contractAudit(g).issues.size,0);
});
test('saved ranks remain exact and cannot be manufactured or moved across owners',()=>{
 const p=position(),g=game('ncaam','SYNTHETIC',p),data=payload([g,game('ncaaw','SYNTHETIC')]);
 data.rankings.ncaam.spread=[{rank:5,event_id:g.event_id,contract_id:p.contract_id,side:'YES',probability:.7}];
 const board=B.savedProbabilityBoard(data,'ncaam','spread');assert.equal(board.rows.length,1);assert.equal(board.rows[0].saved.rank,5);assert.equal(B.savedProbabilityBoard(data,'ncaaw','spread').rows.length,0);
 data.rankings.ncaam.spread[0].side='NO';assert.equal(B.savedProbabilityBoard(data,'ncaam','spread').rows.length,0);assert.equal(data.games.length,2);
});
test('saved resolved NO remains a win while pending and void records stay separate',()=>{
 const no=position({selected_side:'NO',selected_side_probability:.7,yes_probability:.3,no_probability:.7,status:'settled',selection_correct:true});
 const g=game('ncaam','SYNTHETIC',no);g.completed=true;g.actual_outcomes={margin:7,total:147,win:1};
 g.kalshi_positions.push(position({contract_id:'SYNTHETIC-PENDING',status:'pending',selection_correct:true}),position({contract_id:'SYNTHETIC-VOID',status:'void',selection_correct:true}));
 const ledger=B.settlementLedger(payload([g,game('ncaaw')]),'ncaam'),resolved=ledger.find(r=>r.status==='normal resolved');
 assert.equal(resolved.correct,1);assert.equal(resolved.settled,1);assert.equal(ledger.find(r=>r.status==='pending').settled,0);assert.equal(ledger.find(r=>r.status==='void').settled,0);
});
test('replacement qualification stays separate from a real observed prior owner run',()=>{
 const s=status();B.validateStatus(s,'ncaam');assert.equal(B.qualificationLabel(s.owners.ncaaw.qualification,'R03'),'R03 qualification pending');
 const q=s.owners.ncaam.qualification;q.status='PASS';assert.throws(()=>B.validateStatus(s,'ncaam'),/exact completed receipt/);
 qualify(s,'ncaam');
 B.validateStatus(s,'ncaam');assert.match(B.executionHtml(s,'ncaam'),/R03 runtime qualified/);assert.match(B.executionHtml(s,'ncaam'),/55 observed scientific fits/);assert.match(B.executionHtml(s,'ncaam'),/Latest observed owner run · R02/);
 assert.doesNotMatch(B.executionHtml(s,'ncaam'),/0 main runs|Latest owner execution · R01/);
 q.source_sha256='5'.repeat(64);assert.throws(()=>B.validateStatus(s,'ncaam'),/source/);q.source_sha256=s.canonical_source_sha256;
 s.owners.ncaam.campaign.main_runs=1;assert.throws(()=>B.validateStatus(s,'ncaam'),/newer owner campaign/);
});
test('ready release requires both source-bound receipts and each delivered owner command',()=>{
 const s=status();qualify(s,'ncaam');s.owners.ncaam.owner_command_delivered=true;B.validateStatus(s,'ncaam');
 s.readiness='QUALIFIED_AWAITING_OWNER_LAUNCH';assert.throws(()=>B.validateStatus(s,'ncaam'),/both owner qualification/);qualify(s,'ncaaw');B.validateStatus(s,'ncaam');
 s.owner_commands_delivered=true;assert.throws(()=>B.validateStatus(s,'ncaam'),/both qualified owner commands/);s.owners.ncaaw.owner_command_delivered=true;B.validateStatus(s,'ncaam');
 s.owners.ncaaw.qualification.source_sha256='9'.repeat(64);assert.throws(()=>B.validateStatus(s,'ncaam'),/source/);
});
test('short finite work does not prove the three-minute occupancy gate',()=>{
 const s=status();qualify(s,'ncaam');const q=s.owners.ncaam.qualification;q.three_minute_occupancy_gate='PASS';assert.throws(()=>B.validateStatus(s,'ncaam'),/Occupancy PASS/);
 q.occupancy_evidence={eligible_seconds:179,useful_fit_fraction:.9,receipt_sha256:'7'.repeat(64)};assert.throws(()=>B.validateStatus(s,'ncaam'),/Occupancy PASS/);
 q.occupancy_evidence.eligible_seconds=180;q.occupancy_evidence.useful_fit_fraction=.8;B.validateStatus(s,'ncaam');
});
test('public status rejects private paths and invented completion of a running owner attempt',()=>{
 const s=status();s.owners.ncaam.latest_owner_attempt.status_summary='s3://invented-private/path';assert.throws(()=>B.validateStatus(s,'ncaam'),/Private paths/);
 delete s.owners.ncaam.latest_owner_attempt.status_summary;s.owners.ncaam.latest_owner_attempt.status='COMPLETED_VERIFIED';assert.throws(()=>B.validateStatus(s,'ncaam'),/stop clock/);
});
test('partial owner execution retains positive observed fits and requires its actual stop clock',()=>{
 const s=status(),a=s.owners.ncaam.latest_owner_attempt;
 Object.assign(a,{status:'PARTIAL_RESUMABLE',completed_at_utc:'2026-12-03T20:00:00Z',new_scientific_fits:53});B.validateStatus(s,'ncaam');
 assert.match(B.executionHtml(s,'ncaam'),/Partial · resumable/);assert.match(B.executionHtml(s,'ncaam'),/53 observed scientific fits/);
 a.completed_at_utc=null;assert.throws(()=>B.validateStatus(s,'ncaam'),/stop clock/);
});
test('unverified completion keeps observed fits without inventing source or start evidence',()=>{
 const s=status(),a=s.owners.ncaaw.latest_owner_attempt;
 Object.assign(a,{status:'STATUS_NOT_VERIFIED',source_sha256:null,started_at_utc:null,new_scientific_fits:60});B.validateStatus(s,'ncaaw');
 assert.match(B.executionHtml(s,'ncaaw'),/Completion unverified/);assert.match(B.executionHtml(s,'ncaaw'),/60 observed scientific fits/);
 a.status='COMPLETED_VERIFIED';assert.throws(()=>B.validateStatus(s,'ncaaw'),/observed-run evidence/);
});
test('R04 pending qualification never claims owner launch is prepared',()=>{
 const s=status();s.release='NCAA_V13_FRONTIER_R04';for(const row of Object.values(s.owners))row.campaign.release=s.release;
 B.validateStatus(s,'ncaam');assert.match(B.executionHtml(s,'ncaam'),/R04 qualification pending/);
 assert.match(B.executionHtml(s,'ncaam'),/Qualification and command pending/);assert.doesNotMatch(B.executionHtml(s,'ncaam'),/Owner launch prepared/);
});
test('predecessor component recovery never changes newest-attempt fit credit',()=>{
 const s=status(),row=s.owners.ncaaw;row.latest_owner_attempt.new_scientific_fits=null;
 row.predecessor_recovery={status:'PASS',owner:'ncaaw',source_sha256:s.canonical_source_sha256,receipt_sha256:'a'.repeat(64),base_model_components:60,calibrator_components:0,completed_worker_envelopes_without_parent_commit:10,original_indexes_unchanged:true,actual_new_fit_credit:0,actual_calibration_credit:0,staging_is_not_actual_reuse:true,scope:'PREDECESSOR_COMPONENT_INTEGRITY_AND_STAGING_NOT_NEWEST_ATTEMPT_FIT_COUNT'};
 B.validateStatus(s,'ncaaw');assert.match(B.executionHtml(s,'ncaaw'),/Fit count unavailable/);
 assert.match(B.recoveryHtml(s,'ncaaw'),/60 base-model components and 0 calibrator components/);
 row.predecessor_recovery.actual_new_fit_credit=60;assert.throws(()=>B.validateStatus(s,'ncaaw'),/new owner fit or reuse credit/);
});
test('prepared fit budgets cannot acquire completion credit',()=>{
 const s=status();s.prepared_research_scope={status:'SEALED_SOURCE_DEFAULTS_NOT_COMPLETED_RESEARCH',source_sha256:s.canonical_source_sha256,receipt_sha256:'b'.repeat(64),maximum_new_fit_contexts_per_owner:32,canonical_fit_context_budget:24,exploratory_fit_context_budget:8,maximum_calibration_contexts_per_track:5,maximum_feature_candidates:100,scientific_fit_credit:0,all_features_or_models_exhausted:false,registered_estimator_families:['invented'],training_windows:['invented'],source_dependent_branches:[],deferred_branches:[]};
 B.validateStatus(s,'ncaam');assert.match(B.recoveryHtml(s,'ncaam'),/Default ceiling per owner: 32 new fit contexts/);
 s.prepared_research_scope.scientific_fit_credit=32;assert.throws(()=>B.validateStatus(s,'ncaam'),/zero completion credit/);
});
test('a source-bound observed current owner run replaces the pending launch state',()=>{
 const s=status(),row=s.owners.ncaam,a=row.latest_owner_attempt;Object.assign(a,{release:s.release,source_sha256:s.canonical_source_sha256});
 assert.throws(()=>B.validateStatus(s,'ncaam'),/exact observed run/);
 Object.assign(row.campaign,{main_runs:1,status:a.status,run_id:a.run_id,evidence_sha256:a.evidence_sha256,asof_utc:a.status_observed_at_utc,owner_scientific_fit_credit:null});
 B.validateStatus(s,'ncaam');assert.doesNotMatch(B.executionHtml(s,'ncaam'),/Owner launch prepared/);
 for(const owner of ['ncaam','ncaaw']){qualify(s,owner);s.owners[owner].owner_command_delivered=true;}
 Object.assign(s,{readiness:'QUALIFIED_AWAITING_OWNER_LAUNCH',owner_commands_delivered:true});assert.throws(()=>B.validateStatus(s,'ncaam'),/cannot remain awaiting/);
 s.readiness='QUALIFIED_OWNER_EXECUTION_AVAILABLE';B.validateStatus(s,'ncaam');row.campaign.evidence_sha256='9'.repeat(64);
 assert.throws(()=>B.validateStatus(s,'ncaam'),/exact observed run/);
});
test('registration keeps its owner receipt and cannot count as completed research',()=>{
 const s=status();qualify(s,'ncaam');const row=s.owners.ncaam;
 row.registered_campaign={status:'REGISTERED_NOT_EXECUTED',owner:'ncaam',source_sha256:s.canonical_source_sha256,receipt_sha256:'c'.repeat(64),qualification_receipt_sha256:'4'.repeat(64),asof_utc:'2026-12-03T20:00:00Z',registered_contexts:8,canonical_contexts:6,exploratory_contexts:2,recipe_descriptors:10,recipes_with_contexts:3,feature_candidates:20,cataloged_feature_views:4,distinct_training_contexts:2,direct_market_contexts:0,calibrator_task_ids_materialized:0,new_fit_credit:0,new_calibration_credit:0,main_launch_must_refresh_and_reregister:true,all_catalog_views_claimed_in_each_track:false,source_family_gaps:['invented_missing_source'],direct_market_status:'BLOCKED_NO_AUTHENTIC_CONTRACT_ROWS'};
 B.validateStatus(s,'ncaam');assert.match(B.recoveryHtml(s,'ncaam'),/8 fit contexts are registered/);assert.match(B.recoveryHtml(s,'ncaam'),/zero new fit or calibration credit/);
 row.registered_campaign.new_fit_credit=8;assert.throws(()=>B.validateStatus(s,'ncaam'),/Registration counts/);
});
test('cached Pacific formatting keeps daylight-saving transition output unchanged',()=>{
 const P=B;
 for(const stamp of ['2026-03-08T09:30:00Z','2026-03-08T10:30:00Z','2026-11-01T08:30:00Z','2026-11-01T09:30:00Z']){
  const date=new Date(stamp),format=options=>new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',...options}).format(date);
  assert.equal(P.eventTime(stamp),format({weekday:'short',month:'short',day:'numeric'})+' · '+format({hour:'numeric',minute:'2-digit'})+' PT');
  assert.equal(P.pacificClock(stamp),format({month:'short',day:'numeric',year:'numeric'})+' · '+format({hour:'numeric',minute:'2-digit'}).replace('AM','a.m.').replace('PM','p.m.')+' PT');
 }
});
test('the shared saved game bytes must match both size and SHA before use',async()=>{
 const bytes=Buffer.from(JSON.stringify(payload())),expected={bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex')};
 const response={ok:true,arrayBuffer:async()=>bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength)};
 assert.equal((await B.verifiedPayload(response,expected)).games.length,2);
 await assert.rejects(B.verifiedPayload(response,{...expected,bytes:expected.bytes+1}),/size differs/);
 await assert.rejects(B.verifiedPayload(response,{...expected,sha256:'0'.repeat(64)}),/hash differs/);
});
test('publication wording identifies only the exact authorized serving origin',()=>{
 const origin='https://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site';
 assert.equal(B.publicationLabel(origin),'Public board served');
 assert.match(B.executionHtml(status(),'ncaam',origin),/Public board served/);
 for(const other of ['',undefined,'http://localhost:8080',origin+'.invalid',origin+':444',origin+'/men.html','http://alvaro-ncaa-research-review.alv-mendizabal.chatgpt.site'])assert.equal(B.publicationLabel(other),'Preview / source review');
 assert.match(B.executionHtml(status(),'ncaaw'),/Preview \/ source review/);
 assert.match(B.executionHtml(status(),'ncaam',origin),/Deployment receipt recorded separately/);
});
test('preserved diagnostic sample keeps its original source identity and coverage gaps',()=>{
 const s=status();
 for(const owner of ['ncaam','ncaaw']){B.validateStatus(s,owner);const html=B.currentSourcesHtml(s,owner),c=s.owners[owner].current_sources;
  assert.match(html,new RegExp(c.sampled_games+' sampled games'));assert.match(html,/no reviewed Kalshi contracts/);assert.match(html,/availability remains unknown/i);assert.match(html,/not a fresh R03 collection/);
  assert.equal(s.owners[owner].campaign.owner_scientific_fit_credit,0);assert.equal(s.owners[owner].forecasts.new_forecasts,0);
 }
 s.owners.ncaam.current_sources.feature_rows++;assert.throws(()=>B.currentSourcesHtml(s,'ncaam'),/inconsistent/);
});
test('Share cards export retains the actual saved clocks and never exports another owner',()=>{
 const g=game(),data=payload([g]),original=JSON.stringify(data),svg=B.gameSvg(g,data,'ncaam');
 assert.match(svg,/width="1080" height="1920"/);assert.match(svg,/saved-clock-evidence/);assert.match(svg,/2026-12-01T19:15:30\.818881Z/);assert.match(svg,/NCAA men/);assert.match(svg,/qualified model input missing/);
 assert.equal(JSON.stringify(data),original);assert.throws(()=>B.gameSvg(g,data,'ncaaw'),/Cross-owner/);
});
test('untrusted game and contract labels are escaped in owner cards',()=>{
 const p=position({proposition:'<script>not code</script>'}),g=game('ncaam','SYNTHETIC',p);g.home_team='<img src=x onerror=bad>';
 const html=B.cardHtml(g,payload([g]),'ncaam');assert.doesNotMatch(html,/<script>|<img src=x/);assert.match(html,/&lt;script&gt;/);assert.match(html,/&lt;img/);
});
test('the full public snapshot retains every owner game, saved outcome and unavailable forecast',()=>{
 const folder=path.join(__dirname,'../../docs/ncaa'),s=JSON.parse(fs.readFileSync(path.join(folder,'owner_execution_status.json'),'utf8'));
 const bytes=fs.readFileSync(path.join(folder,s.saved_board.path)),d=JSON.parse(bytes),before=JSON.stringify(d);
 assert.equal(bytes.length,s.saved_board.bytes);assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),s.saved_board.sha256);
 let checked=0,completed=0;
 for(const owner of ['ncaam','ncaaw']){
  const scoped=B.scopedPayload(d,owner),expected=s.saved_board.per_owner[owner];
  assert.equal(scoped.games.length,expected.games);assert.equal(B.rowsFor(d,owner,{view:'all'}).length,expected.games);
  assert.equal(scoped.games.filter(g=>g.completed).length,expected.completed);assert.equal(scoped.games.filter(g=>g.this_week_pacific).length,expected.captured_week);
  for(const g of scoped.games){
   assert.equal(g.winner,null);assert.equal(g.expected_total,null);assert.equal(g.expected_home_minus_away_margin,null);assert.equal(B.contractAudit(g).issues.size,0);
   if(g.completed){assert.equal(global.NCAAShareCardPresentation.observedFinal(g,d).status,'CONSISTENT_SAVED_RESULT');completed++;}checked++;
  }
  const first=B.pageRows(d,owner,{view:'all',page:0}),last=B.pageRows(d,owner,{view:'all',page:Number.MAX_SAFE_INTEGER});
  assert.equal(first.total,expected.games);assert(first.rows.length<=18);assert(last.rows.length<=18);
  for(const g of [...first.rows,...last.rows]){const html=B.cardHtml(g,d,owner);assert.match(html,/Predicted winner/);assert.match(html,/Unavailable/);}
  assert.equal(B.savedProbabilityBoard(d,owner,'spread').rows.length,0);assert.equal(B.savedProbabilityBoard(d,owner,'total').rows.length,0);
 }
 assert.equal(checked,3990);assert.equal(completed,3274);assert.equal(JSON.stringify(d),before);
});

test('conference and research filters preserve separate owners, replay labels and scoring orientation',()=>{
  const away=game(),other=game('ncaaw','OTHER');
  away.completed=true;away.research_context={home_conference:'North',away_conference:'South',venue:'Test Hall',
    r04_replay:{as_issued:false,winner_side:'away',win_probability:.62,home_score:70.2,away_score:71.7,
      home_minus_away_margin:-1.5,total:141.9,correct:false,source_cutoff:'2026-12-02T20:00:00Z',
      feature_cutoff:'2026-12-01T19:00:00Z',private_return_verified_by:'2026-12-02T23:00:00Z'}};
  const data=payload([away,other]);assert.equal(B.rowsFor(data,'ncaam',{view:'replays',conference:'South'}).length,1);
  assert.equal(B.rowsFor(data,'ncaam',{view:'replays',conference:'Unknown'}).length,0);
  assert.equal(B.rowsFor(data,'ncaam',{view:'issued'}).length,0);
  const html=B.cardHtml(away,data,'ncaam');assert.match(html,/R04 completed-game replay/);assert.match(html,/Winner missed the result/);
  assert.match(html,/Home margin -1.5/);assert.doesNotMatch(html,/Pregame research issue/);
  assert.match(B.gameSvg(away,data,'ncaam'),/Completed-game replay/);
  assert.throws(()=>B.gameSvg(away,data,'ncaaw'),/Cross-owner/);
});

test('compressed inventory SHA is verified for encoded and transparently decoded HTTP responses',async()=>{
 const value=Buffer.from(JSON.stringify({games:[{id:'fixture'}]})),gz=require('node:zlib').gzipSync(value);
 const pin=bytes=>({bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex')});
 const ref={...pin(gz),encoding:'gzip',decoded:pin(value)};
 for(const body of [value,gz])assert.deepEqual(await B.verifiedPayload(new Response(body),ref),{games:[{id:'fixture'}]});
 await assert.rejects(B.verifiedPayload(new Response(gz),{...ref,decoded:{...ref.decoded,sha256:'0'.repeat(64)}}),/hash differs/);
});
test('verified weekly market rankings use selected side probability and the original owner and target',()=>{
 const high=game('ncaam','fixture-high'),low=game('ncaam','fixture-low'),other=game('ncaaw','fixture-other');
 for(const [g,p] of [[low,.61],[high,.88],[other,.99]])g.research_context={primary_market_selections:{spread:{estimated_side_probability:p}}};
 const source=payload([low,high,other]);
 assert.deepEqual(B.weeklyRanks(source,'ncaam','spread','').map(x=>x.event_id),['fixture-high','fixture-low']);
 assert.deepEqual(B.weeklyRanks(source,'ncaam','total',''),[]);
});

test('verified schedule updates preserve all issued clocks and selections while showing the revised Pacific time',()=>{
 const dir=path.join(__dirname,'../../docs/ncaa');
 const status=JSON.parse(fs.readFileSync(path.join(dir,'owner_execution_status.json')));
 const raw=JSON.parse(require('node:zlib').gunzipSync(fs.readFileSync(path.join(dir,status.observed_board.path))));
 const records=Object.entries(status.schedule_revisions.owners).flatMap(([owner,rows])=>rows.map(change=>({owner,change})));
 const updated=B.withScheduleRevisions(raw,status.schedule_revisions,status.observed_board.sha256);
 assert.equal(updated.games.length,raw.games.length);
 for(const {owner,change} of records){
  const before=raw.games.find(g=>g.event_id===change.event_id),after=updated.games.find(g=>g.event_id===change.event_id);
  assert.equal(after.event_time,before.event_time); assert.equal(before.schedule_revision,undefined);
  assert.equal(after.research_context,before.research_context);assert.equal(after.kalshi_positions,before.kalshi_positions);
  assert.equal(B.scheduleTime(after),change.current_tipoff);
  const markup=B.cardHtml(after,updated,owner);
  assert.ok(markup.includes(B.eventTime(change.current_tipoff))&&markup.includes(B.eventTime(change.issued_tipoff))&&markup.includes(B.pacificClock(change.source_observed_at)));
  const day=B.pacificDay(after);
  assert.ok(B.rowsFor(updated,owner,{view:'issued',date:day}).some(g=>g.event_id===change.event_id));
  assert.equal(B.rowsFor(updated,owner,{date:'1900-01-01'}).length,0);
 }
});

test('schedule date filters cross Los Angeles midnight and preserve frozen seven-day eligibility separately',()=>{
 const owner='ncaaw',other='ncaam',id='ncaaw:espn:event:fixture';
 const original={league:owner,event_id:id,home_team:'Home',away_team:'Away',event_time:'2026-12-06T07:45:00Z',
   source_observed_at:'2026-12-04T16:00:00Z',this_week_pacific:true};
 const frame={schema:'sel.ncaa.r58.all_game_cards.v1',product:'Spread & Totals',week:{start_utc:'2026-11-29T08:00:00Z',end_utc:'2026-12-06T08:00:00Z'},games:[original]};
 const change={event_id:id,away_team:'Away',home_team:'Home',issued_tipoff:original.event_time,current_tipoff:'2026-12-06T08:00:00Z',source:'ESPN schedule',source_sha256:'f'.repeat(64),source_observed_at:'2026-12-04T17:00:00Z'};
 const ref='a'.repeat(64);const meta={board_sha256:ref,owners:{[owner]:[change]}};
 const updated=B.withScheduleRevisions(frame,meta,ref);
 assert.equal(B.rowsFor(frame,owner,{date:'2026-12-05'}).length,1);
 assert.equal(B.rowsFor(updated,owner,{date:'2026-12-05'}).length,0);
 assert.equal(B.rowsFor(updated,owner,{date:'2026-12-06'}).length,1);
 assert.equal(B.rowsFor(frame,owner,{view:'week'}).length,1);
 assert.equal(B.rowsFor(updated,owner,{view:'week'}).length,0);
 assert.equal(updated.games[0].this_week_pacific,true);
 assert.throws(()=>B.withScheduleRevisions(frame,meta,'b'.repeat(64)),/source board/);
 assert.throws(()=>B.withScheduleRevisions(frame,{...meta,owners:{[other]:[change]}},ref),/identity/);
 assert.throws(()=>B.withScheduleRevisions(frame,{...meta,owners:{[owner]:[change,change]}},ref),/identity/);
});

test('later retimed winner retains both original records and adds only the newly issued primary',()=>{
 const dir=path.join(__dirname,'../../docs/ncaa'),s=JSON.parse(fs.readFileSync(path.join(dir,'owner_execution_status.json')));
 const raw=JSON.parse(require('node:zlib').gunzipSync(fs.readFileSync(path.join(dir,s.observed_board.path))));
 const owner='ncaaw',updates=s.schedule_revisions,dated=updates.owners[owner].find(x=>x.winner_supplement),supplement=dated.winner_supplement;
 const view=B.withScheduleRevisions(raw,updates,s.observed_board.sha256),after=view.games.find(g=>g.event_id===dated.event_id);
 const before=raw.games.find(g=>g.event_id===dated.event_id),base=B.weeklyRanks(raw,owner,'winner','');
 assert.equal(before.research_context,after.research_context);assert.equal(before.research_context.primary_market_selections?.winner,undefined);
 assert.equal(B.weeklyRanks(view,owner,'winner','').length,base.length+1);
 assert.equal(new Set(B.weeklyRanks(view,owner,'winner','').map(g=>g.event_id)).size,base.length+1);
 assert.match(B.researchPanel(view,owner),/169 of 278 games and 338 propositions/);
 const card=B.cardHtml(after,view,owner);
 assert.ok(card.includes(B.pacificClock(supplement.selection.issued_at))&&card.includes(B.pacificClock(before.research_context.pregame_issue.issue_time)));
 assert.ok(card.includes(supplement.selection.proposition)&&card.includes('89.3%'));
 assert.ok(!card.includes('Kalshi binary winner market unavailable'));
 const bad=structuredClone(updates);bad.owners[owner].find(x=>x.winner_supplement).winner_supplement.selection.issued_at=dated.current_tipoff;
 assert.throws(()=>B.withScheduleRevisions(raw,bad,s.observed_board.sha256),/issue clocks/);
});

test('Later Kalshi issues are additive, T−60 safe and owner-specific on the frozen event population',()=>{
  const dir=path.join(__dirname,'../../docs/ncaa');
  const status=JSON.parse(fs.readFileSync(path.join(dir,'owner_execution_status.json')));
  if(!status.weekly_market_updates)return;
  const ref=status.observed_board, bytes=fs.readFileSync(path.join(dir,ref.path));
  assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),ref.sha256);
  const original=JSON.parse(require('node:zlib').gunzipSync(bytes));
  const dated=B.withScheduleRevisions(original,status.schedule_revisions,ref.sha256);
  const next=B.withWeeklyMarkets(dated,status.weekly_market_updates,ref.sha256);
  assert.deepEqual(next.games.map(g=>g.event_id),original.games.map(g=>g.event_id));
  for(const owner of ['ncaam','ncaaw']){
    const s=status.weekly_market_updates.owners[owner],ids=new Map(next.games.map(g=>[g.event_id,g]));
    assert.equal(B.weeklyRanks(next,owner,'spread','','').length,s.combined_games.spread);
    assert.equal(B.weeklyRanks(next,owner,'total','','').length,s.combined_games.total);
    for(const r of s.new_selections){
      const g=ids.get(r.event_id),m=g.research_context.primary_market_selections[r.target];
      assert.equal(m.contract,r.selection.contract);
      assert.equal(Date.parse(g.research_context.pregame_issue.issue_time),Date.parse(r.forecast_issued_at));
      assert.ok(Date.parse(m.market_observed_at)<=Date.parse(m.issued_at)&&Date.parse(m.issued_at)<Date.parse(r.tipoff)-3600000);
    }
    const bad=structuredClone(status.weekly_market_updates);
    const r=bad.owners[owner].new_selections[0];
    r.selection.issued_at=r.tipoff;
    assert.throws(()=>B.withWeeklyMarkets(dated,bad,ref.sha256),/cutoff/);
    r.event_id='wrong-owner';
    assert.throws(()=>B.withWeeklyMarkets(dated,bad,ref.sha256),/original owner forecast/);
  }
});

test('Later point issues preserve earlier forecasts and all market selection clocks',()=>{
 const docs=path.join(__dirname,'../../docs/ncaa'),status=JSON.parse(fs.readFileSync(path.join(docs,'owner_execution_status.json'))),ref=status.observed_board,later=status.weekly_point_updates;
 if(!later)return;
 const zlib=require('node:zlib'),raw=fs.readFileSync(path.join(docs,later.path));
 assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),later.sha256);
 const supplement=JSON.parse(zlib.gunzipSync(raw)),original=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(docs,ref.path))));
 const before=B.withWeeklyMarkets(B.withScheduleRevisions(original,status.schedule_revisions,ref.sha256),status.weekly_market_updates,ref.sha256);
 const after=B.withPointIssues(before,supplement,ref.sha256);
 assert.equal(after.games.length,before.games.length);
 after.games.forEach((g,i)=>assert.equal(g.research_context,before.games[i].research_context));
 for(const owner of ['ncaam','ncaaw']){
  const expected=later.owners[owner],cur=B.rowsFor(after,owner,{view:'latest_points'});assert.equal(cur.length,expected.issued);
  const first=cur[0],record=first.later_point_review,card=B.cardHtml(first,after,owner);
  assert.match(card,/Latest point forecast/);assert.match(card,/Original pregame research issue/);
  assert.ok(B.gameSvg(first,after,owner).includes('Latest point forecast'));
  assert.ok(Date.parse(record.issued_at)>Date.parse(record.original_issue_at));
  const bad=structuredClone(supplement);bad.owners[owner].rows.find(r=>r.issued_at).issued_at=first.event_time;
  assert.throws(()=>B.withPointIssues(before,bad,ref.sha256),/verification/);
 }
});
