# Research plan for each return

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Breadth before refinement

Give each applicable method in the [28-method register](contracts/algorithms.json) a chance to compete. Prioritize untested feature combinations, including the injury study, before allocating the remaining budget by earlier out-of-fold training evidence. Retain at least 25 distinct scikit-learn algorithms per sport. Report each incomplete method or cutoff and preserve verified checkpoints. A large number of fits can come from one method.

The first question for every challenger is whether it makes more correct decisions than the incumbent and the market on the same unseen games. Report changes on common rows independently from the benefit of recovering more games. Price and economic analysis follow accuracy.

## Review and register

Begin with [the five-project exchange](exchange.md). Read the latest verified returns and [candidate catalog](contracts/exchange.csv), recording the revision and the last reviewed event for each source. Keep the previous ledger as read-only provenance. Import the [transfer procedure](../v15/transfer.md) and read all new [ledger entries](../v15/transfer-ledger.jsonl) since the last authenticated checkpoint. Inventory every historical feature group, selection, ablation, fitted transform, direct classifier, score law, calibrator, ensemble, blend, threshold, inversion and fallback. Give each a fingerprint, compatible population, exposure record and disposition. Preserve failed and neutral trials so the next run can avoid a known dead end.

Before inspecting a new batch’s outcomes, freeze a finite private registry using the [trial fields](contracts/trial-template.csv). Specify an error mechanism, falsifier, seeds, exact candidate list, grid, feature vintages, transforms, fold boundaries, training budgets, fallback, decisions, comparators and stopping rule. Include the original direction next to every reversal. An unchanged fingerprint reuses its result. A changed definition gets a new identity with a parent. Do not stop when a desired percentage first appears.

## New measurements before search

