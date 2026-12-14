# NFL · Earlier Kalshi prices and alternate lines

[Native clocks](r248-native-clocks.csv.gz) · [Alternate counts](r248-alternate-counts.csv) · [Prior native review](r247-native.md) · [Provider timing](r247-provider.md)

We recovered **11 additional pairs by deadline** in the historical search. The 13 most recent finals at ten cutoffs and the 12 older games at five days yield 426 questions across spread, total and winner. These questions are a subset of the season review. They do not count as 426 independent games.

| Question timing | Before search | After search |
|---|---:|---:|
| At exact minute | 360 | 360 |
| At or before deadline | 413 | 424 |
| Closest pregame minute | 423 | 424 |
| Closest but late | 40 | 40 |

## Thirteen prior gaps

The extension obtained 11 successful responses across 11 requests for 11 target windows. It supplied 1,858 two-sided minute observations. We looked back up to three hours for the 11 open contracts. Two other questions had no matching open contract in the recovered menu. The table shows the YES side of each two-sided pair and the offset from the deadline. A negative offset means earlier. A positive one marks a quote that cannot count as on time.

| Game | Market | Cutoff | By deadline | Closest | Result by deadline |
|---|---|---|---|---|---|
| CHI at GB | Spread | T5D | — | — | No matching contract open |
| CHI at GB | Total | T5D | — | — | No matching contract open |
| NYJ at LAC | Spread | T5D | NYJ -10.5 (-480 s) | LAC -3.5 (+60 s) | Recovered |
| NE at LAC | Spread | T5D | NE -13.5 (-720 s) | NE -6.5 (+60 s) | Recovered |
| NE at LAC | Total | T5D | Over 39.5 (-480 s) | Over 39.5 (-480 s) | Recovered |
| CHI at MIA | Total | T1D | Over 41.5 (-540 s) | Over 40.5 (+60 s) | Recovered |
| DEN at NYJ | Total | T2D | Over 26.5 (-600 s) | Over 44.5 (+60 s) | Recovered |
| HOU at WAS | Winner | T2D | HOU (-600 s) | HOU (+60 s) | Recovered |
| IND at PHI | Spread | T5D | PHI -17.5 (-480 s) | PHI -20.5 (+60 s) | Recovered |
| LA at SF | Total | T2D | Over 46.5 (-1020 s) | Over 41.5 (+60 s) | Recovered |
| NO at CAR | Winner | T5D | CAR (-1080 s) | CAR (+60 s) | Recovered |
| TB at BAL | Spread | T2D | TB -1.5 (-540 s) | BAL -2.5 (+60 s) | Recovered |
| TB at BAL | Winner | T2D | BAL (-420 s) | BAL (+60 s) | Recovered |

We checked [Kalshi minute data](https://docs.kalshi.com/api-reference/market/batch-get-market-candlesticks) against contract terms, the fixture, the known schedule and the original selection rule. At one minute, select the contract with the largest lower gross payout, breaking ties by the other payout and ticker. At equal distances use the earlier minute. Execution size and complete historical menus remain unverified. No price recovery changes the calculation time of an earlier prediction, weekly locks, Circa or the signed record.

## Additional provider lines

The retained Week 14 archive has 4,225 alternate price pairs at the requested one-hour and five-minute snapshots. Of those, 81 duplicate the same source’s main strike at that observation. The table counts the 4,144 others. A line can appear at both cutoffs. The [full count file](r248-alternate-counts.csv) separates cases where the provider supplies no main line at that snapshot. A zero means the archive has no qualifying observation.

| Venue | Spread T−1h | Total T−1h | Spread T−5m | Total T−5m |
|---|---:|---:|---:|---:|
| DraftKings | 542 | 580 | 372 | 399 |
| FanDuel | 0 | 0 | 0 | 0 |
| Kalshi | 268 | 216 | 198 | 144 |
| Polymarket US | 519 | 363 | 320 | 223 |

Alternate lines are available for separate research. We do not carry them forward to other cutoffs or substitute them for registered main lines. Provider exchange prices lack native identity and settlement verification. Signed issues and new grades from this audit are both zero.
