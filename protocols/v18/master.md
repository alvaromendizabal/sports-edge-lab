# Janus Forecast · V18 master directive

Apply the [four-venue model and market-error protocol](venue-models.md) to new studies. For Polymarket US only, validate and select on FanDuel’s 2025–26 quotes alone. Freeze the choices and test on 2026–27 Polymarket US contracts alone. Use each other venue’s own quotes in both phases. Compare sport-only, market and error-corrected models. Preserve historical, validation and verified forward boards separately.

**[Kalshi coverage first](kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data. NFL validation covers 285 games including 13 postseason games. Preserve 207 NFL finals plus the distinct 208th final as historical replay, then append by game ID.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Research and publishing after the coverage audit

Estimate lost and recovered production using cutoff-safe replacement and lineup evidence. Test all 28 named scikit-learn candidates and qualify at least 25 distinct algorithms per sport. Publish their complete leaderboard with comparable counts, ensemble changes, excluded trials and reasons. Preserve approved Stories in every site and offline build. These rules extend the existing family study and caucus. Keep the five competitions independent.

**Select for correct calls.** Give a reader the most accurate supported winner, spread side and total side for the game, market and time they choose. Measure each against a fixed control on the same opportunities. Read [Accuracy priorities](accuracy-priorities.md) before each run and update. Track spread and total accuracy independently at **66.9%, then 70%, then 75%**. Track 75% for winners separately on each venue. A shortfall, a loss to the market or an unavailable result belongs on the board.

The owner starts each production main unless they explicitly delegate that particular run. A past authorization does not carry over to another sport or run. A project chat owns recovery, bounded development, qualification, deployment, verification and handoff. It must finish the supported work now and leave a runnable checkpoint. It may never start a production main under the name of a test.

## Authority and scope

Use the selected [project directive](README.md) with this file and the linked rules. The five studies are NFL, FBS, NBA, NCAA Division I men and NCAA Division I women. Apply the most recent explicit owner corrections. Use **regular DraftKings and FanDuel sportsbooks through The Odds API**, Kalshi and Polymarket US. Keep one visible time per distinct horizon. Preserve the actual times, both legacy fifteen-minute series and every signed prior result under the definition that produced it. The [migration record](migration.md) maps versions, reference files and evidence. V18 governs new editions.

## Shared storage and presentation

Apply the [V57 storage rules](storage.md) before recovery, during execution and at handoff. Use a private S3 archive with verified recall and aim for **1 TB free** across the shared home volume. Record actual space and any shortfall. The five scientific owners stay on V18 with their original clocks, costs, scope and launch controls.

Use the [common layout](storage.md#one-project-layout) under `~/Janus/` for all new work. Centralize each competition separately. After cleanup, [refresh features incrementally](storage.md#incremental-feature-refresh) before V18 research. Maintain one current entry per unique feature and fast local historical views by evidence clock. Preserve revisions, earlier decisions and original recovery generations. Require lossless widths, exact overlapping rows and causal equivalence for any extension. Apply the [feature access checks](storage.md#local-feature-access) before adopting compressed partitioned Parquet or releasing a redundant copy. Start with the oldest fully closed eligible generation, then break ties by recoverable physical space. Storage decisions must preserve every eligible candidate. Register [feature combinations, recombinations and ablations](frontier.md#feature-search-coverage) and report attempted versus possible coverage, gaps and limits.

Use the [Game Center rules](dashboard.md#game-center-identity-and-team-history) in each release. Use only Cutback #53 for every mark and icon. Default and reset to **Porcelain** on all five hosts and their offline editions. Never tint either team mark.

Apply [feature engineering](features.md) after refresh. Each round should build and test new sport-specific inputs and interactions alongside large searches. Separate measured progress from blocked ideas. Show a brief, verified explanation of the features behind each selected model and identify the actual source of each decision.

## One research process, five independent competitions

Before registering a round, read new entries in the [shared exchange](exchange.md), each project’s latest authorized comparison and its failed studies. Rebuild compatible challengers locally. Compare each [caucus](caucus.md) with the incumbent and control on the same priced games, including direct calls, abstentions and fallbacks. Keep all official IDs in every panel. Report the explained difference between complete schedule coverage and gradeable rows.

Publish a sanitized return to the exchange with the source, receiving trial, local validation evidence, decision and limitations. No project can inherit another’s grades or promotion. A study registered because of an observed current-season result stays exposed on that season. Keep recipients’ prospective tests independent.

Use one [worker allocation and cost meter](execution.md#workers-cost-and-launch) per host and run. Show elapsed estimated compute at the verified instance rate on each update and keep the $200 guard separate. Keep research and release actions within the requested scope. An update to these instructions does not launch a main, refresh live picks or authorize spending.

## Order of work on every research invocation

1. **Identify the predecessor.** Read [recovery notes](status.md), the sport's V16 guide, the current site edition, GitHub main and open sport changes, the private production pointer, relocation receipts, failed launches, later committed partials and active leases. Authenticate manifests, part hashes, installed executable, scientific inputs and output identities. Record last production, newest qualified package, latest preparation and latest publication separately. Select by verified lineage and chronology. Resume a failed step under bounded qualification. Protect other projects and work in progress.
2. **Account for the season.** Freeze an as-known official fixture manifest before joining markets. Refresh every completed game and all announced future dates, including postseason. Expand every fixture across ten horizons, four sources and three questions. Reconcile source events both ways. Publish the complete skeleton even when a market, date, lineup or model is absent. [Coverage and recovery](coverage.md)
3. **Serve current games immediately.** Prioritize live capture and imminent deadlines independently of historical work. Publish the best supported early projections, model identities, pending deadlines and verified issues during this invocation. Preserve original receipts. A clock reaching zero never signs a prediction. [Dashboard](dashboard.md)
4. **Recover and seal targets without outcomes.** Apply [markets and timing](markets.md). Request missing history after authenticated cache reuse. Select coherent, eligible observations and contracts independently of contenders. Save time offsets, opening/withdrawal evidence, competing strikes, source precision and reasons. Give every policy the same question. Reprice all compatible saved score laws before new training.
5. **Measure and improve.** Rebuild [matched scorecards](models.md). Test the archive and the [frontier research plan](frontier.md) with chronological transforms and finite registrations. Train new challengers, recalibrate, ablate and blend where evidence permits. Compare every candidate against the incumbent, native market control and negative controls. Include failed ideas. Preserve untouched forward evidence separately.
6. **Freeze then issue.** Lock each selected policy, ballot rule, fallback, code, model, feature availability and target version before its first eligible independent issue. Append immutable issue receipts and grade by native rules. Keep original, historical replay, current-season selection, weekly lock and prospective evidence distinct. A newly recovered line changes the historical edition only.
7. **Publish every time.** Deliver the same checked public edition to GitHub and the official Janus host, with a downloadable version and a separately protected owner view. Publish partial verified work early. On no change, publish a dated verification and queue delta while preserving the prior data time. On failure preserve the last verified board, show the failure and continue other work. [Release procedure](execution.md)
8. **Prove delivery.** Run [acceptance checks](acceptance.md), verify the uploaded bytes and normal launch path, and return one guarded command per requested owner. End with precise incomplete work and resume conditions. Exit when useful work is complete or real limits bind. Never wait on a future sporting event.

## What the owner receives

For status questions, lead with time remaining and the strongest evidence for winner, spread and total by venue. For releases, give the official dashboard and the matching GitHub revision. Give edition and data times in Pacific and UTC. State actual finals and upcoming counts, each denominator and coverage, reviewed leaders and strongest ordinary alternatives, matching control, uncertainty, exposure, post-freeze results and distance to each independent accuracy goal. Link the full tables instead of mixing populations. Report direct versus fallback, missed games by cause, new and reused work, elapsed time and costs, installation status and the separately authenticated production identity.

For any change show old and new manifests, counts on the common rows, gains and losses from changed decisions, changed targets and new coverage separately. Name the most useful failed experiment and the next registered test. Give no performance estimate from training accuracy. Keep stakes and trading execution outside this research workflow.
