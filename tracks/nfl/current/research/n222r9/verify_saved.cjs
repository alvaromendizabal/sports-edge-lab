/* Exact aggregate and public-boundary checks; no provider access or model fits. */
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');

function verifyEvidence(e){
  assert.equal(e.schema,'nfl.public.r9-preparation-r8-results/1');assert.equal(e.owner,'NFL');
  assert.equal(e.status_date_pacific,'2026-12-02');
  const prepared=e.prepared_release;
  assert.equal(prepared.release,'N222 R9');assert.equal(prepared.status,'QUALIFIED_UPLOADED_OWNER_LAUNCH_PENDING');
  assert.equal(prepared.native_tests_passed,1947);assert.equal(prepared.diagnostic_fit_units,148);
  assert.equal(prepared.diagnostic_optimizer_calls,147);assert.equal(prepared.new_real_nfl_fits,0);
  assert.equal(prepared.owner_launches,0);assert.equal(prepared.bootstrap_check_only,'PASS');
  assert.equal(prepared.immutable_upload_full_readback,'PASS');assert.equal(prepared.registered_side_configurations,224);
  assert.equal(prepared.maximum_chronological_fit_slots,896);assert.equal(prepared.registered_scientific_work_completed,false);
  assert.equal(prepared.worker_ceiling,42);assert.equal(prepared.compute_guard_usd,200);
  const actual=e.latest_actual_research;
  assert.equal(actual.release,'N222 R8');assert.equal(actual.new_estimator_fold_components,600);
  assert.equal(actual.reused_fitted_units,16);assert.equal(actual.failed_components,0);
  assert.equal(actual.completed_games_2026,179);assert.equal(actual.scheduled_season_manifest,272);
  assert.equal(actual.native_kalshi_historical_side_accuracy,null);
  const canonical=e.canonical;
  assert.deepEqual(canonical.selection_seasons,[2024,2025]);assert.deepEqual(canonical.selection_weights,[.5,.5]);
  assert.equal(canonical.scope,'SELECTED_VALIDATION_NOT_UNTOUCHED_TEST');
  assert.deepEqual(canonical.winner.annual,[{season:2024,correct:191,games:285},{season:2025,correct:192,games:285}]);
  assert.equal(canonical.winner.correct,383);assert.equal(canonical.winner.games,570);
  assert(Math.abs(canonical.winner.accuracy-383/570)<1e-14);
  assert.equal(canonical.margin_mae,10.044640259032281);assert.equal(canonical.total_mae,10.399297982612538);
  assert.equal(canonical.canonical_2026_test_score_in_this_export,null);assert.equal(canonical.objectives_select_separate_candidates,true);
  const exploratory=e.exploratory;
  assert.equal(exploratory.selection_season,2026);assert.equal(exploratory.scope,'SELECTION_EXPOSED_RETROSPECTIVE');
  assert.equal(exploratory.untouched_out_of_sample,false);assert.equal(exploratory.winner.correct,124);
  assert.equal(exploratory.winner.games,179);assert(Math.abs(exploratory.winner.accuracy-124/179)<1e-14);
  assert.equal(exploratory.margin_mae,9.403338847612826);assert.equal(exploratory.total_mae,11.002676449798754);
  assert.equal(exploratory.scheduled_manifest_games,272);assert.equal(exploratory.scored_completed_games,179);
  assert.equal(exploratory.objectives_select_separate_candidates,true);
  assert.equal(exploratory.native_kalshi_spread_accuracy,null);assert.equal(exploratory.native_kalshi_totals_accuracy,null);
  const saved=e.saved_forecast_board;
  assert.equal(saved.release,'N222 R7');assert.equal(saved.games,14);
  assert.equal(saved.slate_start_pacific,'2026-12-03');assert.equal(saved.slate_end_pacific,'2026-12-07');
  assert.equal(saved.market_capture_pacific,'2026-12-02 12:30 PST');
  assert.equal(saved.football_and_market_history_pacific,'2026-11-24 18:35 PST');
  assert.equal(saved.current_clinical_priced,false);assert.equal(saved.observed_native_game_target_cases,19);
  assert.equal(saved.game_target_cases,42);assert.equal(saved.unqualified_game_target_cases,23);
  assert.equal(saved.observed_native_game_target_cases+saved.unqualified_game_target_cases,saved.game_target_cases);
  assert.equal(saved.prices_refreshed_by_publication,false);assert.equal(saved.forecasts_reissued,false);
  assert.equal(saved.url,'../n222r7/');assert.equal(saved.phone_cards_url,'../n222r7/#phone');
  const market=e.planned_market_qualification;
  assert.equal(market.historical_quote_proxy,'STRICT_PRIOR_ONE_MINUTE_CANDLE');
  assert.equal(market.maximum_proxy_age_seconds,300);assert.equal(market.exact_quote_and_candle_proxy_remain_separate,true);
  assert.equal(market.settlement_publication_clocks_unavailable,true);
  assert.equal(market.certified_as_available_adaptive_evaluation,'BLOCKED');
  assert.equal(market.research_target_accuracy,.7);assert.equal(market.target_attained_claimed,false);
  assert.deepEqual(e.publication,{new_fits:0,new_forecasts:0,provider_refresh:false,canonical_promotions:0,
    circa_new_qualified_five:false,v13_complete:false,source_and_hosted_verification_are_separate:true});
  const forbidden=/(?:s3:\/\/|\/home\/sagemaker-user|private-research\/|\b(?:candidate_id|selected_features|selected_columns|training_row_ids_sha256)\b|\.pyz\b|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b)/i;
  assert(!forbidden.test(JSON.stringify(e)),'Private runtime/source fields in public aggregate');
}

