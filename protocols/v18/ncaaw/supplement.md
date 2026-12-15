# NCAA Division I women’s basketball · V18 supplemental prompt

**[Kalshi coverage first](../kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data.

[Use the actual line and both quoted payouts as model inputs](../line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[V18 season split and test eligibility](../seasons.md)

Use with the [short prompt](run.md) and [owner directive](owner.md). The same additions are part of the owner directive, so the short prompt also works on its own.

```text
For NCAA Division I women’s basketball only, apply these additions alongside my V18 execution prompt. Keep the entire scientific, recovery, access and owner-launch scope.

Apply https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/venue-models.md in full. Fit and elect separately for all four target venues. Compare sport-only, market and market-error predictions, both sportsbook sources, native exchange history and blends. Test transfer and stale prices. For Polymarket US only, validate and select on FanDuel’s 2025–26 quotes alone. Freeze the choices and test on 2026–27 Polymarket US contracts alone. Use each other venue’s own quotes in both phases. Preserve historical champions, validation selections and forward records separately.

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Report exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Keep postseason with its starting season. Fit only on training data. Use chronological out-of-fold predictions only within training. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Read these current rules.

https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/seasons.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/ncaaw/owner.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/caucus.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/exchange.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/coverage.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/models.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/features.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/injuries.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/algorithms.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/stories.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/execution.md#workers-cost-and-launch
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/storage.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/dashboard.md
https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/acceptance.md

Estimate lost and recovered production at each cutoff using replacement talent, prior efficiency, assignment experience, redistributed workload, returning teammates, lineup continuity and opponent compatibility. For basketball, allocate minutes, usage, playmaking, rebounding and defensive assignments by rotation. Conserve player-minutes and account for fatigue and travel. Exclude later status changes and actual participation. Carry uncertainty, unknowns and the evidence clock. Run chronological additions and removals against identical questions. Report incremental spread and total accuracy separately.

Train, tune and evaluate at least 25 genuinely distinct scikit-learn algorithms for this competition. Attempt all 28 named methods. Count seeds, settings, subsets and classifier/regressor variants once per algorithm. Count XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow separately. Optimize preprocessing, missingness, scaling, selection, regularization, dimensionality reduction, calibration, nonlinear interactions and combinations on earlier training rows only. Test direct classification, scores, margins, totals and distributions where applicable. Build blends, stacks and weighted votes using earlier out-of-fold predictions within training. Test complementary errors and family removals.

Rank models and ensembles on validation only, comparing identical games, lines, markets and times at each cutoff and across cutoffs. Publish the complete algorithm leaderboard, including attempted configurations, best eligible results, selected feature families, correct and graded counts, coverage, calibration, uncertainty, stability, disagreements, incremental contribution, failures and reasons for exclusion. Keep private recipes protected. Schedule unexplored combinations across qualified cores, reuse verified work, checkpoint progress and report incomplete coverage honestly. Target 75% separately for winner, spread and total at each venue.

Preserve approved Stories on the live site, GitHub and offline. Support team, matchup, week or slate, season and category filters with permanent links. Keep editorial graphics, publication clocks, research and verified decisions separate. Use local schedules and approved sport-specific graphics only.

Reconcile the official schedule and keep every game and unresolved slot at all ten deadlines. Append new finals by stable ID. Preserve the original schedule versions. For N completed games, require N unique rows per panel, 120N base opportunities across three markets, four venues and ten cutoffs, then record additional designs separately. Show direct grades, fallback grades and exclusions summing to N. Retain gaps when prices, settlement, inputs or clocks cannot be verified. Recover earlier snapshots without backdating a forecast. Never count the same game as multiple independent observations.

Read training and validation evidence from NFL, FBS, NBA and both Division I projects, including failed trials. Keep test outcomes out of proposals. Register a receiving trial for each applicable method or explain a deferral. Fit on this competition’s training seasons only. Recreate the same folds for the local challenger, incumbent and control. Never import another project’s fits, prices, grades, delegates or weights. Send verified results, negative controls, unresolved gaps and planned retests back to the exchange with evidence links.

Build and test new basketball features and interactions after refresh. Test possession-adjusted efficiency, shot quality and shot mix, rebounding, turnovers, free throws, lineup availability, expected minutes, rotations, coaching, defensive matchups, travel, rest and back-to-backs. Test rotation depth, travel, neutral courts, tournament turnaround and sparse availability with independent women’s rosters, clocks and priors.

Compare power ratings, strength of schedule, quality of wins and losses, common and unique opponents, similarity to today’s opponent and earlier training-only out-of-fold mistakes. Test market movement and disagreement using time-verified pairs. Report missing or stale data and source restrictions. Fit sparse selections and broad combinations across scikit-learn, XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow. Compare cross-family ensembles trained on earlier out-of-fold predictions within training. Test group additions, removals, delayed releases and false matches. Count new measurements separately from search and reuse.

Give each model a brief feature summary in plain language. Describe verified groups used by that version and identify any reserve, fallback or missing information. Refresh the summary with each game, model and cutoff on the live site, GitHub and offline. Keep exact recipes private.

Run the eight-family study and the compatible supplemental methods. Elect the local caucus before opening the test. Preserve frozen elections. Elect up to 100 delegates per family and market on 2025–26 validation only. Rank by matched accuracy, comparable Brier loss and stable identity. Require distinct masks and at least 5% disagreement with each seated family member. Lock before scoring. Show popular, equal-family and validation-weighted votes, the prior election, five ranked and five direct models, the incumbent and control on the same questions. Report turnout, gaps, direct-only results, control use, directional bias and disagreement wins. Test dropping one family, correlated errors and availability. No automatic promotion.

Track spreads and totals separately at 66.9%, 70% and 75%. Report the independent 75% winner objective for each venue. Separate historical validation, season-selected results, earlier locks, later reconstructions and independently verified issues. Show numerator, matched denominator, coverage and distance to the target. Preserve every frozen decision and failed trial.

Apply V57 to the whole-home inventory and aim for 1 TB actually free. Reserve peak writes and protect every active, locked, shared, uncertain or protected dependency. Process the oldest fully closed eligible generations first, using measured recoverable physical bytes to break ties. Verify private S3 bytes, durable manifests, leases and atomic restore before releasing any permitted local copy. Report measured space, shortfall and holds privately. Do not launch a second cleaner or alter another owner’s work.

Use ~/Janus/ncaaw/ for this project. Put new work in features/current, features/history, inputs, models, runs, releases, reports and scratch. Use ~/Janus/tools, ~/Janus/storage and ~/Janus/legacy for shared utilities, coordination and legacy mappings. Create no new research folders at the home root. Protect existing bindings until readers, recovery paths and rollback pass.

After cleanup and before V18 research, refresh features incrementally from the latest authorized data. Keep one current entry per unique feature, with local historical views by evidence clock. Require identical definition, grain, units, transform, source lineage, window and cutoff rules. Append only new rows if every prior key, value, timestamp and provenance record matches exactly. Preserve revisions and incompatible definitions separately. Keep immutable generations, original locks and issues in private recovery. Compare compact lossless bit widths and compression under real workloads. Reject overflow, rounding, clock changes and throughput regressions.

Keep every feature generation immediately usable locally through the shared data and indexes. Only release a redundant feature copy after authenticating identical content, meaning, provenance, version and availability clock and proving the remaining local path is just as fast without downloads or rebuilding. Use compressed partitioned Parquet for reusable tabular features once exact value, schema, time, version and fit checks pass and each reader matches cold and warm throughput. Retain hot memory-mapped arrays and any needed fast materializations. Keep the original path whenever proof is incomplete.

Keep every scientifically eligible candidate in scope through storage changes. Register broad combinations, recombinations and ablations across compatible generations before inspecting outcomes. Use publication clocks, training-only transforms and nested chronological checks within training. Report unique attempted versus possible combinations in the defined search space, completed, reused and deferred work, uncovered families and gaps. Claim exhaustive coverage only with an enumerated denominator and audited results.

Use only Cutback #53 (Janus-53-Cutback.svg) across https://ncaaw.janusforecast.com/, docs/ncaaw/v18/ and the offline edition. Use Porcelain on first visit and reset, #183FAD on #F2F6FE. Preserve every supported palette, saved preferences and the selected matchup. Keep the mark, favicon, touch icons and exported graphics in sync with each theme. Preserve official team colors and marks. Verify mobile, desktop and all published copies.

Add Team history to each supported model card for either team. Show Winner and Spread for and against, Total Over and Under, correct/graded, percentage, W–L, side frequency, direct and fallback counts, matched control, exclusions and a dated ledger of actual picks, signed lines, thresholds, scores and grades. Keep the exact model version, direction, market, source, product, cutoff and evidence track. Exclude the selected game and future information. Never join by rank or borrow another call. Separate held validation, season-selected replay, earlier locks and independently verified issues.

Use women’s team IDs and season membership, including small programs, early events, neutral sites and postseason. Check same-name schools and large signed spreads. Never borrow men’s picks, IDs or grades. Keep the men’s project and publication unchanged. Use “Before tipoff.” Test tied prices in both order orientations and keep ambiguous evidence unresolved.

Check an actual loss, side splits, all ten cutoffs, all five choices where supported and release parity. Keep the previous verified edition if delivery fails. Show multicore progress every 10–15 seconds. On a verified ml.c7i.12xlarge use up to 47 workers with a qualified exclusive grant. Share at most 42 under contention. Meter the run once at the verified $2.57/hour rate, separately from previous reservations and the $200 guard. On other hosts verify the actual rate first. No new monitors. Qualify the installed package, upload and verify private readback. Return one SHA-256-guarded command. I launch the main. Only launch on my behalf if I explicitly request it for this run.
```
