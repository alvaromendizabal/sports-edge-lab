# NFL model results

**December 16, 2026** · [NFL game desk](https://nfl.janusforecast.com/) · [Price coverage](https://nfl.janusforecast.com/coverage.html) · [Target construction](../../../../protocols/v19/target-construction.md)

[All-Pro Panel study](all-pro-study.md) compares the latest completed combinations with their markets at all nine deadlines. It keeps the published game desk and the historical records below separate.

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

Each record keeps its original line, deadline and scoring rules. A late price supports a retrospective comparison only. A reversed model takes the opposite side of its source model’s call. Ties favor fewer late prices, then the historical rank. Changing lines, deadlines or price histories can change the result, so a higher count alone does not establish an improvement on matched questions.

## Did the All-Pro Panel beat an individual?

The latest study chose a combination using 2025 results for each venue, market and cutoff. On the 2026 replay, these combinations beat the first individual chosen in 2025 in **71 of 108 comparisons**, tied in 11 and fell behind in 26. They beat the market in 67 comparisons. The first individual beat the market in 39, tied in 9 and fell behind in 60.

The All-Pro Panel included **33 model families in every comparison**, with 161 to 236 representatives in total per panel. A family with many representatives has more influence when each representative votes. Giving each family one vote limits that effect. The weighted rule gives more influence to families that performed better during validation. Each of the first three rows follows one voting rule. The final row follows the 2025 selection from all three rules and 60 learned combinations.

| Rule | Beat market | Tied | Behind | Beat first individual | Tied | Behind | Used market pick |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Each delegate votes | 34 | 9 | 65 | 58 | 6 | 44 | 37 |
| One vote per family | 72 | 10 | 26 | 72 | 9 | 27 | 392 |
| Validation-weighted family vote | 69 | 16 | 23 | 76 | 8 | 24 | 5 |
| Selected vote or blend | 67 | 16 | 25 | 71 | 11 | 26 | 51 |

The first six columns of counts compare **108 panels per row**. The last column counts individual game decisions where the market supplied the pick. These calls count toward the comparison record and receive no direct vote credit. The same games appear at multiple deadlines and venues. The counts measure correct calls and cannot establish profitability.

### Where did the selected combination help?

Each market has 36 comparisons across four venues and nine deadlines. The final three columns compare the selected combination with the first individual.

| Market | Individual beat market | Combination beat market | Combination won | Tied | Individual won |
| --- | ---: | ---: | ---: | ---: | ---: |
| Winner | 10/36 | 14/36 | 20 | 5 | 11 |
| Spread | 19/36 | 27/36 | 23 | 2 | 11 |
| Total | 10/36 | 26/36 | 28 | 4 | 4 |

One example shows why the market control matters. The Gaussian naive Bayes model for DraftKings totals at T−15m scored 184/285 in validation against 138/285 for the market. In the replay it scored 94/208. The weighted family vote improved that to 103/208, still two short of the market’s 105/208.

The top 100 individuals and the family representatives qualify separately. A family can seat up to 100 representatives. Each additional representative needs a distinct feature set and must disagree on at least 5% of the 2025 calls with each representative already in that family. The weighted rule allocates up to 2,000 points per family out of 10,000. A family with zero points can still vote in the other two tallies. A tied family withholds its vote and its points for that game.

## Latest study by venue

The replay leader has the most correct calls among the 100 frozen candidates at each cutoff, taking the highest count across all nine cutoffs. The 2025 leader had the highest validation count among the nine first-ranked individuals. The last column follows that 2025 choice through the 2026 replay. The middle columns show the replay leader’s own grades and market control.

| Venue | Market | Replay leader and cutoff | Correct | Graded | Control correct | 2025 leader and cutoff | 2025 correct | Replay correct |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: |
| Kalshi | Winner | Elastic net · T−1h | 149/208 | 207/208 | 138/208 | Theil–Sen regression · T−5m | 196/285 | 133/208 |
| Kalshi | Spread | Histogram gradient boosting · T−1d | 135/208 | 208/208 | 120/208 | Extra trees · T−45m | 179/285 | 103/208 |
| Kalshi | Total | Gaussian naive Bayes · T−45m | 126/208 | 208/208 | 109/208 | Orthogonal matching pursuit · T−1d | 178/285 | 103/208 |
| DraftKings | Winner | Histogram gradient boosting · T−45m | 146/208 | 207/208 | 139/208 | Nearest neighbors · T−10m | 197/285 | 138/208 |
| DraftKings | Spread | Logistic regression · T−2h | 125/208 | 202/208 | 108/208 | Gaussian naive Bayes · T−45m | 170/285 | 107/208 |
| DraftKings | Total | Ridge regression · T−1d | 128/208 | 208/208 | 108/208 | Gaussian naive Bayes · T−15m | 184/285 | 94/208 |
| FanDuel | Winner | Logistic regression · T−2d | 146/208 | 207/208 | 140/208 | Neural network · T−10m | 198/285 | 141/208 |
| FanDuel | Spread | Ridge regression · T−2d | 127/208 | 206/208 | 103/208 | Ridge regression · T−15m | 169/285 | 110/208 |
| FanDuel | Total | CatBoost · T−30m | 130/208 | 208/208 | 104/208 | CatBoost · T−1d | 176/285 | 97/208 |
| Polymarket US | Winner | Histogram gradient boosting · T−10m | 147/208 | 207/208 | 139/208 | CatBoost · T−2d | 196/285 | 143/208 |
| Polymarket US | Spread | Logistic regression · T−2h | 136/208 | 208/208 | 119/208 | Elastic net · T−30m | 181/285 | 121/208 |
| Polymarket US | Total | Orthogonal matching pursuit · T−45m | 125/208 | 208/208 | 111/208 | Random forest · T−1h | 173/285 | 106/208 |

T−2h means two hours before scheduled kickoff. Earlier deadlines take priority when the counts tie across cutoffs in this table. Within a cutoff, the game desk’s order applies. Lines can change between deadlines. Ranking many models after looking at results can overstate future accuracy.

## Compare all nine cutoffs

Each file covers four venues, three markets and nine deadlines. Match venue, market, cutoff and frozen 2025 rank to follow an individual across files. The files cover the latest completed study. The [previous report](https://github.com/alvaromendizabal/sports-edge-lab/tree/2a7970ce14eb3478b9ab4cf67b25322f74eface8/docs/nfl/v19/results) preserves the preceding rankings.

| Download | Rows | Contents |
| --- | ---: | --- |
| [Five models selected in 2025](validation-five.csv) | 540 | The five highest validation ranks, features, matched control and 2026 records. |
| [Five highest replay records](replay-five.csv) | 540 | The five highest 2026 counts among the 100 frozen candidates, with original validation ranks. |
| [Selected votes and blends](ensembles.csv) | 108 | The 2025 selection and its matched control in both seasons. |
| [All-Pro Panel](all-pro-panel.csv) | 324 | All three voting rules, family and delegate counts, direct calls, market substitutions and comparisons with the first individual. |
| [Family representation](family-seats.csv) | 3,564 | Representatives, vacancies and allocated voting points for each model family in each panel. |

The feature descriptions show groups each model tested. Weather, availability reports and earlier errors varied by game and deadline. An inactive player may be a healthy scratch. The learned combinations used predictions on games outside each base model’s training sample.

## Coverage, checks and failures

- **Training** spanned 2020 through 2024. The study completed 98,823 configurations, with three expanding evaluations in 2022 through 2024 and one final fit through 2024. It recorded 395,292 new fits, 0 reused fits, zero fit failures and zero pending fits.
- **Training prices** covered 75,988 of 76,032 pairs across two sportsbooks. The study excluded 44 unresolved pairs across five games. Other verified prices from those games remained eligible. Three training pairs and two validation pairs used approved later decision times. The conference finals and Super Bowl used 27 qualifying title contracts for winner questions. The [price review](../../../../protocols/v19/target-construction.md#nfl-worked-example-from-december-16-2026) lists exceptions.
- **Validation** covered 285 games, including 13 postseason games. Polymarket US used **Kalshi 2025–26 validation** exclusively, then Polymarket US prices for the 2026 replay. The other venues used their own prices at both stages. The study froze all choices before replay scoring.
- **Replay** covered 208 official finals, including Pittsburgh at Jacksonville. Pushes, voids and other non-decisive outcomes stay in the full denominator. Divide correct by graded for accuracy on decisive games. Each comparison uses the same eligible games for the model and control.
- **Market substitutions** account for 51 calls across 19 of the 108 selected combinations. Neither individual table includes a market substitution.
- **Checks** matched the validation and replay records for all 108 comparisons. Each has five frozen validation choices, five historical leaders and three family voting results. The [game desk](https://nfl.janusforecast.com/) also retains earlier records under their original terms.
