/* NCAA presentation only: retain saved data, provenance and binary selections. */
(function(root,factory){'use strict';const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.NCAARepair2Status=api;})(typeof globalThis==='object'?globalThis:this,function(){
  'use strict';
  const esc=value=>String(value??'Unavailable').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  function validateStatus(value){
    if(value?.schema!=='sel.ncaa.repair2.public_engineering_status.v1'||value?.owner!=='ncaa_basketball'||value?.product!=='Spread & Totals'||value?.repair_release!=='B063R58_REPAIR2')throw new Error('NCAA_REPAIR2_STATUS_SCOPE');
    if(value.science?.new_owner_fits!==0||value.science?.new_forecasts!==0||value.science?.main_run_launched!==false||value.native?.qualification_status!=='BLOCKED_AUTOMATIC_APPROVAL_REVIEW'||value.native?.installation_readback_verified!==false)throw new Error('NCAA_REPAIR2_STATUS_REQUIRES_NEW_RECEIPT');
    if(value.snapshot?.capture_completed_at!=='2026-12-01T19:15:30.818881Z'||value.snapshot?.data_refreshed_by_this_update!==false)throw new Error('NCAA_SAVED_SNAPSHOT_CLOCK_CHANGED');
    if(value.canonical_source_sha256!==null&&!/^[0-9a-f]{64}$/.test(value.canonical_source_sha256))throw new Error('NCAA_REPAIR2_SOURCE_HASH');
    return value;
  }
  function decorateCardSvg(svg,status){
    const value=validateStatus(status);
    if(typeof svg!=='string'||!svg.startsWith('<svg ')||!svg.includes('viewBox="0 0 1080 1920"')||!svg.endsWith('</svg>'))throw new Error('NCAA_PHONE_SVG_SCOPE');
    if(svg.includes('id="ncaa-repair2-stale-banner"'))throw new Error('NCAA_REPAIR2_CARD_ALREADY_DECORATED');
    const metadata={repair_release:value.repair_release,canonical_source_sha256:value.canonical_source_sha256,
      source_snapshot_preserved:true,data_refreshed:false,new_forecasts:0,new_owner_fits:0,
      snapshot_capture_completed_at:value.snapshot.capture_completed_at,native_qualification:value.native.qualification_status,
      original_saved_clock_metadata_unchanged:true};
    const badge='<metadata id="ncaa-repair2-display-status">'+esc(JSON.stringify(metadata))+'</metadata>'+
      '<g id="ncaa-repair2-stale-banner" font-family="Arial,Helvetica,sans-serif">'+
      '<rect x="48" y="1670" width="984" height="64" rx="8" fill="#263044" stroke="#efbd77"/>'+
      '<text x="64" y="1697" fill="#efbd77" font-size="20">Saved source: Dec 1, 2026 · 11:15 a.m. PT · not refreshed</text>'+
      '<text x="64" y="1722" fill="#e4eaf8" font-size="19">Repair2: local engineering verified · native qualification blocked</text></g>';
    // Reserve the release banner's space without covering the original binary
    // scoring statement immediately below it. This changes layout only.
    const laidOut=svg.replace(/(<text[^>]* y=")1740("[^>]*>Exact YES \/ NO choices · integer correct \/ settled<\/text>)/,
      '$11760$2');
    return laidOut.slice(0,-6)+badge+'</svg>';
  }
  return Object.freeze({validateStatus,decorateCardSvg});
});

const NCAA_REPAIR2_PAGE_STATUS={"canonical_source_sha256":"fca9385def3e3e2f0f9df59f655407f07d55a20d00a351754382cf8aa320b0ff","deployment":{"current_live_release_reverified":false,"last_recorded_hosted_version":63,"new_deployment_receipt":false,"status":"PREPARED_SOURCE_NOT_DEPLOYED"},"engineering":{"final_refit_component_evidence_source_sha256":"fca9385def3e3e2f0f9df59f655407f07d55a20d00a351754382cf8aa320b0ff","final_refit_component_tests_passed":85,"merged_tests_passed":851,"native_acceptance_claimed":false,"status":"LOCALLY_VERIFIED_ENGINEERING","whole_source_acceptance_transferred_from_previous_candidate":false},"native":{"installation_readback_verified":false,"qualification_status":"BLOCKED_AUTOMATIC_APPROVAL_REVIEW"},"owner":"ncaa_basketball","prepared_on_pacific":"2026-12-02","previous_owner_run":{"archived_summary_scientific_completeness":"PARTIAL","campaign_completeness":"PARTIAL","completed_at":"2026-12-01T20:28:13.481623+00:00","current_physical_fit_reuses":0,"failure":{"classification":"SOURCE_FAMILY_ISOLATION_GUARD_REJECTED_NEW_AVAILABILITY_MODULE","confirmed_by":"VERIFIED_RETURN_SUMMARY_AND_FAILURE_TRACE","public_summary":"An older source-family isolation guard classified the new availability module as a legacy injury dependency and stopped startup. The correction and actual recovery qualification remain pending."},"failure_phase":"BEFORE_FIRST_SCIENTIFIC_STAGE","fit_count_scope":"THIS_ATTEMPT_NEWLY_COMMITTED_TYPED_HEADS_ONLY; reused same-run checkpoints excluded; unsuccessful or uncommitted estimation not asserted zero","fit_process_ids_observed":[],"historical_work_preserved":true,"launch_actor":"OWNER","monitor_completed_at":"2026-12-01T20:28:18.433216+00:00","monitor_result":"FAILED_RESUMABLE","new_committed_fits":0,"new_optimizer_fit_counts":{"empirical_residual_fits":0,"scalar_calibration_fits":0,"target_estimator_fits":0,"unclassified_committed_model_artifacts":0},"release":"B063R58","run_id":"20261201T202251Z_cf22e4e0","scientific_stages_completed":0,"scientific_stages_registered":21,"source_sha256":"5f0c9bb40cb9bf90af5d973befc45421c1d388c0a13a67536831b4dfbb1a9a28","started_at":"2026-12-01T20:22:57.539258+00:00","status":"FAILED_PARTIAL_WORK_PRESERVED","verified_partial_return":{"archive_members_crc_verified":207,"archive_sha256_verified":true,"bytes":9699365,"campaign_completeness":"PARTIAL","completed_at":"2026-12-01T20:28:13.481623+00:00","current_physical_fit_reuses":0,"manifest_sha256":"ec1a0e01d287b2ba5e09e26aeff7461e4016ee3280df03aaf6110a46e3db3779","manifest_sha256_verified":true,"monitor_completed_at":"2026-12-01T20:28:18.433216+00:00","new_owner_fits":0,"new_science_stages_completed":0,"previously_completed_stages_reused":0,"release":"B063R58","retained_return_integrity_verified":true,"run_id":"20261201T202251Z_cf22e4e0","science_stages_completed":0,"science_stages_registered":21,"scientific_completeness":"FAILED_RESUMABLE","sha256":"5d3e04a78085ab80f569a72d3e897114f2afc39d98c971b5684b49fa4e3dfdc6","source_sha256":"5f0c9bb40cb9bf90af5d973befc45421c1d388c0a13a67536831b4dfbb1a9a28","started_at":"2026-12-01T20:22:57.539258+00:00","status":"FAILED_PARTIAL_WORK_PRESERVED","verification_scope":"INDEPENDENT_NATIVE_ARCHIVE_SHA256_MANIFEST_SHA256_AND_ALL_ZIP_MEMBER_CRCS","zip_crc_verified":true}},"prior_owner_status_source_pin":{"bytes":5258,"sha256":"549cfa4037e31781966d14bd98eed627727f95319a3ff476ef7df23d50aeab2c"},"private_source_payloads_included":false,"product":"Spread & Totals","repair_release":"B063R58_REPAIR2","schema":"sel.ncaa.repair2.public_engineering_status.v1","science":{"main_run_launched":false,"new_forecasts":0,"new_owner_fits":0,"scientific_completion_claimed":false},"snapshot":{"capture_completed_at":"2026-12-01T19:15:30.818881Z","completed_games":3274,"current_week_games":712,"data_refreshed_by_this_update":false,"known_games":3990,"official_full_census_verified":false,"qualified_current_forecasts":0,"saved_card_data_pin":{"bytes":8274648,"sha256":"8d7f07f02bdae95fd06e7b830607848a1dfa5953cce0595f627ad68723daccc5"}}};
/* Public presentation only. Consumes saved probabilities, quotes and fees;
 * performs no fitting, selection, source retrieval or trade execution. */
