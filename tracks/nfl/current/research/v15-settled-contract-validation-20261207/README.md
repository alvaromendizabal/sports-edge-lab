# NFL settled-contract validation

The registered 2026 policy scored **125/191 winners (65.4%)**, **94/192 spreads (49.0%)** and **105/192 totals (54.7%)**. The fixed shorter-payout control scored 129, 99 and 101 on those same contracts. All 192 completed fixtures supplied spread and total grades. The Giants–Washington tie on October 11 accounts for the one ungraded winner.

## Model and matched Kalshi control

| Season | Market | Model, correct/graded | Control, correct/graded | Native exact, model / control | Certified, model / control | More correct for 70% |
|---|---|---:|---:|---|---|---:|
| 2025 | Winner | 84/138 (60.9%) | 94/138 (68.1%) | 84/138 · 94/138 | 84/138 · 94/138 | 13 |
| 2025 | Spread | 73/145 (50.3%) | 76/145 (52.4%) | 23/47 · 24/47 | 21/41 · 22/41 | 29 |
| 2025 | Total | 68/130 (52.3%) | 67/130 (51.5%) | 17/32 · 19/32 | 17/31 · 18/31 | 23 |
| 2026 | Winner | 125/191 (65.4%) | 129/191 (67.5%) | 125/191 · 129/191 | 125/191 · 129/191 | 9 |
| 2026 | Spread | 94/192 (49.0%) | 99/192 (51.6%) | 94/192 · 99/192 | 86/178 · 91/178 | 41 |
| 2026 | Total | 105/192 (54.7%) | 101/192 (52.6%) | 105/192 · 101/192 | 92/175 · 89/175 | 30 |

Each observed grade uses the latest eligible snapshot at or before 15 minutes to scheduled kickoff. For spreads and totals, the selector maximizes the lower of the two gross payouts on one contract, with no floor or cap. At equal lower payouts it uses the other payout and then ascending ticker. The control chooses the side paying less and chooses NO on an exact tie. Each grade reconciles the official result and settled native contract. A native exact observation verifies the market at T−15. Certification also verifies the eligible opposing contracts in the line menu. The final column holds each observed denominator fixed.

The 2025 replay uses the model trained on 2024 games. The 2026 weekly policy locks use only earlier outcomes already settled at the freeze. There were 39 retrospective weekly locks across the three markets in the 2026 study. The independent forward cohort contains 45 original market decisions across 15 fixtures, with zero graded in this return.

[Registered counts and Wilson intervals](validation.csv) · [Earlier weekly lock and settlement times](https://github.com/alvaromendizabal/sports-edge-lab/blob/499363b2eab9d50f142e3ed4ab6c04531ac6e1cc/tracks/nfl/current/research/v15-at-or-before-t15-20261207/registered-weekly-freezes.csv) · [Original independent forward issues](https://github.com/alvaromendizabal/sports-edge-lab/blob/499363b2eab9d50f142e3ed4ab6c04531ac6e1cc/tracks/nfl/current/research/v15-at-or-before-t15-20261207/independent-forward.csv) · [Frozen challengers and 70% research](../v15-asof-policy-transfer-20261207/README.md) · [Archive and cross-sport rechecks](../v15-archive-representatives-20261207/README.md)

## Fixture coverage

| Season | Completed fixtures | Fixtures with a grade | Graded decisions | Missing winner | Missing spread | Missing total |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 285 | 0 | 0/855 | 285 | 285 | 285 |
| 2025 | 285 | 231 | 413/855 | 147 | 140 | 155 |
| 2026 | 192 | 192 | 575/576 | 1 | 0 | 0 |
| All | 762 | 423 | 988/2,286 | 433 | 425 | 440 |

The 2025 settlement review covered 104 previously unavailable fixture-markets. Retained settlement terms supported 50 additional spread grades and 50 additional total grades across 75 games. These include 22 games that previously had no grade in any market. The other four are both spread and total in the Rams–Seahawks and Patriots–Broncos conference championships. The native primary terms specify a divisional-round fixture in each case. Those rows stay ungraded.

[All 2,286 fixture-markets and original issue clocks](fixture-census.csv) · [All 1,298 missing fixture-markets and reasons](missing-fixture-markets.csv) · [2025 recovered fixture-markets](recovered-2025.csv) · [Upcoming cards](../../upcoming-game-cards/README.md)

The underlying forecast issue and original contract issue columns preserve a recorded pregame time where one exists. A blank clock on a retrospective grade means the archive carries no original issue at that level. The 100 recovered rows refer to the existing at-or-before snapshots. Their new evidence resolves settlement terms. Full archived contract observations and clocks for the previous roster remain available individually for [2024](https://github.com/alvaromendizabal/sports-edge-lab/blob/499363b2eab9d50f142e3ed4ab6c04531ac6e1cc/tracks/nfl/current/research/v15-at-or-before-t15-20261207/coverage-2024.csv), [2025](https://github.com/alvaromendizabal/sports-edge-lab/blob/499363b2eab9d50f142e3ed4ab6c04531ac6e1cc/tracks/nfl/current/research/v15-at-or-before-t15-20261207/coverage-2025.csv) and [2026](https://github.com/alvaromendizabal/sports-edge-lab/blob/499363b2eab9d50f142e3ed4ab6c04531ac6e1cc/tracks/nfl/current/research/v15-at-or-before-t15-20261207/coverage-2026.csv). In the two enlarged 2025 samples the model-only and control-only fields are blank pending the verified row-level disagreement counts.
