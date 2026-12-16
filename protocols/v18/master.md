# Janus Forecast · V18 master directive

Follow [target construction](target-construction.md) and the [source matrix](venue-models.md). Select Polymarket US candidates exclusively on Kalshi 2025–26 and test them on Polymarket US 2026–27 only. Use each other venue’s own prices in both phases. Keep historical leaders, validation choices and verified forward results separate.

**[Kalshi coverage first](kalshi.md).** Recover winner, spread and total pairs for every game at all nine cutoffs. Freeze source manifests for training, validation and testing before fitting. Publish gaps by season, venue, market and cutoff. Refresh the audit before selection. Test evidence never drives model choice.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) alongside sport features in training and inference. Reprice each supported question. Test the effects of movement, freshness and interactions in chronological folds. Preserve unsupported questions in the coverage report.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Research and publishing after the coverage audit

Estimate lost and recovered production using cutoff-safe replacement and lineup evidence. Attempt all 28 named scikit-learn methods. Tune at least 25 distinct algorithms for spreads and separately for totals, plus the five external families. Compare registered feature subsets, stacking and three family voting rules using honest earlier predictions. Publish an algorithm leaderboard with comparable counts, ensemble changes, excluded trials and reasons. Preserve approved Stories in site and offline builds. Keep the five competitions independent.

**Select for correct calls.** Give a reader the most accurate supported winner, spread side and total side for the game, market and time they choose. Measure each against a fixed control on the same opportunities. Read [Accuracy priorities](accuracy-priorities.md) before each run and update. Track spread and total accuracy independently at **66.9%, then 70%, then 75%**. Track 75% for winners separately on each venue. A shortfall, a loss to the market or an unavailable result belongs on the board.

The owner starts each production main unless they explicitly delegate that particular run. A past authorization does not carry over to another sport or run. A project chat owns recovery, bounded development, qualification, deployment, verification and handoff. It must finish the supported work now and leave a runnable checkpoint. It may never start a production main under the name of a test.

## Authority and scope

Use the selected [project directive](README.md) with this file and the linked rules. The five studies are NFL, FBS, NBA, NCAA Division I men and NCAA Division I women. Apply the most recent explicit owner corrections. Use **regular DraftKings and FanDuel sportsbooks through The Odds API**, Kalshi and Polymarket US. Keep one visible time per distinct horizon. Preserve the actual times, both legacy fifteen-minute series and every signed prior result under the definition that produced it. The [migration record](migration.md) maps versions, reference files and evidence. V18 governs new editions.

## Shared storage and presentation

Apply the [V57 storage rules](storage.md) before recovery, during execution and at handoff. Use a private S3 archive with verified recall and aim for **1 TB free** across the shared home volume. Record actual space and any shortfall. Keep historical clocks, authorizations and signed records with their originating releases.

