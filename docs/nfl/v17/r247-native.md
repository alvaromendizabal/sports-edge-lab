# NFL · Native Kalshi price audit

[Game and cutoff evidence](r247-native-clocks.csv.gz) · [Original replay and exceptions](r247-207.md) · [Provider coverage](r247-provider.md) · [Caucus at the recovered prices](r247-reprice.md)

For all 13 games completed December 13, a two-sided quote existed at the exact check time on each original one-hour spread and five-minute total. **The original calculation missed the deadline on all 13 spreads and nine totals.** Recovering an earlier quote cannot change when a prediction was calculated. This research adds zero signed issues and leaves the published record, weekly locks and Circa unchanged.

## Which line would the selection rule have used?

All 26 original contracts were available. The rule selected the original line for 10 of 13 spreads and all 13 totals. It selected the following three different spreads.

| Game | Original line | Selected at one hour |
|---|---:|---:|
| Denver at New York Jets | DEN −3.5 | DEN −2.5 |
| Los Angeles Chargers at Las Vegas | LV −3.5 | LV −2.5 |
| New Orleans at Carolina | CAR −6.5 | CAR −5.5 |

At one observation time, rank eligible contracts by the larger minimum gross payout across YES and NO. Break ties by the larger remaining payout, then alphabetically by ticker. The evidence file gives both the original and selected ticker for the 26 priority questions. Recovering the same line does not verify an earlier model output.

## How many pairs did we recover?

The file covers the 13 new games at all ten cutoffs, plus the 12 earlier games under review at five days. Each question appears once under each timing rule. The exact column counts pairs at the deadline minute itself. By deadline includes those pairs and any earlier eligible pairs. Nearest can include later observations, with equal distances resolved toward the earlier one. The late column counts nearest choices after the deadline.

| Games | Market | Questions | Exact | By deadline | Late | Nearest |
|---|---|---:|---:|---:|---:|---:|
| Week 14 | Spread | 130 | 118 | 128 | 8 | 130 |
| Week 14 | Total | 130 | 115 | 127 | 10 | 130 |
| Week 14 | Winner | 130 | 110 | 117 | 7 | 121 |
| Earlier T−5d | Spread | 12 | 5 | 9 | 4 | 11 |
| Earlier T−5d | Total | 12 | 6 | 10 | 2 | 10 |
| Earlier T−5d | Winner | 12 | 6 | 12 | 4 | 12 |
| All | All | 426 | 360 | 403 | 35 | 414 |

This table selects an observation time first, then checks whether the contract at that time has the recorded direction. Of the 23 gaps by deadline, 21 had an open contract but no usable pair at the selected observation. Two had no matching contract open at the deadline in the retrieved menu. In a separate check, filtering by the recorded contract before choosing the time recovered ten more winner pairs at earlier minutes. That brings coverage by deadline to 413 of 426 under the alternative rule. Spread and total coverage stayed the same. Neither rule adds a forward grade.

The native audit uses [Kalshi one-minute bars](https://docs.kalshi.com/api-reference/market/batch-get-market-candlesticks) and [event terms](https://docs.kalshi.com/api-reference/events/get-event). One-minute closes describe historical quotes. YES uses the ask, and NO uses one dollar minus the YES bid on the same contract. A pair requires both quotes, matching sides and a pregame timestamp. Winner uses a binary contract with a previously recorded direction. Separate opposing-team YES offers stay outside this comparison.

The main search spans five minutes on either side of each deadline and stops before kickoff. The three earliest games were checked separately in Kalshi’s historical archive. That search extends up to three hours before each five-day deadline and five minutes afterward. Blank observations indicate that the original selection procedure returned no eligible pair. Neither executable size nor a complete historical menu is certified. The time on the bar is distinct from retrieval and from the original decision.
