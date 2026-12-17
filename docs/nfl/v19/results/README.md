# NFL model results

**December 16, 2026** · [NFL game desk](https://nfl.janusforecast.com/) · [Price coverage](https://nfl.janusforecast.com/coverage.html) · [Target construction](../../../../protocols/v19/target-construction.md)

The highest individual records in this study’s 2026 replay were **149/208 winners (71.6%)**, **136/208 spreads (65.4%)** and **130/208 totals (62.5%)**. Reaching 75% would take 156 correct in each market. These games were already known to the research team. This report has **zero verified forward grades**.

## Which models beat the market?

In the replay, the vote or blend chosen using 2025 results beat its market control in 68 of 108 comparisons. The first individual chosen using 2025 results beat its control in 40. Repeated deadlines and venues cover the same games, so the comparisons are dependent. They measure correct calls. They do not establish profitability.

| 2025 selection | Ahead of market | Tied | Behind |
| --- | ---: | ---: | ---: |
| First individual | 40 | 8 | 60 |
| Selected vote or blend | 68 | 13 | 27 |

## Leaders by venue

Each row compares the highest individual **replay** count with the individual ranked first at the cutoff with the highest **2025 validation** count. The final column follows that 2025 choice through 2026. The controls and grades in the middle belong to the replay leader. Use the files below for each model’s own market control.

| Venue | Market | Replay leader and cutoff | Correct | Graded | Control correct | 2025 leader and cutoff | 2025 correct | Replay correct |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: |
| Kalshi | Winner | Elastic net · T−1h | 149/208 | 207/208 | 138/208 | Theil–Sen regression · T−5m | 196/285 | 133/208 |
| Kalshi | Spread | Histogram gradient boosting · T−1d | 135/208 | 208/208 | 120/208 | Extra trees · T−45m | 179/285 | 103/208 |
| Kalshi | Total | Gaussian naive Bayes · T−45m | 126/208 | 208/208 | 109/208 | Orthogonal matching pursuit · T−1d | 178/285 | 103/208 |
| DraftKings | Winner | Random forest · T−45m | 147/208 | 207/208 | 139/208 | Ridge regression · T−2d | 196/285 | 131/208 |
| DraftKings | Spread | Logistic regression · T−2h | 125/208 | 202/208 | 108/208 | Gaussian naive Bayes · T−45m | 170/285 | 107/208 |
| DraftKings | Total | Ridge regression · T−1d | 128/208 | 208/208 | 108/208 | Huber regression · T−2d | 175/285 | 107/208 |
| FanDuel | Winner | Logistic regression · T−2d | 146/208 | 207/208 | 140/208 | Neural network · T−10m | 198/285 | 141/208 |
| FanDuel | Spread | Poisson regression · T−1h | 128/208 | 204/208 | 102/208 | Ridge regression · T−15m | 169/285 | 110/208 |
| FanDuel | Total | CatBoost · T−30m | 130/208 | 208/208 | 104/208 | CatBoost · T−1d | 176/285 | 97/208 |
| Polymarket US | Winner | Logistic regression · T−2h | 148/208 | 207/208 | 137/208 | CatBoost · T−2d | 196/285 | 143/208 |
| Polymarket US | Spread | Logistic regression · T−2h | 136/208 | 208/208 | 119/208 | Random forest · T−2h | 180/285 | 115/208 |
| Polymarket US | Total | Orthogonal matching pursuit · T−45m | 125/208 | 208/208 | 111/208 | Random forest · T−1h | 173/285 | 106/208 |

T−2h means two hours before scheduled kickoff. The summary shows the earlier deadline when counts tie across cutoffs. Within each cutoff the tables keep the game desk’s order. Lines can change between deadlines. Selecting a historical winner after looking at many records can overstate future accuracy. The game desk also shows earlier studies in its combined standings. This report covers the latest completed study alone.

## Compare all nine cutoffs

Each file covers four venues and three markets at nine times before kickoff. Match venue, market, cutoff and frozen 2025 rank to follow an individual between tables. Two models can share an algorithm and still make different picks.

| Download | Rows | Contents |
| --- | ---: | --- |
| [Five models selected in 2025](validation-five.csv) | 540 | Five individuals per comparison, in frozen validation order, with their subsequent replay records. |
| [Five highest replay records](replay-five.csv) | 540 | The five highest replay counts among the 100 frozen candidates per comparison, with original validation ranks. |
| [Votes and blends](ensembles.csv) | 108 | The combination chosen on 2025 performance, its matched market control and any fallback calls. |

The feature descriptions list the inputs each model tested. Weather, player reports and prior errors varied by game and deadline. An inactive player may be a healthy scratch. A team’s availability report does not establish any one player’s lost workload. Combinations used predictions made outside each base model’s training sample. Voting alternatives counted individual votes, gave each family one vote or weighted families by validation performance.

## Evidence and exceptions

- **Training** used 2020 through 2024. Each of 79,129 configurations used three expanding folds for 2022 through 2024 and a final fit through 2024. All 316,516 fits were new, with zero reported failures.
- **Prices** covered 75,988 of 76,032 training pairs across the two books under the reviewed timing rules. The study excluded 44 unresolved pairs across five games. Other verified questions from those games remained eligible. Three training pairs and two validation pairs used approved later decision times. The conference finals and Super Bowl used 27 qualifying title contracts for winner questions. The [price review](../../v18/r273-coverage/README.md) lists the exceptions.
- **Validation** covered 285 games, including 13 postseason games. Polymarket US used only Kalshi for 2025 selection, then Polymarket US prices for 2026 replay. Each other venue used its own prices at both stages. The choices were frozen before replay scoring.
- **Replay** covered 208 official finals, including Pittsburgh at Jacksonville. A push, void or other non-decisive result stays in the full denominator. For accuracy on decisive games, divide correct by graded. The model and control share the same eligible questions.
- **Fallbacks** occurred when a combination used the market pick. The 108 combination rows contain 54 fallback calls across 23 rows. Neither individual table contains a fallback call.

The tables use the completed NFL validation and replay ledgers published on the game desk. The [previous report](https://github.com/alvaromendizabal/sports-edge-lab/tree/d66e70b1adf1a0173cc533cb3f9e90cd6c48162c/docs/nfl/v19/results) retains the earlier selection and replay results.
