'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const EXPECTED=['2026_13_BUF_NE','2026_13_CAR_MIN','2026_13_CIN_CLE','2026_13_DAL_SEA','2026_13_DET_ATL','2026_13_GB_NO','2026_13_HOU_PIT','2026_13_JAX_CHI','2026_13_KC_LA','2026_13_LAC_TB','2026_13_MIA_DEN','2026_13_PHI_ARI','2026_13_SF_NYG','2026_13_WAS_TEN'];
function verify(root=__dirname){
 const b=JSON.parse(fs.readFileSync(path.join(root,'board.json'),'utf8')),html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 assert.equal(b.schema,'nfl.public.r8-selected-weekly-reconstruction/1');assert.equal(b.owner,'NFL');assert.equal(b.release,'N222 R8');
 assert.equal(b.game_count,14);assert.equal(b.selected_role_rows,42);assert.equal(b.ranked_fallback_role_rows,0);
 assert.equal(b.native_contracts_qualified,0);assert.equal(b.native_contracts_missing,42);
 assert.equal(b.new_forecasts_issued_by_publication,0);assert.equal(b.new_model_fits_by_publication,0);
 assert.equal(b.current_source_refresh_applied,false);assert.equal(b.original_issued_record_claimed,false);assert.equal(b.T90_validation_claimed,false);
 assert.equal(b.prior_2026_test_exposure,true);assert.equal(b.source_feature_cutoff_utc,'2026-11-25T02:39:13+00:00');
 assert.equal(b.replay_finished_utc,'2026-12-02T23:51:01.107955+00:00');
 assert.deepEqual(b.games.map(g=>g.game_id).sort(),EXPECTED);assert.equal(new Set(b.games.map(g=>g.game_id)).size,14);
 assert(!/(s3:\/\/|\/home\/sagemaker-user|private-research|candidate_id|primary_candidate_id|selected_features|\.pyz\b)/i.test(JSON.stringify(b)+html),'Private fields in public projection');
 assert.equal((html.match(/class="game"/g)||[]).length,14);assert.equal((html.match(/class="market"/g)||[]).length,42);
 for(const g of b.games){
  assert.equal(g.forecast_class,'FROZEN_WEEKLY_RECONSTRUCTION');assert.equal(g.original_issued_forecast,false);
  assert.equal(g.source_feature_cutoff_utc,b.source_feature_cutoff_utc);assert.deepEqual(g.ranked_fallback_used,{winner:false,margin:false,total:false});
  assert.deepEqual(g.native_contracts,{winner:null,spread:null,total:null});assert.equal(g.native_missing_reason,'NO_AUTHENTIC_CONTRACT_AND_ISSUE_BINDING');
  assert.equal(g.roles.winner,'CANONICAL_WINNER_ACCURACY');assert.equal(g.roles.margin,'CANONICAL_MARGIN_MAE');assert.equal(g.roles.total,'CANONICAL_TOTAL_MAE');
  assert([g.away,g.home].includes(g.winner));assert(Number.isFinite(g.selected_win_probability_pct)&&g.selected_win_probability_pct>=0&&g.selected_win_probability_pct<=100);
  for(const key of ['selected_win_probability_pct','away_minus_home_margin','combined_total','derived_away_score','derived_home_score'])assert(Math.abs(g[key]*10-Math.round(g[key]*10))<1e-8);
  assert(Math.abs(g.derived_away_score-(g.combined_total+g.away_minus_home_margin)/2)<=.101);
  assert(Math.abs(g.derived_home_score-(g.combined_total-g.away_minus_home_margin)/2)<=.101);
  const card=html.split(`data-game="${g.game_id}"`)[1].split('</article>')[0];
  assert(card.includes(`${g.selected_win_probability_pct.toFixed(1)}% win marginal`));assert(card.includes(`>${g.combined_total.toFixed(1)}</b>`));
  assert(card.includes(`${g.margin_favorite} by ${g.margin_favorite_points.toFixed(1)}`));assert(card.includes(g.kickoff_pacific));
  assert.equal((card.match(/<strong>Unavailable<\/strong>/g)||[]).length,3);
 }
 const first=b.games.find(g=>g.game_id==='2026_13_KC_LA');
 assert.equal(first.winner,'LA');assert.equal(first.selected_win_probability_pct,53.6);assert.equal(first.away_minus_home_margin,-5);assert.equal(first.combined_total,44.2);
 const m=JSON.parse(fs.readFileSync(path.join(root,'phone-manifest.json'),'utf8'));assert.equal(m.sheets,7);assert.equal(m.games,14);
 assert.equal(m.native_qualified,0);assert.equal(m.native_missing,42);assert.equal(m.source_feature_cutoff_utc,b.source_feature_cutoff_utc);assert.equal(m.replay_finished_utc,b.replay_finished_utc);
 assert.deepEqual(m.images.flatMap(i=>i.game_ids).sort(),EXPECTED);
 for(const i of m.images){const raw=fs.readFileSync(path.join(root,i.path));assert.equal(raw.length,i.bytes);assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),i.sha256);assert.equal(raw.readUInt32BE(16),1080);assert.equal(raw.readUInt32BE(20),1920);assert.equal(i.game_ids.length,2);}
 return {status:'PASS',games:14,roles:42,native_missing:42,phone_sheets:7,new_fits:0,new_issues:0,scope:'SANITIZED_SAVED_RECONSTRUCTION_AND_IMAGE_INTEGRITY'};
}
module.exports=verify;if(require.main===module)console.log(JSON.stringify(verify(process.argv[2]||__dirname)));
