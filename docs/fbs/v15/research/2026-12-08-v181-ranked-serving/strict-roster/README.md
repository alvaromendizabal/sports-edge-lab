# FBS 2026 common-contract and score-distribution validation

The original FBS football ridge and ExtraTrees score models had dated, pregame numerical inputs for five completed fixtures at least two hours before kickoff. The two-model roster scored 4/5 winners, 3/5 spreads and 4/5 totals on those fixtures. Kalshi scored 4/5 in each market. Adding the 2016-start ridge yielded 4/5, 4/5 and 3/5. Remaining eligible contracts used the matched paired-market direction. This transfer from NCAA ledger entries 221 and 222 has zero independently issued 2026 grades.

| Market | Common observed | All three quote clocks at T−15 | Common certified T−15 | All three within five minutes |
|---|---:|---:|---:|---:|
| Winner | 695 vs 692 / 890 | 614 vs 611 / 806 | 362 vs 357 / 471 | 681 vs 678 / 876 |
| Spread | 480 vs 455 / 890 | 431 vs 405 / 806 | 250 vs 239 / 471 | 471 vs 444 / 876 |
| Total | 476 vs 444 / 890 | 431 vs 400 / 806 | 248 vs 231 / 471 | 469 vs 438 / 876 |

Each cell shows the fixed season leader’s correct count, matched Kalshi correct count and common graded denominator. The three season representatives stayed fixed across the four fixture groups. The 901-row membership file identifies the eleven missing two-sided winners and each fixture’s clock and certification memberships.

## Same-law FBS scoring estimates

Each saved FBS point pair was combined with its 160 nearest prior-season paired score residuals. Each of the three candidate models used 1,853 completed 2024–25 calibration games. The saved model fits and the integer-score generation code came from the dated V148 archive. All decisions reuse the selected native side, strike and original quote. Equal decision margins go to the matched market side.

| Policy | Winner / 890 | Spread / 901 | Total / 901 |
|---|---:|---:|---:|
| 2020-start ridge expectation | 657 | 447 | 423 |
| Same distribution, median | 659 | 450 | 425 |
| Same distribution, settlement probability | 659 | 451 | 424 |
| Two original constituent models, T−120 | 692 | 459 | 447 |
| Three original constituent models, T−120 | 692 | 460 | 446 |
| Paired Kalshi | 692 | 460 | 447 |

The single-ridge policies had numerical inputs on 882, 893 and 893 observed winner, spread and total contracts. They are retrospective forecasts on the original input clock. For the strict rosters we additionally verified that the fitted objects, source observations, residual definition and fixture pivots were already in the December 4 archive by T−120. That source had already been uploaded at 23:21:09 UTC. Each strict roster made direct decisions on five fixtures in each market. A reversal of every 2026 settlement left all 16,152 recorded decisions identical. A clean offline run reproduced all four result files byte-for-byte. No model overtook the broad historical leaders.

[123 scorecards](scorecards.csv) · [901 fixture memberships](every-fixture.csv) · [Validation receipt](verification.json) · [Study registration](registration.json)
