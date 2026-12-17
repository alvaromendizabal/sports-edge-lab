# NFL validation, historical replay and Week 15 eligibility

**December 17, 2026** · [NFL game desk](https://nfl.janusforecast.com/) · [Week 15 projections](../../game-desk/week15-20261217-1234/) · [Price coverage](https://nfl.janusforecast.com/coverage.html) · [Target construction](../../../../../protocols/v19/target-construction.md)

## Highest historical counts by venue

These individual records cover **208 known finals**. The rankings use the season’s outcomes. **No spread or total record reached 70%. The study established no new matched venue record.** With 208 decisive games, the thresholds are 140 correct for 66.9%, 146 for 70% and 156 for 75%. Each market has a separate goal. There are **zero verified forward grades** in this report.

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

Each record keeps its original line, deadline and scoring rules. A late price supports a retrospective comparison only. A reversed model takes the opposite side of its source model’s call. The table retains earlier published choices on ties. The two older Polymarket US winner and total records retain their published timing counts. Their archived summaries lack the individual timestamps needed to repeat that check. Changing lines, deadlines or price histories can change the result, so a higher count alone does not establish an improvement on matched questions.



## Which models made the weekly picks?

The [Kalshi previews](../../game-desk/week15-20261217-1234/) use the highest-scoring **individual** with verified inputs for that market and deadline. The comparison covers 200 distinct eligible models drawn from three lists frozen on 2025. Ranking them with the known 2026 results makes this a historical selection. The game desk keeps the 2025 choices and the general list’s five-model vote separate.

| Kalshi | Higher than the eligible general leader | Higher / tied / lower against all 100 general candidates | Highest weekly count | Correct / graded | Market / graded |
| --- | ---: | ---: | --- | ---: | ---: |
| Winner | 9 of 9 | 4 / 0 / 5 | LightGBM at T−2d and T−45m, extra trees at T−15m · 146/208 | 146/207 | 140/207, 138/207, 140/207 |
| Spread | 9 of 9 | 7 / 0 / 2 | Logistic regression at T−1d · 134/208 | 134/208 | 120/208 |
| Total | 4 of 9 | 2 / 2 / 5 | RANSAC regression at T−2d · 123/208 | 123/208 | 116/208 |

The two extra weekly lists found a higher count at 22 of 27 deadlines. The larger comparison includes models missing inputs for Week 15. At T−15m, the weekly spread leader had 132 correct on 208 timely prices. The older record of 128 used nine late prices and a different market control. At T−1d, the weekly winner leader had 144 of 207 graded calls against 143 for the general leader. Both had 208 finals and the same 139-correct control.

**Earlier records have limits.** The historical comparison covers 21,474 archive rows, 540 earlier game desk entries and five recent editions. We also cross-checked 1,620 published ranks from [the first report](https://github.com/alvaromendizabal/sports-edge-lab/pull/1068), [the next study](https://github.com/alvaromendizabal/sports-edge-lab/pull/1069) and [the expanded roster](https://github.com/alvaromendizabal/sports-edge-lab/pull/1070). These sources overlap. At 93 of 108 cutoffs the older count exceeded the current general list’s maximum. Of those 93 records, 65 used late prices, 14 lacked complete timing evidence, six used a training venue outside today's policy and eight remain historical comparisons without established weekly eligibility. A blank timing cell means the evidence was unavailable.

Kalshi’s 136-correct spread model trained on FanDuel. The current Kalshi policy starts with DraftKings and eligible native history. The 136-correct total record used nine late prices. Removing them leaves 131/199 against 103/199 for the market. The weekly models rely on available team history and prices. Some tendencies end in 2021 and some lagged inputs extend only through November 24 UTC. **The Week 15 previews omit current weather and injury reports.** Separate research candidates used pregame and game-time weather projections.

## Do the All-Pro votes beat the ensembles?

For Kalshi spreads, the All-Pro rule selected on 2025 beat the ensemble selected on 2025 at five of nine cutoffs, tied twice and trailed twice. For totals the split was four, two and three. There is **no consistent advantage across venues**. The same games recur at multiple deadlines, so a count of cutoffs cannot measure game accuracy.

Each row gives **better / tied / worse** counts on the 208-final replay. At each cutoff the first individual, strongest of three voting rules and strongest of 68 ensemble methods were chosen separately using 2025 correct counts and the frozen tie order. Market substitutions count in the full comparison.

| Venue | Market | All-Pro vs market | Ensemble vs market | All-Pro vs ensemble | All-Pro vs individual | Ensemble vs individual |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Winner | 8 / 0 / 1 | 4 / 3 / 2 | 5 / 3 / 1 | 9 / 0 / 0 | 9 / 0 / 0 |
| Kalshi | Spread | 5 / 1 / 3 | 2 / 1 / 6 | 5 / 2 / 2 | 6 / 1 / 2 | 6 / 0 / 3 |
| Kalshi | Total | 6 / 0 / 3 | 5 / 1 / 3 | 4 / 2 / 3 | 5 / 2 / 2 | 6 / 0 / 3 |
| DraftKings | Winner | 4 / 4 / 1 | 5 / 2 / 2 | 3 / 3 / 3 | 6 / 2 / 1 | 7 / 0 / 2 |
| DraftKings | Spread | 8 / 0 / 1 | 5 / 0 / 4 | 6 / 0 / 3 | 5 / 0 / 4 | 4 / 1 / 4 |
| DraftKings | Total | 7 / 1 / 1 | 6 / 0 / 3 | 4 / 2 / 3 | 8 / 0 / 1 | 7 / 0 / 2 |
| FanDuel | Winner | 7 / 1 / 1 | 3 / 2 / 4 | 5 / 2 / 2 | 5 / 2 / 2 | 3 / 3 / 3 |
| FanDuel | Spread | 8 / 0 / 1 | 7 / 0 / 2 | 5 / 1 / 3 | 7 / 1 / 1 | 6 / 1 / 2 |
| FanDuel | Total | 5 / 0 / 4 | 6 / 0 / 3 | 4 / 0 / 5 | 4 / 1 / 4 | 5 / 1 / 3 |
| Polymarket US | Winner | 6 / 2 / 1 | 4 / 4 / 1 | 4 / 3 / 2 | 5 / 1 / 3 | 4 / 3 / 2 |
| Polymarket US | Spread | 2 / 1 / 6 | 3 / 1 / 5 | 5 / 1 / 3 | 3 / 3 / 3 | 4 / 1 / 4 |
| Polymarket US | Total | 6 / 0 / 3 | 4 / 0 / 5 | 5 / 0 / 4 | 7 / 0 / 2 | 8 / 0 / 1 |

All 33 families had representation, with 198 to 236 delegates per panel. A delegate can vote directly. A family can cast one vote or its validation points. A tied family abstains. A tied panel uses the market as a fallback. For example, the Kalshi one-day spread family vote had 183/285 in validation and 127/208 in replay against the market’s 120/208. Direct calls contributed 124/201 and substitutions contributed 3/7. The weighted family vote for ten-minute totals had 181/285 in validation and 106/208 in replay against 102/208, with no substitutions.

## Why the displayed records vary

In 32 of 36 spread panels and 31 of 36 total panels, the 2025 top five and the 2026 replay five had **no model in common**. Selecting the maximum after observing the games can raise the displayed record without improving forecasts of new games. The two individual validation leaders matched or beaten in at most four of 99 shuffled searches both trailed their own market in replay. Neither passed a correction across all 108 individual searches.

The [previous study](https://github.com/alvaromendizabal/sports-edge-lab/tree/8cb13f09b5af5cd9be314bf8d2264e9557ae02e1/docs/nfl/v19/results/r281) and this study had identical best general replay counts at all 108 cutoffs. Among the combinations selected on validation, two cutoffs improved, two declined and the other 104 had the same score. The smallest adjusted p-value for 72 spread and total comparisons with the previous study was 1.000.

## What changed in training

The study added 2,376 spread and 2,376 total configurations. It tested how score variation changes with price movement and team style, how the two tails of the score distribution differ, and whether an error correction remains stable when one training year is omitted. These tests used earlier training seasons. No subsequent in-game price was used to revise a pregame forecast.

- **Boosted trees** gained 432 LightGBM and 432 XGBoost configurations. The additions earned eight and six top-100 positions respectively, with no new top-five finish.
- **Neural models** retained 463 PyTorch and 499 TensorFlow configurations. This edition added no new neural networks.
- **Across all additions**, 52 positions in spread lists and 46 in total lists went to new candidates. Three reached a validation top five. None reached a replay top five. The new seasonal correction took first on Polymarket US T−45m totals in Kalshi validation. Its replay rank on Polymarket US was 96 of 100.

## Download the comparisons

| File | Rows | Scope |
| --- | ---: | --- |
| [historical-comparison.csv](historical-comparison.csv) | 108 | Highest archived counts, timing evidence, original controls and current general leaders |
| [weekly-eligibility.csv](weekly-eligibility.csv) | 27 | Kalshi weekly leaders, list eligibility, original ranks, matched gains and sensitivity to omitting one week |
| [nine-cutoffs.csv](nine-cutoffs.csv) | 72 | Voting rules, ensemble and overall selection against the market and individual choices |
| [group-leaders.csv](group-leaders.csv) | 216 | All-Pro and ensemble choices separately, validation ties and paired comparisons |
| [ensemble-methods.csv](ensemble-methods.csv) | 7,344 | All 68 ensembles at each cutoff, validation ranks, replay counts and fallback use |
| [selection-stability.csv](selection-stability.csv) | 108 | Changes of rank, shared leaders and agreement between votes and ensembles |
| [study-changes.csv](study-changes.csv) | 108 | Changes since the prior study, including newly correct and lost calls |
| [family-fits.csv](family-fits.csv) | 99 | Added configurations, new and reused fits, failures and positions earned |
| [matched-audit.csv](matched-audit.csv) | 108 | Selected combination across all 71 methods, controls, uncertainty and shortfalls |
| [validation-five.csv](validation-five.csv) | 540 | Individual leaders chosen in 2025 with feature groups and records |
| [replay-five.csv](replay-five.csv) | 540 | Best individual records after replay within the general list |
| [ensembles.csv](ensembles.csv) | 108 | One overall combination per cutoff chosen on validation, including eligible votes |
| [all-pro-panel.csv](all-pro-panel.csv) | 324 | Three voting rules with direct and fallback performance |
| [family-seats.csv](family-seats.csv) | 3,564 | Seats, vacancies and points for all 33 families |

## Evidence and checks

- **Training** used 2020–24. Three expanding evaluations predicted 2022, 2023 and 2024 from earlier seasons. The audit retained 44 approved missing-price exclusions. The 176,331 configurations accounted for 19,008 new and 686,316 reused fits. No fit was pending or failed. Restoration reproduced 347,724,732 probabilities exactly with zero refits or changes of side.
- **Validation** used 285 games starting in 2025, including 13 postseason games. Polymarket US used Kalshi 2025–26 validation and its own 2026–27 prices for testing. Each other venue used its own prices in both seasons. The general list froze 100 individuals per panel.
- **Replay** includes all 208 finals through Pittsburgh at Jacksonville. A spread uses the signed handicap. A total uses the quoted threshold. Ties and pushes stay in the official count and receive no grade. Thresholds use the unrounded ratio of correct to graded. All 22,464 current replay prices met their deadlines. The audit reconstructed 10,800 individual and 7,668 combination records and independently verified all 22,464 settlements with archived final scores and side labels.
- **Uncertainty** uses Wilson 95% intervals for selected combinations and resamples 14 whole weeks 10,000 times for paired differences in percentage points. Weekly sign tests enumerate all 16,384 sign patterns under symmetry. Holm adjustment covers 216 primary comparisons against the market and first individual. The smallest adjusted p-value was 0.369. Separately, 540 secondary comparisons cover each group versus those baselines and All-Pro versus the ensemble. Their smallest adjusted p-value was 0.923. Few weeks, shared games and repeated selection limit inference.
- **Evidence boundaries** keep prior weekly locks, Circa decisions, validation choices, season-selected replays and prospective issues separate. The [NFL protocol](../../../../../protocols/v19/nfl/owner.md) describes the required checks. The signed forward ledger contains zero verified grades for this study.
