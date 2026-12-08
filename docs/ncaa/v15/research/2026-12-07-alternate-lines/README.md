# NCAA validation of NFL alternate-line and archived forecasts

The recommendations were frozen before grading in commit `b31a0465d144429688bab7627eae16d7acd8a7f7`. The study reconstructed the alternate-strike curve using other lines from the same timestamp on The Odds API's Kalshi feed. It compared fixed and adaptive curves, equal blends with the quoted market, and precommitted NCAA votes across 34 recipes. The 544 scorecards cover 307,190 decisions on 9,035 matched game–contract records in 16 overlapping populations. Each division was graded independently against the shorter-payout control on the identical contract. All 544 results were independently rebuilt from the position-coded decision records, with separate archive, curve and fallback routes.

| Division and population | Leading model correct / graded | Kalshi correct / graded | Model only / Kalshi only |
|---|---:|---:|---:|
| Men’s spreads, certified at T−15 | 112/198 | 100/198 | 33 / 21 |
| Men’s spreads, best observed at T−15 | 693/1,189 | 671/1,189 | 68 / 46 |
| Men’s totals, last eligible provider snapshot | 715/1,354 | 707/1,354 | — |
| Women’s spreads, certified at T−15 | 60/102 | 55/102 | — |

The winning men’s certified recipe used the archived score agreement vote where available, then the alternate-line curve, followed by the quoted Kalshi side. Its 198 decisions used 52 archive votes, 115 curve predictions and 31 fallbacks. The best-observed recipe used 90 archive votes, 869 blended curve predictions and 230 fallbacks. The receiving validation improved the men’s spread leaders. Its spread and total results remained below 70%. Live policy promotion requires independent evidence.

[Registered methods](registration.json) · [All registered project and donor dispositions](intake/README.md) · [Complete-population validation results](../../current/paired-validation-dec07/README.md)
