# NFL model results

**December 16, 2026** · [NFL game desk](https://nfl.janusforecast.com/) · [Price coverage](https://nfl.janusforecast.com/coverage.html) · [How the targets were constructed](../../../../protocols/v19/target-construction.md)

The highest counts in this study’s 2026 replay were **148/208 winners**, **134/208 spreads** and **128/208 totals**. None reached 75%. That would take 156 correct across 208 finals. These games were already known to the research team. The replay cannot establish future accuracy or betting returns. **Verified forward grades in this report — 0.**

## Results by venue

The first four result columns show the best historical individual in this study, how often it was right, how many games had a decisive grade and how often the market control was right on those same questions. The last two columns follow the individual chosen using 2025 results. The two models may use different cutoffs and lines. Compare each with its own market control in the files below.

| Venue | Market | Replay leader and cutoff | Correct | Graded | Control correct | 2025 choice and cutoff | Replay correct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kalshi | Winner | Logistic regression · T−2h | 148/208 | 207/208 | 137/208 | TensorFlow · T−2d | 137/208 |
| Kalshi | Spread | Logistic regression · T−1d | 129/208 | 208/208 | 120/208 | Neural network · T−2h | 121/208 |
| Kalshi | Total | Extra trees · T−15m | 125/208 | 208/208 | 110/208 | Gaussian naive Bayes · T−2h | 108/208 |
| DraftKings | Winner | Logistic regression · T−2h | 148/208 | 207/208 | 137/208 | Extra trees · T−10m | 138/208 |
| DraftKings | Spread | Logistic regression · T−2h | 124/208 | 202/208 | 108/208 | Ridge regression · T−15m | 95/208 |
| DraftKings | Total | Ridge regression · T−1d | 126/208 | 208/208 | 108/208 | LightGBM · T−1d | 110/208 |
| FanDuel | Winner | Extra trees · T−10m | 145/208 | 207/208 | 137/208 | Extra trees · T−15m | 139/208 |
| FanDuel | Spread | Logistic regression · T−2h | 122/208 | 204/208 | 100/208 | Ridge regression · T−10m | 102/208 |
| FanDuel | Total | Extra trees · T−30m | 128/208 | 208/208 | 104/208 | Support vector regression · T−45m | 106/208 |
| Polymarket US | Winner | Logistic regression · T−1h | 147/208 | 207/208 | 138/208 | Extra trees · T−10m | 139/208 |
| Polymarket US | Spread | Logistic regression · T−2h | 134/208 | 208/208 | 119/208 | Ridge regression · T−1d | 101/208 |
| Polymarket US | Total | Ridge regression · T−1d | 126/208 | 208/208 | 111/208 | Support vector regression · T−1d | 111/208 |

Each cutoff is the time before the scheduled kickoff. For example, T−2h means two hours before the game. Each row represents one venue and one market. A result at one line does not establish performance at a different line or with another provider. Prior studies retain their original records and prices.

## Compare every cutoff

Each file covers four venues, three markets and nine cutoffs. Use venue, market, cutoff and frozen rank to follow an individual model between files. Two models can use the same algorithm and still make different picks.

| Download | Rows | How to use it |
| --- | ---: | --- |
| [Five models selected in 2025](validation-five.csv) | 540 | Compare the five individuals in their original validation order and follow each into the replay. |
| [Five highest replay records](replay-five.csv) | 540 | See the highest 2026 counts among the frozen candidates. This ranking uses the replay results. |
| [Votes and blends](ensembles.csv) | 108 | Compare the combination selected for each venue, market and cutoff with its own control. |

The feature descriptions summarize groups tested. The availability of weather, player reports and earlier errors varies by game and cutoff. An inactive player may be a healthy scratch. The source record does not establish an individual player’s lost workload. Learned combinations used earlier out-of-fold forecasts. The separate voting methods counted individual votes, gave each family one vote or weighted families by validation performance.

The files keep the game desk’s order in ties. For example, two FanDuel winner combinations at T−1h had 192 correct in validation. The desk’s choice replayed at 138/208. A separate summary broke the tie differently and showed 140/208. The ensemble file retains the desk’s choice.

## Evidence and exceptions

- **Training.** The study completed 37,658 configurations using three expanding folds for 2022–24 and a final fit through 2024. It recorded 150,632 new fits, 0 reused fits and **0 reported fit failures**. Missing prices and ungraded outcomes are separate from fit failures.
- **Price coverage.** The two training books supplied 75,988 of 76,032 price pairs under the reviewed timing rules. The study excluded 44 unresolved pairs across five games and retained other verified questions from those games. See the [price review](../../v18/r273-coverage/README.md) for the exact exceptions. Three training pairs and two validation pairs used approved later decision times. The conference finals and Super Bowl used 27 separately identified qualifying title contracts for winner questions.
- **Validation.** The 2025 season covers 285 games, including 13 postseason games. Polymarket US used Kalshi alone for 2025 selection and Polymarket US prices for the 2026 replay. Other venues used their own prices for both stages. Model choices were frozen before replay scoring.
- **Replay.** The 208 official finals include Pittsburgh at Jacksonville. A push, void or other non-decisive outcome stays in the full count. For accuracy on graded games, divide correct by graded. The market control uses the same eligible questions. The ensemble file counts seven market fallback calls across four rows. A fallback is separate from a direct model call.

The source for these aggregates is the completed NFL study’s validation and replay ledgers, reconciled with the game desk. Repeated cutoffs on one game are dependent observations. Picking a historical leader after comparing many models makes its record an optimistic estimate of future performance.
