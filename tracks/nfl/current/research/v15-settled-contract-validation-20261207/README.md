# NFL settled-contract validation

**Archived before the Dallas–Seattle final.** [Open the current 993-grade validation, all 193 completed 2026 fixtures and six independent policy calls](../v15-weekly-expert-aggregation-20261207/README.md) · [Qualified owner launch](../v15-release-a10a311fed60/README.md)


The registered 2026 policy scored **125/191 winners (65.4%)**, **94/192 spreads (49.0%)** and **105/192 totals (54.7%)**. The fixed shorter-payout control scored 129, 99 and 101 on those same contracts. All 192 completed fixtures supplied spread and total grades. The Giants–Washington tie on October 11 accounts for the one ungraded winner.

![Observed accuracy for winner, spread and total against the same-contract Kalshi control in 2025 and 2026. The dashed line marks 70 percent.](registered-accuracy.png)

## Model and matched Kalshi control

| Season | Market | Model, correct/graded | Control, correct/graded | Native exact, model / control | Certified, model / control | More correct for 70% |
|---|---|---:|---:|---|---|---:|
| 2025 | Winner | 84/138 (60.9%) | 94/138 (68.1%) | 84/138 · 94/138 | 84/138 · 94/138 | 13 |
| 2025 | Spread | 74/146 (50.7%) | 77/146 (52.7%) | 23/47 · 24/47 | 21/41 · 22/41 | 29 |
| 2025 | Total | 69/131 (52.7%) | 67/131 (51.1%) | 17/32 · 19/32 | 17/31 · 18/31 | 23 |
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
| 2025 | 285 | 231 | 415/855 | 147 | 139 | 154 |
| 2026 | 192 | 192 | 575/576 | 1 | 0 | 0 |
| All | 762 | 423 | 990/2,286 | 433 | 424 | 439 |

The December 7 production return at 6:40 p.m. Pacific also recovered the Giants–Patriots spread and total for December 1, 2025. Both sides used the same verified Kalshi contract for each market. The model got both picks right and the fixed control got the spread right. The complete-source union preserves the later exact native observations for three other historical contracts. It contains 792 exact native and 198 earlier paid grades, with 754 market-wide certified grades. [Checkpoint reconciliation](checkpoint.json)

The 2025 settlement review covered 104 previously unavailable fixture-markets. Retained settlement terms supported 50 additional spread grades and 50 additional total grades across 75 games. These include 22 games that previously had no grade in any market. The other four are both spread and total in the Rams–Seahawks and Patriots–Broncos conference championships. The native primary terms specify a divisional-round fixture in each case. Those rows stay ungraded.

[All 2,286 fixture-markets and original issue clocks](fixture-census.csv) · [All 1,296 missing fixture-markets and reasons](missing-fixture-markets.csv) · [2025 recovered fixture-markets](recovered-2025.csv) · [Upcoming cards](../../upcoming-game-cards/README.md)

The underlying forecast issue and original contract issue columns preserve a recorded pregame time where one exists. A blank clock on a retrospective grade means the archive carries no original issue at that level. The 100 recovered rows refer to the existing at-or-before snapshots. Their new evidence resolves settlement terms. Each selected contract, both graded sides, and the observation, forecast and settlement clocks are listed in the season files. [2024 contracts and clocks](coverage-2024.csv) · [2025 contracts and clocks](coverage-2025.csv) · [2026 contracts and clocks](coverage-2026.csv)

For the enlarged 2025 populations, the model alone was right on 39 spreads and the control alone was right on 42. For totals the counts were 34 and 32. All 27 observed, exact and certified score rows reconcile to the game-level sides and native settlements.

## All 272 regular-season fixtures

At the verified 7:51 p.m. Pacific board, 192 games were complete, Dallas–Seattle was in progress and 79 were scheduled. The December 7–14 cards cover Dallas and 15 future fixtures. The other 64 future fixtures appear in the season file as schedule only. The league had published kickoff times for 55 of the 79 scheduled games. The 24 open kickoff times stay blank.

The schedule lists the native exact-cutoff target independently of the latest pregame picks or paid pre-cutoff quote. Dallas’s 5:12:01 p.m. spread and total remain visible with their original clocks. [All 816 season fixture-markets](season-fixtures-2026.csv) · [Eight-day game cards](../../upcoming-game-cards/README.md) · [Market-by-market challenger leaders](strict-family-leaders.md) · [Challenger comparison CSV](strict-family-leaders.csv)

## Reproduce the published accuracy

With Python 3 installed, run the following from this directory. The verifier recounts all 27 published accuracy rows from the fixture records and checks the native side, settlement, quote cutoff and original clocks.

```bash
python3 verify_validation.py
```

[Download the verifier](verify_validation.py) · [Full three-market comparison](strict-family-leaders.md) · [Winner and spread signed-margin study](../v15-cross-market-margin-20261207/README.md) · [NBA joint score-error study](../v15-nba-score-residuals-20261207/README.md)

The single-file comparison prints frozen-policy, same-contract Kalshi and retrospective leader counts. It reads the verified files in this directory or retrieves the pinned public Git objects when run on its own. The private owner download contains an offline copy with the census embedded. [Download the single-file comparison](accuracy.py)

The latest full-season spread challenger scored 113/192 (58.9%) against the same-contract control at 99/192. Its weekly selector scored 105/192. The other full-season best observed counts are 133/191 winners and 109/192 totals. [All 289 comparisons](strict-family-leaders.csv) · [Held games and alternate-line validation](../v15-alternate-menu-20261207/README.md)
