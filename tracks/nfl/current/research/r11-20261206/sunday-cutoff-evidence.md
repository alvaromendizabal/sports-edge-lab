# NFL Sunday, December 6 • verified T−15 targets

These 11 games passed their decision deadlines. By 4:16 PM Pacific the NFL had reported 9 final scores. Each replay is graded after the native selected contract has also finalized. Houston–Pittsburgh appears on the upcoming board.

| Market | Selected out of 11 | No eligible pair | Unresolved | Graded | Model replay | Shorter payout | Model alone correct | Control alone correct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Winner | 11 | 0 | 0 | 9 | 6/9 | 6/9 | 0 | 0 |
| Spread | 9 | 1 | 1 | 8 | 3/8 | 2/8 | 2 | 1 |
| Total | 8 | 2 | 1 | 7 | 5/7 | 5/7 | 2 | 2 |

The original score distributions were issued before kickoff minus 900 seconds. The seven morning games use December 4 forecasts. The four afternoon games use the December 6 forecasts issued at 11:54 a.m. Pacific. The CSV records each actual model issue time. The picks shown here were reconstructed afterward by applying the pregame distribution to the selected native contract. These model replay records form their own policy series. The market control selects the shorter reciprocal purchase payout, with native NO on ties.

**One settled spread.** Cincinnati at Cleveland kicked off at 10:00 a.m. Pacific. At 9:45 a.m. the selected ticker was `KXNFLSPREAD-26DEC06CINCLE-CIN7`. YES was Cincinnati −6.5 at a $0.53 ask, a gross payout of 100/53. NO was Cleveland +6.5 at a $0.48 ask, a payout of 25/12. The rank was (6/53, 125/636, KXNFLSPREAD-26DEC06CINCLE-CIN7). The native candle ended at 17:45:00 UTC. Its closing YES bid was $0.52, equivalent to the $0.48 NO ask. Cleveland won 27–10 and Kalshi settled YES at $0. The replay selected Cleveland +6.5. [Native market](https://external-api.kalshi.com/trade-api/v2/markets/KXNFLSPREAD-26DEC06CINCLE-CIN7) · [Official schedule and scores](https://www.nfl.com/schedules/2026/by-week/week-13)

Both official market catalogs were exhausted for each event. The target selector used only contract terms, schedule, lifecycle, and quote evidence. Each exact ask pair came from a native candle ending at the cutoff. For contracts missing that minute, verified quote extrema over a containing hour could exclude the contract only when they mathematically precluded a qualifying payout. No hourly extremum was published as a purchase price. Native terms and exact rational ranking were verified using the R11 selector. CAR–MIN spread and BUF–NE total remain unresolved because missing exact quotes could change selection. No qualifying pair was found in JAX–CHI spread, JAX–CHI total, or DET–ATL total.

[Game-by-game evidence and outcomes](sunday-cutoff-grades.csv)
