# FBS cutoff recovery and validation

[Open the dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Every fixture and cutoff](../../weekly/horizon-fixtures.csv) · [Top five and features](../../weekly/horizon-top-five.csv) · [Latest picks and issue times](../../forward/week.md)

The dated season roster contains 949 FBS-involved fixtures. The 901 finals include games against FCS opponents and conference championships. The remaining 48 fixtures include seven unfilled CFP slots.

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 510/672 | 75.89% | 508/672 | 229 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 298/549 | 54.28% | 284/549 | 352 | 87 |
| T−5 days | Total | book and form ridge from 2020 · score means | 343/647 | 53.01% | 314/647 | 254 | 110 |
| T−1 day | Winner | interactions ridge from 2020 · 55% confidence gate | 571/749 | 76.23% | 561/749 | 152 | 0 |
| T−1 day | Spread | Book and form ridge · Football score advantage of 3 points | 323/616 | 52.44% | 298/616 | 285 | 109 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 398/749 | 53.14% | 378/749 | 152 | 127 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 579/759 | 76.28% | 571/759 | 142 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 339/625 | 54.24% | 319/625 | 276 | 99 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 411/759 | 54.15% | 392/759 | 142 | 121 |
| Just before T−15 | Winner | forecast-only preseason stack | 683/878 | 77.79% | 680/878 | 23 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 498/901 | 55.27% | 460/901 | 0 | 133 |
| Just before T−15 | Total | team_h84_s8_m2 | 480/901 | 53.27% | 447/901 | 0 | 151 |
| Exact T−15 | Winner | forecast-only preseason stack | 623/816 | 76.35% | 620/816 | 85 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 369/658 | 56.08% | 331/658 | 243 | 92 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 336/606 | 55.45% | 300/606 | 295 | 89 |


Every scored model and the shorter-payout control use the same game and contract within each row. The near-15 window covers the five minutes ending at the deadline. The exact panel requires native evidence of the selected contract at T−15. Independently timed future issues have their own ledger. The selected 2026 policies have retrospective selection exposure.

## Source and model recovery

The historical subscription captured 4,367 distinct source responses using the Kalshi bookmaker, including alternate spreads and totals. Excluding explicit zero-size offers left 6,125 selected early game-market pairs out of 8,109. The exact and near-15 populations retain their separate proofs. A shorter-payout tie selects native NO.

All nine early panels compare 198 settings on the same contracts. Fourteen fitted football models supplied score forecasts. Each panel replayed the 189 registered policies and nine additional score-based challengers, amounting to 1,212,750 signed decisions. Rerunning the leaders on the earlier price archive reproduced all nine earlier first-place scores. One Oklahoma–Ole Miss schedule revision at the one-hour cutoff required the retained named forecast or the documented market fallback for other components. Some earlier-week residual and ensemble comparisons differ from the older archive. The late panels retain the wider archive of signed decisions. The just-before spread leader is uniquely first among the tested distinct ballots across all 901 finals. The exact panels have 85 missing winners, 243 missing spreads and 295 missing totals.

[Football score-head transfer and paired results](score-heads.md) · [Historical receipt](source-receipt.json) · [198-setting regrade](summary.csv) · [Original FBS recovery record](../../../v14/owner-status.md)

## All three markets at all five cutoffs

310 completed fixtures have all 15 prices and grades. Across those same games the exact-T−15 models scored 223/310 winners, 169/310 spreads and 174/310 totals. Kalshi scored 219, 158 and 161 respectively. Selection used the broader market-specific samples and the models were then evaluated on this intersection.

[310-game membership and all excluded fixtures](../../weekly/all-cutoffs-membership.csv) · [Matched counts across all five deadlines](../../weekly/all-cutoffs-scorecards.csv) · [All three markets at each deadline](../../weekly/same-fixture-scorecards.csv)

## Contract proof and historical coverage

Of 1,984 missing early cells, 1,679 lacked a positive-size two-sided offer in the retained responses, 164 had no listed event in the snapshot and 141 had a conflicting kickoff version. The near-T−15 view accepts quotes within five minutes leading up to the deadline. Separately, the native archive observed an exact pair on 897 spreads and 892 totals. Exhaustive menu evidence certified the selections on 658 spreads and 606 totals. Historical native coverage in 2024 was zero on the registered validation target. In 2025, certified rows existed for 237 spreads and 215 totals. The two-season historical selection remains provisional.

[Native proof levels](../../current/native-only-coverage.csv) · [Historical validation weights](../../current/historical-validation-weights.csv) · [Texas Tech–Utah native terms and settlement](../../current/texas-tech-utah.json)

## Exact observed prices, held validation and follow-up studies

The all-season outright forecast with its registered football fallback scored **706/901**. The paired spread and total comparison closest to T−15 covers every final, with **498/901 spreads** and **480/901 totals**. The official certified exact comparison has a different denominator for each market. [All 901 outright results](../2026-12-08-three-market-matched/README.md) · [Reviewed policies and matched 95% intervals](matched-validation.csv) · [Held 2026 performance using 2025-only model selection](exact-clock-and-held-evaluation.md)

- [Rank on observed exact-clock prices](exact-observed-ballot-ranking.md)
- [FBS receiving test for transfer records 233–236](receiving-233-236/README.md)