(function (root, factory) {
  'use strict';
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.NCAAJmacPresentation = api;
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  const SIDES = new Set(['YES', 'NO']);
  const finite = v => typeof v === 'number' && Number.isFinite(v);
  const probability = v => finite(v) && v >= 0 && v <= 1;
  const esc = v => String(v ?? 'Unavailable').replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c]));
  const pct = v => probability(v) ? (100 * v).toFixed(1) + '%' : 'Unavailable';
  const usd = v => finite(v) ? '$' + v.toFixed(4) : 'Unavailable';
  const signedUsd = v => finite(v) ? (v < 0 ? '−' : '+') + '$' + Math.abs(v).toFixed(4) : 'Unavailable';
  const labels = Object.freeze({
    EXPOSED_TEST_EVALUATION: 'Previously inspected test season',
    VALIDATION_SELECTION: 'Historical validation',
    HISTORICAL_OTHER: 'Other historical comparison',
    SAVED_ROLE_UNCLASSIFIED: 'Saved forecast · provenance unclassified',
    REPLAY_RECONSTRUCTION_NOT_ISSUED: 'Reconstruction · not originally issued',
    REPLAY_RECONSTRUCTION: 'Historical reconstruction',
    ORIGINAL_AS_ISSUED: 'Original issued forecast',
    AS_ISSUED: 'As issued',
    FROZEN_ORIGINAL: 'Frozen original forecast',
    RETAINED_PREVIOUS_PUBLIC_OBSERVATION: 'Earlier captured observation',
    NEWER_EXACT_ESPN_EVENT_OBSERVATION_DISPLAYED_PRIOR_RETAINED_IN_HISTORY: 'Updated source observation · earlier capture preserved',
    ADDED_AUTHENTIC_TBD_EVENT_DISPLAY_ONLY_NOT_SCIENTIFIC_INPUT: 'Unnamed opponent · display only',
    UNKNOWN_NOT_INFERRED_FROM_SOURCE_SCOREBOARD: 'Availability unknown',
    POINT_SIDE_BASELINE: 'Point-estimate side baseline'
  });
  function label(value) {
    if (typeof value !== 'string' || !value) return 'Unavailable';
    if (Object.prototype.hasOwnProperty.call(labels, value)) return labels[value];
    if (/^[A-Z][A-Z0-9_]+$/.test(value)) {
      const words = value.toLowerCase().replace(/_/g, ' ');
      return words[0].toUpperCase() + words.slice(1);
    }
    return value;
  }
  function gameState(card, payload) {
    const raw = card?.source_status;
    const captured = ({scheduled: 'scheduled', in_progress: 'in progress',
      source_status_unqualified: 'unqualified status'})[raw] || (raw ? label(raw).toLowerCase() : 'unavailable');
    const detail = 'At last capture: ' + captured;
    if (card?.completed === true) return {code: 'COMPLETED', label: 'Completed', detail};
    if (['canceled', 'cancelled', 'postponed', 'void'].includes(raw)) {
      return {code: 'NON_NORMAL_SOURCE_STATUS', label: label(raw[0].toUpperCase() + raw.slice(1)) + ' at last capture', detail};
    }
    const start = card?.event_time || card?.event_time_pacific;
    const review = payload?.presentation_review_prepared_at ?? payload?.asof_utc;
    const validClock = value => typeof value === 'string' && /(?:Z|[+-]\d{2}:\d{2})$/i.test(value) && Number.isFinite(Date.parse(value));
    if (!validClock(start)) return {code: 'GAME_TIME_UNAVAILABLE', label: 'Game time unavailable', detail};
    if (!validClock(review)) return {code: 'REVIEW_TIME_UNAVAILABLE', label: 'Review time unavailable', detail};
    if (Date.parse(start) <= Date.parse(review)) return {code: 'RESULT_NOT_REFRESHED', label: 'Result not refreshed', detail};
    if (raw !== 'scheduled') return {code: 'SOURCE_STATUS_UNVERIFIED', label: 'Game status unverified', detail};
    return {code: 'UPCOMING_AT_REVIEW', label: 'Upcoming at review', detail};
  }
  function evaluationLabel(card, payload) {
    return card?.evaluation_role === 'CURRENT_PREGAME' ? gameState(card, payload).label : label(card?.evaluation_role);
  }
  function observedFinal(card, payload) {
    if (card?.completed !== true) return null;
    const unavailable = reason => ({status: 'UNAVAILABLE', reason});
    // B171 and the source-only refresh share this schema: actual margin is
    // home minus away, and actual win is 1 for a home win and 0 for an away win.
    if (payload?.schema !== 'sel.ncaa.r58.all_game_cards.v1' || !['ncaam', 'ncaaw'].includes(card.league))
      return unavailable('Saved result orientation is not established');
    if (card.source_status !== 'completed') return unavailable('Completed source status is not established');
    if (![card.home_team, card.away_team].every(v => typeof v === 'string' && v.trim()) || card.home_team === card.away_team)
      return unavailable('Distinct team identities are unavailable');
    const clock = value => typeof value === 'string' && /(?:Z|[+-]\d{2}:\d{2})$/i.test(value) && Number.isFinite(Date.parse(value));
    const event = card.event_time || card.event_time_pacific, observed = card.source_observed_at;
    if (!clock(event) || !clock(observed) || Date.parse(observed) < Date.parse(event) ||
        typeof card.source_sha256 !== 'string' || !/^[0-9a-f]{64}$/.test(card.source_sha256))
      return unavailable('Result source clock or source identity is unavailable');
    const {margin, total, win} = card.actual_outcomes || {};
    if (!Number.isSafeInteger(margin) || !Number.isSafeInteger(total) || total < 0 || margin === 0 ||
        Math.abs(margin) > total || (win !== 0 && win !== 1) || (margin > 0) !== (win === 1))
      return unavailable('Saved margin, total and winner are inconsistent');
    const homeTwice = total + margin, awayTwice = total - margin;
    if (!Number.isSafeInteger(homeTwice) || !Number.isSafeInteger(awayTwice) || homeTwice % 2 || awayTwice % 2)
      return unavailable('Saved outcomes do not yield integer scores');
    const homeScore = homeTwice / 2, awayScore = awayTwice / 2;
    if (homeScore < 0 || awayScore < 0 || homeScore === awayScore)
      return unavailable('A normal completed result is unavailable');
    return {status: 'CONSISTENT_SAVED_RESULT', homeScore, awayScore,
      winner: win === 1 ? card.home_team : card.away_team, winnerSide: win === 1 ? 'HOME' : 'AWAY',
      sourceObservedAt: observed, sourceSha256: card.source_sha256};
  }
  function observedResultHtml(card, payload) {
    const result = observedFinal(card, payload);
    if (!result) return '';
    if (result.status !== 'CONSISTENT_SAVED_RESULT') return '<div class="observed-result"><span class="label">Observed final result</span>' +
      '<span class="missing">Unavailable · ' + esc(result.reason) + '</span></div>';
    return '<div class="observed-result"><span class="label">Observed final score</span>' +
      '<div class="result-line"><span>' + esc(card.away_team) + '</span><strong>' + result.awayScore + '</strong></div>' +
      '<div class="result-line"><span>' + esc(card.home_team) + '</span><strong>' + result.homeScore + '</strong></div>' +
      '<div class="fine">Observed winner: ' + esc(result.winner) + '</div></div>';
  }
  function quoteClock(position) {
    for (const value of [position?.market_quote_time, position?.priced_at]) {
      if (typeof value === 'string' && value && Number.isFinite(Date.parse(value))) return value;
    }
    return null;
  }
  function forecastHorizon(position) {
    if (typeof position?.forecast_horizon === 'string' && position.forecast_horizon.trim()) return position.forecast_horizon;
    return Number.isInteger(position?.horizon_minutes) && position.horizon_minutes >= 0
      ? 'T−' + position.horizon_minutes + ' min (nominal)' : 'Unavailable';
  }
  function mostLikely(position) {
    if (!position || !SIDES.has(position.selected_side) || !probability(position.selected_side_probability) || position.selected_side_probability < 0.5) return null;
    const declared = position.price_comparison?.most_probable_side;
    if (declared != null && declared !== position.selected_side) return null;
    return {side: position.selected_side, probability: position.selected_side_probability};
  }
  function bestReturn(position) {
    const comparison = position?.price_comparison;
    const side = comparison?.best_net_return_side;
    const saved = comparison?.sides?.[side];
    const clock = quoteClock(position);
    if (comparison?.net_return_qualification !== 'OBSERVED_PRICE_AND_EXPLICIT_FEE' ||
        !SIDES.has(side) || !saved || saved.executable_unit_at_observation !== true ||
        !probability(saved.probability) || !finite(saved.observed_ask) || saved.observed_ask <= 0 || saved.observed_ask >= 1 ||
        !finite(saved.fee_per_unit) || saved.fee_per_unit < 0 || !finite(saved.expected_net_per_unit) || !clock) return null;
    // Display the saved value only when the supplied price/fee arithmetic agrees.
    if (Math.abs(saved.expected_net_per_unit - (saved.probability - saved.observed_ask - saved.fee_per_unit)) > 1e-9) return null;
    return {side, probability: saved.probability, ask: saved.observed_ask,
      fee: saved.fee_per_unit, net: saved.expected_net_per_unit, quoteTime: clock};
  }
  function returnUnavailable(position) {
    if (!position) return 'Unavailable — exact market or model input missing';
    if (!quoteClock(position)) return 'Unavailable — recorded quote time, executable price or fee evidence missing';
    return 'Unavailable — executable price and explicit fee evidence are required';
  }
  function verifiedContractTerms(position) {
    const t = position?.contract_terms, sha = value => typeof value === 'string' && /^[0-9a-f]{64}$/.test(value);
    const urls = {margin: 'https://assets.kalshi.com/contract_terms/BASKETBALLSPREADS.pdf',
      total: 'https://assets.kalshi.com/contract_terms/BASKETBALLTOTALS.pdf'};
    return t?.status === 'VERIFIED_EXACT_REVIEWED_JOIN' && t.period === 'full_game' && t.includes_overtime === true &&
      ['gt', 'ge', 'lt', 'le'].includes(position.operator) &&
      ({margin: ['home_minus_away', 'away_minus_home'], total: ['total']}[position.target] || []).includes(position.coordinate) &&
      typeof t.postponement_rule === 'string' && t.postponement_rule.length > 0 &&
      typeof t.void_rule === 'string' && t.void_rule.length > 0 && t.source?.provider === 'Kalshi' &&
      typeof t.settlement_scope_id === 'string' && t.settlement_scope_id.length > 0 &&
      typeof t.source.metadata_observed_at === 'string' && Number.isFinite(Date.parse(t.source.metadata_observed_at)) &&
      Date.parse(t.source.metadata_observed_at) === Date.parse(position.metadata_observed_at) &&
      sha(t.source.metadata_sha256) && sha(t.source.contract_sha256) && sha(t.reviewed_terms?.sha256) &&
      Number.isInteger(t.reviewed_terms.bytes) && t.reviewed_terms.bytes > 0 &&
      sha(t.review?.ledger_sha256) && sha(t.review?.record_sha256) && sha(t.official_terms?.sha256) &&
      typeof t.review.parser_version === 'string' && t.review.parser_version.length > 0 &&
      t.official_terms?.url === urls[position.target] &&
      Number.isInteger(t.official_terms.bytes) && t.official_terms.bytes > 0 &&
      typeof t.official_terms.retrieved_at_utc === 'string' && Number.isFinite(Date.parse(t.official_terms.retrieved_at_utc)) &&
      t.hints?.normal_resolution_only === true && t.hints?.fair_price_is_not_binary_no === true &&
      typeof t.hints.period_basis === 'string' && t.hints.period_basis.length > 0 &&
      t.hints?.historical_asof_or_rights_qualification_inferred === false;
  }
  function contractTermsHtml(position) {
    if (!position) return '';
    const t = position.contract_terms;
    if (!verifiedContractTerms(position)) {
      const reason = t?.status === 'UNAVAILABLE' && /^[A-Z0-9_]+$/.test(t.reason || '') ? ' · ' + label(t.reason) : '';
      return '<div class="fine">Settlement details unavailable — an exact verified terms join is required' + esc(reason) + '.</div>';
    }
    const threshold = {gt: 'Strictly greater than', ge: 'Greater than or equal to', lt: 'Strictly less than', le: 'Less than or equal to'}[position.operator];
    const coordinate = {home_minus_away: 'home minus away', away_minus_home: 'away minus home', total: 'combined total'}[position.coordinate];
    return '<details class="release-details contract-terms"><summary>Settlement rules and exact source evidence</summary><dl>' +
      '<dt>YES threshold</dt><dd>' + esc(threshold || 'Operator unavailable') + ' ' + esc(position.strike) +
      ' · ' + esc(coordinate || 'Orientation unavailable') + '</dd>' +
      '<dt>Period and overtime</dt><dd>Full game · overtime included</dd>' +
      '<dt>Postponement</dt><dd>' + esc(t.postponement_rule) + '</dd>' +
      '<dt>Void and exceptional settlement</dt><dd>' + esc(t.void_rule) + '</dd>' +
      '<dt>Settlement scope</dt><dd>' + esc(t.settlement_scope_id) + '</dd>' +
      '<dt>Source observation</dt><dd>Kalshi · ' + esc(t.source.metadata_observed_at) + '</dd>' +
      '<dt>Native metadata SHA-256</dt><dd>' + esc(t.source.metadata_sha256) + '</dd>' +
      '<dt>Exact contract SHA-256</dt><dd>' + esc(t.source.contract_sha256) + '</dd>' +
      '<dt>Reviewed terms SHA-256</dt><dd>' + esc(t.reviewed_terms.sha256) + '</dd>' +
      '<dt>Official terms</dt><dd><a href="' + esc(t.official_terms.url) + '" target="_blank" rel="noopener noreferrer">Observed Kalshi terms PDF</a>' +
      '<br>SHA-256 ' + esc(t.official_terms.sha256) + '<br>Retrieved ' + esc(t.official_terms.retrieved_at_utc) + '</dd>' +
      '<dt>Review evidence</dt><dd>' + esc(t.review.parser_version) + '<br>Ledger SHA-256 ' + esc(t.review.ledger_sha256) +
      '<br>Record SHA-256 ' + esc(t.review.record_sha256) + '</dd>' +
      '<dt>Qualification</dt><dd>' + esc(t.hints.period_basis) +
      '<br>Two binary outcomes apply to normal resolution. A fair-price exception is not a resolved NO.' +
      '<br>This join does not establish historical availability or source rights. A native source URL is unavailable; exact metadata hashes are retained.</dd></dl></details>';
  }
  function positionHtml(position, title) {
    const most = mostLikely(position), best = bestReturn(position);
    const mostText = most ? esc(most.side) + ' · ' + pct(most.probability) : 'Unavailable — exact market or model input missing';
    const result = position?.selection_correct === true ? ' · Correct' : position?.selection_correct === false ? ' · Incorrect' : position?.status === 'pending' ? ' · Pending' : '';
    const mostQuote = most && position.price_comparison?.sides?.[most.side];
    const mostAsk = mostQuote?.executable_unit_at_observation === true && finite(mostQuote.observed_ask) && mostQuote.observed_ask > 0 && mostQuote.observed_ask < 1 && quoteClock(position)
      ? 'Observed ask ' + usd(mostQuote.observed_ask) : 'Unpriced at the recorded observation';
    let output = '<div class="contract"><span class="label">' + esc(title) +
      (position?.week_probability_rank ? ' · probability rank #' + esc(position.week_probability_rank) : '') + '</span>' +
      '<div class="side-choice"><span class="label">Most likely side</span><strong>' + mostText + '</strong>' +
      (most ? '<div class="fine">' + esc(mostAsk + result) + '</div>' : '') + '</div>' +
      '<div class="side-choice return-choice"><span class="label">Best return at quoted prices</span>';
    if (best) {
      output += '<strong>' + esc(best.side) + ' · ' + pct(best.probability) + '</strong>' +
        '<div class="expected-net' + (best.net < 0 ? ' negative-net' : '') + '">' + signedUsd(best.net) +
        ' expected net per contract after fees' + (best.net < 0 ? ' · negative expected return' : '') + '</div>' +
        '<div class="fine">Observed ask ' + usd(best.ask) + ' · fee ' + usd(best.fee) + ' per contract<br>Quote observed ' + esc(best.quoteTime) + '</div>';
    } else output += '<span class="status">' + esc(returnUnavailable(position)) + '</span>';
    output += '</div>';
    if (position) output += '<p>' + esc(position.proposition) + '</p><span class="badge">' +
      esc(position.qualified_binary_champion ? 'Binary validation champion' : label(position.candidate_status)) +
      '</span><div class="fine">' + esc(position.contract_id) + ' · strike ' + esc(position.strike) + ' · ' + esc(position.operator) +
      '<br>Model ' + esc(position.model_id) + ' · saved horizon ' + esc(forecastHorizon(position)) +
      '<br>Feature cutoff ' + esc(position.feature_cutoff || 'Unavailable') +
      ' · forecast issued ' + esc(position.forecast_issued_at || 'Unavailable') +
      '<br>Quote observed ' + esc(quoteClock(position) || 'Unavailable') + '</div>';
    return output + contractTermsHtml(position) + '</div>';
  }
  function returnBoard(payload, options) {
    const league = options?.league || 'all', query = (options?.query || '').toLowerCase();
    const games = new Map((payload.games || []).map(card => [card.league + ':' + card.event_id, card]));
    const rows = [], seen = new Set();
    let unsupportedRows = 0;
    for (const name of ['ncaam', 'ncaaw']) {
      if (league !== 'all' && league !== name) continue;
      for (const saved of payload.rankings?.[name]?.net_return || []) {
        const card = games.get(name + ':' + saved.event_id);
        if (card && query && !(card.home_team + ' ' + card.away_team + ' ' + card.event_id).toLowerCase().includes(query)) continue;
        const position = saved.target === 'margin' ? card?.preferred_spread : saved.target === 'total' ? card?.preferred_total : null;
        const best = bestReturn(position);
        const key = name + ':' + saved.event_id + ':' + saved.contract_id;
        if (!card || !card.this_week_pacific || gameState(card, payload).code !== 'UPCOMING_AT_REVIEW' || position?.primary_strike !== true || position?.horizon_minutes !== 60 ||
            !best || position.contract_id !== saved.contract_id || best.side !== saved.side ||
            !finite(saved.expected_net_per_unit) || Math.abs(best.net - saved.expected_net_per_unit) > 1e-9 ||
            !Number.isInteger(saved.rank) || saved.rank < 1 || seen.has(key)) { unsupportedRows++; continue; }
        seen.add(key);
        rows.push({league: name, rank: saved.rank, eventId: card.event_id, contractId: position.contract_id,
          target: saved.target === 'margin' ? 'Spread' : 'Total', game: card.away_team + ' at ' + card.home_team,
          most: mostLikely(position), best});
      }
    }
    rows.sort((a, b) => a.league.localeCompare(b.league) || a.rank - b.rank || a.contractId.localeCompare(b.contractId));
    return {rows, unsupportedRows};
  }
  function returnBoardHtml(board) {
    let html = '<p class="fine">Primary T−60 contracts still upcoming at the fixed review cutoff this week. Men and women retain their separate saved ranks. ' +
      'Net estimates include the supplied fee at the recorded ask; a best-ranked estimate can still be negative.</p>';
    if (!board.rows.length) html += '<p class="empty">Unavailable — no qualified quoted-price and fee comparisons for this selection.</p>';
    for (const row of board.rows) html += '<article class="return-row"><div><span class="label">' +
      (row.league === 'ncaam' ? 'NCAA men' : 'NCAA women') + ' · saved rank #' + row.rank + ' · ' + row.target +
      '</span><strong>' + esc(row.game) + '</strong><div class="fine">' + esc(row.contractId) + '</div></div><div>' +
      '<span class="label">Most likely side</span>' + (row.most ? esc(row.most.side) + ' · ' + pct(row.most.probability) : 'Unavailable') +
      '<span class="label">Best return at quoted prices</span><strong>' + esc(row.best.side) + ' · ' + signedUsd(row.best.net) +
      ' expected net / contract</strong>' + (row.best.net < 0 ? '<div class="negative-net">Negative expected return</div>' : '') +
      '</div><div class="fine">Observed ask ' + usd(row.best.ask) + ' · fee ' + usd(row.best.fee) +
      '<br>Quote observed ' + esc(row.best.quoteTime) + '</div></article>';
    if (board.unsupportedRows) html += '<p class="missing">' + board.unsupportedRows +
      ' saved ranking rows are outside the upcoming board at this review cutoff or lack matching qualified price/fee evidence. Their game cards remain visible.</p>';
    return html;
  }
  function gameNetIndex(board) {
    const index = new Map();
    for (const row of board.rows) index.set(row.league + ':' + row.eventId,
      Math.max(index.get(row.league + ':' + row.eventId) ?? -Infinity, row.best.net));
    return index;
  }
  function wrap(value, maxChars) {
    const lines = [];
    for (const word of String(value ?? 'Unavailable').split(/\s+/)) {
      if (!lines.length || (lines[lines.length - 1].length + word.length + 1) > maxChars) lines.push(word);
      else lines[lines.length - 1] += ' ' + word;
    }
    return lines;
  }
  function eventTime(value) {
    if (typeof value !== 'string' || !Number.isFinite(Date.parse(value))) return 'Time unavailable';
    return new Intl.DateTimeFormat('en-US', {timeZone: 'America/Los_Angeles', weekday: 'short', month: 'short', day: 'numeric'}).format(new Date(value)) +
      ' · ' + new Intl.DateTimeFormat('en-US', {timeZone: 'America/Los_Angeles', hour: 'numeric', minute: '2-digit'}).format(new Date(value)) + ' PT';
  }
  function pacificDate(value) {
    if (typeof value !== 'string' || !Number.isFinite(Date.parse(value))) return 'Date unavailable';
    return new Intl.DateTimeFormat('en-US', {timeZone: 'America/Los_Angeles', month: 'short', day: 'numeric', year: 'numeric'}).format(new Date(value));
  }
  function pacificClock(value) {
    if (typeof value !== 'string' || !Number.isFinite(Date.parse(value))) return 'Time unavailable';
    const clock = new Intl.DateTimeFormat('en-US', {timeZone: 'America/Los_Angeles', hour: 'numeric', minute: '2-digit'}).format(new Date(value));
    return pacificDate(value) + ' · ' + clock.replace('AM', 'a.m.').replace('PM', 'p.m.') + ' PT';
  }
  function cardSvg(card, payload) {
    const state = gameState(card, payload);
    const finalResult = observedFinal(card, payload), finalAvailable = finalResult?.status === 'CONSISTENT_SAVED_RESULT';
    const lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" role="img" aria-labelledby="title description">',
      '<title id="title">' + esc(card.away_team + ' at ' + card.home_team) + ' · Spread &amp; Totals</title>',
      '<desc id="description">Most likely sides and best expected returns at recorded prices are separate. Unsupported inputs remain unavailable.</desc>',
      '<metadata id="saved-clock-evidence">' + esc(JSON.stringify({event_time: card.event_time,
        source_observed_at: card.source_observed_at, forecast_data_asof_utc: payload.asof_utc,
        presentation_review_prepared_at: payload.presentation_review_prepared_at,
        release_source_sha256: payload.release_source_sha256, display_status_at_review: state.code,
        source_status_as_captured: card.source_status, evaluation_role_as_saved: card.evaluation_role,
        ...(finalResult ? {observed_final_result: finalResult} : {}),
        spread_quote_time: quoteClock(card.preferred_spread), total_quote_time: quoteClock(card.preferred_total),
        contracts: ['spread', 'total'].map(target => {
          const p = card['preferred_' + target];
          return {target, contract_id: p?.contract_id ?? null, strike: p?.strike ?? null,
            operator: p?.operator ?? null, model_id: p?.model_id ?? null,
            saved_horizon: forecastHorizon(p), feature_cutoff: p?.feature_cutoff ?? null,
            forecast_issued_at: p?.forecast_issued_at ?? null,
            ...(verifiedContractTerms(p) ? {contract_terms: {
              period: p.contract_terms.period, includes_overtime: p.contract_terms.includes_overtime,
              settlement_scope_id: p.contract_terms.settlement_scope_id,
              metadata_sha256: p.contract_terms.source.metadata_sha256,
              contract_sha256: p.contract_terms.source.contract_sha256,
              reviewed_terms_sha256: p.contract_terms.reviewed_terms.sha256,
              official_terms_url: p.contract_terms.official_terms.url,
              official_terms_sha256: p.contract_terms.official_terms.sha256,
              metadata_observed_at: p.contract_terms.source.metadata_observed_at
            }} : {})};
        })})) + '</metadata>',
      '<rect width="1080" height="1920" rx="42" fill="#091326"/><rect x="32" y="32" width="1016" height="1856" rx="30" fill="#111f37" stroke="#294261"/>',
      '<g font-family="Arial,Helvetica,sans-serif">'];
    const text = (y, value, size = 25, color = '#e4eaf8', weight = 400) =>
      lines.push('<text x="64" y="' + y + '" fill="' + color + '" font-size="' + size + '" font-weight="' + weight + '">' + esc(value) + '</text>');
    const wrapped = (y, value, max = 64, size = 23, color = '#c0cde5') => {
      wrap(value, max).slice(0, 2).forEach((s, i) => text(y + i * 29, s, size, color));
    };
    text(95, 'SPREAD & TOTALS · JMAC', 25, '#5be4c3', 700);
    if (finalResult) text(120, finalAvailable ? 'OBSERVED FINAL SCORE' : 'Observed final result unavailable', 17, finalAvailable ? '#5be4c3' : '#efbd77');
    wrapped(154, card.away_team, finalAvailable ? 36 : 43, 36, '#ffffff');
    wrapped(245, 'at ' + card.home_team, finalAvailable ? 36 : 43, 36, '#ffffff');
    if (finalAvailable) {
      for (const [side, y, score] of [['AWAY', 154, finalResult.awayScore], ['HOME', 245, finalResult.homeScore]]) {
        lines.push('<text x="998" y="' + y + '" text-anchor="end" fill="#5be4c3" font-size="40" font-weight="700">' + score + '</text>');
        if (side === finalResult.winnerSide) lines.push('<text x="998" y="' + (y + 37) + '" text-anchor="end" fill="#5be4c3" font-size="17">OBSERVED WINNER</text>');
      }
    }
    text(332, eventTime(card.event_time_pacific) + ' · ' + (card.league === 'ncaam' ? 'NCAA men' : 'NCAA women'), 22, '#8da3c9');
    text(360, state.label + ' · ' + state.detail, 20, '#efbd77');
    text(388, 'PREDICTED WINNER', 22, '#8da3c9');
    wrapped(433, card.winner ? card.winner.team + ' · ' + pct(card.winner.side_probability) : 'Unavailable · qualified model input missing', 50, 29);
    text(507, 'Validation winner accuracy · 50/50: ' + pct(card.winner?.validation_accuracy_50_50), 22, '#8da3c9');
    text(552, 'EXPECTED HOME − AWAY MARGIN', 22, '#8da3c9');
    wrapped(594, finite(card.expected_home_minus_away_margin) ? card.expected_home_minus_away_margin.toFixed(2) + ' · ' + (card.margin_named_favorite || 'Favorite unavailable') : 'Unavailable', 55, 27);
    text(662, 'EXPECTED COMBINED TOTAL', 22, '#8da3c9');
    text(703, finite(card.expected_total) ? card.expected_total.toFixed(2) : 'Unavailable', 29);
    for (const [target, y] of [['spread', 768], ['total', 1123]]) {
      const position = card['preferred_' + target], most = mostLikely(position), best = bestReturn(position);
      text(y, 'KALSHI ' + target.toUpperCase(), 25, '#5be4c3', 700);
      text(y + 42, 'Most likely side: ' + (most ? most.side + ' · ' + pct(most.probability) : 'Unavailable'), 27);
      text(y + 86, 'Best return at quoted prices: ' + (best ? best.side : 'Unavailable'), 25);
      if (best) {
        text(y + 124, signedUsd(best.net) + ' expected net / contract after fees', 25, best.net < 0 ? '#efbd77' : '#5be4c3');
        text(y + 158, 'Observed ask ' + usd(best.ask) + ' · fee ' + usd(best.fee) + ' · probability ' + pct(best.probability), 22, '#c0cde5');
        if (best.net < 0) text(y + 190, 'Negative expected return', 21, '#efbd77');
      } else wrapped(y + 124, 'Executable price, quote time and fee evidence are required.', 66, 21, '#efbd77');
      wrapped(y + 229, position?.proposition || 'Exact contract and qualified model inputs unavailable', 65, 22);
      const savedStrike = position?.strike == null ? 'Unavailable' :
        (position.operator || 'Operator unavailable') + ' ' + position.strike;
      text(y + 278, 'Strike: ' + savedStrike + ' · Saved horizon: ' + forecastHorizon(position), 19, '#8da3c9');
      text(y + 303, 'Quote observed: ' + (quoteClock(position) ? pacificClock(quoteClock(position)) : 'Unavailable'), 19, '#8da3c9');
      if (position) text(y + 327, verifiedContractTerms(position) ? 'Full game · overtime included · exact rules on board' : 'Settlement details unavailable · see board', 18, '#8da3c9');
    }
    text(1505, evaluationLabel(card, payload), 23, '#efbd77');
    text(1550, 'Source observed: ' + (card.source_observed_at ? pacificClock(card.source_observed_at) : 'Unavailable'), 21, '#8da3c9');
    const modelLine = (name, id) => {
      const value = name + ' model: ' + (id || 'Unavailable');
      return value.length > 84 ? value.slice(0, 81) + '…' : value;
    };
    text(1590, modelLine('Winner', card.winner?.model_id), 21, '#8da3c9');
    text(1622, modelLine('Spread', card.preferred_spread?.model_id), 21, '#8da3c9');
    text(1654, modelLine('Total', card.preferred_total?.model_id), 21, '#8da3c9');
    text(1695, 'Release: ' + (payload.source_projection?.release_label || 'Unavailable'), 22, '#8da3c9');
    text(1740, 'Exact YES / NO choices · integer correct / settled', 24, '#c0cde5');
    wrapped(1784, 'Expected return uses saved probabilities, observed asks and supplied fees. Current prices may differ.', 72, 21, '#8da3c9');
    text(1855, 'Full contract alternatives and source evidence are on the board.', 21, '#8da3c9');
    const svg=lines.join('') + '</g></svg>';
    return payload.source_projection?.capture_completed_at===NCAA_REPAIR2_PAGE_STATUS.snapshot.capture_completed_at
      ? globalThis.NCAARepair2Status.decorateCardSvg(svg,NCAA_REPAIR2_PAGE_STATUS) : svg;
  }
  return Object.freeze({label, gameState, evaluationLabel, observedFinal, observedResultHtml, forecastHorizon, mostLikely, bestReturn, contractTermsHtml, positionHtml, returnBoard, returnBoardHtml, gameNetIndex, cardSvg, eventTime, pacificDate, pacificClock});
});