Use the [common layout](storage.md#one-project-layout) under `~/Janus/` for all new work. Centralize each competition separately. After cleanup, [refresh features incrementally](storage.md#incremental-feature-refresh) before V18 research. Maintain one current entry per unique feature and fast local historical views by evidence clock. Preserve revisions, earlier decisions and original recovery generations. Require lossless widths, exact overlapping rows and causal equivalence for any extension. Apply the [feature access checks](storage.md#local-feature-access) before adopting compressed partitioned Parquet or releasing a redundant copy. Start with the oldest fully closed eligible generation, then break ties by recoverable physical space. Storage decisions must preserve every eligible candidate. Register [feature combinations, recombinations and ablations](frontier.md#feature-search-coverage) and report attempted versus possible coverage, gaps and limits.

Use the [Game Center rules](dashboard.md#game-center-identity-and-team-history) in each release. Use only Cutback #53 for every mark and icon. Default and reset to **Porcelain** on all five hosts and their offline editions. Never tint either team mark.

Apply [feature engineering](features.md) after refresh. Each round should build and test new sport-specific inputs and interactions alongside large searches. Separate measured progress from blocked ideas. Show a brief, verified explanation of the features behind each selected model and identify the actual source of each decision.

## One research process, five independent competitions

Before registering a round, read new entries in the [shared exchange](exchange.md), each project’s latest authorized comparison and its failed studies. Rebuild compatible challengers locally. Compare each [voting rule](caucus.md) with the incumbent and control on the same priced games, including direct calls, abstentions and fallbacks. Keep all official IDs in every panel. Report the explained difference between complete schedule coverage and gradeable rows.

Publish a sanitized return to the exchange with the source, receiving trial, local validation evidence, decision and limitations. No project can inherit another’s grades or promotion. A study registered because of an observed current-season result stays exposed on that season. Keep recipients’ prospective tests independent.

Use one [worker allocation and cost meter](execution.md#workers-cost-and-launch) per host and run. Verify the instance type, actual CPU quota, available memory, storage and competing leases. Benchmark useful throughput before saturating the available cores. Avoid nested oversubscription. Report progress, current leaders and feature groups every 10–15 seconds, with elapsed estimated compute at the verified hourly rate and any applicable safety guard separately. Work only within the authorized scope. Updating these documents grants no spending, launch or automation authority.

## Order of work on every research invocation

1. **Identify the predecessor.** Read [recovery notes](status.md), the sport's V16 guide, the current site edition, GitHub main and open sport changes, the private production pointer, relocation receipts, failed launches, later committed partials and active leases. Authenticate manifests, part hashes, installed executable, scientific inputs and output identities. Record last production, newest qualified package, latest preparation and latest publication separately. Select by verified lineage and chronology. Resume a failed step under bounded qualification. Protect other projects and work in progress.
2. **Account for the season.** Freeze an as-known official fixture manifest before joining markets. Refresh every completed game and all announced future dates, including postseason. Expand every fixture across nine cutoffs, four venues and three questions. Reconcile IDs both ways. Publish each gap and its cause. [Coverage and recovery](coverage.md)
3. **Serve current games.** During authorized refreshes, prioritize imminent deadlines. Show the latest verified line, observation time and changeable preview before each deadline. Lead with the five-model majority, then show each pick, record over all finals, actual inputs and prior team history. Keep earlier picks attached to their original prices. Signed issues require actual receipts. [Dashboard](dashboard.md)
4. **Recover and seal targets without outcomes.** Apply [markets and timing](markets.md). Search authenticated archives before new requests. Record opening, withdrawal, signed offsets, full menus, predicates, pricing precision and failure reasons. Freeze the exact or latest eligible earlier pair for each decision. Keep approved shifts, title markets and display history separately labeled. Evaluate each competitor on the same question. Apply the approved gap policy. Retain the complete official census.
5. **Measure and improve.** Rebuild [matched scorecards](models.md) and register the [frontier research plan](frontier.md). Compare verified single-book histories with tagged, game-weighted pools. Train all parameters on 2020–24 using expanding 2022–24 folds and prior out-of-fold errors. Rebuild changed fits and dependent calibrations, stacks and votes. Refresh gaps before selection. Select only on matched 2025 questions at the assigned source. Report gains against the fixed control, failures and exclusions.
6. **Freeze then issue.** Freeze the trained states, eligibility, ranking, reserves, delegates, voting policies and cutoffs before joining test outcomes. Reprice frozen predictions on 2026 terms. Never refit after selection. Append verified final scores and settlements once per game on each authorized refresh. Regrade the top 100 frozen candidates per venue, market and cutoff where available. Show the five historical leaders separately from the validation lineup and signed forward record. Preserve weekly locks and original issue receipts.
7. **Publish every time.** Deliver the same checked public edition to GitHub and the official Janus host, with a downloadable version and a separately protected owner view. Publish partial verified work early. On no change, publish a dated verification and queue delta while preserving the prior data time. On failure preserve the last verified board, show the failure and continue other work. [Release procedure](execution.md)
8. **Prove delivery.** Run [acceptance checks](acceptance.md), verify the uploaded bytes and normal launch path, and return one guarded command per requested owner. End with precise incomplete work and resume conditions. Exit when useful work is complete or real limits bind. Never wait on a future sporting event.

## What the owner receives

For status questions, lead with time remaining and the strongest evidence for winner, spread and total by venue. For releases, give the official dashboard and the matching GitHub revision. Give edition and data times in Pacific and UTC. State actual finals and upcoming counts, each denominator and coverage, reviewed leaders and strongest ordinary alternatives, matching control, uncertainty, exposure, post-freeze results and distance to each independent accuracy goal. Link the full tables instead of mixing populations. Report direct versus fallback, missed games by cause, new and reused work, elapsed time and costs, installation status and the separately authenticated production identity.

For any change show old and new manifests, counts on the common rows, gains and losses from changed decisions, changed targets and new coverage separately. Name the most useful failed experiment and the next registered test. Give no performance estimate from training accuracy. Keep stakes and trading execution outside this research workflow.