Apply the [feature engineering plan](features.md). Register a new input and an interaction, with matched baselines, publication checks and a falsifier. Revisit earlier mistakes without exposing the next label. Use the [football](features.md#football-research) or [basketball](features.md#basketball-research) research list for the selected owner. Document genuine engineering separately from mask counts, fits and cache hits. Report coverage barriers and retain small models when they win.

## Feature search coverage

Complete the authorized [incremental refresh](storage.md#incremental-feature-refresh) after cleanup. Freeze the current catalog and resolve historical evidence by decision clock through a [verified local reader](storage.md#local-feature-access). Count repeated materializations and supersets with the same as-known rows and semantics once in the search. Preserve genuinely changed definitions or observations as distinct versioned inputs. Index compatible definitions by origin, release time, sport, market, horizon and version. Preserve earlier and revised values separately. At each fold use only the versions available by the original decision clock. Keep rows, labels and matched controls sealed across storage changes.

For each family register additions to the mandatory sport, line and paired-price inputs, combinations across compatible families, recombinations with prior strong and weak alternatives, and leave-one-group-out ablations. Use matched budgets and identical folds. Freeze compatible pairs, higher-order subsets, negative controls, ordering, deduplication, limits and stopping rules before inspecting outcomes. Rotate uncovered families into later registrations. Fit all selection and transformations inside training folds. Check delayed releases and outcome masking. Preserve separate independent forward evidence.

Report the defined finite search space and constraints. Count distinct possible compatible combinations, registered, attempted, completed, reused, failed and deferred, with overlaps explained. Report attempted divided by possible for the same scope, by family and overall. Count retries once and proactive cache reuse separately from new work. Identify untouched combinations, incompatible pairs and other gaps with their reasons. Mark an unbounded or unknown denominator explicitly. Do not extrapolate a sampled search to all combinations. Archive location cannot remove an eligible trial from the denominator. Report search breadth and uncertainty with the selected result.

## Required comparisons

| Study | Test | Required adversarial check |
| --- | --- | --- |
| Archive and repricing | Re-evaluate all compatible saved joint team-score, margin and total laws at the sealed strikes. Compare direct sides, score thresholds and distributional probabilities | Reuse a binary decision only if target, direction, clock and input lineage match. Test sign reversal, equality, overtime and changed strikes |
| Selection and ablation | Re-run historical selectors inside training folds. Compare retained sets, all usable families, each family added and dropped, and preregistered interactions | Keep the same games, folds, availability rules, tuning opportunity and fallback. Count net flips, including regressions |
| New inputs | For every family, propose an as-known feature or record the source barrier. Test freshness, publication lag, missingness, revisions and prior residuals | Mask late updates, shift releases later, swap irrelevant actors or permute within comparable blocks. A negative control that wins triggers a leakage audit |
| Learners | Compare regularized linear and count models, Extra Trees, boosting, qualified neural models, joint score simulation, hierarchical and distributional challengers | Include a simple baseline and check held-out tail mass, discrete support, calibrated threshold probabilities and monotonicity across strikes |
| Calibration and blending | Compare raw, logistic, isotonic and supported conditional calibration. Test equal blends, convex stacks and learned gates fitted on inner chronological predictions | Compare against each member, ablate optional market features, freeze blend weights and thresholds, report fallback rates and direction errors |
| Cross-project tests | Compare transferred model classes, calibration, decision rules, masks, weighting and availability repairs with the local implementation | Refit inside local folds. Freeze the local comparison before scoring. Record the source and outcome in the [return template](contracts/transfer-template.csv) |
| All-Pro Panel | Compare three ballots, top-five models, prior roster, incumbent and market. Check direction, payout, turnout and errors on disagreements | Remove one family at a time. Compare a separately registered reserve with verified sport and price inputs, an earlier-only calibration and equal-weight controls. Do not convert an abstention into a win |
| Locks and repricing | Test weekly locks, reversed totals, issue custody and repricing in the receiving sport | Retain the native timing, game length, postseason, tie, push, void and settlement rules |
| Venue information | Compare combined sport and price models with and without earlier out-of-fold market errors against the fixed market control. Add line movement, exchange/book disagreement, time-to-start and liquidity separately | Remove auxiliary sources in turn, isolate stale prices and late openings, and test whether the gain survives on identical contracts |

Advance all feasible families each invocation. Prioritize measured bottlenecks from [current evidence](status.md). A completed return must do more than rename saved scores when new work is possible. Register new features, train genuinely new models and record fresh versus reused fits and interrupted tasks. Record a specific next experiment on any uncovered family.

## Minimum comparable search

Use the [shared method inventory](contracts/methods.json) to reconcile the scope of every full round. Include previous champions, failed methods, new transfers and a simple control. For ten optional feature groups added to the mandatory sport and price inputs the full NFL-style baseline has 1,023 nonempty masks. With four settings, two recency rules, two targets and three inner origins and one final training fit per family, eight families would require 654,720 ordinary annual fits before controls. Local group and origin counts can differ. Register the true denominator, unsupported combinations and a verified continuation point. Never count output markets or calibrations as extra base fits. Compare the same transforms and fold identities across engines.

## Chronology and diagnostics

Use rolling-origin outer predictions and inner time-ordered folds for feature selection, missing-data handling, scaling, estimation, stopping, threshold optimization, calibration and blend fitting. Require settlement and source-publication cutoffs inside each fold. Purge overlapping outcomes and simultaneous game leakage. Persist imputer, scaler, transforms, estimator and calibrator together. Scale all continuous and newly engineered inputs, preserve categorical and indicator semantics, handle constants and nonfinite values, and check out-of-range behavior. Capture convergence warnings. Repair causes, rerun affected folds and withhold unqualified fits.

Estimate a coherent joint distribution of team scores. Derive winner, margin, total and settlement probabilities, including tie or push mass where applicable. Check symmetry under team reversal and monotone exceedance across the ladder. Compare against market-specific heads. Evaluate whether the error comes from location, dispersion, skew, dependence, pace or availability. Keep a score model’s implied answer distinguishable from the selected side model.

## Three separate outputs

1. **Accuracy** sets the ranking in [model selection](models.md). Report trials, common-game flips, paired intervals and exposure.
2. **Market evaluation** compares prices, matched direction, line movement and consensus by native predicate. Convert decimal odds to reciprocals and normalize over a complete mutually exclusive outcome set for the no-vig benchmark. Preserve the quoted payout separately. Do not normalize incompatible or incomplete markets.
3. **Economic diagnostics** use executable price, verified volume, fee version, slippage, settlement, void and push terms. On one unit of stake, expected net before costs is winning probability times gross payout plus refund probability minus one. Subtract documented costs in the same units. Missing execution evidence leaves net value unavailable. Keep historical marks and feasible executions distinct. Price rankings, return, closing-line movement and confidence filters never select the accuracy champion.

Publish a sanitized entry for every transfer and local test with registration hash, parent, exposure, jurisdiction, cohort hash, results and disposition. Keep private recipes and raw observations out of the ledger. Write immutable records by sport and run so simultaneous owners preserve each other’s work. A null result with a verified mechanism is a valid scientific outcome.
