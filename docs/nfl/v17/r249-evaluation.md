# NFL R249 · Matched comparisons

The published first ranks kept their lead on the 207 completed games. For native Kalshi, the strongest observed R249 representative model in each market got **117 of 207 spreads** at one hour and **112 of 207 totals** at five minutes. The [six new caucus tests](r249-six.md) are separate. The best of those reached 113 spreads and 122 totals. These different policies emerged after inspection. Neither reached the first 66.9% milestone, which requires 139 correct on 207. The 70% and 75% thresholds require 145 and 156. This replay earned zero independent forward grades.

## Same games and original questions

Every row includes the same 207 original questions per market. Thirteen spreads had late quotes and calculations. Nine totals had late calculations. These same questions with deadline exclusions appear under `strict` in the [original ranking](r249-original-rank.csv.gz). Exclusions leave 194 spreads and 198 totals. The first published ranks, chosen using 2026 results, got 124 and 130 correct on those subsets. The validation leaders, selected using equally weighted 2024 and 2025 weekly accuracy, got 108 and 84.

| Method | Spread correct | Spread direct | Total correct | Total direct |
|---|---:|---:|---:|---:|
| Published first rank | 129/207 | 116/180 | 135/207 | 122/180 |
| Market benchmark | 111/207 | — | 104/207 | — |
| Validation leader | 113/207 | 100/179 | 90/207 | 76/179 |
| Best observed R249 representative policy | 117/207 | 108/192 | 112/207 | 105/192 |
| Popular vote | 103/207 | 93/189 | 94/207 | 87/192 |
| Equal families | 102/207 | 90/186 | 94/207 | 86/191 |
| Validation points | 102/207 | 93/190 | 93/207 | 86/192 |

The published first ranks have 14 known fallbacks and 13 more calls with unavailable direct status. R249 uses the market control when a model lacks timely inputs or the voting rule ties or has no votes. Its direct columns omit these cases. The published first rank and individual rankings remain fixed through the replay. On the full original comparison, the new TensorFlow spread validation leader gained 19 correct decisions over its R248 counterpart. The new Random Forest total validation leader lost three. The popular caucus lost one spread and two totals versus R248.

## How to read the methods

- **Ranked** uses one validation leader per family. The same validation selections travel across the cutoff replays. Predictions use the quoted strike, applying each model’s input clock.
- **Direct** selects within the subset excluding weekly market features and market-residual targets. The strike still determines the question. In a column headed direct, the count always means calls made without a market fallback.
- **Reserve** starts with that family’s ranked representative. If the ranked forecast lacks timely features, the same family’s market-independent representative gets a chance before market fallback. The strongest observed R249 spread result used this rule with TensorFlow. The strongest total result used the second-ranked market-independent family, PyTorch.
- **Equal** and **weighted** within each view use its eight representatives. The three separate caucuses vote across up to 100 delegates per family. Neither vote margin nor turnout estimates a win probability.
- **Matched rank** counts the methods with strictly more correct answers and adds one. Ties share the rank. This observed order does not select the model for the next game.

[Validation identities](r249-validation.csv) · [Original fixtures](r249-original.csv.gz) · [Original coverage](r249-original-coverage.csv) · [Original disagreements](r249-original-comparison.csv.gz)

## Reconstructed prices

The second ledger starts from the original archived contracts and recovers earlier observations when supported. It scores 207 native Kalshi spreads at one hour and 207 totals at five minutes by deadline. The TensorFlow reserve obtained 116 spreads and the market-independent PyTorch model obtained 112 totals. The market benchmark obtained 110 spreads and 104 totals. The popular vote obtained 103 and 94. Changing the deadline evidence can change the strike. The historical first rank is absent from this separate panel when an identical original question cannot be guaranteed.

For 160 latest-by-deadline panels, 31 have 207 grades. The ledger includes 19,879 supported prices and settlements and 13,241 exclusions or gaps. The separate nearest-observation view scores 20,436, including 6,896 late observations. No figures pool repeated games into one accuracy. Provider-only exchange observations without verified settlement stay ungraded. The fixture ledgers retain timing, ties and gaps. The earlier [quote assessment](r248-repriced-observations.csv.gz) documents the historical source questions. Its model grades belong to R248.

[Reconstructed ranking](r249-repriced-rank.csv.gz) · [Fixtures](r249-repriced.csv.gz) · [Coverage](r249-repriced-coverage.csv) · [Disagreements](r249-repriced-comparison.csv.gz)

## Uncertainty and limits

The [paired audit](r249-pairs.csv.gz) compared the 33 R249 methods here to the market on 400 supported panels and to the first published rank on 200 original panels. Of 13,200 market comparisons, 2,568 had a higher point estimate. Of 6,600 comparisons to the published first rank, none had a higher point estimate. No positive result survived Holm adjustment across these 19,800 comparisons. Different experimental caucuses have their own comparisons.

The audit includes both correct, both wrong and both directions of disagreement. It uses a two-sided exact binomial test on discordant decisions and Wilson 95% intervals on accuracy. For paired changes it resamples entire game weeks 2,000 times per panel, reporting the 2.5th and 97.5th percentiles in percentage points. Fourteen weeks provide limited independent information. Reusing these games for experiments and inspecting the published leaders can overstate performance. The adjustment covers this audit only.

The [reliability table](r249-reliability.csv.gz) groups direct positive probabilities in ten bins, with the highest bin including one. The paired audit reports Brier and natural log loss with a probability floor of 1e-10 for direct predictions. Neither market fallbacks nor aggregate vote shares enter these losses. This additional audit followed inspection of individual results. It is exploratory.

## Future slots

The forward ledger covers one [Monday matchup](r249-monday.json), [15 more games](r249-week15.csv.gz) within seven days, and [62 later games or playoff slots](r249-remaining.md). For the 15-game window, the five weekly market-independent representatives supplied 4,500 decisions on 900 sportsbook questions. Six of those 900 deadlines had passed. The 870 provider-only exchange questions remain price-only and 30 had no verified pair. The unrestricted first five lacked the required current inputs on these sportsbook questions. The forecast clocks in this window go back to November 25 UTC. Missing signed issues leave all forward grades pending. The 648 earlier weekly elections, schedule revisions and Circa remain separate.
