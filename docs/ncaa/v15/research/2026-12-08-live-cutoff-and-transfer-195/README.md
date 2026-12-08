# NCAA archived forecast transfer and pregame receipt recovery

The best of the six newly registered NCAA calibrations beat the shorter Kalshi payout on winners in each division. None improved the previous best season-wide result. The original pregame Stony Brook receipt and the newly authenticated campus start-time sources bring the women's spread denominator to 437. The expanded panels contain 12 additional fixture/markets from the campus evidence. The historical comparisons below use one contract per market and game, selected at the closest qualifying snapshot through 15 minutes before the verified tip. [All-game scorecards, independent champions, exact subsets and fixture-level exclusions](../2026-12-08-all-final-games/README.md)

| 2026–27 division | Market | Best of six correct / graded | Kalshi, same games and contracts | Receiver with most correct |
| --- | --- | ---: | ---: | --- |
| Men | Winner | 1,053/1,450 (72.62%) | 1,051/1,450 (72.48%) | Earlier feature, forecast only |
| Men | Spread | 798/1,537 (51.92%) | 850/1,537 (55.30%) | Earlier feature, forecast only |
| Men | Total | 848/1,601 (52.97%) | 879/1,601 (54.90%) | Residual only, both timing rules |
| Women | Winner | 263/321 (81.93%) | 259/321 (80.69%) | Residual only, both timing rules |
| Women | Spread | 280/437 (64.07%) | 282/437 (64.53%) | Earlier feature, forecast only |
| Women | Total | 326/517 (63.06%) | 326/517 (63.06%) | Originally recorded forecast, forecast only |

NBA register entry 195 used preserved 120-minute, basketball-only linear-model outputs. The NCAA archives supply dated prior-season point directions and 2026–27 saved forecasts. Their metadata cannot identify a matching prior NBA-style linear-member object and nominal issue horizon. The receiving study applies an input-availability gate at 120 minutes before tip. Its contract selection and price offset use the normal cutoff. One version permits a chronologically reconstructed point direction whose inputs were available by the gate. The other also requires a saved original issue clock by the gate. These receiving policies were registered after season results became known. They have zero original 2026–27 policy issues. [Pre-scoring registration](https://github.com/alvaromendizabal/sports-edge-lab/blob/a722f1d580a22f13d7bfbdb4db912c5a9f9932fc/docs/ncaa/v15/research/2026-12-08-live-cutoff-and-transfer-195/registration.json) · [NBA donor study](../../../../nba/v15/2026-12-08/registered-194/README.md)

The 365 paired 2025–26 NCAA game/markets supplied earlier-season targets. Men had 57/85 winner, 50/71 spread and 53/80 total reconstructed forecast inputs. Women had 24/57, 10/25 and 17/47. Neither division archived an original timely forecast issue on those prior training rows. All six registered panel fits use the earlier-season results. The six scorecards in each held division/market include the full model, forecast-only and residual-only fits for both timing rules. An absent forecast input contributes zero to its standardized-fit feature input before centering. A fitted price offset may still predict in these cases. Direct calibration support and actual forecast support appear separately. The original-recorded forecast-only lane has no variation in the prior forecast feature and thus uses a fitted market offset. Reversing every observed outcome in the last held week changed zero of 35,178 votes and zero fitted coefficients. The six-result maximum per panel was selected using held outcomes. It is a retrospective comparison. [All 36 scorecards with support, paired discordance, uncertainty and 70% gap](calibration-scorecards.csv) · [The 36 fits](coefficients.json) · [All 5,863 fixture/markets with vote bits, matched controls, source hashes and clocks](calibration-decisions.csv.gz)

The six ballot bits are ordered as earlier-feature full, forecast only and residual only, followed by original-recorded full, forecast only and residual only. A one selects the positive side displayed on the fixture row. The corresponding calibration-support bit records whether the fitted rule contributed. Each of these 36 panels is ranked by the live owner alongside the other frozen methods.

## What the feature comparisons establish

The 1,241 men's and 656 women's archived feature-pair recipes were matched against the registered all-sources baseline on estimator, prediction target, training seasons, history window, parameter variant and track. The table counts tests where both original objects had a direct vote on the identical selected fixture/contract. Repeated games across models are counted once in the distinct-game column. Every paired prediction object had a different original publication time. These results describe paired predictions and cannot isolate a causal feature effect.

| Division | Market | Testable / registered pairs | Improved / worse / tied | Distinct games |
| --- | --- | ---: | ---: | ---: |
| Men | Winner | 292 / 693 | 82 / 124 / 86 | 86 |
| Men | Spread | 145 / 546 | 40 / 71 / 34 | 89 |
| Men | Total | 146 / 548 | 59 / 56 / 31 | 90 |
| Women | Winner | 0 / 328 | 0 / 0 / 0 | 0 |
| Women | Spread | 0 / 328 | 0 / 0 / 0 | 0 |
| Women | Total | 0 / 328 | 0 / 0 / 0 | 0 |

Across men's panels, 90 distinct games supported at least one overlapping comparison. Women's feature variants and their matched baselines never supplied two eligible, contemporaneously available original forecasts on a selected game and contract. Coverage includes add/drop feature groups, ranked interactions, paired feature groups and linear, tree, neural and spline families where the archive contains them. [Every pair, original object hashes, both commit clocks, feature arm, common support, correct counts and Kalshi control](paired-feature-scorecards.csv.gz) · [Division and market coverage](feature-coverage.csv) · [Original feature registration](../2026-12-07-paired-features/registration.json)

## Earlier snapshots and original issues

We searched 2,140 signed men's and 856 signed women's historical subscriber responses for earlier eligible snapshots on every missing cutoff market. The searches covered 1,460 and 4,633 missing fixture/markets, including 156 and 110 candidate cells whose response metadata showed at least two listed outcome entries. Nine winner cells had a distinct earlier snapshot. Replaying their original HTTP bytes found one executable team price at each source clock in all nine. The other 257 cells had only the already-checked snapshot. Opposite legs from independent responses were never combined. No new historical paired quote resulted. [All 266 candidate fixture/markets with exact source clocks, hashes and exclusions](historical-candidate-search.csv.gz) · [Per-division source audit](historical-and-live-receipt-audit.json)

A separate search of all 1,102 signed, originally issued live-provider records recovered three Dec 8 Stony Brook–Florida Atlantic markets. Their source updated at 15:41:39 UTC, was received at 15:41:40.389352 and was issued at 15:41:42.711277, before the 15:45 cutoff. The selected spread had nine observed paired lines and the total had 11. The archived historical endpoint's earlier snapshot remains identified at 15:40:36. Stony Brook won 63–60. The original winner choice won, the spread and total choices lost. The shorter-payout winner and spread controls won, and its total lost. The provider winner quoted the two individually named team-win instruments. The spread and total had verified native orientation on the same instrument. This adds one graded women's spread. These three prices remain earlier observations.

Three older Dec 7 native HTTP receipts for St. Bonaventure at Cornell show complete original issue controls for the selected winner, spread and total instruments. Each was best observed at the original capture and lacked market-wide proof. The original Cornell selections went 2/3 against 3/3 for the same-instrument shorter payouts. The original-issue comparison is published separately because it uses its own contemporaneous prices, clocks and contracts. [All four Dec 8 finals, every original issue, quote and matched control](../../current/2026-12-08/quotes-1039/dec08-original-market-grades.md)
