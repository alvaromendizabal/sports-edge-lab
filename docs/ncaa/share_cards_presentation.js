/* Public presentation only. Consumes saved probabilities, quotes and fees;
 * performs no fitting, selection, source retrieval or trade execution. */
(function (root, factory) {
  'use strict';
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.NCAAShareCardPresentation = api;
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
    text(95, 'SPREAD & TOTALS · SHARE CARDS', 25, '#5be4c3', 700);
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
    return lines.join('') + '</g></svg>';
  }
  return Object.freeze({label, gameState, evaluationLabel, observedFinal, observedResultHtml, forecastHorizon, mostLikely, bestReturn, contractTermsHtml, positionHtml, returnBoard, returnBoardHtml, gameNetIndex, cardSvg, eventTime, pacificDate, pacificClock});
});
