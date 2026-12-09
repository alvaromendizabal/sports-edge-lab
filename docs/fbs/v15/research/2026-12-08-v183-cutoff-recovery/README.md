# FBS cutoff recovery and validation

[Open the dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Every fixture and cutoff](../../weekly/horizon-fixtures.csv) · [Top five and features](../../weekly/horizon-top-five.csv) · [Latest picks and issue times](../../forward/week.md)

The dated season roster contains 949 FBS-involved fixtures. The 901 finals include games against FCS opponents and conference championships. The remaining 48 fixtures include seven unfilled CFP slots.

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend with corrected-book fallback | 510/672 | 75.89% | 508/672 | 229 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means with corrected-book fallback | 297/549 | 54.10% | 284/549 | 352 | 88 |
| T−5 days | Total | book and form ridge from 2020 · score means with corrected-book fallback | 339/647 | 52.40% | 314/647 | 254 | 114 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate with corrected-book fallback | 571/749 | 76.23% | 561/749 | 152 | 0 |
| T−1 day | Spread | Joint148 book_form ridge since 2020 · Football score advantage of 3 points | 323/616 | 52.44% | 298/616 | 285 | 109 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve with corrected-book fallback | 396/749 | 52.87% | 378/749 | 152 | 129 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate with corrected-book fallback | 579/759 | 76.28% | 571/759 | 142 | 0 |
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

Seven revised early panels show the best of 12 re-evaluated policies. Two one-hour panels retained their previous 189-setting review on identical contracts. The late panels also carry their registered archived settings. The ranking scope is shown per market.

[Football score-head transfer and paired results](score-heads.md) · [Historical receipt](source-receipt.json) · [Earlier model scope](corrected-early-scope.csv) · [Original FBS recovery record](../../../v14/owner-status.md)
