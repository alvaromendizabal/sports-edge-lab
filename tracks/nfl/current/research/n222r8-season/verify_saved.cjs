'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
function evidence(d){
 assert.equal(d.schema,'nfl.public.r8.full-season-selected-replay/1');assert.equal(d.owner,'NFL');
 assert.equal(d.scope,'RETROSPECTIVE_PRIOR_2026_EXPOSURE_NOT_UNTOUCHED_TEST');assert.equal(d.original_issue_claimed,false);
 assert.equal(d.new_source_refresh,false);assert.equal(d.new_model_inference,false);assert.equal(d.native_contract_accuracy,null);
 assert.equal(d.manifest_games,272);assert.equal(d.completed_games,179);assert.equal(d.upcoming_games,93);assert.equal(d.native_missing_game_target_cases,816);
 assert.equal(d.games.length,272);assert.equal(new Set(d.games.map(r=>r.game_id)).size,272);
 const completed=d.games.filter(r=>r.status==='completed'),upcoming=d.games.filter(r=>r.status==='upcoming');assert.equal(completed.length,179);assert.equal(upcoming.length,93);
 let correct=0,ties=0,margin=0,total=0;
 for(const r of d.games){
  assert(Date.parse(r.source_feature_cutoff_utc)<=Date.parse(r.kickoff_utc),'Saved source cutoff cannot be after kickoff');assert.equal(r.replay_at_utc,'2026-12-02T23:51:01.107955+00:00');
  assert([r.away,r.home].includes(r.winner));assert(r.winner_probability>=0&&r.winner_probability<=1);
  assert(Math.abs(r.derived_away_score+r.derived_home_score-r.total_points)<.00011);
  assert(Math.abs(r.derived_away_score-r.derived_home_score-r.margin_away_minus_home)<.00011);
  for(const k of ['native_winner','native_spread','native_total'])assert.equal(r[k],null);
  assert.equal(r.native_status,'MISSING_AUTHENTIC_CONTRACT_NO_INVENTED_SIDE');
  if(r.status==='completed'){
   assert(Number.isInteger(r.actual_away_score)&&Number.isInteger(r.actual_home_score));assert(r.actual_result_observed_utc);
   const delta=r.actual_away_score-r.actual_home_score,hit=(delta>0&&r.winner===r.away)||(delta<0&&r.winner===r.home);
   assert.equal(r.winner_correct,hit);correct+=Number(hit);ties+=Number(delta===0);
   margin+=Math.abs(r.margin_away_minus_home-delta);total+=Math.abs(r.total_points-r.actual_away_score-r.actual_home_score);
  }else{assert.equal(r.status,'upcoming');for(const k of ['actual_away_score','actual_home_score','winner_correct'])assert.equal(r[k],null);}
 }
 assert.equal(correct,113);assert.equal(ties,1);assert.equal(d.metrics.winner_correct,113);assert.equal(d.metrics.winner_games,179);
 assert.equal(d.metrics.winner_accuracy,113/179);assert.equal(d.metrics.margin_mae,9.559761879951244);assert.equal(d.metrics.total_mae,11.007866642650013);
 assert(Math.abs(margin/179-d.metrics.margin_mae)<.000051);assert(Math.abs(total/179-d.metrics.total_mae)<.000051);
 const car=d.games.find(r=>r.game_id==='2026_12_CAR_TB');assert.equal(car.actual_away_score,38);assert.equal(car.actual_home_score,20);assert.equal(car.winner_correct,false);
 assert.equal(d.provenance.public_outcome_conflicts,0);assert.equal(d.provenance.all_game_ids_and_team_sides_matched,true);
 assert(!/(?:s3:\/\/|\/home\/sagemaker-user|private-research\/|candidate_id|primary_candidate|selected_columns|selected_features|\.pyz\b)/i.test(JSON.stringify(d)),'Private source material in public projection');
}
function verify(root=__dirname){
 const d=JSON.parse(fs.readFileSync(path.join(root,'season.json'),'utf8')),html=fs.readFileSync(path.join(root,'index.html'),'utf8');evidence(d);
 assert.equal((html.match(/<tr data-game=/g)||[]).length,272);for(const r of d.games)assert(html.includes(`data-game="${r.game_id}"`));
 for(const s of ['113 / 179','63.13%','9.560 points','11.008 points','Retrospective replay','Native contracts remain unavailable','Nov 24, 2026','Dec 2, 2026'])assert(html.includes(s),s);
 assert(!/fetch\(/.test(html),'Self-contained table must not fetch local JSON');
 const changes=[x=>x.original_issue_claimed=true,x=>x.metrics.winner_games=178,x=>x.games.find(g=>g.game_id==='2026_05_NYG_WAS').winner_correct=true,x=>x.games[0].native_spread='invented',x=>x.games.pop(),x=>x.native_contract_accuracy=.7];
 for(const mutate of changes){const bad=JSON.parse(JSON.stringify(d));mutate(bad);assert.throws(()=>evidence(bad));}
 return {status:'PASS',games:272,completed:179,upcoming:93,winner_correct:113,actual_ties_retained:1,negative_cases:changes.length,source_requests:0,new_inference_calls:0};
}
module.exports={verify,evidence};if(require.main===module)console.log(JSON.stringify(verify(process.argv[2]||__dirname)));
