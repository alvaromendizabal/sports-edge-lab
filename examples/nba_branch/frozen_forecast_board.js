/* Display saved, selected NBA output. No inference, fitting or provider calls. */
(() => {
  "use strict";
  const b = BOARD.frozen_forecast_board;
  if (!b) return;
  document.getElementById("current-frozen").hidden=false;
  document.getElementById("retained-history").open=false;
  const $ = id => document.getElementById(id);
  const e = value => String(value ?? "").replace(/[&<>"']/g, s => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[s]));
  const number = (value, digits=1) => Number.isFinite(value) ? value.toFixed(digits) : "Unavailable";
  const percent = value => Number.isFinite(value) ? `${(value * 100).toFixed(1)}%` : "Unavailable";
  const clock = value => value ? new Intl.DateTimeFormat("en-US", {timeZone:"America/Los_Angeles", month:"short",day:"numeric",hour:"numeric",minute:"2-digit",timeZoneName:"short"}).format(new Date(value)) : "No saved pregame issue";
  const lane = value => ({CURRENT_FROZEN_EARLY_OUTLOOK:"Frozen early outlook",CURRENT_FROZEN_PREGAME_APPLICATION:"Frozen pregame application",SAVED_AS_ISSUED:"Saved pregame issue",RETROSPECTIVE_REPLAY:"Retrospective replay",SAVED_EARLY_OUTLOOK_NOT_A_FRESH_PREGAME_ISSUE:"Saved outlook; current source qualification unavailable"}[value] || "Forecast unavailable");
  const overlay=BOARD.current_market_overlay;
  const lastObserved=BOARD.last_observed_pregame_market;
  const latestRows=new Map((lastObserved?.rows||[]).map(r=>[`${r.game_id}:${r.forecast_horizon_minutes}`,r]));
  const calendar=BOARD.latest_calendar_observation;
  const latestStatus=new Map((calendar?.rows||[]).map(r=>[r.game_id,r]));
  const statusFor=game=>{const observed=latestStatus.get(game.game_id);return observed?{completed:observed.status==="FINAL",status:observed.status,away_score:observed.away_points,home_score:observed.home_points,clock:observed.source_checked_at_utc}:game;};
  const knownCompleted=b.games.filter(g=>statusFor(g).completed).length;
  const laterSpread=new Map((overlay?.spread_total_rows||[]).map(r=>[`${r.game_id}:${r.horizon_minutes}`,r]));
  const laterWinner=new Map((overlay?.winner_rows||[]).map(r=>[`${r.game_id}:${r.horizon_minutes}`,r]));
  const viewRow=(game,h)=>{
    const original=game.horizons[h];if(!original)return original;
    const row={...original}, market=laterSpread.get(`${game.game_id}:${h}`);
    if(market){row.contracts=market.contracts;row.retained_original_contracts=original.contracts;row.market_overlay_observed_at_utc=overlay.captured_at_utc;
      for(const target of ["spread","total"]){const c=market.contracts.find(c=>c.primary_strike&&((c.variable==="total")===(target==="total")));row[`preferred_${target}`]=c?{contract_id:c.contract_id,side:c.most_probable_side,probability:c.chosen_side_probability}:null;}}
    row.winner_contracts=laterWinner.get(`${game.game_id}:${h}`)?.contracts||[];
    const latest=latestRows.get(`${game.game_id}:${h}`);
    if(latest){row.last_observed_market_lane=true;row.last_observed_market_notes=latest.missing_inputs||[];
      if(latest.spread_total_observed){row.retained_earlier_market_contracts=row.contracts;row.contracts=latest.contracts;
        for(const target of ["spread","total"]){const c=latest.contracts.find(c=>c.primary_strike&&((c.variable==="total")===(target==="total")));row[`preferred_${target}`]=c&&Number.isFinite(c.p_yes)?{contract_id:c.contract_id,side:c.most_probable_side,probability:c.chosen_side_probability}:null;}}
      if(latest.winner_observed)row.winner_contracts=latest.winner_contracts;
    }
    return row;
  };
  const primary = game => {
    const requested = $("frozen-horizon").value;
    if (requested !== "primary") return [requested, viewRow(game,requested), "Declared horizon"];
    for (const key of ["60", "120"]) {
      const row=viewRow(game,key);
      if(row && ["win_probability","expected_away_minus_home_margin","expected_total"].every(field => Number.isFinite(row[field]))) return [key,row,key === "60" ? "Primary T−60" : "T−120 fallback: T−60 unavailable"];
    }
    return ["60",game.horizons["60"],"Primary forecast unavailable"];
  };
  const contract = (row,target) => {const p=row?.[`preferred_${target}`];return p ? row.contracts.find(c=>c.contract_id===p.contract_id) : null;};
  const observationPrice = c => {
    if(!c) return "No authenticated contract observation";
    const prices=c.observed_prices||c;
    if((c.quote_issues||prices.quote_issues||[]).length)return `Invalid or crossed price withheld · observed ${clock(c.observed_at_utc)}`;
    const side=c.most_probable_side?.toLowerCase();
    const ask=side ? prices[`${side}_ask`] : null;
    return Number.isFinite(ask) ? `Observed ${c.most_probable_side} ask ${(ask*100).toFixed(0)}¢ · ${clock(c.observed_at_utc)}` : `Executable side price unavailable · observed ${clock(c.observed_at_utc)}`;
  };
  const compactProp = c => {
    const sign={gt:">",ge:"≥",lt:"<",le:"≤"}[c.operator]||c.operator;
    return `${c.variable === "total" ? "Combined points" : c.variable === "away_margin" ? "Away margin" : "Home margin"} ${sign} ${c.strike}`;
  };
  const sideBlock = (row,target) => {
    const c=contract(row,target), title=target === "spread" ? "Preferred spread" : "Preferred total";
    if(!c) return `<div class="frozen-side"><span class="frozen-label">${title}</span><strong>Contract unavailable</strong><p>${row?.last_observed_market_notes?.length?"An observed strike needs its matching saved probability distribution. All observed alternatives remain below.":"No eligible observed proposition for this game and forecast. The point forecast stays visible."}</p></div>`;
    return `<div class="frozen-side"><span class="frozen-label">${title}</span><strong class="frozen-choice">${e(c.most_probable_side)} · ${percent(c.chosen_side_probability)}</strong><p>${e(c.proposition)}</p><p class="frozen-clock">${e(observationPrice(c))}</p><p class="frozen-clock">${c.best_net_return_side ? `Best return side: ${e(c.best_net_return_side)}` : "Best return after fees: unavailable"}. ${e(compactProp(c))}.</p></div>`;
  };
  const winnerBlock = row => {
    const c=(row.winner_contracts||[]).find(c=>c.primary_contract);
    if(!c)return `<div class="frozen-winner-position"><span class="frozen-label">Kalshi winner position</span><strong>Contract unavailable</strong><p>The model winner probability remains visible above.</p></div>`;
    return `<div class="frozen-winner-position"><span class="frozen-label">Kalshi winner position</span><strong class="frozen-choice">${e(c.most_probable_side)} · ${percent(c.chosen_side_probability)}</strong><p>${e(c.proposition)}</p><p class="frozen-clock">${e(observationPrice(c))}. Best return after fees: unavailable.</p><details><summary>Both offered winner propositions and exact terms</summary>${row.winner_contracts.map(w=>`<div><p><strong>${e(w.most_probable_side)} · ${percent(w.chosen_side_probability)}</strong> · ${e(w.proposition)}</p><p>YES ${percent(w.p_yes)} / NO ${percent(w.p_no)}. ${e(observationPrice(w))}. Source: ${e(w.source)} · ${e(w.contract_id)}.</p><p>Full game; overtime included. Status ${e(w.settlement_status)}. Named-team proposition; no invented numeric strike.</p><p>${e(w.postponement_rule)}</p><a href="${e(w.terms_url)}">Exact Kalshi contract terms</a></div>`).join("")}</details></div>`;
  };
  const modelDetail = row => Object.entries(row?.models||{}).map(([target,m])=>`<li>${e(target.replaceAll("_"," "))}: ${e(m.family)} · ${e(m.role)} · ${e(m.model_identity)}</li>`).join("");
  const card = game => {
    const [h,row,choice]=primary(game), r=row||{}, m=r.expected_away_minus_home_margin;
    const margin=Number.isFinite(m) ? `${m>=0?"+":""}${number(m)} away − home` : "Unavailable";
    const favorite=Number.isFinite(m) ? `${e(r.favorite||"Equal expected scores")}${m!==0?` by ${number(Math.abs(m))}`:""}` : "Named favorite unavailable";
    const missing=(r.missing_inputs||[]).map(x=>e(x.replaceAll("_"," ").toLowerCase())).join(" · ");
    const image=(BOARD.frozen_phone_graphics?.images||[]).find(i=>i.game_id===game.game_id);
    const status=statusFor(game), result=(status.completed?`Final ${status.away_score}–${status.home_score}`:status.status)+(status.clock?` · observed ${clock(status.clock)}`:" · at input cutoff");
    return `<article class="frozen-game" data-frozen-game-id="${e(game.game_id)}"><header><span>${e(clock(game.tip_at_utc))}</span><span>${e(result)}</span></header><h3>${e(game.away)} <span>at</span> ${e(game.home)}</h3><div class="frozen-lane">${e(lane(r.evidence_lane))} · ${e(choice)}</div><div class="frozen-points"><div><span class="frozen-label">Predicted winner</span><strong>${e(r.predicted_winner||"Unavailable")}</strong><b>${percent(r.win_probability)}</b></div><div><span class="frozen-label">Expected margin</span><strong>${favorite}</strong><small>${e(margin)}</small></div><div><span class="frozen-label">Expected total</span><strong>${number(r.expected_total)}</strong><small>Combined full-game points</small></div></div>${r.last_observed_market_lane?`<p class="frozen-gap"><strong>Last observed pregame market</strong> · paired with this saved outlook. Quote time is separate from the original forecast issue; no new near-tip forecast is claimed.</p>`:""}${winnerBlock(r)}<div class="frozen-sides">${sideBlock(r,"spread")}${sideBlock(r,"total")}</div><p class="frozen-clock">Forecast issue: ${e(clock(r.forecast_issued_at_utc))}. Source inputs: ${e(clock(game.source_as_of_at_utc))}. <a href="${e(game.source_url)}">NBA official date source</a>. Nominal T−${e(h)} does not assert the actual issue horizon.</p>${missing?`<p class="frozen-gap">Original forecast input gap: ${missing}</p>`:""}<details class="frozen-alternatives" data-frozen-contract-game="${e(game.game_id)}"><summary>All ${r.contracts?.length||0} observed alternatives and model identities</summary><div class="frozen-alternative-content"></div><ul class="frozen-model-list">${modelDetail(r)}</ul><p class="frozen-clock">Saved calibration: ${e(r.probability_calibration_claim||"Unqualified")}. Original issue: ${e(r.historical_original_issue_qualification||"Not established")}. Previously inspected test results remain exposed.</p></details>${image?`<a class="frozen-download" href="${e(image.path)}" download>Save this iPhone card</a>`:""}</article>`;
  };
  const alternatives = (game, row) => (row.contracts||[]).map(c=>`<article class="frozen-alternative"><h4>${e(c.proposition)}</h4><p>Source: ${e(c.source)} · Contract ${e(c.contract_id)}</p><p><strong>${c.most_probable_side?`${e(c.most_probable_side)} · ${percent(c.chosen_side_probability)}`:"Side unavailable"}</strong> · YES ${percent(c.p_yes)} / NO ${percent(c.p_no)}${c.primary_strike?" · Preregistered primary strike":""}</p><p>${e(observationPrice(c))}. Observed prices are dated snapshots; current execution and fees remain unverified.</p><p>Settlement: ${e(c.settlement?.status||"Unavailable")}. Period: ${e(c.period)}. Overtime: ${c.overtime_included?"included":"not established"}. Operator ${e(c.operator)} at strike ${e(c.strike)}. Exact equality follows this operator; no half credit.</p><details><summary>Postponement and void terms</summary><p>${e(c.postponement_rule||"Terms unavailable")}</p><p>${e(c.void_rule||"")}</p></details></article>`).join("") || `<p>No eligible contract observations. Missing markets remain visible and are excluded from side accuracy denominators.</p>`;
  const rankBoard = (games,target) => {
    const rankingCutoff=new Date(lastObserved?.captured_at_utc||overlay?.captured_at_utc||b.projected_at_utc);
    const rows=games.filter(game=>!statusFor(game).completed&&new Date(game.tip_at_utc)>rankingCutoff).map(game=>({game,c:contract(primary(game)[1],target)})).filter(r=>r.c&&Number.isFinite(r.c.chosen_side_probability)).sort((a,b)=>b.c.chosen_side_probability-a.c.chosen_side_probability||a.game.tip_at_utc.localeCompare(b.game.tip_at_utc)||a.game.game_id.localeCompare(b.game.game_id));
    return rows.length?`<ol class="frozen-ranks">${rows.map(({game,c})=>`<li><strong>${e(game.away)} at ${e(game.home)}</strong><span>${e(c.most_probable_side)} · ${percent(c.chosen_side_probability)} · ${e(compactProp(c))}</span><small>${e(c.proposition)}</small></li>`).join("")}</ol>`:`<p>No eligible ${target} contracts in this view. Every game remains in the forecast board.</p>`;
  };
  const sideLedger = games => {
    const rows=["spread","total"].map(target=>{
      const counts={target,primary:0,settled:0,correct:0,pending:0,void:0,other:0,missing:0};
      for(const game of games){const c=contract(primary(game)[1],target);if(!c){counts.missing++;continue;}counts.primary++;const s=c.settlement||{},status=s.status;
        if(status==="SETTLED"&&[0,1,false,true].includes(s.yes_outcome)&&["YES","NO"].includes(c.most_probable_side)){counts.settled++;counts.correct+=Number(c.most_probable_side==="YES"?s.yes_outcome:!s.yes_outcome);}
        else if(status==="PENDING")counts.pending++;else if(["VOID","CANCELED","CANCELLED"].includes(status))counts.void++;else counts.other++;
      }return counts;
    });
    return `<table><caption>Spread and total settlement ledger · selected view, ${games.length} games</caption><thead><tr><th>Target</th><th>Primary contract</th><th>Correct / settled</th><th>Pending</th><th>Void / canceled</th><th>Other unavailable settlement</th><th>No qualified contract</th></tr></thead><tbody>${rows.map(c=>`<tr><td>${c.target==="spread"?"Spread":"Total"}</td><td>${c.primary} / ${games.length}</td><td>${c.correct} / ${c.settled}${c.settled?` · ${percent(c.correct/c.settled)}`:" · accuracy unavailable"}</td><td>${c.pending}</td><td>${c.void}</td><td>${c.other}</td><td>${c.missing}</td></tr>`).join("")}</tbody></table><p>These are the saved contract resolution states. Pending, void, canceled and unavailable rows remain separate from normal binary settlements. The full game denominator remains visible; current point forecasts do not establish historical side coverage.</p>`;
  };
  const render = () => {
    const scope=$("frozen-window").value, q=$("frozen-search").value.trim().toLowerCase(), date=$("frozen-date").value;
    const rows=b.games.filter(g=>(scope==="all"||scope==="completed"&&statusFor(g).completed||scope==="completed-at-cutoff"&&g.completed||scope==="week"&&g.in_current_week||scope==="week-uncompleted"&&g.in_current_week&&!statusFor(g).completed)&&(!q||[g.away,g.home,g.pacific_date].join(" ").toLowerCase().includes(q))&&(!date||g.pacific_date===date)).sort((a,b)=>a.tip_at_utc.localeCompare(b.tip_at_utc)||a.game_id.localeCompare(b.game_id));
    $("frozen-count").textContent=`${rows.length} visible games · observed season manifest ${b.declared_games} · ${knownCompleted} known finals${calendar?` (${b.completed_games} at original model-input cutoff)`:" at the source cutoff"}`;
    $("frozen-games").innerHTML=rows.map(card).join("")||`<p>No games match these display filters. The full manifest remains retained.</p>`;
    $("frozen-spread-ranks").innerHTML=rankBoard(rows,"spread");$("frozen-total-ranks").innerHTML=rankBoard(rows,"total");
    $("frozen-side-ledger").innerHTML=sideLedger(rows);
    document.querySelectorAll(".frozen-alternatives").forEach(detail=>detail.addEventListener("toggle",()=>{if(!detail.open||detail.dataset.loaded)return;const g=b.games.find(g=>g.game_id===detail.dataset.frozenContractGame);detail.querySelector(".frozen-alternative-content").innerHTML=alternatives(g,primary(g)[1]||{});detail.dataset.loaded="true";}));
  };
  const week=b.games.filter(g=>g.in_current_week), pointGames=week.filter(g=>["60","120"].some(h=>{const r=g.horizons[h];return r&&["win_probability","expected_away_minus_home_margin","expected_total"].every(k=>Number.isFinite(r[k]));}));
  $("current-frozen-title").textContent=`${b.week_start_pacific}–${b.week_end_pacific} · NBA forecasts`;
  const currentIds=new Set(week.map(g=>g.game_id));
  const latestSpreadGames=lastObserved?lastObserved.week_spread_total_games_observed:(BOARD.public_evidence_status?.weekly_observed_spread_total_market_games ?? new Set((overlay?.spread_total_rows||[]).filter(r=>currentIds.has(r.game_id)).map(r=>r.game_id)).size);
  const latestWinnerGames=lastObserved?lastObserved.week_winner_games_observed:new Set((overlay?.winner_rows||[]).filter(r=>currentIds.has(r.game_id)).map(r=>r.game_id)).size;
  $("frozen-summary").textContent=`${pointGames.length} of ${week.length} week games have selected winner, margin and total values. Source inputs ${clock(b.source_as_of_at_utc)}; saved projection ${clock(b.projected_at_utc)}. Each game preserves its original issue or replay qualification.`+(overlay?` Observed Kalshi terms cover ${latestSpreadGames}/${week.length} spread and total games, and ${latestWinnerGames}/${week.length} winner games. Winner quotes ${clock(lastObserved?.captured_at_utc||overlay.captured_at_utc)} use the saved model probabilities; quote capture and model application clocks remain separate.`:"");
  $("frozen-source-gaps").textContent=calendar?`Later official NBA date observations ${clock(calendar.observed_at_utc)} matched ${calendar.rows.length} game identities. The bound original census plus ${calendar.newly_observed_finals.length} additional final gives ${knownCompleted} known completed games. Other dates retain their original status cutoff; this is not a new full-season calendar refresh. Player-availability completeness and new near-tip forecast input application remain unestablished by source-only captures.`:(overlay?.schedule_observation?.diagnostics?.source_current_season_object_missing?`Latest schedule lookup ${clock(overlay.schedule_observation.observed_at_utc)} returned no bound 2026–27 season object. Game statuses and the ${b.completed_games}-completed census retain their original model-input cutoff. Availability completeness and new near-tip forecast input application are not established by this source-only market capture.`:"");
  if(b.full_completed_census_qualified){$("frozen-source-gaps").textContent=`The completed-game census is verified through ${clock(b.source_as_of_at_utc)}: ${b.completed_games} finals within ${b.declared_games.toLocaleString()} observed manifest games. This week has ${week.filter(g=>g.completed).length} completed and ${week.filter(g=>!g.completed).length} future games. Full future and postseason schedule completeness, player-availability completeness and historical last-pregame market coverage remain unverified.`;}
  if(lastObserved?.schedule_observation?.diagnostics?.source_current_season_object_missing){
    $("frozen-source-gaps").textContent+=` The official schedule check at ${clock(lastObserved.schedule_observation.observed_at_utc)} returned no bound 2026–27 season object; it does not replace the retained census or the earlier verified game statuses.`;
  }
  $("frozen-date").innerHTML=`<option value="">All dates</option>`+[...new Set(week.map(g=>g.pacific_date))].sort().map(d=>`<option value="${d}">${d}</option>`).join("");
  $("frozen-horizon").innerHTML=`<option value="primary">Primary T−60; T−120 fallback</option>`+b.horizons_minutes.map(h=>`<option value="${h}">Nominal T−${h} minutes</option>`).join("");
  ["frozen-window","frozen-horizon","frozen-date"].forEach(id=>$(id).addEventListener("change",render));$("frozen-search").addEventListener("input",render);
  const metrics=[...(BOARD.latest_observed_performance||[]).filter(m=>m.horizon_minutes===60).map(m=>({...m,later_results:true})),...(b.performance||[]).filter(m=>m.horizon_minutes===60)];
  $("frozen-performance").innerHTML=`<table><caption>T−60 saved winner performance, with point errors on the same completed manifest</caption><thead><tr><th>Evidence</th><th>Correct / settled</th><th>Accuracy</th><th>Coverage</th><th>Brier / log loss</th><th>Margin / total MAE</th></tr></thead><tbody>${metrics.map(m=>`<tr><td>${m.later_results?"Later official results · ":"Original cutoff · "}${m.lane==="SAVED_AS_ISSUED_ONLY"?"Saved as issued only":"Locked forecasts, including replay"}</td><td>${m.correct} / ${m.settled}</td><td>${percent(m.accuracy)}${m.accuracy_uncertainty?`<small>95% ${m.later_results?"Pacific-date slate":"saved slate"} interval ${percent(m.accuracy_uncertainty.lower_95)}–${percent(m.accuracy_uncertainty.upper_95)}</small>`:""}</td><td>${m.settled} / ${m.expected_completed_games}</td><td>${number(m.brier,4)} / ${number(m.log_loss,4)}</td><td>${number(m.margin?.mae)} / ${number(m.total?.mae)}</td></tr>`).join("")}</tbody></table><p>Winner accuracy is separate from spread and total side accuracy. Price-based net returns require qualified fees and execution prices. The 70% research target is not an achieved claim. Previously inspected test results remain exposed; this publication does not choose a model.</p>`;
  const evidence=BOARD.public_evidence_status;
  if(evidence){
    const w=evidence.winner, pct2=value=>Number.isFinite(value)?`${(value*100).toFixed(2)}%`:"Unavailable";
    const v2=evidence.schema==="public.nba.evidence_status.v2";
    const sideEvidence=target=>{const m=evidence[target],name=target==="spread"?"Spread":"Total";return `<article class="evidence-target"><h4>${name} · exact Kalshi side</h4><strong class="evidence-value${m.settled?"":" unavailable"}">${pct2(m.accuracy)}</strong><p><strong>${m.settled?`${m.correct} / ${m.settled} correct`:`${m.settled} verified settlements`}</strong>${v2?" · saved research replay":""}</p><small>${v2?`Coverage ${m.settled} / ${m.full_completed_game_denominator} completed games; ${m.missing_completed_games} ungraded. One preregistered T−60 primary per game. ${m.settled?`95% slate interval ${pct2(m.accuracy_uncertainty?.lower_95)}–${pct2(m.accuracy_uncertainty?.upper_95)}; this small subset does not establish all-game accuracy.`:"Accuracy remains unavailable."}`:`${m.pending_distinct_contracts} distinct observed contracts remain pending in the saved quote layer.`}</small></article>`;};
    $("current-evidence").innerHTML=`<h3 id="current-evidence-title">Winner, spread &amp; total accuracy</h3><p class="evidence-clock">Saved 2026–27 evidence · T−60 nominal forecast horizon · results observed ${e(clock(evidence.results_observed_at_utc))}</p><div class="evidence-targets"><article class="evidence-target"><h4>Winner</h4><strong class="evidence-value">${pct2(w.accuracy)}</strong><p><strong>${w.correct} / ${w.settled} correct</strong> · dated retrospective replay</p><small>95% slate interval ${pct2(w.lower_95)}–${pct2(w.upper_95)}. As-issued settled coverage: ${w.as_issued_settled} / ${w.as_issued_expected_completed}.</small></article>${sideEvidence("spread")}${sideEvidence("total")}</div><div class="evidence-coverage"><p><strong>${evidence.known_completed_games} known finals / ${evidence.manifest_games.toLocaleString()} observed manifest games.</strong> All ${evidence.known_completed_games} known finals have saved winner replay scores. ${v2?`The completed-game census is verified at the source cutoff. The remaining ${evidence.other_manifest_rows_with_retained_status} rows retain their statuses; full future and postseason schedule completeness remains unverified.`:`The remaining ${evidence.other_manifest_rows_with_retained_status} rows retain dated statuses; the current complete schedule and completed-game census remain unverified.`}</p><p><strong>${evidence.saved_weekly_forecasts} saved weekly forecasts · ${evidence.saved_phone_cards} phone cards.</strong> ${v2?`${evidence.week_completed_games} completed and ${evidence.week_future_games} future games. `:""}Dated Kalshi coverage: winner ${evidence.weekly_observed_winner_market_games}/${evidence.saved_weekly_forecasts}; spread and total ${evidence.weekly_observed_spread_total_market_games}/${evidence.saved_weekly_forecasts}. ${v2?`Winner quotes ${e(clock(evidence.winner_quote_observed_at_utc))}; spread/total quotes ${e(clock(evidence.spread_total_quote_observed_at_utc))}.`:`Quotes observed ${e(clock(evidence.last_quote_observed_at_utc))}.`} These observations do not establish historical near-tip coverage.</p><p>Point errors below measure margin and total prediction error, not side accuracy. Kalshi selections are YES or NO; pending, void and unavailable outcomes receive no half credit. The 70% research target remains unmet by verified results.</p></div>`;
  }
  const run=BOARD.current_owner_execution, checkpoint=BOARD.current_forecast_checkpoint, forecastRelease=checkpoint?.release||run?.release;
  if(run){const c=run.fit_counts,t=run.current_application_tasks;$("current-run-summary").innerHTML=`<strong>${e(run.release)} · verified partial, resumable.</strong> ${c.new_estimator_fits} new estimators, ${c.new_calibration_fits} calibrations and ${c.new_residual_distribution_fits} residual fits; ${c.reused_estimator_fits}/${c.reused_calibration_fits}/${c.reused_residual_distribution_fits} reused, respectively. ${t.completed}/${t.planned} current application tasks durably completed; ${run.failure_count} recorded failures across the campaign. Return verified ${e(clock(run.return_verified_at_utc))}.`;
    $("release-badge").textContent=`${run.release} · Verified partial`;document.querySelector(".notice > .wrap").textContent=run.summary||`${run.release} preserved new work and a verified resumable return. Research remains incomplete.`;
  }
  if(checkpoint){$("current-run-summary").innerHTML=`<strong>${e(checkpoint.release)} · recovered saved forecast application.</strong> Frozen selections were reused on ${checkpoint.unique_games.toLocaleString()} games with ${checkpoint.new_prediction_values.toLocaleString()} saved model-recipe prediction values and ${checkpoint.new_feature_banks} new feature banks. This application made ${checkpoint.new_estimator_fits} new estimator fits, ${checkpoint.new_calibration_fits} calibrations and ${checkpoint.new_residual_distribution_fits} residual fits. Full R11 campaign fit accounting remains incomplete. Inputs ${e(clock(checkpoint.source_as_of_at_utc))}; application completed ${e(clock(checkpoint.application_finished_at_utc))}.<details><summary>Earlier verified physical return and fit accounting</summary>${$("current-run-summary").innerHTML}</details>`;}
  const recovery=BOARD.latest_execution_observation;
  if(recovery){
    $("current-run-summary").innerHTML+=`<p><strong>${e(recovery.latest_execution_release)} · ${e(recovery.latest_execution_status.replaceAll("_"," ").toLowerCase())}.</strong> ${e(recovery.summary)} Latest observation ${e(clock(recovery.observed_at_utc))}. ${checkpoint?`${e(checkpoint.last_verified_reconstructable_return_release)} remains the last verified reconstructable return; the active forecasts come from the separately verified ${e(checkpoint.release)} checkpoint.`:"R8 remains the verified return behind these saved forecasts."}</p>`;
    const ready=recovery.next_release_status==="PREPARED_AND_VERIFIED_USER_LAUNCH_READY";
    $("release-badge").textContent=ready?`${recovery.next_release} · Ready for user launch`:`${recovery.next_release} · ${recovery.next_release_status_label||"Qualification pending"}`;
    if(ready){$("current-run-summary").innerHTML+=`<p><strong>${e(recovery.next_release)} · preparation verified.</strong> Native delivery verified ${e(clock(recovery.next_release_verification.verified_at_utc))}. ${recovery.next_release_verification.native_engineering_tests_passed?`${recovery.next_release_verification.preparation_phases_passed}/${recovery.next_release_verification.preparation_phases_total} preparation phases and ${recovery.next_release_verification.native_engineering_tests_passed} native engineering tests passed. The reconstructable package is preparation evidence; the active forecasts remain ${e(forecastRelease)}. `:""}Preparation launched zero main research runs and establishes no new model result. The owner launches the main run; it resolves the newest durable checkpoint at that time.</p>`;}
    else if(recovery.next_release_verification){$("current-run-summary").innerHTML+=`<p><strong>${e(recovery.next_release)} · local repair verified.</strong> Bounded parallel input preparation, timely worker-progress reporting and preservation of completed work passed ${recovery.next_release_verification.local_combined_regression_tests_passed || recovery.next_release_verification.local_runtime_regression_tests_passed} local engineering checks, including ${recovery.next_release_verification.local_runtime_regression_tests_passed} runtime checks. Native qualification is ${recovery.next_release_verification.native_qualification_status==="IN_PROGRESS"?"in progress":"awaiting connection"}; the main research run has not been launched by this publication. New winner, spread and total model results remain pending.</p>`;}
    document.querySelector(".notice > .wrap").textContent=recovery.summary;
  }
  $("source-clock").textContent=`Current model inputs ${clock(b.source_as_of_at_utc)}`;
  $("calendar-clock").textContent=calendar?`${knownCompleted} known finals · official date check ${clock(calendar.observed_at_utc)} · original cutoff ${b.completed_games}`:`${b.completed_games} completed / ${b.declared_games} season games at the model-input cutoff`;
  const quoteClocks=b.games.flatMap(g=>Object.values(g.horizons).flatMap(r=>(r.contracts||[]).map(c=>c.observed_at_utc))).filter(Boolean).sort();
  $("market-clock").textContent=overlay?`Winner quotes ${clock(lastObserved?.captured_at_utc||overlay.captured_at_utc)} · ${latestWinnerGames}/${week.length} games; spread/total ${latestSpreadGames}/${week.length}, separate dated observations`:(quoteClocks.length?`Latest retained Kalshi observation ${clock(quoteClocks.at(-1))}`:"Kalshi observation unavailable");
  $("publication-state").textContent=`Saved projection ${clock(b.projected_at_utc)}. ${evidence?.publication_status==="LOCAL_UPDATE_PREPARED_NOT_YET_PUBLISHED"?"Status update prepared locally; public deployment pending.":"Public deployment is recorded separately."} Website publication makes no model fit or new forecast issue.`;
  $("live-board-status").textContent=window.location.hostname === "sports-edge-lab-nba.alv-mendizabal.chatgpt.site"?`Live public board · ${forecastRelease||"saved NBA projection"}. Source and forecast times above are separate from deployment.`:`Public board preview · ${forecastRelease||"saved NBA projection"}. Hosting publication is recorded separately.`;
  const weekDate=value=>new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",month:"long",day:"numeric"}).format(new Date(value+"T12:00:00Z"));
  $("hero-week").textContent=`${weekDate(b.week_start_pacific)}–${weekDate(b.week_end_pacific)}, 2026`;
  $("footer-clock").textContent=`${forecastRelease||"Saved NBA projection"} · Model inputs ${clock(b.source_as_of_at_utc)} · Projection ${clock(b.projected_at_utc)}`;
  const graphic=BOARD.frozen_phone_graphics;
  if(graphic){$("frozen-graphics").innerHTML=`<a href="${e(graphic.gallery_path)}">Open all ${graphic.games} iPhone game cards</a>${graphic.archive_path?` · <a href="${e(graphic.archive_path)}" download>Download all ${graphic.games} PNGs</a>`:""} · source and forecast clocks are printed on every card`;const a=document.querySelector('nav a[href*="/graphics/index.html"]');if(a)a.href=graphic.gallery_path;}
  document.querySelector('nav a[href="#current-week"]')?.setAttribute("href","#current-frozen");
  document.querySelector('nav a[href="#latest-incident"]')?.setAttribute("href","#current-frozen");
  document.querySelector('nav a[href="#contracts"]')?.setAttribute("href","#frozen-spread-ranks");
  document.querySelector('nav a[href="#research"]')?.setAttribute("href","#frozen-performance");
  document.querySelector('footer a[href="#slate"]')?.setAttribute("href","#current-frozen");
  document.querySelectorAll('nav a[href^="#"]').forEach(a=>a.addEventListener("click",()=>{const target=document.querySelector(a.getAttribute("href"));if(target?.closest("#retained-history"))$("retained-history").open=true;}));
  $("current-week-title").textContent="Earlier schedule-only snapshot · before restored forecasts";
  $("latest-incident-title").textContent="Earlier R6 interruption during market preparation";
  render();
})();
