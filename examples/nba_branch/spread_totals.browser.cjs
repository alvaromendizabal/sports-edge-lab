/* Hosted offline browser checks for the public, dated NBA projection. */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_DIR || "playwright");

(async () => {
  const root = path.resolve(__dirname, "../..");
  const board = JSON.parse(fs.readFileSync(path.join(root, "tracks/nba/current/board.json"), "utf8"));
  const output = path.resolve(process.env.NBA_MONITOR_SCREENSHOTS || "nba-spread-totals-browser-artifacts");
  fs.mkdirSync(output, { recursive: true });
  const url = pathToFileURL(path.join(root, "docs/nba/spread-totals/index.html")).href;
  const week = board.games.filter(game => game.in_week);
  const upcoming = week.filter(game => !(game.calendar_observation || game).completed);
  const observations = board.observed_contracts || [];
  const quoteGame = upcoming.find(game => observations.some(row => row.game_id === game.game_id));
  assert.ok(quoteGame, "A current public observation is required for the contract-card regression");
  const quotes = observations.filter(row => row.game_id === quoteGame.game_id);
  const browser = await chromium.launch({ headless: true, ...(process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE ? { executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE } : {}) });
  const checks = [];
  const errors = [];
  let remoteRequests = 0;
  try {
    const context = await browser.newContext({ viewport: { width: 1366, height: 1000 }, reducedMotion: "reduce" });
    await context.route(/^https?:\/\//, async route => { remoteRequests += 1; await route.abort(); });
    const page = await context.newPage();
    page.on("pageerror", error => errors.push(error.message));
    await page.goto(url);
    await page.waitForSelector("#current-frozen:not([hidden])");
    const frozen = board.frozen_forecast_board;
    if (frozen) {
      const currentGames = frozen.games.filter(game => game.in_current_week);
      assert.equal(await page.locator("[data-frozen-game-id]").count(), currentGames.length);
      assert.equal(await page.locator("#retained-history").getAttribute("open"), null);
      if(board.current_market_overlay){
        const later=board.current_market_overlay,currentIds=new Set(currentGames.map(g=>g.game_id));
        const winnerGames=new Set(later.winner_rows.filter(r=>currentIds.has(r.game_id)&&r.horizon_minutes===60).map(r=>r.game_id));
        assert.equal(await page.locator(".frozen-winner-position .frozen-choice").count(),winnerGames.size);
        assert.match(await page.locator("#frozen-source-gaps").innerText(),frozen.full_completed_census_qualified?/completed-game census is verified/:board.latest_calendar_observation?/Later official NBA date observations/:/no bound 2026–27 season object/);
        assert.match(await page.locator("#calendar-clock").innerText(),new RegExp(String(frozen.completed_games)));
        const baseMarket=currentGames.find(g=>g.horizons["60"]?.contracts.some(c=>c.primary_strike&&c.variable!=="total"));
        const currentQuote=later.spread_total_rows.find(r=>currentIds.has(r.game_id)&&r.horizon_minutes===60)||{game_id:baseMarket.game_id,contracts:baseMarket.horizons["60"].contracts};
        const card=page.locator(`[data-frozen-game-id="${currentQuote.game_id}"]`);
        const primary=currentQuote.contracts.find(c=>c.primary_strike&&c.variable!=="total");
        assert.ok((await card.locator(".frozen-sides").innerText()).includes(primary.proposition));
        assert.ok((await card.locator(".frozen-sides").innerText()).includes((primary.chosen_side_probability*100).toFixed(1)+"%"));
        assert.ok((await card.locator(".frozen-winner-position").innerText()).includes("Kalshi winner position"));
        const details=card.locator(".frozen-alternatives");await details.locator(":scope > summary").click();
        await page.waitForFunction(id => document.querySelector(`[data-frozen-contract-game="${id}"]`).dataset.loaded === "true", currentQuote.game_id);
        assert.equal(await details.locator(".frozen-alternative").count(),currentQuote.contracts.length);
        checks.push("fresh_source_capture_preserves_frozen_points_exact_winner_position_and_calendar_gap");
      }
      if(board.last_observed_pregame_market){
        const fresh=board.last_observed_pregame_market;
        const record=fresh.rows.find(r=>r.forecast_horizon_minutes===60&&r.contracts.length);
        const card=page.locator(`[data-frozen-game-id="${record.game_id}"]`);
        assert.match(await card.innerText(),/Last observed pregame market/);
        assert.match(await card.innerText(),/no new near-tip forecast is claimed/);
        const primary=record.contracts.find(c=>c.primary_strike&&c.variable!=="total");
        assert.equal(primary.horizon_minutes,null);
        assert.equal(primary.quote_nominal_horizon_minutes,null);
        assert.ok(primary.actual_quote_minutes_to_tip>0);
        assert.ok((await card.innerText()).includes(primary.proposition));
        const quoteClock=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",timeZoneName:"short"}).format(new Date(primary.observed_at_utc));
        assert.ok((await card.innerText()).includes(quoteClock));
        assert.match(await page.locator("#current-run-summary").innerText(),/R11.*progress monitor.*no new out-of-memory event/s);
        checks.push("last_observed_quote_clock_is_distinct_from_frozen_forecast_horizon_and_recovery_status");
      }
      for (const game of currentGames) {
        const row = ["60", "120"].map(h => game.horizons[h]).find(row => row && ["win_probability", "expected_away_minus_home_margin", "expected_total"].every(key => Number.isFinite(row[key])));
        if (!row) continue;
        const card = page.locator(`[data-frozen-game-id="${game.game_id}"]`);
        assert.match(await card.locator(".frozen-points").innerText(), new RegExp(row.predicted_winner.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")));
        assert.ok((await card.locator(".frozen-points").innerText()).includes((row.win_probability * 100).toFixed(1) + "%"));
        assert.ok((await card.locator(".frozen-points").innerText()).includes(row.expected_total.toFixed(1)));
      }
      const marketGame = currentGames.find(game => game.horizons["60"]?.contracts.length);
      if (marketGame) {
        const detail = page.locator(`[data-frozen-contract-game="${marketGame.game_id}"]`);
        if(await detail.getAttribute("open")===null)await detail.locator(":scope > summary").click();
        await page.waitForFunction(id => document.querySelector(`[data-frozen-contract-game="${id}"]`).dataset.loaded === "true", marketGame.game_id);
        assert.equal(await detail.locator(".frozen-alternative").count(), marketGame.horizons["60"].contracts.length);
        assert.equal(await detail.locator(".frozen-alternative h4").first().innerText(), marketGame.horizons["60"].contracts[0].proposition);
      }
      await page.selectOption("#frozen-window", "completed");
      assert.equal(await page.locator("[data-frozen-game-id]").count(), frozen.completed_games+(board.latest_calendar_observation?.newly_observed_finals.length||0));
      await page.selectOption("#frozen-window", "completed-at-cutoff");
      assert.equal(await page.locator("[data-frozen-game-id]").count(), frozen.completed_games);
      await page.selectOption("#frozen-window", "all");
      assert.equal(await page.locator("[data-frozen-game-id]").count(), frozen.declared_games);
      await page.selectOption("#frozen-window", "week");
      await page.selectOption("#frozen-horizon", "120");
      assert.equal(await page.locator("[data-frozen-game-id]").count(), currentGames.length);
      await page.selectOption("#frozen-horizon", "primary");
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
      await page.locator("#current-frozen").scrollIntoViewIfNeeded();
      await page.screenshot({path:path.join(output,"nba-frozen-current-desktop.png")});
      checks.push("latest_saved_forecasts_all_week_all_completed_full_manifest_and_exact_alternatives");
      await page.locator("#retained-history > summary").click();
    }
    const currentWeek = board.current_week_schedule;
    assert.ok(currentWeek, "A separate current-week calendar must remain visible");
    assert.deepEqual((await page.locator("[data-current-game-id]").evaluateAll(nodes => nodes.map(node => node.dataset.currentGameId))).sort(), currentWeek.game_ids);
    assert.equal(await page.locator("#current-week-games .forecast .empty").count(), currentWeek.visible_games * 3);
    assert.match(await page.locator("#current-week-summary").innerText(), /0 current qualified forecasts/);
    assert.match(await page.locator("#slate-title").innerText(), /Saved outlooks.*November 23–29/);
    assert.match(await page.locator("#live-board-status").innerText(), /Public board preview/);
    await page.locator("#current-week").scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(output, "nba-spread-totals-current-week-desktop.png") });
    checks.push("current_week_all_games_separate_null_forecasts_source_clocks_and_preview_host_status");
    const ownerRun = board.r4_owner_execution;
    assert.match(await page.locator("#checkpoint-fit-counts").innerText(), /0 new fits.*0 fit-reuse credit/);
    assert.match(await page.locator("#checkpoint-return-status").innerText(), /Physical return pending/);
    assert.match(await page.locator("#incident-title").innerText(), /R5 stopped at the runtime cost check/);
    assert.equal(await page.locator("#incident-readiness").innerText(), board.next_release_preparation.summary);
    assert.equal(await page.locator("#r6-gate-heading").innerText(), board.next_release_preparation.owner_launch_ready ? "Prepared for user launch" : board.next_release_preparation.status_label);
    assert.match(await page.locator("#current-incident").innerText(), /321 native engineering tests/);
    assert.match(await page.locator("#current-incident").innerText(), /16 available CPU identities/);
    assert.match(await page.locator("#current-incident").innerText(), /\$0\.857 per hour/);
    assert.match(await page.locator("#incident-summary").innerText(), /No new fits or forecasts are evidenced/);
    assert.match(await page.locator("#execution-title").innerText(), /R4 completed new fits/);
    assert.equal(await page.locator("#owner-new-fit-counts").innerText(), `${ownerRun.new_estimator_fits} new estimators · ${ownerRun.new_calibration_fits} calibrations · ${ownerRun.new_residual_distribution_fits} residual fits`);
    assert.match(await page.locator("#owner-current-coverage").innerText(), /^0 \/ 4,904 current V10 rows available$/);
    assert.match(await page.locator("#owner-manifest-summary").innerText(), /15,476.*10,572.*4,904.*1,226/);
    assert.match(await page.locator("#owner-observation").innerText(), /B120 R4, partial and resumable/);
    assert.match(await page.locator("#owner-run-clocks").innerText(), /Science finished.*Verified return published/);
    const replacement = board.latest_operational_update?.replacement || board.next_release_preparation;
    const recovery = board.latest_execution_observation;
    const ready = recovery?.next_release_status === "PREPARED_AND_VERIFIED_USER_LAUNCH_READY";
    assert.equal(await page.locator("#release-badge").innerText(), (ready ? `${recovery.next_release} · Ready for user launch` : recovery ? `${recovery.next_release} · ${recovery.next_release_status_label || "Qualification pending"}` : board.current_owner_execution ? `${board.current_owner_execution.release} · Verified partial` : `${replacement.release_label} · ${replacement.status_label}`).toUpperCase());
    if (ready) {
      assert.match(await page.locator("#current-run-summary").innerText(), /Native delivery verified.*zero main research runs.*no new model result/s);
      assert.equal(recovery.next_release_verification.research_result_verified, false);
    }
    if (board.public_evidence_status) {
      const summary = await page.locator("#current-evidence").innerText();
      assert.match(summary, /64\.95%.*202 \/ 311 correct.*retrospective replay/s);
      assert.match(summary, /As-issued settled coverage: 0 \/ 311/);
      assert.match(summary, /Spread.*42\.86%.*3 \/ 7 correct.*Coverage 7 \/ 311 completed games; 304 ungraded/s);
      assert.match(summary, /Total.*Unavailable.*0 verified settlements.*Coverage 0 \/ 311/s);
      assert.match(summary, /311 known finals \/ 1,226 observed manifest games/);
      assert.match(summary, /completed-game census is verified.*future and postseason schedule completeness remains unverified/s);
      assert.match(summary, /15 completed and 25 future games/);
      assert.match(await page.locator("#current-run-summary").innerText(), /R11.*recovered saved forecast application.*18,390.*prediction values/s);
      if(ready){assert.match(await page.locator("#current-run-summary").innerText(), /11\/11 preparation phases and 804 native engineering tests passed/);assert.match(await page.locator("#current-run-summary").innerText(), /owner launches the main run/);}else{assert.match(await page.locator("#current-run-summary").innerText(), /native qualification is in progress/i);}
      checks.push("three_targets_replay_settlement_denominators_and_pending_native_qualification");
    }
    assert.match(await page.locator("#latest-incident-summary").innerText(), /signal 9.*exit 137/);
    assert.match(await page.locator("#latest-injury-current").innerText(), /202 \/ 4,904/);
    assert.match(await page.locator("#latest-injury-historical").innerText(), /312 \/ 15,556/);
    assert.match(await page.locator("#latest-memory-summary").innerText(), /does not identify the killed process/);
    assert.match(await page.locator("#latest-incident").innerText(), /November 30–December 6 week have not been verified/);
    checks.push("R6_SIGKILL_checkpoint_zero_fit_scope_OOM_attribution_and_full_injury_denominators");
    await page.locator("#execution").scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(output, "nba-spread-totals-owner-status-desktop.png") });
    checks.push("R4_partial_fit_categories_current_missing_denominator_and_separate_R5_failure_and_evidence_gated_R6_preparation");
    assert.equal(await page.locator("#games .game").count(), upcoming.length);
    assert.equal(await page.locator("#stat-contracts").innerText(), String(observations.length));
    assert.equal(await page.locator(".contract-observations").count(), new Set(observations.map(row => row.game_id)).size);
    assert.match(await page.locator("#market-snapshot-summary").innerText(), /NO ask quantities remain unavailable/);
    checks.push("all_nonfinal_week_games_and_separate_current_contract_census");

    for (const game of upcoming) {
      const role = game.horizons["120"].winner;
      if (!Number.isFinite(role.value)) continue;
      const favorite = role.value >= 0.5 ? game.home_abbr : game.away_abbr;
      const probability = (Math.max(role.value, 1 - role.value) * 100).toFixed(1);
      const card = page.locator(`[data-game-id="${game.game_id}"]`);
      assert.match(await card.locator(".forecast > div").first().innerText(), new RegExp(`${favorite} ${probability.replace(".", "\\.")}%`));
      assert.match(await card.locator(".forecast > div").first().innerText(), /Stale saved outlook/);
    }
    checks.push("P_home_orientation_and_saved_issue_freshness_for_each_displayed_winner");

    const observedCard = page.locator(`[data-game-id="${quoteGame.game_id}"]`);
    const disclosure = observedCard.locator(".contract-observations");
    assert.equal(await disclosure.locator(".contract-item").count(), 0);
    await disclosure.locator(":scope > summary").click();
    await page.waitForFunction(id => document.querySelector(`[data-contract-game="${id}"]`).dataset.loaded === "true", quoteGame.game_id);
    assert.equal(await disclosure.locator(".contract-item").count(), quotes.length);
    const first = disclosure.locator(".contract-item").first();
    const firstSpread = quotes.find(row => row.market_kind === "spread");
    assert.equal(await first.locator("h4").textContent(), firstSpread.proposition);
    assert.equal(await first.locator("time").getAttribute("datetime"), firstSpread.observed_at_utc);
    assert.match(await first.locator(".quote-grid > div").nth(1).textContent(), /Quantity unavailable/);
    assert.match(await first.locator(".quote-unavailable").textContent(), /Chosen YES\/NO side and probability: unavailable/);
    assert.match(await first.locator(".quote-unavailable").textContent(), /Current execution size is unqualified/);
    assert.match(await disclosure.locator(".contract-content > p").textContent(), /no executable NO fill is established/);
    assert.match(await page.locator("#contracts").innerText(), /fee-adjusted returns are unavailable/);
    checks.push("all_exact_alternatives_lazy_rendered_with_capture_clock_missing_size_and_unavailable_model_side");

    assert.match(await observedCard.locator(".forecast > div").nth(2).innerText(), /Issued Nov 19/);
    await page.locator('[data-horizon="60"]').click();
    assert.match(await page.locator(`[data-game-id="${quoteGame.game_id}"] .forecast > div`).nth(2).innerText(), /Issued Nov 24/);
    const missing = upcoming.find(game => game.horizons["60"].total.value === null);
    assert.ok(missing, "The named missing-total fixture must remain visible");
    assert.match(await page.locator(`[data-game-id="${missing.game_id}"] .forecast > div`).nth(2).innerText(), /Unavailable/);
    await page.locator('[data-horizon="120"]').click();
    checks.push("distinct_T60_T120_total_issue_clocks_and_missing_total_retained");

    await page.selectOption("#window", "week");
    assert.equal(await page.locator("#games .game").count(), week.length);
    await page.selectOption("#window", "all");
    assert.equal(await page.locator("#games .game").count(), board.games.length);
    await page.selectOption("#window", "week_upcoming");
    await page.locator("#team-search").fill(quoteGame.home_abbr);
    assert.equal(await page.locator("#games .game").count(), upcoming.filter(game => [game.home, game.away, game.home_abbr, game.away_abbr, game.pacific_date].join(" ").toLowerCase().includes(quoteGame.home_abbr.toLowerCase())).length);
    await page.locator("#team-search").fill("");
    checks.push("week_season_and_team_controls_keep_full_observed_population");

    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.locator("#slate").scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(output, "nba-spread-totals-desktop.png") });
    await page.setViewportSize({ width: 375, height: 812 });
    await page.goto(url);
    await page.waitForSelector("#current-frozen:not([hidden])");
    if (frozen) {
      assert.equal(await page.locator("[data-frozen-game-id]").count(), frozen.current_week_games);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
      assert.ok(await page.locator(".frozen-side p").first().evaluate(element => parseFloat(getComputedStyle(element).fontSize) >= 14));
      await page.locator("#current-frozen").scrollIntoViewIfNeeded();
      await page.screenshot({path:path.join(output,"nba-frozen-current-mobile.png")});
      await page.locator("#retained-history > summary").click();
      checks.push("current_week_phone_layout_and_visible_proposition_text");
    }
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    assert.equal(await page.locator("[data-current-game-id]").count(), currentWeek.visible_games);
    await page.locator("#current-week").scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(output, "nba-spread-totals-current-week-mobile.png") });
    await page.locator("#execution").scrollIntoViewIfNeeded();
    assert.ok(await page.locator("#owner-run-clocks").evaluate(element => parseFloat(getComputedStyle(element).fontSize) >= 14));
    await page.screenshot({ path: path.join(output, "nba-spread-totals-owner-status-mobile.png") });
    const mobileDisclosure = page.locator(`[data-game-id="${quoteGame.game_id}"] .contract-observations`);
    await mobileDisclosure.locator(":scope > summary").click();
    await mobileDisclosure.locator(".contract-content > details > summary").first().click();
    await mobileDisclosure.locator(".contract-item").first().scrollIntoViewIfNeeded();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.screenshot({ path: path.join(output, "nba-spread-totals-mobile-contract.png") });
    checks.push("desktop_and_375px_mobile_contract_cards_do_not_overflow");

    assert.deepEqual(errors, []);
    assert.equal(remoteRequests, 0);
    checks.push("no_page_errors_or_remote_provider_requests");
    const result = { status: "PASS", browser_version: await browser.version(), checks,
      displayed_upcoming_games: upcoming.length, full_week_games: week.length,
      full_observed_season_games: board.games.length, captured_contracts: observations.length,
      current_week_visible_games: currentWeek.visible_games, current_week_qualified_forecasts: 0,
      remote_page_requests: remoteRequests, new_model_fits: 0,
      screenshots: ["nba-spread-totals-current-week-desktop.png", "nba-spread-totals-current-week-mobile.png", "nba-spread-totals-desktop.png", "nba-spread-totals-mobile-contract.png",
        "nba-spread-totals-owner-status-desktop.png", "nba-spread-totals-owner-status-mobile.png"] };
    fs.writeFileSync(path.join(output, "nba-spread-totals-browser-result.json"), JSON.stringify(result, null, 2) + "\n");
    console.log(JSON.stringify(result, null, 2));
    await context.close();
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exit(1); });
