# Weekly NBA probability correction

A new NBA challenger scored **227/336 outright winners (67.6%)** through December 7, four more than Kalshi's shorter-payout side. It corrected five market misses and lost one correct market call. The date-block 95% interval for the accuracy difference ran from 0.0 to +2.7 percentage points. The same rule trailed Kalshi on spreads and totals. It remains a research comparison with zero independently issued picks.

| Season and population | Correct / graded | Matched Kalshi | Model-only / Kalshi-only correct |
|---|---:|---:|---:|
| 2024–25 winner | 42/68 | 41/68 | 1 / 0 |
| 2025–26 winner | 732/1,060 | 730/1,060 | 7 / 5 |
| 2026–27 winner | 227/336 | 223/336 | 5 / 1 |
| 2026–27 spread, best observed | 179/336 | 182/336 | 60 / 63 |
| 2026–27 spread, market-wide best proven | 123/257 | 146/257 | 42 / 65 |
| 2026–27 total, best observed | 169/336 | 189/336 | 25 / 45 |
| 2026–27 total, market-wide best proven | 121/248 | 138/248 | 14 / 31 |

The NCAA and football projects had previously tested whether earlier settlements could improve the next week's decisions. This NBA test adapts the FBS weekly logistic model. It starts with Kalshi's normalized two-sided ask probability and uses the disagreement between that price and two saved NBA forecast distributions to estimate a correction. All three probabilities refer to the same contract and native YES side.

Before the first scheduled T−15 of each Pacific week, the challenger standardized its inputs and fitted its correction using only earlier verified settlements in the same market and proof population. One fixed regularization setting applied across all weeks. Each target received its own weekly model. Where fewer than 32 eligible prior games or either outcome class was missing, the fixed native market supplied the pick. All 336 current-season winners, observed spreads and observed totals had direct model decisions.

The two earlier seasons use held-out game predictions. Their equal-weight winner accuracy was 65.4% for the challenger and 64.6% for Kalshi. The 2024–25 spread and total native-price denominators were zero. In 2025–26 the challenger scored 523/1,071 on observed spreads and 571/1,066 on observed totals, versus 561 and 581 for Kalshi. The 2026–27 research design was registered after other current-season candidates had been studied. Its replay adds a comparison without replacing the prior-season nominees.

The challenger recorded 5,155 held contract decisions across seasons and overlapping evidence levels, using 178 weekly fits and the registered fallback. The earlier owner return's 54,598 base policy rows and 18,869 transfer decisions reproduced. A warm run reused all 178 weekly fits. Moving one game's settlement clock to a later season changed later eligible fits and preserved every decision frozen before that settlement.

[Registration](weekly-logit-registration.json) · [All annual outcomes, direct coverage and uncertainty](weekly-logit-validation.csv) · [Weekly training clocks and fit receipts](weekly-logit-fit-receipts.csv) · [Replay checks](weekly-logit-proof.json)

The independent SageMaker replay agreed on all 24,024 decision keys, sides and outcomes. Of the weekly YES probabilities, 561 differed by at most 0.0000000000000002 between environments. The full-precision fit hashes therefore differ for some records.
