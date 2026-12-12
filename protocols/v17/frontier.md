# Research plan for each return

The first question for every challenger is whether it makes more correct decisions than the incumbent and the market on the same unseen games. Report changes on common rows independently from the benefit of recovering more games. Price and economic analysis follow accuracy.

## Review and register

Import the [transfer procedure](../v15/transfer.md) and read all new [ledger entries](../v15/transfer-ledger.jsonl) since the last authenticated checkpoint. Inventory every historical feature group, selection, ablation, fitted transform, direct classifier, score law, calibrator, ensemble, blend, threshold, inversion and fallback. Give each a fingerprint, compatible population, exposure record and disposition. Preserve failed and neutral trials so the next run can avoid a known dead end.

Before inspecting a new batch’s outcomes, freeze a finite private registry using the [trial fields](contracts/trial-template.csv). Specify an error mechanism, falsifier, seeds, exact candidate list, grid, feature vintages, transforms, fold boundaries, training budgets, fallback, decisions, comparators and stopping rule. Include the original direction next to every reversal. An unchanged fingerprint reuses its result. A changed definition gets a new identity with a parent. Do not stop when a desired percentage first appears.

## Feature search coverage

Complete the authorized [incremental refresh](storage.md#incremental-feature-refresh) after cleanup. Freeze the current catalog and resolve historical evidence by decision clock through a [verified local reader](storage.md#local-feature-access). Count repeated materializations and supersets with the same as-known rows and semantics once in the search. Preserve genuinely changed definitions or observations as distinct versioned inputs. Index compatible definitions by origin, release time, sport, market, horizon and version. Preserve earlier and revised values separately. At each fold use only the versions available by the original decision clock. Keep rows, labels and matched controls sealed across storage changes.

For each family register standalone tests, combinations across compatible families, recombinations with prior strong and weak alternatives, and leave-one-group-out ablations. Use matched budgets and identical folds. Freeze compatible pairs, higher-order subsets, negative controls, ordering, deduplication, limits and stopping rules before inspecting outcomes. Rotate uncovered families into later registrations. Fit all selection and transformations inside training folds. Check delayed releases and outcome masking. Preserve separate independent forward evidence.

Report the defined finite search space and constraints. Count distinct possible compatible combinations, registered, attempted, completed, reused, failed and deferred, with overlaps explained. Report attempted divided by possible for the same scope, by family and overall. Count retries once and proactive cache reuse separately from new work. Identify untouched combinations, incompatible pairs and other gaps with their reasons. Mark an unbounded or unknown denominator explicitly. Do not extrapolate a sampled search to all combinations. Archive location cannot remove an eligible trial from the denominator. Report search breadth and uncertainty with the selected result.

## Required comparisons

| Study | Test | Required adversarial check |
| --- | --- | --- |
| Archive and repricing | Re-evaluate all compatible saved joint team-score, margin and total laws at the sealed strikes. Compare direct sides, score thresholds and distributional probabilities | Reuse a binary decision only if target, direction, clock and input lineage match. Test sign reversal, equality, overtime and changed strikes |
| Selection and ablation | Re-run historical selectors inside training folds. Compare retained sets, all usable families, each family added and dropped, and preregistered interactions | Keep the same games, folds, availability rules, tuning opportunity and fallback. Count net flips, including regressions |
| New inputs | For every family, propose an as-known feature or record the source barrier. Test freshness, publication lag, missingness, revisions and prior residuals | Mask late updates, shift releases later, swap irrelevant actors or permute within comparable blocks. A negative control that wins triggers a leakage audit |
| Learners | Compare regularized linear and count models, Extra Trees, boosting, qualified neural models, joint score simulation, hierarchical and distributional challengers | Include a simple baseline and check held-out tail mass, discrete support, calibrated threshold probabilities and monotonicity across strikes |
| Calibration and blending | Compare raw, logistic, isotonic and supported conditional calibration. Test equal blends, convex stacks and learned gates fitted on inner chronological predictions | Compare against each member, remove market inputs, freeze blend weights and thresholds, report fallback rates and direction errors |
| NFL transfer | Test weekly locks, original versus reversed totals, per-model issue custody, disagreement and contract repricing in each receiving sport | Transfer a method, never a fitted winner. Refit local folds and verify a matched improvement against the local incumbent |
| Venue information | Compare sport-only, market-only, combined and market-residual models. Add line movement, exchange/book disagreement, time-to-start and liquidity separately | Leave the target source out, isolate stale prices and late openings, and test whether the gain survives on identical contracts |

Advance all feasible families each invocation. Prioritize measured bottlenecks from [current evidence](status.md). A completed return must do more than rename saved scores when new work is possible. Register new features, train genuinely new models and record fresh versus reused fits and interrupted tasks. Record a specific next experiment on any uncovered family.

## Chronology and diagnostics

Use rolling-origin outer predictions and inner time-ordered folds for feature selection, missing-data handling, scaling, estimation, stopping, threshold optimization, calibration and blend fitting. Require settlement and source-publication cutoffs inside each fold. Purge overlapping outcomes and simultaneous game leakage. Persist imputer, scaler, transforms, estimator and calibrator together. Scale all continuous and newly engineered inputs, preserve categorical and indicator semantics, handle constants and nonfinite values, and check out-of-range behavior. Capture convergence warnings. Repair causes, rerun affected folds and withhold unqualified fits.

Estimate a coherent joint distribution of team scores. Derive winner, margin, total and settlement probabilities, including tie or push mass where applicable. Check symmetry under team reversal and monotone exceedance across the ladder. Compare against market-specific heads. Evaluate whether the error comes from location, dispersion, skew, dependence, pace or availability. Keep a score model’s implied answer distinguishable from the selected side model.

## Three separate outputs

1. **Accuracy** sets the ranking in [model selection](models.md). Report trials, common-game flips, paired intervals and exposure.
2. **Market evaluation** compares prices, matched direction, line movement and consensus by native predicate. Convert decimal odds to reciprocals and normalize over a complete mutually exclusive outcome set for the no-vig benchmark. Preserve the quoted payout separately. Do not normalize incompatible or incomplete markets.
3. **Economic diagnostics** use executable price, verified volume, fee version, slippage, settlement, void and push terms. On one unit of stake, expected net before costs is winning probability times gross payout plus refund probability minus one. Subtract documented costs in the same units. Missing execution evidence leaves net value unavailable. Keep historical marks and feasible executions distinct. Price rankings, return, closing-line movement and confidence filters never select the accuracy champion.

Publish a sanitized entry for every transfer and local test with registration hash, parent, exposure, jurisdiction, cohort hash, results and disposition. Keep private recipes and raw observations out of the ledger. Write immutable records by sport and run so simultaneous owners preserve each other’s work. A null result with a verified mechanism is a valid scientific outcome.
