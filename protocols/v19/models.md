# Select by accuracy and verify out of time

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Count distinct algorithms

Apply the [algorithm register](contracts/algorithms.json) and [comparison rules](algorithms.md). The eight-family study remains the incumbent comparison. Every sport must separately train, tune and evaluate at least 25 distinct scikit-learn algorithms. Different settings, seeds, inputs, target heads, classifiers and regressors within one algorithm share an identity. Count external libraries separately. A qualification smoke test cannot certify a held-season result. Keep missing and losing entries in the public leaderboard.

Rank independently by **competition × venue × market × cutoff × contract design × evidence basis**. Winner, spread and total may have different leaders. Never select on training performance, expected profit, return, the size of winning wagers, selective confidence or a variable subset. Use only validation results for this ranking. Publish historical and verified forward results in [separate boards](dashboard.md#three-leaderboards-for-each-venue), with exposure labels and denominators. Keep the best ordinary policy, unrestricted leader and market control visible even when identical.

At each authorized refresh, append verified finals by game ID. Re-evaluate the best 100 historical models and other eligible challengers per venue, market and cutoff on identical targets. If fewer qualify, report the exact count. Show five distinct historical leaders and their current picks at the selected line where supported. Keep these exposed standings separate from the frozen validation lineup and its prospective decisions. Sign no retroactive issue. Show correct over all official finals before matched correct over graded.

## Training source and historical rank

Apply the [two-book comparison](venue-models.md#compare-the-two-sportsbooks) before publishing the five historical picks. Deduplicate identical fits and ballots. Give both training sources access to every rank. Compare source-matched specifications separately from the best models within each book. Keep validation, replay and issued lineups independent. When older saved predictions lack a restorable state, display the historical evidence and explain why that model cannot price a new game.

## Separate the records

| Track | Eligible evidence and use |
| --- | --- |
| Training and validation | Train on 2020–24 by start year, including postseason. Fit preprocessing and all learned parameters on earlier training rows. Compare fixed candidates on the single 2025 validation season. Rank by correct calls, comparable Brier and stable ID. |
| Current test | Evaluate the frozen 2025 choice on every completed 2026 football or 2026–27 basketball game. Use the identical model state. No refit, reselection or use of results to adjust policies. Flag previously seen outcomes. |
| Archived, season-selected | Preserve earlier exposed policies and their prices, rankings, records and trial counts in a separate historical view. Use a dated alias and never count archived records as blind tests. |
| Earlier-only weekly | Preserve each actual prior lock and its fit vintage. A reconstructed lock remains separate. Use only the frozen V19 choice and cutoff-eligible facts for new V19 tests. |
| Independent forward | Count only genuine original issues produced after preregistration and policy freeze, with permitted inputs, immutable on-time delivery and independently checked settlements. Stratify by policy version. Print zero when none have settled. |

Use **available-at-decision** validation for the forward lineup. Report the closest historical results alongside it under identical instructions, with their own leaders, offsets, coverage and later counts. A model chosen using subsequent quotes cannot retroactively lead a decision. Show a newly registered model as provisional until the relevant evaluation exists.

## One denominator for every rival

1. Seal the comparison universe before scoring. Bind sorted row IDs including game revision, question, basis, cutoff, selected contract and strike, source state and terms. Join the verified result as a separate version. Record SHA-256 and exact exclusions. All contenders and the fixed benchmark receive the identical row keys, even when two unequal samples have the same size.
2. Require a forced side per eligible binary game. A predeclared, causally available fallback for a **known** line may complete a policy. Log it and show the standalone direct count and fallback count. An incomplete candidate is unranked on that panel. A missing target remains in the census. Display partial diagnostics without rewarding smaller samples. Never shrink all contenders to a candidate’s convenient subset.
3. Sort by correct calls on the sealed validation set. For an accuracy tie use lower Brier only if the entire tie group provides comparable probabilities. Apply preregistered stable ID next. Retain ties in the audit. Assign the first five distinct full side vectors to the five roles and list equivalent aliases privately. Keep controls clearly marked when they win. If fewer than five qualify, show gaps rather than another copy of the leader.
4. Give each of the five selected policies its **own winner, spread and total outputs** where supported, even when its ranking came from another question. Bind the corresponding fitted head and market-specific rank, show unranked companion calls as such, and explain unavailable heads. Also provide each market’s own top five. Never imply rank 2 in three different markets is one model. Use stable model identity across switches.
5. Report within-venue full eligible cohorts, common all-three and all-four intersections, and pairwise provider overlaps. A head-to-head improvement needs the same target predicate. Freeze comparator probabilities and tie rules. Leave price-only support, different strikes and score-only forecasts in their own views.

## Evaluate the vote as a challenger

Use the [shared All-Pro Panel procedure](caucus.md) in all five projects. Select contenders on earlier local validation, record each family’s availability, and publish the ranked and direct alternatives separately. For a common binary cohort, report both correct, only the individual correct, only the vote correct and both wrong. The vote’s gain is its sole wins minus its sole losses. Pair every challenger with the incumbent and the market before considering an upgrade.

An ensemble improves accuracy only when the members correct enough different errors. Count repeated decisions, common residual errors, direct turnout by family and directional imbalances. Test a genuine reserve and calibrated specialists with fixed eligibility on earlier chronological folds. An exchange candidate enters as a local challenger and must pass the [transfer gates](exchange.md). Use the same frozen selection rule for a loss as for a gain.

## New inputs and ensembles

Use the [feature engineering guide](features.md) to build new measurements and interactions. Compare sparse and broad models with identical budgets and controls. For cross-family blends and stacks, train each new stage only on earlier out-of-fold inputs. Test the contribution of every constituent against its inclusion cost, lost coverage, shared mistakes and strongest individual alternative. Preserve input provenance, forecast lineage and the actual fallback for [public model summaries](features.md#what-this-model-uses).

## Selection across feature versions

Apply the [feature search checks](frontier.md#feature-search-coverage) before election. Pin the exact feature generation used for each prediction. Resolve historical folds using the evidence clock, independent of the current catalog pointer. When an [incremental refresh](storage.md#incremental-feature-refresh) adds rows, separate coverage changes from decision changes on identical rows. Multiple encodings of the same observations earn no extra votes or trials. Compare the trial registry, versioned feature IDs, as-known rows and matched controls across storage migrations. Require the same eligible population and common-row hashes. Preserve unavailable trials as unresolved and repair access. A partial search must show its attempted and possible scope, gaps and selection exposure. Never promote an unevaluated contender or convert reuse, an in-sample search or a retrospective replay into prospective evidence.

## Scoring and claims

For each panel show correct over all official finals, eligible, paired, menu-certified, issued, graded, ungraded by reason, direct, fallback, model and control correct/graded, percentage and paired percentage-point change. Include counts for both right, model only, control only and both wrong. Report a 95% Wilson interval, Brier and log loss for supported probabilities, calibration by reliability band, paired week/slate-block bootstrap intervals and sensitivity to dependence and repeated search. Use a registered family-wise procedure such as Holm for declared comparisons. Disclose when there are too few independent blocks. A point lead alone does not prove an edge.

Apply [Accuracy priorities](accuracy-priorities.md) separately to spreads and totals. Compare unrounded accuracy with 66.9%, then 70%, then 75%. Report the separate 75% winner objective at each venue. For a fixed binary cohort with G graded and C correct, the additional correct calls needed at threshold t are **max(0, ceil(t × G) − C)**. Use t = 669/1000, 7/10 or 3/4. Show shortfalls separately in validation and testing. With U unresolved but known binary outcomes in N, show bounds C/N to (C+U)/N. Unknown eligibility stays separate. Zero graded is unavailable. A partial cohort cannot establish season-wide performance.

**Best observed** means leading the described scored cohort. **Proven best within a registry** requires the finite rival list, identical rows and rules, and no missing ballots or ties that could reverse the claim. **Forward evidence** requires a frozen record and uncertainty against the named independent control. Menu certification is a different assertion. Publish negative and null results.

## Independent verification

A separate read-only verifier reconstructs the selected policy ID, training end, fold memberships, feature release clocks, original delivery hash, contract predicate, target seal and result from immutable records. Check freeze ≤ calculation ≤ issue ≤ D, availability and target observation ≤ calculation, issue strictly pregame and settlement after issue. A receipt recorded retrospectively cannot qualify. Compare verifier and producer row hashes and disagreement counts. Quarantine mismatches, record corrections append-only and retain the old scorecard. Freeze the candidate list, decision rule, analysis calendar and review boundary before first forward use. Never promote automatically on a favorable look.

[Frontier trials](frontier.md) · [Market comparisons](markets.md) · [Official game ledger](coverage.md)
