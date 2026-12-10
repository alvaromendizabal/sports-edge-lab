# NFL winner and spread cross-market validation

A challenger priced the selected spread from the same game's paired winner quote. It scored **107/192 spreads (55.7%)** against **99/192 (51.6%)** for the fixed shorter-payout Kalshi control. On 48 contracts the challenger alone was correct and on 40 the control alone was correct. This is one more correct spread than the previous eligible retrospective high. The 95% Wilson interval for the challenger's accuracy is 48.7%–62.6%.

| 2026 market | Graded | Shorter-payout control | Other market | Equal blend |
|---|---:|---:|---:|---:|
| Winner | 191 | 129 | 130 | 130 |
| Spread, observed | 192 | 99 | 107 | 106 |
| Spread, certified best line | 178 | 91 | 97 | 95 |

The spread and winner prices came from the same game's verified exact T−15 snapshot. The original no-floor, no-cap line selection was fixed before model scoring. A preseason archive supplied all 1,693 prior final scores from 2020–25. The margin scale and both decision rules were fixed across the 13 held weeks. All 766 policy decisions had direct support and preserved the original target and settlement times. The winner tie remains in the fixture census. The transfer tests winner and spread. The board's totals are graded separately.

The method was registered before inspecting its scores. The season had already been reviewed in earlier studies. This is retrospective, selection-exposed validation. Independent settled grades for these policies are zero. The challenger still needs 28 additional correct observed spreads for 70% on the same 192 games.

[Prior registration](https://github.com/alvaromendizabal/sports-edge-lab/blob/fba95b85eb015455fae1b81fa3fe3535463eb827/tracks/nfl/current/research/v15-cross-market-margin-20261207/registration.json) · Six scorecards and paired differences (unavailable public artifact; original target: `validation.csv`) · Weekly freezes (unavailable public artifact; original target: `weekly-freezes.csv`) · Graded decisions (unavailable public artifact; original target: `held-decisions.csv`) · Full three-market comparison (unavailable public artifact; original target: `../v15-settled-contract-validation-20261207/strict-family-leaders.md`)