function verify(root=__dirname){
  const evidence=JSON.parse(fs.readFileSync(path.join(root,'evidence.json'),'utf8'));
  const html=fs.readFileSync(path.join(root,'index.html'),'utf8');verifyEvidence(evidence);
  assert.match(html,/<main\b[^>]*\bid=["']r9-status["']/i);
  for(const track of ['canonical','exploratory']){
    assert.match(html,new RegExp(`<button\\b[^>]*data-track=["']${track}["']`,'i'));
    assert.match(html,new RegExp(`<section\\b[^>]*data-track-panel=["']${track}["']`,'i'));
  }
  for(const metric of ['winner','margin_mae','total_mae'])assert.equal((html.match(new RegExp(`data-metric=["']${metric}["']`,'g'))||[]).length,2);
  assert.match(html,/R9 owner launches:\s*0/);assert.match(html,/No new forecasts or prices in this publication\./);
  assert.match(html,/Dec 2 · 12:30 PM PT/);assert.match(html,/Nov 24 · 6:35 PM PT/);
  for(const fraction of [/191\s*\/\s*285/,/192\s*\/\s*285/,/383\s*\/\s*570/,/124\s*\/\s*179/])assert.match(html,fraction);
  assert(!/(?:s3:\/\/|\/home\/sagemaker-user|private-research\/|\b(?:candidate_id|selected_features|selected_columns)\b|\.pyz\b)/i.test(html),'Private runtime/source fields in HTML');
  const mutations=[
    value=>value.prepared_release.owner_launches=1,
    value=>value.prepared_release.new_real_nfl_fits=148,
    value=>value.prepared_release.registered_scientific_work_completed=true,
    value=>value.latest_actual_research.new_estimator_fold_components=616,
    value=>value.canonical.winner.games=569,
    value=>value.exploratory.winner.games=272,
    value=>value.exploratory.untouched_out_of_sample=true,
    value=>value.exploratory.native_kalshi_totals_accuracy=.7,
    value=>value.saved_forecast_board.prices_refreshed_by_publication=true,
    value=>value.planned_market_qualification.target_attained_claimed=true,
    value=>value.publication.v13_complete=true,
    value=>value.private_path='s3://private-example',
  ];
  for(const mutate of mutations){const bad=JSON.parse(JSON.stringify(evidence));mutate(bad);assert.throws(()=>verifyEvidence(bad));}
  const report={status:'PASS',scope:'PUBLIC_AGGREGATE_AND_STATIC_PAGE',negative_claim_cases:mutations.length,
    canonical_validation_games:570,exploratory_scored_games:179,scheduled_manifest_games:272,
    new_publication_fits:0,new_forecasts:0,source_requests:0,owner_launches:0};
  return report;
}
module.exports={verify,verifyEvidence};
if(require.main===module)console.log(JSON.stringify(verify(process.argv[2]||__dirname)));
