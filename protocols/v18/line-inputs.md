# Use the quoted line and both payouts in the model

Apply the [four-venue model and market-error protocol](venue-models.md) to new studies. For Polymarket US only, validate and select on FanDuel’s 2025–26 quotes alone. Freeze the choices and test on 2026–27 Polymarket US contracts alone. Use each other venue’s own quotes in both phases. Compare sport-only, market and error-corrected models. Preserve historical, validation and verified forward boards separately.

Start with the [Kalshi coverage audit](kalshi.md). For each sport, venue, game, market and cutoff, predict the question a reader can actually take. Pass the sealed target into inference every time. Require a study that uses the actual line where applicable **and both quoted payouts as predictors** during fitting and inference. Keep an independent comparison that learns without market inputs. Merely grading a score forecast against a line gives no evidence that the model learned from prices.

## Bind one question

Use the [line and price rules](markets.md) before evaluating a model or seeing an outcome. Preserve game revision, market, venue, cutoff, source, full-game period, side order, strike, predicate, settlement, timestamp, menu version and both offered payouts on the target. Keep native and provider evidence distinct. Keep an explicit draw, equality, push, overtime, void or refund rule when applicable.

| Market | Model inputs at the selected cutoff |
| --- | --- |
| Winner | Named team or registered binary predicate and the quoted returns for each side. Include a draw price when required. A straight winner has no point line. Never invent a zero handicap. |
| Spread | Actual signed handicap for the named side, both side labels and their own offered payouts. For a native contract keep the exact threshold and strict or inclusive comparison. |
| Total | Actual points threshold, Over and Under or the native predicate, and both quoted payouts in that order. Preserve the equality rule. |

For example, a hypothetical home team at −3.5 with gross returns of 1.91 home and 1.97 away gives a spread model three numeric inputs before any derived features. Moving to −4.5 changes the question. Holding −3.5 and changing the returns still changes the input. Recompute the prediction with the frozen fitted pipeline in either case. Never carry over a previous side, confidence or vote as the answer to a different quote.

Score and distribution models with no learned market features must still convert their frozen predictions to the exact target before a pick. Apply the settlement rule to the predicted distribution. Keep any model-based interpolation clearly separate from actual quoted evidence. A classifier that cannot answer another line has a gap on that line. Reprice each delegate and each of the five model choices separately before comparing or voting. Never change a signed prior decision.

## Build features from information available then

- Retain the original prices, units, precision, fees and available size privately. Normalize offered gross returns to decimal payouts including stake. A unit-payoff binary bought at an executable ask of 0.40 has a gross return of 2.50 before fees. Require the actual coherent opposite price under the venue’s matching rules. Never force the implied probabilities to sum to one by fabricating a second price.
- For a complete set of mutually exclusive, exhaustive outcomes with compatible settlement, calculate each raw implied probability as 1 divided by the gross payout. Overround is their sum minus one. Divide each raw probability by the sum for a no-vig comparison. Label conditional probabilities when pushes refund stakes. Keep fees and exchange spreads distinct from sportsbook margin. Preserve raw payouts alongside any normalized estimates.
- Measure age of the snapshot and of each side at the decision. Preserve update, first availability and retrieval clocks independently. Reject a late, withdrawn, crossed or mismatched pair. Never feed a nearest-late replay or a later closing line to an earlier model.
- Measure signed line movement from a verified opening and prior cutoffs using a consistent team orientation. Measure payout and probability changes only on the same strike, source, predicate and terms. Retain elapsed time, gaps and prior observations. Derive rolling ranges and volatility only from the history available by the cutoff. Record alternate menu depth, strike spacing and dispersion. Compare across venues only on aligned questions and keep each venue’s actual input separate.
- Test interactions with sport-specific matchup strength, availability and replacement quality. Include travel and rest in basketball and eligible weather in football. Compare every interaction with its separate components. A missing opening or a thin menu needs a missingness flag and a separate control.

## Compare the contribution of each input

Within the [five training seasons](seasons.md), use expanding folds, training-only transformations and out-of-fold predictions. Register the comparison before evaluation. Fit all applicable model families and compare these variants on identical, clock-eligible questions.

1. A market-only control and a separate price-free model trained without market features or market-derived targets.
2. The same base inputs plus the actual line alone where meaningful. Mark this comparison inapplicable for a straight winner.
3. The evaluated line where present plus **both payouts**, then test adding implied and no-vig probabilities, overround and quote age.
4. Add paired movement, rolling changes and menu dispersion. Remove each group in turn.
5. Add matchup interactions, then remove the market block, each interaction and each underlying component independently.

Report incremental spread and total accuracy separately, correct counts, denominators, paired changes, calibration, uncertainty, coverage and failures for every cutoff. Keep winner results separate. Use only 2025 validation to select any variant. Freeze the fitted state and choices before testing on 2026. A previously exposed test remains a replay. Never revise a selection using its test performance.

## Gaps and publication

Report unavailable training prices separately by training year, market, venue and cutoff. Missing historical input blocks a direct price-aware fit for those rows. Do not substitute another year, a different book, a weekly line, an unpaired side or future evidence. Report partial studies on shared support beside the full census. Preserve a separately qualified price-free fallback and label it. If the question itself is unsupported, keep score-only output separate from a wager.

Record target and feature hashes, fit schema, applied input groups, exclusions, age and fallback at inference. In the [model summary](features.md#what-this-model-uses), say whether the model learned from the line, both payouts, movement or none of these. Keep exact private transformations, credentials and restricted observations out of public releases.

## Check the adapter

Use [the two-sided example](reference/price_features.py) and its [invented test cases](reference/test_price_features.py) to verify price orientation, both payouts, overround, quote age and comparable movement. A provider menu can change its primary handicap. Keep the total change across a repriced menu distinct from a price difference at a fixed strike. Test a changed line with constant payouts, changed payouts with a fixed line, and reversal of team orientation. Check the input vector and prediction lineage, even when the chosen side stays the same.

The caller authenticates the raw observations, settlement, fees, side identity, schedule revision and first publication time. This reference handles two-way outcomes. Use a separately qualified complete outcome set when a draw is possible. Build the longer rolling history, cross-venue comparisons, menu features and learned interactions from their own verified observations. The example creates no production predictions.
