# NFL R279 results

**December 16, 2026** · [NFL game desk](https://nfl.janusforecast.com/) · [Earlier study](https://github.com/alvaromendizabal/sports-edge-lab/tree/e48e14dd220ec26f0405418183f41b985844d180/docs/nfl/v19/results) · [Target construction](../../../../../protocols/v19/target-construction.md)

## Highest historical counts by venue

These individual records cover **208 known finals**. The rankings use the season’s outcomes. No individual leader reached 75% on its graded games. With 208 decisive games, the thresholds are 140 correct for 66.9%, 146 for 70% and 156 for 75%. Each market has a separate goal. There are **zero verified forward grades** in this report.

| Venue | Market | Model and cutoff | Correct / finals | Correct / graded | Graded / finals | Control / finals | Late prices |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Winner | PyTorch · T−10m | 151/208 | 151/207 (72.95%) | 207/208 | 140/208 | 0 |
| Kalshi | Spread | Huber regression · T−1d | 136/208 | 136/208 (65.38%) | 208/208 | 120/208 | 0 |
| Kalshi | Total | Extra trees score model · reversed · T−15m | 136/208 | 136/208 (65.38%) | 208/208 | 109/208 | 9 |
| DraftKings | Winner | AdaBoost · T−45m | 152/208 | 152/207 (73.43%) | 207/208 | 139/208 | 0 |
| DraftKings | Spread | Kernel ridge residual model · T−2h | 127/208 | 127/202 (62.87%) | 202/208 | 108/208 | 13 |
| DraftKings | Total | Random forest score model · reversed · T−15m | 139/208 | 139/208 (66.83%) | 208/208 | 107/208 | 9 |
| FanDuel | Winner | Automatic relevance determination · T−15m | 148/208 | 148/207 (71.50%) | 207/208 | 140/208 | 0 |
| FanDuel | Spread | Histogram gradient boosting · T−1h | 132/208 | 132/205 (64.39%) | 205/208 | 103/208 | 0 |
| FanDuel | Total | Extra trees score model · reversed · T−1h | 138/208 | 138/208 (66.35%) | 208/208 | 105/208 | 13 |
| Polymarket US | Winner | Logistic regression · T−2h | 148/208 | 148/207 (71.50%) | 207/208 | 137/208 | 0 |
| Polymarket US | Spread | Logistic regression · T−2h | 136/208 | 136/208 (65.38%) | 208/208 | 119/208 | 0 |
| Polymarket US | Total | Ridge regression · T−1d | 126/208 | 126/208 (60.58%) | 208/208 | 111/208 | 0 |

The table retains earlier leaders and their original contract definitions. A reversed model took the opposite side of its source model’s call. Later prices are included only in retrospective comparisons. Each market stays separate.

**R279 did not establish 70% on spreads or totals.** No combination or member of the frozen top 100 reached that level on its full set of decisive replay games. A model can lead a search across completed games and still fall behind the market on games outside the selection period.

## How the validation choices held up

For each venue, market and deadline, the study kept the leading individual and the top combination by 2025 correct calls. The combination comparison includes three voting rules and 68 learned methods. The comparison uses the first method in stable identifier order for the 28 panels tied on the highest validation count. The [audit](matched-audit.csv) includes the earlier selection scores, market controls, ungraded games, late prices and the extra correct calls each combination needed to hit each target.

Each row below covers nine deadlines. The counts show how often the chosen combination won, tied or lost that comparison in 2026. Several rows reuse the same games, so these are descriptive counts.

| Venue | Market | Against the market (W / T / L) | Against the first individual (W / T / L) | Market substitutions |
| --- | --- | ---: | ---: | ---: |
| Kalshi | Winner | 6 / 2 / 1 | 9 / 0 / 0 | 4 |
| Kalshi | Spread | 5 / 1 / 3 | 7 / 0 / 2 | 16 |
| Kalshi | Total | 6 / 0 / 3 | 5 / 2 / 2 | 3 |
| DraftKings | Winner | 3 / 4 / 2 | 6 / 1 / 2 | 1 |
| DraftKings | Spread | 8 / 0 / 1 | 5 / 0 / 4 | 10 |
| DraftKings | Total | 9 / 0 / 0 | 8 / 0 / 1 | 0 |
| FanDuel | Winner | 4 / 1 / 4 | 3 / 3 / 3 | 2 |
| FanDuel | Spread | 8 / 0 / 1 | 6 / 1 / 2 | 2 |
| FanDuel | Total | 4 / 0 / 5 | 3 / 1 / 5 | 6 |
| Polymarket US | Winner | 4 / 3 / 2 | 4 / 3 / 2 | 3 |
| Polymarket US | Spread | 4 / 1 / 4 | 5 / 2 / 2 | 4 |
| Polymarket US | Total | 5 / 1 / 3 | 7 / 0 / 2 | 5 |

## Three ways to count the votes

All 108 panels represented 33 model families. Each panel seated between 198 and 236 delegates. Under a family vote, a tied family abstains. A tied panel falls back to the market in the comparison. Substitutions stay separate from direct calls in every score table.

| Voting method | Against market (W / T / L) | Against first individual (W / T / L) | Market substitutions |
| --- | ---: | ---: | ---: |
| Each delegate votes | 35 / 9 / 64 | 56 / 7 / 45 | 34 |
| One vote per family | 71 / 12 / 25 | 77 / 6 / 25 | 403 |
| Validation-weighted family vote | 73 / 9 / 26 | 71 / 12 / 25 | 5 |
| Selected vote or blend | 66 / 13 / 29 | 68 / 13 / 27 | 56 |

## Download the results

| File | Rows | What it shows |
| --- | ---: | --- |
| [Matched audit](matched-audit.csv) | 108 | Validation choices, disagreement counts, late-price sensitivity, uncertainty and target shortfalls |
| [Validation five](validation-five.csv) | 540 | Five individuals chosen before replay, with input groups and both seasons |
| [Replay five](replay-five.csv) | 540 | Five highest-scoring individuals after replay, with original selection ranks |
| [Ensembles](ensembles.csv) | 108 | Combination chosen using 2025 only, its validation tie count and both seasons |
| [All-Pro Panel](all-pro-panel.csv) | 324 | Each vote against the same market and first individual |
| [Family representation](family-seats.csv) | 3,564 | Delegates, vacancies and voting points |

## Reading the evidence

- **Training** covered seasons starting in 2020–24. Three expanding evaluations used earlier years to predict 2022, 2023 and 2024. The primary search finished 162,075 configurations, with 36,432 new fits and 611,868 reused fits. No primary fits failed or remained pending. The comparison registry expanded by 9,108 configurations across spreads and totals. It is a bounded search.
- **Selection** covered 285 games starting in 2025, including 13 postseason games. Each venue used its own validation prices except Polymarket US, which used Kalshi 2025–26 validation and then its own prices for replay. The study froze 100 individuals per panel before replay. Historical rankings use these 100 and cannot change a frozen roster or an earlier weekly decision.
- **Replay** includes all 208 finals through Pittsburgh at Jacksonville. A spread needs a decisive result after applying the signed handicap. A total needs a score above or below the posted threshold. A tied winner or a push stays in the official denominator and earns no grade. Thresholds use unrounded correct divided by graded. The by-deadline columns exclude observations after the stated cutoff and retain the same choices. All 22,464 R279 replay observations met their price deadlines. The older leaders in the first table retain the late counts from their own editions. They measure price timing only. No signed pregame issue is inferred.
- **Checks** rebuilt all 10,800 individual records and the vote and blend records from the same replay questions and finals. The 99 shuffled comparisons per panel ask how often the best individual validation count could be matched or exceeded in a shuffled search. They do not test a selected combination.
- **Uncertainty** includes 95% Wilson intervals for each chosen combination’s graded percentage. For each paired difference in percentage points, the audit resamples 14 entire game weeks with replacement 10,000 times and reports the central 95% range. It also tests all 16,384 weekly sign patterns under symmetry and adjusts 216 comparisons by Holm’s method. The smallest adjusted p-value was 0.369. Few weeks, shared games and repeated model searches limit these checks. Neither these intervals nor the retrospective rankings establish a forward edge.

The replay manifest has SHA-256 `9da375751bc702aa2751370ebc79e61295f98fcd1118d00287fac2674d11561e`. The aggregate files omit private model settings, proprietary source records and game-by-game forecast grids. The [NFL protocol](../../../../../protocols/v19/nfl/owner.md) defines the evidence required for independent grades.
