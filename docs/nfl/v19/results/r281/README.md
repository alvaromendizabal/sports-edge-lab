# NFL R281 results

**December 17, 2026** · [NFL game desk](https://nfl.janusforecast.com/) · [Earlier study](https://github.com/alvaromendizabal/sports-edge-lab/tree/54c33812639d8a1c885934444ba25b8afc6421db/docs/nfl/v19/results/r280) · [Target construction](../../../../../protocols/v19/target-construction.md)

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

**R281 did not establish 70% on spreads or totals.** For these two markets, every combination and each individual in the frozen top 100 fell below 66.9% on its full set of decisive replay games. Both markets also fell below 66.9% in 2025 validation.

The earlier records used their original contracts, training sources and selection rules. Their scores describe historical performance only. For example, the older Kalshi spread model trained on FanDuel. The older Kalshi total reversed a score model’s side and included nine late prices. It scored 131/199 on the questions available by the deadline.

### What the earlier leaders used

The columns below show how those earlier models performed after excluding late prices. The counts use decisive games only. A reversed model took the opposite side of its source model’s call.

| Venue | Market | By deadline | Market by deadline | Selected inputs |
| --- | --- | ---: | ---: | --- |
| Kalshi | Winner | 151/207 | 140/207 | Opponent strength, passing and rushing matchups, coaching, rest, turnovers, line and payouts |
| Kalshi | Spread | 136/208 | 120/208 | Earlier forecast errors, opponents, rest, coaching, line and payouts |
| Kalshi | Total | 131/199 | 103/199 | Team strength, scoring form, rolling results, weekly markets and matchups |
| DraftKings | Winner | 152/207 | 139/207 | Pressure, rushing, passing, rest, coaching, turnover risk, scoring variation, line and payouts |
| DraftKings | Spread | 122/189 | 101/189 | Scoring form, schedule strength, margin variation, weekly markets and matchups |
| DraftKings | Total | 134/199 | 102/199 | Earlier weekly form and weekly market prices |
| FanDuel | Winner | 148/207 | 140/207 | Matchups, team ratings, schedule strength, rest, coaching, form, line and payouts |
| FanDuel | Spread | 132/205 | 103/205 | Earlier errors, matchups, team ratings, rest, scoring opportunities, turnovers, line and payouts |
| FanDuel | Total | 132/195 | 101/195 | Team strength, scoring form, rolling results, weekly markets and matchups |
| Polymarket US | Winner | 148/207 | 137/207 | Forecast errors, play interactions, rest, coaching, form, uncertainty, line and payouts |
| Polymarket US | Spread | 136/208 | 119/208 | Schedule, game pace, pressure, weather, availability, scoring history, line and payouts |
| Polymarket US | Total | 126/208 | 111/208 | Opponents, play types, pace, turnovers, weather, availability, earlier errors, line and payouts |

The [previous records](https://github.com/alvaromendizabal/sports-edge-lab/tree/e48e14dd220ec26f0405418183f41b985844d180/docs/nfl/v19/results) preserve the original full counts. The table uses the earlier NFL standings archive and the published Polymarket US [winner and spread](https://github.com/alvaromendizabal/sports-edge-lab/blob/2a7970ce14eb3478b9ab4cf67b25322f74eface8/docs/nfl/v19/results/replay-five.csv) and [total](https://github.com/alvaromendizabal/sports-edge-lab/blob/d66e70b1adf1a0173cc533cb3f9e90cd6c48162c/docs/nfl/v19/results/replay-five.csv) comparisons.

## What changed in the new study

The study asked whether an earlier pricing error tends to recur when the football matchup and line movement are similar. It also tested whether that pattern held after leaving out either a season or the teams in the game. All of these comparisons used earlier training seasons. Each spread and total panel received 132 more candidates.

The new models earned 52 of 3,600 spread places across 23 panels and 42 of 3,600 total places across 19 panels. They held four spread places and two total places in the validation top fives. Each panel covers one venue, market and deadline. A candidate can appear in several panels.

**The highest individual replay score stayed the same in all 108 panels.** The model ranked first on validation changed in two spread panels. On the DraftKings five-minute question the new leader scored 107/201, up from 106/201. On the Polymarket US two-day question the new leader scored 109/208, down from 126/208. Each comparison covers 208 finals. Seven DraftKings spreads pushed. None of the winner selections changed.

The number of delegates in each family stayed the same. Validation points changed for 79 family entries in the spread panels and 10 in the total panels. The [family table](family-seats.csv) identifies every change. Point totals describe votes allocated before replay. They do not measure the effect of removing a family.

| Venue | Market | New slots out of 900 | Deadlines with additions | Chosen combination vs previous study (W / T / L) |
| --- | --- | ---: | ---: | ---: |
| Kalshi | Spread | 7 | 5 | 0 / 9 / 0 |
| Kalshi | Total | 14 | 5 | 1 / 7 / 1 |
| DraftKings | Spread | 14 | 6 | 1 / 7 / 1 |
| DraftKings | Total | 4 | 4 | 0 / 8 / 1 |
| FanDuel | Spread | 14 | 5 | 1 / 8 / 0 |
| FanDuel | Total | 6 | 3 | 0 / 8 / 1 |
| Polymarket US | Spread | 17 | 7 | 0 / 8 / 1 |
| Polymarket US | Total | 18 | 7 | 0 / 9 / 0 |

A win means more correct calls than in the previous study at the same venue, market and deadline. The two studies used the same 208 games, quoted questions, side labels, settlement outcomes, control calls and deadline eligibility. The [changes table](study-changes.csv) separates gains from losses. A weekly paired test of these changes adjusted for 72 spread and total comparisons. The smallest adjusted p-value was 1.0. Several deadlines use the same games. These differences are descriptive and do not establish a new record.

## Results of the strongest 2025 combinations

The table shows every cutoff tied for the most correct validation calls at each venue and market. All choices use 2025 results only. Polymarket US uses Kalshi 2025–26 validation. The 2026–27 columns replay the same choices against each venue’s own prices. A market substitution counts toward the full comparison. The direct column excludes those substitutions. A push or tie stays in the 208 finals and receives no grade.

| Venue | Market | Validation leader and cutoff | 2025 correct / graded | Replay correct / finals | Replay correct / graded | Control / graded | Direct correct / graded |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Winner | Validation-weighted family vote · T−2d | 195/284 | 141/208 | 141/207 | 140/207 | 141/207 |
| Kalshi | Spread | One vote per family · T−1d | 183/285 | 127/208 | 127/208 | 120/208 | 124/201 |
| Kalshi | Total | Validation-weighted family vote · T−10m | 181/285 | 106/208 | 106/208 | 102/208 | 106/208 |
| DraftKings | Winner | Equal family average · T−45m | 193/284 | 140/208 | 140/207 | 139/207 | 140/207 |
| DraftKings | Spread | Validation-weighted family vote · T−45m | 176/284 | 116/208 | 116/202 | 101/202 | 116/202 |
| DraftKings | Total | Validation-weighted family vote · T−45m | 179/285 | 113/208 | 113/208 | 112/208 | 113/208 |
| FanDuel | Winner | One vote per family · T−1d | 194/284 | 142/208 | 142/207 | 140/207 | 140/205 |
| FanDuel | Spread | Validation-weighted family vote · T−10m | 185/285 | 115/208 | 115/205 | 109/205 | 115/205 |
| FanDuel | Total | Validation-weighted family vote · T−2d | 178/285 | 101/208 | 101/208 | 105/208 | 101/208 |
| Polymarket US | Winner | One vote per family · T−2d | 194/284 | 139/208 | 139/207 | 140/207 | 139/207 |
| Polymarket US | Winner | One vote per family · T−1d | 194/284 | 141/208 | 141/207 | 139/207 | 140/206 |
| Polymarket US | Spread | Validation-weighted family vote · T−1d | 186/285 | 112/208 | 112/208 | 109/208 | 112/208 |
| Polymarket US | Total | Validation-weighted family vote · T−1d | 176/285 | 109/208 | 109/208 | 111/208 | 109/208 |
| Polymarket US | Total | Validation-weighted family vote · T−10m | 176/285 | 111/208 | 111/208 | 108/208 | 111/208 |

On Kalshi, the best spread combination from validation scored **127/208 (61.06%)**. It made 124 correct calls directly and used the market on seven games, three of them correct. The corresponding total combination scored **106/208 (50.96%)**, one fewer than in the prior study. On these fixed samples, the spread needed 19 more correct calls to reach 70% and the total needed 40. The 95% weekly resampling ranges for their differences from the market both include zero.

## How the validation choices held up

For each venue, market and deadline, the study kept the leading individual and the top combination by 2025 correct calls. The combination comparison includes three voting rules and 68 other combinations. The report picks the first method in stable identifier order for the 30 panels tied on the highest validation count. The [audit](matched-audit.csv) includes the earlier selection scores, market controls, ungraded games, late prices and the extra correct calls each combination needed to hit each target.

Each row below covers nine deadlines. The counts show how often the chosen combination won, tied or lost that comparison in 2026. Several rows reuse the same games, so these are descriptive counts.

| Venue | Market | Against the market (W / T / L) | Against the first individual (W / T / L) | Market substitutions |
| --- | --- | ---: | ---: | ---: |
| Kalshi | Winner | 6 / 2 / 1 | 9 / 0 / 0 | 4 |
| Kalshi | Spread | 5 / 1 / 3 | 7 / 0 / 2 | 16 |
| Kalshi | Total | 6 / 0 / 3 | 5 / 2 / 2 | 3 |
| DraftKings | Winner | 3 / 4 / 2 | 6 / 1 / 2 | 1 |
| DraftKings | Spread | 8 / 0 / 1 | 5 / 0 / 4 | 0 |
| DraftKings | Total | 7 / 1 / 1 | 8 / 0 / 1 | 4 |
| FanDuel | Winner | 4 / 1 / 4 | 3 / 3 / 3 | 2 |
| FanDuel | Spread | 8 / 0 / 1 | 7 / 1 / 1 | 2 |
| FanDuel | Total | 4 / 0 / 5 | 3 / 1 / 5 | 5 |
| Polymarket US | Winner | 4 / 3 / 2 | 4 / 3 / 2 | 3 |
| Polymarket US | Spread | 3 / 2 / 4 | 3 / 3 / 3 | 4 |
| Polymarket US | Total | 6 / 0 / 3 | 7 / 0 / 2 | 4 |

## Three ways to count the votes

All 108 panels represented 33 model families. Each panel seated between 198 and 236 delegates. Under a family vote, a tied family abstains. A tied panel falls back to the market in the comparison. Substitutions stay separate from direct calls in every score table.

| Voting method | Against market (W / T / L) | Against first individual (W / T / L) | Market substitutions |
| --- | ---: | ---: | ---: |
| Each delegate votes | 34 / 10 / 64 | 56 / 9 / 43 | 30 |
| One vote per family | 70 / 13 / 25 | 77 / 7 / 24 | 383 |
| Validation-weighted family vote | 73 / 9 / 26 | 73 / 12 / 23 | 3 |
| Selected vote or blend | 64 / 14 / 30 | 67 / 14 / 27 | 48 |

## Download the results

| File | Rows | What it shows |
| --- | ---: | --- |
| [Changes since R280](study-changes.csv) | 108 | New candidate ranks, previous and current scores, newly correct calls and lost calls |
| [Training by family](family-fits.csv) | 99 | Added and retained configurations, new and reused fits, failed configurations and top ranks |
| [Matched audit](matched-audit.csv) | 108 | Validation choices, disagreement counts, late-price sensitivity, uncertainty and target shortfalls |
| [Validation five](validation-five.csv) | 540 | Five individuals chosen before replay, with input groups and both seasons |
| [Replay five](replay-five.csv) | 540 | Five highest-scoring individuals after replay, with original selection ranks |
| [Ensembles](ensembles.csv) | 108 | Combination chosen using 2025 only, its validation tie count and both seasons |
| [All-Pro Panel](all-pro-panel.csv) | 324 | Each vote against the same market and first individual |
| [Family representation](family-seats.csv) | 3,564 | Delegates, vacancies, voting points and changes since R280 |

## Reading the evidence

- **Training** covered seasons starting in 2020–24. Three expanding evaluations used earlier years to predict 2022, 2023 and 2024. The primary search finished 171,579 configurations, with 19,008 new fits and 667,308 reused fits. No primary fits failed or remained pending. The comparison registry expanded by 4,752 configurations across spreads and totals. Restoring all 171,579 configurations reproduced 338,353,788 probabilities exactly, with no refits or changes of side. The search covered the registered candidates. The training set retained the 44 approved missing-price exclusions.
- **Selection** covered 285 games starting in 2025, including 13 postseason games. Each venue used its own validation prices except Polymarket US, which used Kalshi 2025–26 validation and then its own prices for replay. The study froze 100 individuals per panel before replay. Historical rankings use these 100 and cannot change a frozen roster or an earlier weekly decision.
- **Replay** includes all 208 finals through Pittsburgh at Jacksonville. A spread needs a decisive result after applying the signed handicap. A total needs a score above or below the posted threshold. A tied winner or a push stays in the official denominator and earns no grade. Thresholds use unrounded correct divided by graded. The by-deadline columns exclude observations after the stated cutoff and retain the same choices. All 22,464 R281 replay observations met their price deadlines. The older leaders in the first table retain the late counts from their own editions. They measure price timing only. No signed pregame issue is inferred.
- **Checks** rebuilt 10,800 individual records and 7,668 combination records from the same replay questions and finals. An independent check verified all 22,464 settlements using the archived side labels, lines and final scores. The 99 shuffled comparisons per panel ask how often the best individual validation count could be matched or exceeded in a shuffled search. This test applies only to the individual search.
- **Uncertainty** includes 95% Wilson intervals for each chosen combination’s graded percentage. For each paired difference in percentage points, the audit resamples 14 entire game weeks with replacement 10,000 times and reports the central 95% range. It also tests all 16,384 weekly sign patterns under symmetry and adjusts 216 comparisons by Holm’s method. The smallest adjusted p-value was 0.369. Few weeks, shared games and repeated model searches limit these checks. The study has no independently graded forward calls.

The replay manifest has SHA-256 `f480f59ce24c9a9f8ae519e1ba270f6e7d61edd0783e06b2e2c6931d9b0aa39f`. The aggregate files omit private model settings, proprietary source records and game-by-game forecast grids. The [NFL protocol](../../../../../protocols/v19/nfl/owner.md) defines the evidence required for independent grades.
