# V18 season boundaries and re-evaluation

Apply the [four-venue model and market-error protocol](venue-models.md) to new studies. Select and grade each venue on its own quotes. Compare sport-only, market and error-corrected models. Preserve historical, validation and verified forward boards separately.

**[Kalshi coverage first](kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data. NFL validation covers 285 games including 13 postseason games. Preserve 207 NFL finals plus the distinct 208th final as historical replay, then append by game ID.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

These windows replace all earlier training, weighting and selection rules for new Janus work. Retain all five independent project histories. A season belongs to the year it starts, even when the last game occurs in the next calendar year.

| Competition | Train models and transformations | Validate and select | Test the frozen selection |
| --- | --- | --- | --- |
| NFL and FBS | 2020, 2021, 2022, 2023, 2024 | 2025 | 2026 |
| NBA and Division I men and women | 2020–21 through 2024–25 inclusive | 2025–26 | 2026–27 |

Keep postseason games with their season. Retain the NFL’s weekly and flex versions and Circa rules, both college divisions, FBS–FCS, bowls, CFP, the NBA Cup and its separate final, play-in and playoffs. Reconcile the official calendar, IDs and settlement rules separately in each sport.

## How to repeat earlier work

1. Inventory every parent run, forecast, model, calibration, blend, vote, election, threshold, feature, fallback, price and issue. Retain the old record with its original evidence label. List a disposition for every entry. Use **reusable** only for an exact match to the new definition and input, clock, training, feature, configuration and software hashes. Otherwise mark **refit**, **reconstruct**, **blocked** with a reason, or **superseded** with the replacement ID. Do not give old performance a new label.
2. Build the official ledger for each season, including unsupported rows. Recompute eligibility at every clock and venue. A season with only final scores can support an appropriate score model or prior. Missing historical lines prevent direct side fits for those rows. List each lost game, family and feature. Keep partial studies separate. No replacement prices, hidden exclusions or invented earlier inputs.
3. Use only settled training seasons for fitting, including imputers, clipping, feature selection, calibration, stacking, thresholds learned from data, score distributions and policies. Use expanding inner origins at the 2022, 2023 and 2024 season starts with earlier settled labels, then fit the final base models on 2020–24. Fit meta-models only on honest earlier out-of-fold predictions from training. Preserve each model’s own feature clocks. Purge overlaps and concurrent outcomes. For basketball use corresponding season starts.
4. Use the single 2025 validation season to compare the registered alternatives on identical decisions, rank the five choices, elect delegates, compute the registered voting points and select policies. Run each comparison separately for winner, spread and total at each target venue. Keep the precise count, denominator, fallback rate, paired losses and gains, calibration, temporal stability and blocked uncertainty. Do not average 2024 and 2025. No sensitivity weights may change selection.
5. Freeze a durable record of input manifests, estimators, transforms, settings, rank, tie rules, reserves, delegations and weights before joining any 2026 results. The exact same fitted state must emit validation and test predictions. Never retrain on validation. A frozen feature rule can read a published pregame fact at its valid cutoff. A future answer, later revision, recalibrated parameter or test-driven choice is prohibited. Identify any profile using earlier settled games. Preserve a strict frozen-history comparison when testing rolling features.
6. Test the frozen choices on every eligible completed 2026 game. For NFL retain the 207-final snapshot, append new verified finals separately and show the expanded total. Reconcile coverage, quote gaps, pushes, official missing games and unsupported features. Do not use test results for model choice, repaired votes, sign reversals, cutoff choices, promotion or a second attempt at the same holdout. Record pre-existing exposure. A previously viewed season is a retrospective test. Independently verified forward issues require genuine on-time receipts.
7. Keep any post-test hypothesis in a dated exploratory register. Validate it on a fresh predeclared period. Preserve losing studies and reject a supposed gain from a changed denominator. Keep earlier issues, prices and public archives immutable. Existing jobs must finish under their original rules and receive explicit migration dispositions afterward.

## Release checks

Fail closed on a fit using validation rows, a roster chosen on test results, a missing freeze, silently missing seasons or a duplicate game. Assert that changing test labels cannot change selection, probabilities or the freeze digest. Changing validation outcomes may change the chosen roster but must leave fitted parameters intact. Verify that early and exact prices remain separately scored. Report coverage by start year, phase, market, venue and cutoff. Keep the [accuracy targets](accuracy-priorities.md), [injury comparisons](injuries.md), [algorithm leaderboard](algorithms.md), [caucus](caucus.md) and [Stories](stories.md) intact.