(function(){if(typeof document==='undefined')return;
function install(){
  if(typeof D!=='object'||!D||D.product!=='Spread & Totals'||D.source_projection?.capture_completed_at!==NCAA_REPAIR2_PAGE_STATUS.snapshot.capture_completed_at)return;
  if(document.getElementById('repair2-title'))return;
  const style=document.createElement('style');style.textContent=":root{color-scheme:dark;--ncaa-bg:#091326;--ncaa-panel:#111f37;--ncaa-line:#294261;--ncaa-text:#e4eaf8;--ncaa-muted:#b6c6e2;--ncaa-accent:#5be4c3;--ncaa-warn:#efbd77}\n.ncaa-repair2{font-family:Arial,Helvetica,sans-serif;background:var(--ncaa-panel);color:var(--ncaa-text);border:1px solid var(--ncaa-line);border-radius:20px;padding:clamp(20px,4vw,36px);margin:24px auto;max-width:1120px;box-sizing:border-box;line-height:1.5}\n.ncaa-repair2 *{box-sizing:border-box}.ncaa-repair2 h1,.ncaa-repair2 h2,.ncaa-repair2 h3,.ncaa-repair2 p{margin-top:0}.ncaa-repair2 h1{font-size:clamp(2rem,4vw,3.4rem);line-height:1.1;letter-spacing:-.04em;margin-bottom:18px}.ncaa-repair2 h2{font-size:1.5rem}.ncaa-repair2 h3{font-size:1.05rem;margin-bottom:8px}.ncaa-repair2 p,.ncaa-repair2 li{font-size:1rem}.ncaa-repair2 a{color:var(--ncaa-accent);text-underline-offset:4px}.ncaa-repair2 .eyebrow{font-size:.9rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ncaa-accent);margin-bottom:12px}.ncaa-repair2 .lead{max-width:780px;color:var(--ncaa-muted);font-size:1.125rem}.ncaa-repair2 .notice{border-left:4px solid var(--ncaa-warn);padding:12px 16px;background:#263044;border-radius:0 8px 8px 0;margin:24px 0}.ncaa-repair2 .notice p{margin:0}.ncaa-repair2 .status-grid,.ncaa-repair2 .numbers{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:22px 0}.ncaa-repair2 .status-cell,.ncaa-repair2 .number-cell{padding:18px;border:1px solid var(--ncaa-line);border-radius:12px;background:#0c192c;min-width:0}.ncaa-repair2 .status-cell strong{display:block;margin:8px 0;font-size:1.12rem}.ncaa-repair2 .number-cell strong{display:block;font-size:2rem;line-height:1.15;margin-bottom:7px}.ncaa-repair2 .label{font-size:.875rem;color:var(--ncaa-muted)}.ncaa-repair2 .ok{color:var(--ncaa-accent)}.ncaa-repair2 .blocked{color:var(--ncaa-warn)}.ncaa-repair2 .links{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0}.ncaa-repair2 .link-button{border:1px solid var(--ncaa-line);border-radius:10px;padding:12px 16px;text-decoration:none;display:inline-block;font-size:1rem}.ncaa-repair2 details{border-top:1px solid var(--ncaa-line);padding-top:18px}.ncaa-repair2 summary{cursor:pointer;font-weight:700;font-size:1rem}.ncaa-repair2 dl{display:grid;grid-template-columns:minmax(180px,1fr) 3fr;gap:12px 22px;margin:18px 0 0}.ncaa-repair2 dt{font-weight:700;font-size:.9rem}.ncaa-repair2 dd{margin:0;overflow-wrap:anywhere;font-size:.9rem;color:var(--ncaa-muted)}.ncaa-repair2 .foot{font-size:.9rem;color:var(--ncaa-muted);margin-bottom:0}.repair2-page{margin:0;background:var(--ncaa-bg);color:var(--ncaa-text);font-family:Arial,Helvetica,sans-serif}.repair2-page main{padding:12px 18px 40px}.repair2-page .phone-preview{display:grid;grid-template-columns:minmax(240px,400px) 1fr;gap:32px;align-items:start;max-width:1120px;margin:32px auto}.repair2-page .phone-preview img{width:100%;height:auto;max-width:400px;border-radius:18px}.repair2-page .phone-preview>div{padding:20px 0;line-height:1.6;font-size:1rem}.repair2-page .phone-preview a{color:var(--ncaa-accent)}\n@media(max-width:760px){.ncaa-repair2 .status-grid,.ncaa-repair2 .numbers{grid-template-columns:repeat(2,minmax(0,1fr))}.ncaa-repair2 dl{grid-template-columns:1fr;gap:5px}.ncaa-repair2 dd{margin-bottom:14px}.repair2-page .phone-preview{grid-template-columns:1fr}.repair2-page .phone-preview img{max-width:360px;margin:auto}.repair2-page .phone-preview>div{padding:0}.ncaa-repair2 .links{flex-direction:column}.ncaa-repair2 .link-button{text-align:center}}\n@media(prefers-reduced-motion:reduce){.ncaa-repair2 *{scroll-behavior:auto!important}}\n";document.head.append(style);
  const holder=document.createElement('div');holder.innerHTML="\u003csection class=\"ncaa-repair2\" aria-labelledby=\"repair2-title\">\n\u003cp class=\"eyebrow\">Sports Edge Lab \u00b7 NCAA men and women\u003c/p>\u003ch1 id=\"repair2-title\">Spread &amp; Totals\u003c/h1>\n\u003cp class=\"lead\">Repair2 has passed local engineering checks. Native AWS qualification and installation are blocked by automatic approval review. The next owner research run has not launched.\u003c/p>\n\u003cdiv class=\"status-grid\">\u003cdiv class=\"status-cell\">\u003cspan class=\"label\">REPLACEMENT CODE\u003c/span>\u003cstrong class=\"ok\">Locally verified\u003c/strong>\u003cspan class=\"label\">851 exact-source startup checks passed\u003c/span>\u003c/div>\n\u003cdiv class=\"status-cell\">\u003cspan class=\"label\">NATIVE QUALIFICATION\u003c/span>\u003cstrong class=\"blocked\">Blocked\u003c/strong>\u003cspan class=\"label\">Automatic approval review\u003c/span>\u003c/div>\n\u003cdiv class=\"status-cell\">\u003cspan class=\"label\">REPAIR2 OWNER RUN\u003c/span>\u003cstrong>Not launched\u003c/strong>\u003cspan class=\"label\">0 new owner fits \u00b7 0 forecasts\u003c/span>\u003c/div>\n\u003cdiv class=\"status-cell\">\u003cspan class=\"label\">PUBLIC RELEASE\u003c/span>\u003cstrong>Source prepared\u003c/strong>\u003cspan class=\"label\">No new deployment receipt\u003c/span>\u003c/div>\u003c/div>\n\u003cdiv class=\"notice\">\u003cp>\u003cstrong>Saved source snapshot \u00b7 December 1, 2026, 11:15 a.m. Pacific.\u003c/strong>\u003cbr>Game rows, results and missing inputs remain as captured. This preparation has not refreshed games, availability, market prices or forecasts. Upcoming labels refer to that saved capture.\u003c/p>\u003c/div>\n\u003cdiv class=\"numbers\">\u003cdiv class=\"number-cell\">\u003cstrong>3,990\u003c/strong>\u003cspan class=\"label\">Observed games retained\u003c/span>\u003c/div>\u003cdiv class=\"number-cell\">\u003cstrong>3,274\u003c/strong>\u003cspan class=\"label\">Completed in saved source\u003c/span>\u003c/div>\u003cdiv class=\"number-cell\">\u003cstrong>712\u003c/strong>\u003cspan class=\"label\">Captured Nov 30\u2013Dec 6 games\u003c/span>\u003c/div>\u003cdiv class=\"number-cell\">\u003cstrong>0\u003c/strong>\u003cspan class=\"label\">Qualified current forecasts\u003c/span>\u003c/div>\u003c/div>\n\u003cp>Official full-season and postseason completeness remain unverified. The latest verified R58 owner attempt stopped before the first scientific stage; its partial return and historical work are preserved.\u003c/p>\n\u003cdiv class=\"links\">\u003ca class=\"link-button\" href=\"jmac.html\">Open saved game board\u003c/a>\u003ca class=\"link-button\" href=\"repair2_status_phone.png\" download>Download status card PNG\u003c/a>\u003ca class=\"link-button\" href=\"repair2_status_phone.svg\" download>Download status card SVG\u003c/a>\u003ca class=\"link-button\" href=\"repair2_status.json\" download>Download release evidence\u003c/a>\u003c/div>\n\u003cdetails>\u003csummary>Release identity, cutoff and verification\u003c/summary>\u003cdl>\u003cdt>Prepared replacement\u003c/dt>\u003cdd>B063R58_REPAIR2\u003c/dd>\u003cdt>Canonical executable SHA-256\u003c/dt>\u003cdd>fca9385def3e3e2f0f9df59f655407f07d55a20d00a351754382cf8aa320b0ff\u003c/dd>\u003cdt>Actual saved source cutoff\u003c/dt>\u003cdd>2026-12-01T19:15:30.818881Z\u003c/dd>\u003cdt>Saved all-game data SHA-256\u003c/dt>\u003cdd>8d7f07f02bdae95fd06e7b830607848a1dfa5953cce0595f627ad68723daccc5\u003c/dd>\u003cdt>Engineering component evidence\u003c/dt>\u003cdd>85 final-refit/card checks passed on their recorded candidate source. This evidence is separate from the final executable startup receipt and owner science.\u003c/dd>\u003cdt>Component evidence source SHA-256\u003c/dt>\u003cdd>fca9385def3e3e2f0f9df59f655407f07d55a20d00a351754382cf8aa320b0ff\u003c/dd>\u003cdt>Native installation\u003c/dt>\u003cdd>No verified installation or source-bound native acceptance receipt.\u003c/dd>\u003cdt>Deployment\u003c/dt>\u003cdd>Prepared source only. Last recorded hosted version: 63; the current live release has not been reverified by this update.\u003c/dd>\u003c/dl>\u003c/details>\n\u003cp class=\"foot\" style=\"margin-top:22px\">Men and women retain separate evaluations. Offered Kalshi selections are YES or NO under the observed contract terms. No current positions are generated by this status update.\u003c/p>\u003c/section>";
  const target=document.querySelector('main')||document.body;target.prepend(holder.firstElementChild);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install,{once:true});else install();
})();
