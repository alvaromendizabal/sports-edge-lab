# NFL validation of NBA paired score errors

The [later 990-contract replay](../v15-transfer-validation-990-20261207/README.md) added two 2025 contracts and reproduced every 2026 score on the enlarged historical ledger.

Across 192 completed 2026 NFL fixtures, the strongest of the three registered score-error rules recorded **126/191 winners (66.0%)**, **92/192 spreads (47.9%)** and **86/192 totals (44.8%)**. Kalshi's shorter-payout side scored 129/191, 99/192 and 101/192 on the identical contracts. The comparable-game rule mixed with the market gave the highest winner and spread counts. The two rules using score errors alone tied on totals.

| 2026 policy | Winners | Spreads | Certified spreads | Totals | Certified totals |
|---|---:|---:|---:|---:|---:|
| Fixed shorter payout | 129/191 | 99/192 | 91/178 | 101/192 | 89/175 |
| All earlier paired score errors | 115/191 | 90/192 | 86/178 | 86/192 | 80/175 |
| Up to 160 comparable earlier games | 117/191 | 90/192 | 86/178 | 86/192 | 80/175 |
| Comparable errors with half Kalshi | 126/191 | 92/192 | 88/178 | 83/192 | 77/175 |

The half-market rule corrected two Kalshi winner misses and gave back five correct calls. It corrected 36 spread misses and gave back 43. The comparable-game totals rule corrected 40 misses and gave back 55. Each rule made 175 direct winner calls and 176 direct spread and total calls. Its remaining 16 calls per market used the registered control. The target was 70% per market. The best of these transfers needed eight more correct winners, 43 more spreads and 49 more totals.

## How the NFL comparison worked

The NBA method starts with the teams’ ten most recent eligible score lines. It shrinks scoring and conceding rates toward the league scoring rate using four additional observations. For the NFL test, each weekly forecast used only already-settled games whose official score had been witnessed before the NFL week froze. Each earlier training result also had to clear a 48-hour reporting lag. The method combined the home and away forecasts with paired margin and total errors from earlier games. Its three prespecified versions used every eligible error, up to 160 nearest earlier forecasts, or a 50/50 blend with the normalized purchase price. Winner simulation excludes ties when estimating a two-way result. The official Giants–Washington tie stays in the fixture census.

The NFL selection had already sealed the highest lower payout across each spread or total pair without a floor or cap. Each model called that contract against the fixed shorter-payout side. The study reused the owner’s complete signed quote archive, official score witnesses and native settlements. Its source intake made zero new quote requests. [NBA donor registration](../../../../../docs/nba/v15/2026-12-07/residual-transport-registration.json) · NFL registration before scoring (unavailable public artifact; original target: `registration.json`) · All source coverage and missing games (unavailable public artifact; original target: `../v15-settled-contract-validation-20261207/README.md`)

## Historical coverage and checks

All 413 eligible 2025 contracts stayed in the assessment. The 40-game minimum for a mature paired forecast-error library was never available at a held 2025 weekly freeze. The rules therefore used the control for all 138 winners, 145 spreads and 130 totals, scoring 94/138, 76/145 and 67/130. By the start of the 2026 season, 42 independently clocked paired errors from eligible 2025 games could enter the new season’s calibration. By 2026 Week 13 that pool comprised 205 games. The 2024 archive supplied zero eligible contracts across 285 fixtures.

The study reproduced all 2,964 calls over 988 distinct game-market grades, including all 1,581 direct calls using a second exact-rational implementation. Moving 17 later official score values left all 2,847 evaluated calls through 2026 Week 12 identical and changed 115 later probabilities. Every eligible source maturity preceded its recorded weekly freeze. These results are retrospective validation. The study issued zero prospective decisions and supports no proven-best promotion.

45 complete scorecards and uncertainty (unavailable public artifact; original target: `scorecards.csv`) · 988 matched contracts and all three decisions (unavailable public artifact; original target: `held-contracts.csv`) · 34 weekly freezes and eligibility clocks (unavailable public artifact; original target: `weekly-freezes.csv`) · Independent verification receipt (unavailable public artifact; original target: `verification.json`)
