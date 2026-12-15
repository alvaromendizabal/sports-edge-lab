async function loadEarlyClockReport(dir, files, games, previous) {
  if(!files['horizons.json']||!files['horizon-fixtures.csv']||!files['horizon-finalist-decisions.csv.gz'])return previous;
  const [report,rows,ballots]=await Promise.all(['horizons.json','horizon-fixtures.csv','horizon-finalist-decisions.csv.gz'].map(name=>receiptFile(dir,name,files)));
  const ids=new Map(games.filter(g=>g.s==='final').map(g=>[g.id,g]));
  if(report.completed!==ids.size)throw Error('Clock report and final-game count differ');
  const expected=new Set(['T5D','T1D','T1H']),seen=new Set(),byId=new Map(),targets=new Map();
  const gameResults={};
  for(const [id,old] of Object.entries(previous?.gameResults||{})){
    if(!ids.has(id))continue;
    const keep=Object.fromEntries(Object.entries(old).filter(([clock])=>!expected.has(clock)));
    if(Object.keys(keep).length)gameResults[id]=keep;
  }
  for(const panel of report.horizons){
    if(!expected.delete(panel.id))throw Error('Duplicate or unknown cutoff');
    panel.fixtureStatus={winner:{},spread:{},total:{}};
    panel.sourceUrl=dir+'horizon-fixtures.csv';
    const finalDate=Array.from(ids.values(),g=>g.date).sort().at(-1);
    panel.asOf=finalDate?'Final scores through '+finalDate:'Published owner cutoff report';
    byId.set(panel.id,panel);
  }
  if(expected.size||rows.length!==ids.size*9)throw Error('Incomplete forecast clock ledger');
  for(const row of rows){
    const p=byId.get(row.horizon),g=ids.get(row.game_id);
    const key=[row.game_id,row.market,row.horizon].join('/');
    if(seen.has(key)||!p||!markets.includes(row.market)||!sameGame(g,row))throw Error('Clock fixture mismatch');
    seen.add(key);
    if(row.missing)p.fixtureStatus[row.market][row.game_id]=row.missing;
    else if(!row.ticker||!row.target_fingerprint||!Number.isFinite(Date.parse(row.quote_utc))||Date.parse(row.quote_utc)>Date.parse(row.snapshot_utc)||
      !(Date.parse(row.snapshot_utc)<=Date.parse(g.tip)-p.minutes*60000))throw Error('Invalid pregame clock evidence');
    else targets.set(key,row);
  }
  for(const p of report.horizons){
    for(const m of markets){
      const c=p.markets[m],missing=Object.keys(p.fixtureStatus[m]).length;
      if(c.completed!==ids.size||c.graded!==ids.size-missing||!Array.isArray(c.top_five)||
        c.top_five.some(r=>r.graded!==c.graded||!Number.isInteger(r.correct)||r.correct>r.graded||r.correct<0||r.kalshi_correct!==c.kalshi_correct))throw Error('Clock ranking and game ledger disagree');
    }
  }
  const counted=new Set();
  for(const v of ballots){
    const panel=byId.get(v.horizon),card=panel?.markets?.[v.market];
    if(!card||card.best?.model_id!==v.model_id)continue;
    const key=[v.game_id,v.market,v.horizon].join('/'),t=targets.get(key);
    if(!t||t.target_fingerprint!==v.target_fingerprint||t.ticker!==v.ticker||counted.has(key)||!['0','1'].includes(v.model_correct))throw Error('Clock finalist fails contract match');
    counted.add(key);gameResults[v.game_id]??={};gameResults[v.game_id][v.horizon]??={};
    gameResults[v.game_id][v.horizon][v.market]=[v.model_pick,v.kalshi_pick,+v.model_correct,t.quote_utc,t.snapshot_utc,t.ticker];
  }
  for(const row of targets.values()){
    const card=byId.get(row.horizon).markets[row.market];
    if(card.best&&!counted.has([row.game_id,row.market,row.horizon].join('/')))throw Error('Missing finalist decision');
  }
  return {...previous,gameResults,horizons:[...report.horizons,...(previous?.horizons||[]).filter(p=>!byId.has(p.id))]};
}

