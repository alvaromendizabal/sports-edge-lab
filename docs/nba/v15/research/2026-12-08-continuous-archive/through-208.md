# NBA probability models through register entry 208

Two weekly probability models each called **235 of 340 winners correctly (69.12%)** in 2026–27 validation. Kalshi called 226/340 (66.47%) on the identical contracts. Three more correct calls would reach 70%. The family-only model also called 191/340 spreads (56.18%) against 185/340 (54.41%). For totals, its 177/340 trailed Kalshi’s 195/340 (57.35%). [42 scorecards](through-208-scorecards.csv) · [14,280 matched decisions](through-208-decisions.csv.gz)

| Winner model | Correct / graded | Kalshi | Model only / Kalshi only | Exact T−15 model / Kalshi | Earlier pair model / Kalshi |
|---|---:|---:|---:|---:|---:|
| Weekly archive-family probabilities | 235/340 | 226/340 | 13 / 4 | 233/338 · 225/338 | 2/2 · 1/2 |
| Weekly full model | 235/340 | 226/340 | 20 / 11 | 234/338 · 225/338 | 1/2 · 1/2 |

The two models disagreed on 16 fixtures. Each used 297 weekly fitted decisions and the shorter-payout side for 43 warm-up decisions. Each had a 95% Wilson interval of 64.02%–73.79% on the observed winner rate. The models were evaluated after earlier studies of this season. Neither has independent pregame issues or a proven predictive lead. [Source support and season](through-208-summary.json)

## What the models used

The family-only model took each eligible saved recipe’s raw and calibrated numerical probability for the selected YES side. It averaged available variants within each estimator family, then averaged the families. The weekly fit used the difference from the probability implied by the two Kalshi asks. The full model added the numerical probability from a fixed raw Huber score distribution, agreement and separation between the two signals, and dispersion across families. Monday midnight Pacific fixed each model’s coefficients. A week qualified for fitting after at least 32 contracts from earlier weeks had verified settlement timestamps before that Monday. [Every week and its available prior outcomes](through-208-locks.csv)

The eligible NBA recipe roster contained 30 sport-only distributions. Their last fitted labels were dated June 19, 2024. The saved roster froze October 1, 2026, ahead of the validation season. All 338 exact-price fixtures per market had a matching saved numerical Huber distribution with eligible T−120 inputs and a matching archive-family probability. The other two contracts had earlier provider snapshots. They retained their prices and grades with missing numerical signals assigned zero difference from the market. A weekly fit can still vote using its learned intercept on those two games. The Huber score archive is a chronology-checked retrospective reconstruction. Its archived input time and issue time have distinct meanings.

## Other receiving comparisons

| Method | Winner / 340 | Spread / 340 | Total / 340 |
|---|---:|---:|---:|
| Matched Kalshi side | 226 | 185 | 195 |
| Raw, chronologically qualified NBA Huber probabilities | 220 | 162 | 158 |
| Price correction fit on 2025–26 Huber probabilities | 226 | 185 | 179 |
| Weekly family-only probability correction | 235 | 191 | 177 |
| Weekly full probability correction | 235 | 170 | 166 |
| Weekly Huber-only correction | 233 | 182 | 176 |
| NCAA three-design weekly election, chronological inputs | 225 | 185 | 168 |
| NCAA three-design weekly election, original input gate | 226 | 176 | 195 |

For entry 208, NBA supplied its own signed saved numerical distributions at the native contract strike. Its prior-only Huber calibration had 1,060 winner, 1,071 spread and 1,066 total rows. The NFL team/rest law, fitted weights and reported totals improvement remain specific to that sport. For the shared NCAA entries 206–207, the three prior-fitted NBA designs used the forecast alone, team residual alone, or both. The election ranked them on the prior season and changed choices only on prior witnessed outcomes at Monday lock. Earlier-week estimates and their public comparison use already observed current-season data. Reversing the last held week’s outcomes changed zero weekly picks. [Frozen supplemental registration](through-208-registration.json)

Entry 205 returned the NCAA policy that first consults an original score component, then the basketball forecast, then a designated home or under fallback. Its separately registered NBA version had a matched, original, before-cutoff numerical use on two games per market. [All 1,020 original-component decisions](signed-component.md)

The independent verifier rejoined all 14,280 votes to their production ticker, target fingerprint, quote time, cutoff, result and market side. It reproduced every scorecard’s correct count, market count and disagreement totals. The same check reproduced all 16,320 decisions from the preceding continuous-forecast study. The intake closed at record 208. [Independent recount](combined-recount.json)

A separate SciPy trust-region optimizer with independently implemented likelihood, gradient and Hessian reproduced every one of the 14,280 held decisions, including the 16 winner decisions on which the two leading models differed. [Independent numerical verification](through208-independent-optimizer.json)
