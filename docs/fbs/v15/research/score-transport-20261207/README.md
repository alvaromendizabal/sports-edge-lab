# FBS score-distribution validation on the V162 production targets

The 76 V162 feature-removal tests found that the football score forecast consistently helped when picking spreads. Removing it cost 12 and seven correct calls on certified spreads in 2025 and 2026, and 14 and 24 calls on observed spreads. Removing opponent-adjusted scoring cost another six and ten certified spread calls in its separate test. Totals behaved differently. Removing the native price-curvature terms improved certified totals by one and 14 calls, while removing the eight-game team scoring input improved observed totals by seven and eight.

Across 38 pairs of season-specific removals, nine improved accuracy in both years and ten reduced accuracy in both. Twelve changed direction. Seven tied the complete model in at least one year. [Every pair of feature-removal results](prior-feature-results.csv)

[Updated scorecards on all nine newly certified V163 targets](revised-targets.md)

## Testing the score forecasts directly

Three registered V163 policies repriced the retained paired home and away score distributions on V162’s target manifest. The three inputs were football ridge models trained from 2016 and 2020, and Extra Trees trained from 2020. Each policy used predictions made for an entirely held-out year. Every week, predictions and actual scores from earlier FBS games supplied the errors used to price the next set of contracts. Two policies selected the 160 most comparable previous games by expected total, expected margin and disagreement between the three score forecasts.

The most accurate of the three methods by population appears below. The V162 held-week classifier leaders have different registered recipes and remain separately identified. The figures describe the V162 production target manifest before subsequent rival-quote work. Each line decision uses the exact T−15 market. The historical scorecards contain zero as-issued decisions.

| Season | Market and proof | Best of the three | Correct / graded | Model / Kalshi (matched games) | V162 comparison policy on selected population |
|---|---|---|---:|---:|---:|
| 2025 | Winner, established | Learned weights, 160 comparable games | 462/606 | 370 / 371 (505) | 468/606 |
| 2025 | Spread, certified | Equal weights, all calibration games | 125/227 | 125 / 118 (227) | 113/227 |
| 2025 | Total, certified | Equal weights, all calibration games / Learned weights, 160 comparable games and native price | 105/196 | 105 / 108 (196) | 102/196 |
| 2025 | Spread, observed | Equal weights, all calibration games | 207/391 | 207 / 198 (391) | 204/391 |
| 2025 | Total, observed | Learned weights, 160 comparable games and native price | 200/356 | 200 / 199 (356) | 192/356 |
| 2026 | Winner, established | Learned weights, 160 comparable games and native price | 695/901 | 582 / 591 (780) | 704/901 |
| 2026 | Spread, certified | Equal weights, all calibration games | 317/621 | 317 / 315 (621) | 327/621 |
| 2026 | Total, certified | Learned weights, 160 comparable games and native price | 263/558 | 263 / 270 (558) | 294/558 |
| 2026 | Spread, observed | Equal weights, all calibration games | 454/897 | 454 / 458 (897) | 471/897 |
| 2026 | Total, observed | Learned weights, 160 comparable games | 434/892 | 434 / 444 (892) | 462/892 |

In 2026 the equal-weight policy won 317/621 certified spreads against Kalshi’s 315. The model corrected 163 market misses and lost 161 games the market called correctly. The 95% paired week-block interval was −3.8 to +4.3 percentage points. None of the three score-distribution policies exceeded Kalshi on 2026 certified totals. The earlier V162 held-week classifier leaders on certified contracts remain 327/621 spreads and 294/558 totals on these contracts. The 2024 native denominator was zero, leaving the canonical two-year selection and all annual weight sensitivities unavailable.

At each weekly freeze, the oldest 60% of eligible weeks supplied the three score weights. The most recent 40% supplied an independent block of paired forecast errors. The weight-training fixtures also had to mature before the calibration block started. All calibration outcomes had to be mature before the held week. The earliest score tape covers 2022–24 and preserves season forecasts and final scores. The original publication time of each final box score is unavailable. The replay uses seven-day score maturity. From 2025 on it also verifies a later native settlement against the official final. The locked 2026 forecast tape omits actual scores, so the study binds them by fixture and teams from the settled official results. An archived kickoff mismatch uses the registered fallback on that same target and stays in the denominator.

A change to 331 late-season settled scores left all 2,921 tested predictions through the November 2 held week identical and changed 162 later sides. The direct test reproduced all 30 scorecards on a separate run. Thirteen reversed spread predicates gave complementary probabilities. [Timing and bounded qualification checks](timing-qualification.json)

## One forward research issue

The equal-weight challenger issued Army outright (55.69%), Army +1.5 (59.29%) and Over 37.5 (74.56%) at 1:22:21 p.m. Pacific on December 7. The forecast combines three Army–Navy score estimates demonstrably committed December 5 at 4:56:20 p.m. Pacific. The native winner, spread and total observations were recorded at 1:11:44, 1:11:58 and 1:12:11 p.m. Pacific respectively on December 7. These are three unsettled early research picks on one fixture. The primary owner card and each earlier issue retain their original clocks. Exact T−15 validation is still pending. [Forecast commitment, signed contracts and issue times](army-navy-research-issue.json)

## Remaining owner comparisons

The owner campaign adds eight distinct comparisons in each of five target populations and two held seasons. It isolates the three source models, tests the complete residual pool, narrows or broadens the historical neighborhood to 64 or 320 games, gives recent residuals an 84-day half life, and tests a rule that takes the paired native price when the three point forecasts disagree. The tests preserve the same full set of eligible fixtures within each population. Qualification exercised three of the 80 campaign comparisons on real 2025 markets. The remaining 77 are held for the owner invocation.

[All matched scorecards, coverage and uncertainty](anchor-scorecards.csv) · [Weekly source identities, score counts and cohort fingerprints](anchor-scorecards.json)
