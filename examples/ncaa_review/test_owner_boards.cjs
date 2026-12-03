/* Invented display fixtures plus the pinned, already-public saved game payload.
 * No fits, provider retrievals, trading or outcome updates. */
'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
global.NCAAJmacPresentation=require('../../docs/ncaa/jmac_presentation.js');
const B=require('../../docs/ncaa/owner_boards.js');
function position(extra={}){return {contract_id:'SYNTHETIC-CONTRACT',target:'margin',coordinate:'home_minus_away',operator:'gt',strike:7,model_id:'SYNTHETIC-MODEL',horizon_minutes:60,feature_cutoff:'2026-12-01T17:00:00Z',forecast_issued_at:'2026-12-01T18:00:00Z',primary_strike:true,selected_side:'YES',selected_side_probability:.7,yes_probability:.7,no_probability:.3,proposition:'Invented Home wins by more than 7',candidate_status:'POINT_SIDE_BASELINE',status:'pending',...extra};}
function game(owner='ncaam',id='SYNTHETIC-SHARED-ID',p=null){return {league:owner,event_id:id,home_team:owner==='ncaam'?'Invented Men Home':'Invented Women Home',away_team:'Invented Away',event_time:'2026-12-03T20:00:00Z',event_time_pacific:'2026-12-03T12:00:00-08:00',source_observed_at:'2026-12-01T19:15:30.818881Z',source_sha256:'1'.repeat(64),source_status:'scheduled',completed:false,this_week_pacific:true,winner:null,expected_home_minus_away_margin:null,expected_total:null,kalshi_positions:p?[p]:[],preferred_spread:p,preferred_total:null,missing_inputs:['Qualified forecast unavailable'],predictions:[],evaluation_role:'CURRENT_PREGAME'};}
function payload(games=[game(),game('ncaaw')]){return {schema:'sel.ncaa.r58.all_game_cards.v1',product:'Spread & Totals',games,asof_utc:'2026-12-01T19:15:30.850792Z',presentation_review_prepared_at:'2026-12-01T19:34:32.637098Z',release_source_sha256:'2'.repeat(64),source_projection:{release_label:'Invented source fixture'},coverage:[{league:'ncaam',season_end_year:2027},{league:'ncaaw',season_end_year:2027}],rankings:{ncaam:{spread:[],total:[],net_return:[]},ncaaw:{spread:[],total:[],net_return:[]}}};}
function status(){const s=JSON.parse(fs.readFileSync(path.join(__dirname,'../../docs/ncaa/owner_execution_status.json'),'utf8'));for(const row of Object.values(s.owners))Object.assign(row.qualification,{status:'PENDING_FINAL_RECEIPT',receipt_sha256:null,qualified_at_utc:null});return s;}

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
test('qualification PASS needs an exact owner/source receipt and cannot imply a main run',()=>{
 const s=status();B.validateStatus(s,'ncaam');assert.equal(B.qualificationLabel(s.owners.ncaaw.qualification),'Qualification evidence pending');
 const q=s.owners.ncaam.qualification;q.status='PASS';assert.throws(()=>B.validateStatus(s,'ncaam'),/exact completed receipt/);
 Object.assign(q,{receipt_sha256:'4'.repeat(64),qualified_at_utc:'2026-12-02T23:00:00Z',real_data_diagnostic_fits:10,calibrations:4,exact_reuses:2,interruption_recovery_verified:true,worker_cpu_seconds:25.6});
 B.validateStatus(s,'ncaam');assert.match(B.executionHtml(s,'ncaam'),/Runtime qualified/);assert.match(B.executionHtml(s,'ncaam'),/0 main runs/);
 q.source_sha256='5'.repeat(64);assert.throws(()=>B.validateStatus(s,'ncaam'),/source/);q.source_sha256=s.canonical_source_sha256;
 s.owners.ncaam.campaign.main_runs=1;assert.throws(()=>B.validateStatus(s,'ncaam'),/newer owner campaign/);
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
test('final diagnostic status exposes bounded gaps without granting owner research credit',()=>{
 const s=JSON.parse(fs.readFileSync(path.join(__dirname,'../../docs/ncaa/owner_execution_status.json'),'utf8'));
 for(const owner of ['ncaam','ncaaw']){B.validateStatus(s,owner);const html=B.currentSourcesHtml(s,owner),c=s.owners[owner].current_sources;
  assert.match(html,new RegExp(c.sampled_games+' sampled games'));assert.match(html,/no reviewed Kalshi contracts/);assert.match(html,/availability remains unknown/i);assert.match(html,/three-minute occupancy gate was not exercised/);
  assert.equal(s.owners[owner].campaign.owner_scientific_fit_credit,0);assert.equal(s.owners[owner].forecasts.new_forecasts,0);
 }
 s.owners.ncaam.current_sources.feature_rows++;assert.throws(()=>B.currentSourcesHtml(s,'ncaam'),/inconsistent/);
});
test('JMac export retains the actual saved clocks and never exports another owner',()=>{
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
   const html=B.cardHtml(g,d,owner);assert.match(html,/Predicted winner/);assert.match(html,/Unavailable/);
   if(g.completed){assert.equal(global.NCAAJmacPresentation.observedFinal(g,d).status,'CONSISTENT_SAVED_RESULT');completed++;}checked++;
  }
  assert.equal(B.savedProbabilityBoard(d,owner,'spread').rows.length,0);assert.equal(B.savedProbabilityBoard(d,owner,'total').rows.length,0);
 }
 assert.equal(checked,3990);assert.equal(completed,3274);assert.equal(JSON.stringify(d),before);
});
