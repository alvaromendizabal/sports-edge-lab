# NBA 2026–27 · Model accuracy by forecast deadline

[Open the interactive model comparison](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#models) · [All 1,231 season games by week](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#games) · [Current December 8–15 picks and missing inputs](../../2026-12-08/upcoming.md)

The table compares the highest observed model or policy with the Kalshi shorter-payout side on the **same game, side pair and strike**. Each entry gives correct / graded. The 340 finals are the validation population. The last column counts fixtures with all three markets available at that deadline. The [common-fixture scorecards](common-fixture-scorecards.csv) recalculate each market on exactly those game IDs.

| Pregame pricing deadline | Winner | Spread | Total | All three priced |
|---|---:|---:|---:|---:|
| Five days | 13/20 vs 12/20 | 10/15 vs 8/15 | 10/15 vs 6/15 | 15 |
| One day | 123/183 vs 119/183 | 99/179 vs 99/179 | 98/180 vs 98/180 | 177 |
| One hour | 236/339 vs 227/339 | 195/340 vs 180/340 | 194/340 vs 183/340 | 339 |
| Strictly before T−15 | 232/337 vs 225/337 | 196/340 vs 183/340 | 203/340 vs 194/340 | 337 |
| Exact T−15 | 237/338 vs 225/338 | 195/338 vs 184/338 | 202/338 vs 193/338 | 338 |
| Exact T−15, market-wide line verified | 237/338 vs 225/338 | 155/259 vs 148/259 | 74/126 vs 72/126 | 114 |
| Latest at or before T−15, all finals | 237/340 vs 226/340 | 196/340 vs 185/340 | 204/340 vs 195/340 | 340 |

## Price and model coverage

For each game independently, the spread and total maximize the smaller of the two offered gross payouts, including alternate lines, with no floor or cap. A contract must have identified, positive-size opposing sides. The rankings use the latest eligible observed subscription snapshot at or before each deadline. All source prices came from The Odds API with the bookmaker set to Kalshi. Every fixture retains its timestamp, snapshot age, source hash or specific gap. Original schedule evidence and historical model inputs must both predate the relevant decision. Pregame score histories use only outcomes known by the model's freeze.

At five days, all recorded spread and total menus opened after the deadline for 315 fixtures. Ten more games lack an eligible dated schedule, leaving 15 grades in each market. At one day, 153 of those menus opened too late. At one hour all 340 spreads and totals were priced, and one winner lacked an eligible pair. All 1,611 early selections passed a separate check of both native contract identifiers and venue opening times. Five one-hour grades originally used the final NBA score with verified half-point terms. At 2:47 p.m. Pacific, the venue returned finalized outcomes for all five, confirming each grade. [Five supplemental settlement receipts](supplemental-venue-settlements.json) [Every missing game and price](horizon-fixtures.csv) · [Independent venue opening and closing checks](cutoff-market-lifecycle.csv.gz) · [22 additional pregame schedule receipts](schedule-witnesses.json)

Exact T−15 supplied 338 grades per market. The full-population review fills Brooklyn at Chicago and Golden State at New Orleans with the snapshot 4 minutes 24 seconds before T−15. The strictly-before comparison independently searches for an earlier observation even when an exact one exists. It found 337 winners and 340 spreads and totals. Its winner, spread and total grades on the 337 common fixtures are 232, 194 and 201 versus Kalshi’s 225, 181 and 192. [Every exact or earlier observation](late-clock-games.csv.gz)

The proven-market-wide subset requires evidence that the price menu establishes the best available line. That yields 259 spreads and 126 totals, with 114 games shared across all three markets. The early-horizon results are best observed in the subscription archive. Current-season outcomes were used to rank policies, so these results are retrospective. A model with a prospectively proven advantage has yet to be established.

## Leading policies

| Deadline | Market | Best observed model or policy | Correct / graded | Kalshi | Direct / fallback |
|---|---|---|---:|---:|---:|
| Five days | Winner | FBS team-scoring tail | 13/20 | 12/20 | 20/0 |
| Five days | Spread | FBS team-scoring tail | 10/15 | 8/15 | 15/0 |
| Five days | Total | FBS iterated offense–defense adjustment | 10/15 | 6/15 | 15/0 |
| One day | Winner | Paired team scores from Kalshi-settled games | 123/183 | 119/183 | 66/117 |
| One day | Spread | FBS iterated offense–defense adjustment | 99/179 | 99/179 | 179/0 |
| One day | Total | Kalshi shorter-payout policy | 98/180 | 98/180 | 180/0 |
| One hour | Winner | Paired team scores from Kalshi-settled games | 236/339 | 227/339 | 151/188 |
| One hour | Spread | NFL team-margin tail, half-market blend · venue clocks | 195/340 | 180/340 | 340/0 |
| One hour | Total | sklearn_linear · ALL_MARKET_PLUS_BASKETBALL · b095_mean_bias | 194/340 | 183/340 | 110/230 |
| Strictly before T−15 | Winner | PyTorch MLP, basketball without last ten, market fallback | 232/337 | 225/337 | 107/230 |
| Strictly before T−15 | Spread | FBS prior-season calibration · offset only curve 16 | 196/340 | 183/340 | 340/0 |
| Strictly before T−15 | Total | Linear regression, basketball and market, market fallback | 203/340 | 194/340 | 110/230 |
| Exact T−15 | Winner | Paired team scores from Kalshi-settled games | 237/338 | 225/338 | 150/188 |
| Exact T−15 | Spread | NFL team-margin tail with a half-market blend | 195/338 | 184/338 | 338/0 |
| Exact T−15 | Total | XGBoost · availability rule | 202/338 | 193/338 | 337/1 |
| Exact T−15, market-wide line verified | Winner | Paired team scores from Kalshi-settled games | 237/338 | 225/338 | 150/188 |
| Exact T−15, market-wide line verified | Spread | FBS prior-season calibration · offset full 4 | 155/259 | 148/259 | 259/0 |
| Exact T−15, market-wide line verified | Total | PyTorch MLP · Basketball team ratings | 74/126 | 72/126 | 126/0 |

The early comparison checked 5,808 saved numerical forecast vectors alongside fixed policy, score-distribution and blend candidates. Each policy must have source timing appropriate to its deadline. When eligible forecasts are sparse, several policies can issue identical picks. The five-day spread comparison includes only two distinct sets of picks. Results include the number of direct calls and fallbacks, calibration, family, features, matched Kalshi results and descriptive uncertainty for each ranked policy. The broader quarter-hour study included 38,852 historical settings and 640 feature ablations. Current-season selection used held-game features known by the relevant issue time. A single outcome could affect the retrospective choice of leader, and the reported intervals do not adjust for trying many settings.

[Five per early cutoff and market, including features](horizon-top-five.csv) · [Complete early scorecards](horizon-scorecards.csv.gz) · [Every top-five decision](horizon-finalist-decisions.csv.gz) · [Early rankings and distinct picks](horizons.json) · [Quarter-hour models, methods and ties](late-clocks.json) · [Earlier model, calibration, ensemble and feature-selection review](../2026-12-08-reviewed-rankings/README.md)

## Registered cross-project challengers

The 226–231 receiving test repriced authentic archived NBA Extra Trees forecasts, the opposite of each direct forecast, and an orientation frozen using earlier settled weeks. Held and future outcome perturbations preserved all 144 weekly choices. The 54 scorecards give 16,542 matched decisions, with chronologically reconstructed and originally recorded forecasts shown separately. The recorded T−120 totals scored 187/340 for the original direction, 193/340 for the fixed inverse and 181/340 for prior-week direction selection. Kalshi scored 195/340 and the reviewed total policy scored 204/340 on the same contracts. The original numerical archive qualified directly on 110 of those totals. No model refits or prospective outcomes entered this test. [Preregistration](transfer-registration.json) · [Scorecards](extra-trees-scorecards.csv) · [Every direction](extra-trees-held-directions.csv.gz) · [Week-by-week locks](extra-trees-weekly-locks.csv)

For the timely-points transfers, 324 of 340 available score estimates were retrospective replays. Sixteen came from earlier published previews, of which 15 passed issue, input and storage clock checks. Across those 15, mean absolute error was 11.90 points for the home margin and 13.31 points for the total. [All 340 point-source decisions](point-source-audit.csv)

The NFL supplement in register row 232 tested how often the exact T−15 ticker was already present earlier. The NBA check found that exact spread at five days in 15 cases, at one day in 173, and at one hour in 336. For totals, the counts were 15, 159 and 332. The independently selected five-day line matched the later exact line on only six spreads and three totals. This same-ticker diagnostic uses the later contract identity retrospectively. Every ranked early policy selects its contract independently at its own deadline. [Supplemental registration](registration-232.md) · [Matched earlier and later Kalshi directions](identical-ticker-summary.csv) · [Fixture detail](identical-ticker-decisions.csv.gz)

## Issued picks

The December 8–15 board covers all 43 fixtures and 129 market slots. At 2:27:47 p.m. Pacific, six reviewed picks were issued from 111 opposing price pairs. Eighteen earlier issues retain their own clocks and 105 slots identify the missing input. The current board uses the reviewed full-season winner, spread and total policies. The early-cutoff comparisons measure historical performance at their own deadlines. [Full eight-day board and quote times](../../2026-12-08/upcoming.md) · [All Kalshi-listed season events](../../2026-12-08/season-event-census/README.md) · [Owner launch and qualification](../../launch.md)