'use strict';
// Read published, receipt-verified owner output once when the dashboard opens.
const rawOwner='https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/docs/nba/v15/owner-runs/';
const records=text=>{const lines=[],values=[];let value='',quoted=false,cols=[];function push(){cols.push(value);value=''}function line(){push();if(cols.some(s=>s!==''))lines.push(cols);cols=[]}for(let i=0;i<text.length;i++){const ch=text[i];if(ch==='"'){if(quoted&&text[i+1]==='"'){value+='"';i++}else quoted=!quoted}else if(!quoted&&ch===',')push();else if(!quoted&&(ch==='\r'||ch==='\n')){if(ch==='\r'&&text[i+1]==='\n')i++;line()}else value+=ch}if(quoted)throw Error('Incomplete CSV');if(cols.length||value)line();const head=lines.shift()||[];for(const row of lines){if(row.length!==head.length)throw Error('CSV row width mismatch');values.push(Object.fromEntries(head.map((k,i)=>[k,row[i]])))}return values};
const bytes=async(url)=>{const r=await fetch(url,{cache:'no-cache',signal:AbortSignal.timeout(12000),credentials:'omit'});if(!r.ok)throw Error('Public receipt unavailable');return r.arrayBuffer()};
async function receiptFile(dir,name,hashes){const expected=hashes[name];if(!/^[a-f0-9]{64}$/.test(expected||''))throw Error('File hash missing');const a=await bytes(dir+name);const actual=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',a)),b=>b.toString(16).padStart(2,'0')).join('');if(actual!==expected)throw Error('File readback mismatch');const blob=new Blob([a]);const text=name.endsWith('.gz')?await new Response(blob.stream().pipeThrough(new DecompressionStream('gzip'))).text():await blob.text();return name.endsWith('.json')?JSON.parse(text):records(text)}
const okRun=v=>typeof v==='string'&&/^[0-9]{8}T[0-9]{6}(?:\.[0-9]+)?Z-[a-zA-Z0-9-]+$/.test(v);
const metajson=async name=>JSON.parse(new TextDecoder().decode(await bytes(rawOwner+name)));
const sameGame=(g,x)=>g?.a===(x.away_team||undefined)&&g?.h===(x.home_team||undefined)&&Date.parse(g.tip)===Date.parse(x.scheduled_start_utc);
async function loadReviewedSeason(dir, files, games, previous) {
  const rankName='reviewed-top-five.json', votesName='reviewed-game-decisions.csv.gz';
  if(!files[rankName]&&!files[votesName])return previous;
  const [models, votes]=await Promise.all([receiptFile(dir,rankName,files),receiptFile(dir,votesName,files)]);
  if(!Array.isArray(models)||!models.length)throw Error('Missing reviewed rankings');
  const winners=Object.fromEntries(markets.map(m=>{
    const panel=models.filter(x=>x.market===m).sort((a,b)=>a.display_order-b.display_order);
    if(panel.length<5||panel.some((x,i)=>x.display_order!==i+1||!Number.isInteger(x.correct)||!Number.isInteger(x.graded)||x.correct>x.graded)||panel.filter(x=>x.chosen).length!==1)throw Error('Incomplete reviewed ranking');
    return [m,panel.find(x=>x.chosen).model_id];
  }));
  const byId=new Map(games.map(g=>[g.id,g])), byModel=new Map(models.map(r=>[r.market+'/'+r.model_id,r]));
  const totals=new Map(), seen=new Set(), all=new Map();
  for(const row of votes){
    const m=row.market, key=m+'/'+row.model_id, model=byModel.get(key), g=byId.get(row.game_id), x=g?.m?.[m];
    if(!model||model.display_order!==+row.display_order||!['0','1'].includes(row.model_correct)||!['0','1'].includes(row.kalshi_correct)||!row.game_id||!row.contract_fingerprint)throw Error('Invalid frozen decision');
    const identity=row.game_id+'/'+key;if(seen.has(identity))throw Error('Duplicate reviewed decision');seen.add(identity);
    const t=totals.get(key)||[0,0,0];t[0]++;t[1]+=+row.model_correct;t[2]+=+row.kalshi_correct;totals.set(key,t);
    const sameContract=g?.s==='final'&&g.a===row.away_team&&g.h===row.home_team&&Date.parse(g.tip)===Date.parse(row.scheduled_tip_utc)&&x?.fp===row.contract_fingerprint&&x.tick===row.ticker&&x.k===row.kalshi_pick&&x.settle===row.settled_label&&x.kc===+row.kalshi_correct;
    if(!sameContract)continue;
    const entry=all.get(g.id)||{review:{},rankGrades:{}};const grades=entry.rankGrades[m]||[];
    grades[model.display_order-1]=row.model_correct;entry.rankGrades[m]=grades;
    if(winners[m]===model.model_id)entry.review[m]={pick:row.model_pick,correct:+row.model_correct,branch:row.input_route};
    all.set(g.id,entry);
  }
  for(const model of models){
    const c=totals.get(model.market+'/'+model.model_id);
    if(!c||c[0]!==model.graded||c[1]!==model.correct||c[2]!==model.kalshi_correct)throw Error('Reviewed rankings and grades disagree');
  }
  for(const g of games){if(g.s==='final'){g.review={};g.rankGrades={}}}
  for(const [id,entry] of all){
    const g=byId.get(id);g.review=entry.review;
    g.rankGrades=Object.fromEntries(Object.entries(entry.rankGrades).map(([m,v])=>[m,v.join('')]));
  }
  return {...previous,models};
}

function attachReviewedProjection(g,v) {
  const num=(raw)=>raw==null||raw===''?null:(Number.isFinite(+raw)?+raw:null);
  if(!sameGame(g,v)||g.s!=='scheduled'||!v.issued_utc||!(Date.parse(v.issued_utc)<Date.parse(g.tip)))return false;
  g.reviewedScore={a:num(v.reviewed_projected_away),h:num(v.reviewed_projected_home),margin:num(v.reviewed_projected_margin),total:num(v.reviewed_projected_total),winnerA:num(v.winner_law_away),winnerH:num(v.winner_law_home),winnerMargin:num(v.winner_law_margin),winnerTotal:num(v.winner_law_total),spreadA:num(v.spread_component_away),spreadH:num(v.spread_component_home),source:v.reviewed_score_source,issued:v.issued_utc,reason:v.reviewed_score_missing_input,totalDetail:v.reviewed_total_input_detail,winProb:num(v.reviewed_winner_probability),winSide:v.reviewed_winner};
  g.reviewConditional={winner:{pick:v.reviewed_winner,tie:!v.reviewed_winner&&num(v.reviewed_p_home)===.5,prob:num(v.reviewed_winner_probability)??num(v.reviewed_p_home),issued:v.issued_utc,reason:v.winner_input_detail,branch:'Winner score distribution'},spread:{reason:v.spread_input_detail},total:{reason:v.total_input_detail}};
  return true;
}

async function newerSeason(meta){if(!okRun(meta.run_id)||meta.run_id<=data.run)return false;if(meta.relative_base!==meta.run_id+'/shareable/')throw Error('Unknown owner directory');const dir=rawOwner+meta.relative_base;const [fixtures,graded,coverage,calendar,leaders]=await Promise.all(['full-season-fixtures.csv','season-model-graded-games.csv.gz','season-markets.csv.gz','season-calendar-games.csv.gz','season-model-leaders.csv'].map(n=>receiptFile(dir,n,meta.files)));
const prior=new Map(data.games.map(g=>[g.id,g])),gs=new Map(graded.map(x=>[x.game_id+'/'+x.market,x])),cs=new Map(coverage.map(x=>[x.game_id+'/'+x.market,x])),cal=new Map(calendar.map(x=>[x.game_id,x]));
if(fixtures.length!==meta.fixtures||new Set(fixtures.map(g=>g.game_id)).size!==fixtures.length||leaders.length!==3||new Set(leaders.map(x=>x.market)).size!==3)throw Error('Incomplete season');
const games=fixtures.map(f=>{const old=prior.get(f.game_id),keep=sameGame(old,f),v=cal.get(f.game_id)||{};let g={id:f.game_id,a:f.away_team||undefined,h:f.home_team||undefined,date:f.date_pt,week:monday(f.date_pt),tip:f.scheduled_start_utc,cut:f.cutoff_utc,s:f.status,af:f.away_score||null,hf:f.home_score||null,events:['KXNBAGAME','KXNBASPREAD','KXNBATOTAL','KXNBATOTALPRECISE','KXNBAWINMARGIN'].map(k=>v[k]||''),contracts:keep?old.contracts:0,m:{}};g.listing=g.events.some(Boolean)?'Listed in matched series':'No event in the checked season calendars';if(keep&&old.p&&(Date.parse(old.p.t)<Date.parse(g.tip)||(old.s==='final'&&g.s==='final'&&old.p.mode==='chronological_archive_reconstruction')))g.p=old.p;for(const m of markets){const x=gs.get(g.id+'/'+m),z=cs.get(g.id+'/'+m)||{};if(g.s==='final'&&x){if(!['0','1'].includes(x.best_observed_model_correct)||!['0','1'].includes(x.kalshi_correct))throw Error('Invalid match');g.m[m]={fp:x.contract_fingerprint,pick:x.best_observed_model_pick,k:x.kalshi_pick,mc:+x.best_observed_model_correct,kc:+x.kalshi_correct,settle:x.settled_label,yes:x.yes_label,no:x.no_label,q:x.quote_utc,snap:x.snapshot_utc,tick:x.ticker,prev:x.frozen_prior_model_pick,state:x.price_tier,why:x.best_observed_input,menu:z.native_listed,pairs:z.native_exact_pairs,rivals:z.native_unresolved_rivals,proof:x.price_tier==='native_exact_observed'?(m==='winner'?'verified exact winner pair':z.native_proven_ticker===x.ticker?'proven market-wide at exact T−15':'best observed at exact T−15; market-wide optimum unproven'):'earlier eligible quote only'}}else if(g.s==='final'){g.m[m]={gap:z.provider_missing||'No validated matched grade in the new return'}}else g.m[m]=keep&&old.s==='scheduled'?old.m[m]||{}:{}}if(keep&&old.s==='scheduled'&&g.s==='scheduled'){g.reviewConditional=old.reviewConditional;g.reviewedScore=old.reviewedScore}if(keep&&old.s==='final'&&g.s==='final'){if(old.af===g.af&&old.hf===g.hf)g.finalTime=old.finalTime;for(const m of markets){if(g.m[m]?.fp&&g.m[m].fp===old.m[m]?.fp&&g.m[m].tick===old.m[m]?.tick&&g.m[m].settle===old.m[m]?.settle&&g.m[m].k===old.m[m]?.k&&old.m[m]?.sensitivity){if(old.review?.[m]){g.review??={};g.review[m]=old.review[m]}if(old.rankGrades?.[m]){g.rankGrades??={};g.rankGrades[m]=old.rankGrades[m]}g.m[m].sensitivity=old.m[m].sensitivity;g.m[m].secondary=old.m[m].secondary;g.m[m].official=old.m[m].official}}}return g});
for(const x of leaders){const z=scores(games,x.market);if(+x.graded!==z.n||+x.correct!==z.c||+x.kalshi_correct!==z.k)throw Error('Season tally mismatch')}const review=await loadReviewedSeason(dir,meta.files,games,data.review);
if(meta.files['reviewed-season-projections.csv']){
  const projected=await receiptFile(dir,'reviewed-season-projections.csv',meta.files);
  const byId=new Map(games.map(g=>[g.id,g]));
  if(new Set(projected.map(x=>x.game_id)).size!==projected.length)throw Error('Duplicate season projection');
  for(const entry of projected){const g=byId.get(entry.game_id);if(g)attachReviewedProjection(g,entry)}
}
const clockReview=await loadEarlyClockReport(dir,meta.files,games,data.clockReview);
const reviewStatus=meta.files['reviewed-validation-status.json']?await receiptFile(dir,'reviewed-validation-status.json',meta.files):data.reviewStatus;data={...data,games,review,reviewStatus,clockReview,run:meta.run_id,runTime:meta.progress?.at_utc||meta.generated_utc,names:markets.map(m=>leaders.find(x=>x.market===m).model)};return true}
async function newerBoard(meta){if(Date.parse(meta.board_generated_utc)<=Date.parse(data.board))return false;if(!okRun(meta.source)||!/^\d{4}-\d{2}-\d{2}$/.test(meta.day))throw Error('Unknown board source');const dir=rawOwner+meta.source+'/pregame/';const [next,up,late,early]=await Promise.all(['following-week.csv','upcoming.csv','following-week-markets.csv','upcoming-markets.csv'].map(n=>receiptFile(dir,n,meta.sha256)));if(early.length!==meta.summaries.upcoming.slots||up.length!==meta.summaries.upcoming.fixtures||late.length!==meta.summaries['following-week'].slots||next.length!==meta.summaries['following-week'].fixtures)throw Error('Incomplete board');const changed=new Map(data.games.map(g=>[g.id,{...g,m:{...g.m}}]));const scheduledIds=new Set();for(const v of [...next,...up]){const g=changed.get(v.game_id);if(!sameGame(g,v)||g.s!=='scheduled')continue;scheduledIds.add(g.id);if(v.projected_away&&v.projected_home&&v.forecast_issued_utc&&(!g.p||Date.parse(v.forecast_issued_utc)>Date.parse(g.p.t))){g.p={a:+v.projected_away,h:+v.projected_home,t:v.forecast_issued_utc,winner:g.p?.winner||(+v.projected_home>=+v.projected_away?g.h:g.a),p:g.p?.p}}if(v.sport_winner)g.conditionalWinner={pick:v.sport_winner,prob:+v.sport_win_probability,t:v.forecast_issued_utc}}
for(const x of [...late,...early]){const g=changed.get(x.game_id);if(!g||!scheduledIds.has(g.id)||g.s!=='scheduled'||!markets.includes(x.market)||g.a!==(x.away_team||undefined)||g.h!==(x.home_team||undefined))continue;const previous=g.m[x.market]||{},history=[...(previous.issueHistory||[])];
if(previous.pick&&previous.issue&&!previous.retained&&previous.issue!==x.side_issued_utc&&!history.some(v=>v.issue===previous.issue)){history.push({pick:previous.pick,issue:previous.issue,q:previous.q,tick:previous.tick,branch:previous.branch})}
g.m[x.market]={issueHistory:history,previousIssue:history.at(-1),modelId:x.reviewed_model_id,modelName:x.reviewed_model_name,branch:x.reviewed_branch,inputThrough:x.reviewed_input_through_utc,inputDetail:x.reviewed_input_detail,freeze:x.reviewed_freeze_sha256,legacyModel:x.model,pick:x.model_pick,k:x.control_pick,prob:x.model_probability?+x.model_probability:null,tick:x.selected_ticker,q:x.quote_utc,issue:x.side_issued_utc,state:x.selection_status,gap:x.missing_input,conditional:x.conditional_outlook,fore:x.forecast_computed_utc,yes:x.yes_label,no:x.no_label,yesGross:+x.yes_decimal_odds,noGross:+x.no_decimal_odds};
  if(x.reviewed_last_known_pick){
    g.reviewConditional??={};g.reviewConditional[x.market]={pick:x.reviewed_last_known_pick,prob:x.reviewed_last_known_probability?+x.reviewed_last_known_probability:null,branch:x.reviewed_last_known_branch,quote:x.reviewed_last_known_quote_utc,issued:x.reviewed_last_known_issued_utc,reason:x.reviewed_last_known_input_detail,earlier:true}
  }
}
data={...data,games:[...changed.values()],board:meta.board_generated_utc,day:meta.day};return true}
(async()=>{await window.nbaReady;if(!data||location.protocol==='file:')return;const checks=await Promise.allSettled([metajson('current-season.json'),metajson('current-board.json')]);let changed=false;for(let i=0;i<checks.length;i++){if(checks[i].status!=='fulfilled')continue;try{changed=(await (i?newerBoard:newerSeason)(checks[i].value))||changed}catch{statusMessage='Showing the last verified local edition for unavailable source data.'}}if(checks[0].status==='fulfilled'&&checks[0].value.run_id===data.run){latestRunReport=checks[0].value;if(tab()==='progress')changed=true}if(changed)render()})();
