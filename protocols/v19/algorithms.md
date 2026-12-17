# Algorithm search and reporting

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Train, tune and evaluate at least **25 distinct scikit-learn algorithms per sport**. Run this search independently for NFL, FBS, NBA, Division I men and Division I women. Report the count separately for spreads and totals. Both markets must reach the minimum. Target **75% accuracy independently for winner, spread and total at each venue**. Preserve the actual result, denominator, uncertainty and shortfall when a target remains unmet. Winner results cannot satisfy a spread or total target.

## Register all 28 candidates

| Family | Required candidates |
| --- | --- |
| Linear and regularized | Logistic Regression, Linear Regression, Ridge, Elastic Net, Orthogonal Matching Pursuit, ARD Regression, Partial Least Squares |
| Robust and distributional | Huber, Theil–Sen, RANSAC, Quantile Regression, Poisson Regression |
| Trees | Decision Trees, Random Forest, Extra Trees, AdaBoost, Gradient Boosting, Histogram Gradient Boosting |
| Kernel and distance | Support Vector Machines, Gaussian Processes, K-Nearest Neighbors, Nearest Centroid |
| Probabilistic | Gaussian Naive Bayes, Bernoulli Naive Bayes, Linear Discriminant Analysis, Quadratic Discriminant Analysis |
| Neural | Multilayer Perceptrons, Perceptrons |

The [identity registry](contracts/algorithms.json) extends the [method inventory](contracts/methods.json). A classifier and regressor for the same algorithm count once. So do different seeds, solvers, preprocessing options, targets, feature sets, hyperparameters, calibration maps, clocks and aliases. Trace wrappers to the fitted base algorithm. An Elastic Net configured as ordinary least squares cannot earn another identity for that fit. A new independent method needs a registered definition and alias review before counting. Keep the [All-Pro Panel](caucus.md) family structure separate from this count.

Include XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow as additional families outside the minimum. Blends, stacks, votes, policies, ablations, controls and reruns earn no extra algorithm credit. Cover all applicable candidates even after reaching 25. Publish a reason and next action for every failure, deferral and exclusion. A method with one unsuitable target still needs testing on appropriate targets.

## Run the search

1. Freeze the [official ledger](coverage.md), line and settlement predicates, timing basis, feature versions, folds, controls, tuning budgets and trial IDs before opening held results. Use all nine cutoffs and four venues. Reprice a compatible score distribution at each supported line. Keep incompatible questions separate.
2. Train rolling-origin models with nested earlier-only tuning. Fit preprocessing, clipping, imputation, scaling, regularization, dimensionality reduction, feature selection, stopping rules, thresholds and probability calibration inside training folds. Use only inputs known by the decision deadline and outcomes already settled before each training origin. Purge overlapping labels and simultaneous-game leakage. Check solver convergence, finite predictions and valid support. Fit each meta-learner on earlier out-of-fold predictions. Never reuse an outer holdout as an inner tuning fold.
3. For every applicable algorithm test direct classification, separate and joint team scores, margin, total and predictive distributions. Map predictions to the exact sealed line. For example, use nonnegative counts for Poisson, training-fitted indicators for Bernoulli and calibrated distances for margin-only methods. Check tail support, push mass, quantile ordering and calibration. Document unsupported heads. Never turn an uncalibrated score or vote share into a probability.
4. Compare full and reduced feature sets, sparse selectors, nonlinear interactions, combinations and recombinations across every available [feature family](features.md). Include injury impact and replacement production. Start from sport inputs, the evaluated line and both payouts. Add each optional group separately, drop each optional group in turn and remove each important interaction. Keep budgets comparable, preserve stricter local grids and reconcile [attempted versus possible trials](frontier.md#feature-search-coverage).
5. Build cross-family ensembles with blending, stacking, weighted voting and complementary-error selection. Measure disagreement on earlier folds. Against the best single model, incumbent, market and each panel vote, report both right, full only, comparator only and both wrong. Refit without each member using the same folds and budget. Report the signed accuracy change in percentage points, calibration change, coverage, marginal compute cost and lost or recovered errors. Retain harmful and null contributions.
6. Allocate a first pass to every feasible identity before concentrating on earlier winners. Prioritize promising unexplored combinations using earlier folds alone. Bound native threads, respect the [worker and cost rules](execution.md), checkpoint verified results and resume missing work. Reuse only exact data, label, clock, fold, transform, code and configuration matches. Report new and reused fits separately. A resource stop leaves partial coverage.

## Publish the complete leaderboard

Publish an aggregate table and downloadable rows in every edition. Include every registered algorithm and external family, individual configuration and ensemble with a stable public ID. Retain failures and skipped rows in the same inventory. Show public settings, attempts, successful fits, reuse, best validated configuration, selected feature families, targets, calibration, reasons for exclusions and incremental ensemble contribution. Keep exact fitted state, private inputs, restricted recipes and trial receipts private.

- **Per cutoff.** Separate project, venue, market, contract design and evidence basis. Use identical sealed questions and controls, including game revision, line, payout terms and deadline. Show official, eligible, graded, correct, direct, fallback and unresolved counts, reasons, coverage, unrounded accuracy, rank and paired change. Display incomplete entries without rank. A fallback requires prior registration and a known line. A fallback-only result cannot establish that the algorithm was evaluated.
- **Across cutoffs.** Register the same procedure or an earlier-selected cutoff policy before evaluation. Average the nine cutoff scores equally, requiring complete matched results for each. A missing cutoff leaves this ranking unavailable. Never assemble an oracle from the nine held winners. Count repeated observations as dependent and keep all clocks for a game in one resampling block.
- **Chronology.** Follow [model selection](models.md). Train on start years 2020 through 2024 only. Rank on 2025 alone. Resolve ties by comparable Brier loss across the entire tie group, then stable ID. Lock final models and policies, then test once on 2026 without refitting. Preserve exposure, weekly and forward records separately.
- **Uncertainty and stability.** Show per-season results, rank ranges by fold and cutoff, Brier, log loss, reliability bands, Wilson intervals for individual counts and paired week or slate block intervals for gains. Disclose sparse blocks, repeated search and multiplicity corrections. Show unavailable values explicitly. Report distinct qualified identities at each cutoff and across all nine for each venue. A partial panel cannot establish full coverage.

## Reproduce the accounting

Run `python3 -B protocols/v19/reference/test_algorithm_ledger.py` from the repository root. The [offline audit](reference/algorithm_ledger.py) consumes authenticated on-time validation records after the [official coverage audit](reference/game_ledger.py). Use one project, venue, design and market per call. The [synthetic tests](reference/test_algorithm_ledger.py) show the input contract.

Supply a unique sealed question ID per eligible binary decision. Season means starting year. Record the last training or selection evidence time, latest input time, positive-side probability if comparable, and direct or fallback status. Each trial represents one preregistered procedure with a unique evidence receipt and the number of inner configurations evaluated. Pass qualified aliases under their registry names. Use separate records for failed attempts. Review the receipt against the actual estimator, fold provenance and preprocessing before assigning verified or reused status.

The audit reports matched ranks, counts and gaps. Its breadth flag covers only the 25-method accounting check on that panel and requires a disposition for all 28 identities. Use `contribution` for matched full versus drop-one comparisons. The production adapter must still verify timestamps and signatures independently, reconcile missing games, estimate blocked uncertainty and apply the [acceptance checks](acceptance.md). Synthetic test results never enter a real leaderboard.
