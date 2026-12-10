# Can adjacent Kalshi contracts improve FBS side picks?

Using only the neighboring strikes' prices, the FBS replay won 278 of 558 certified 2026 totals, eight more than the paired Kalshi control and 21 more than the fixed FBS score model. The same policy won four fewer games than Kalshi on the wider observed-totals population. Both paired 95% intervals include zero, and the policy lost two certified totals to Kalshi in 2025. It remains an exploratory comparison.

The NFL study supplied two prespecified policies. In each FBS game, the study first retained the owner's selected native T−15 contract. It then found the closest lower and higher strikes with verified paired purchase asks around the selected line. It translated opposing team spreads to the same team's scoring-margin axis and removed all offers equivalent to the selected strike. The interpolation weights came from the frequencies of scores in earlier FBS seasons. The primary policy averaged that estimate with the two-ask probability of the selected contract. The secondary policy used the neighbors alone. Each used the shorter-gross-payout side when it lacked both neighbors.

| Season and population | Games | Primary half blend correct | Neighbors alone correct | Kalshi correct | Fixed FBS model correct | Games with both neighbors |
|---|---:|---:|---:|---:|---:|---:|
| 2025 spread, certified | 227 | 115 | 116 | 118 | 122 | 153 |
| 2025 spread, observed | 391 | 195 | 197 | 198 | 206 | 207 |
| 2025 total, certified | 196 | 105 | 106 | 108 | 99 | 134 |
| 2025 total, observed | 356 | 196 | 196 | 199 | 186 | 180 |
| 2026 spread, certified | 621 | 306 | 316 | 315 | 314 | 596 |
| 2026 spread, observed | 897 | 455 | 459 | 458 | 446 | 839 |
| 2026 total, certified | 558 | 272 | 278 | 270 | 257 | 501 |
| 2026 total, observed | 892 | 439 | 440 | 444 | 422 | 752 |

On 2026 certified totals, neighbors alone corrected 57 errors by Kalshi and lost 49 games Kalshi called correctly. The net advantage was 1.4 percentage points, with a 95% paired weekly interval of −2.7 to +5.5 points. In the wider population they corrected 67 and lost 71. On 2026 certified spreads the net was a single call in the method's favor. The primary half blend lost nine certified spread calls to Kalshi and gained two certified total calls.

The 2025 score prior used 2,725 earlier FBS games, and the 2026 prior used 3,659. Every score passed the earlier-season and seven-day maturity rules. The archive lacks the original publication timestamp of each individual final. The 2024 validation season supplied zero native grades. These are held-out historical replays, and the 2026 study was designed after prior season-level results had been seen. No candidate side from this study was originally issued at those historical deadlines.

All 8,276 decisions across the two methods and overlapping target populations were sealed before the settlement join. In a separate test, reversing every eligible settlement left every decision's fingerprint unchanged. Changing the selected and equivalent-strike input prices on a real FBS fixture left the pure neighbor estimate unchanged. The opposing-team integer-margin transformation passed 116 checks.

[All scorecards, matched controls, uncertainty and input fingerprints](results.json) · [Validation tests](validation.json) · [Latest FBS production board](../../current/) · Original NFL comparison (unavailable public artifact; original target: `../../../../../tracks/nfl/current/research/v15-validation-192-20261206/native-curve-study.md`)
