# FBS validation of the NBA weekly selector on the original football archive

The selector called **618/816 exact winners, 339/658 certified spreads and 294/606 certified totals**. Kalshi called 620, 331 and 300 correctly on those same contracts. On quotes obtained through The Odds API alone, the selector called 579/765 winners, 318/630 spreads and 397/765 totals. The matched Kalshi scores were 578, 330 and 383.

| Original FBS contracts | Market | Weekly selector | Kalshi | Unmatched among 901 finals |
|---|---|---:|---:|---:|
| Verified exact winner | Winner | 618/816 | 620/816 | 85 |
| Certified exact line | Spread | 339/658 | 331/658 | 243 |
| Certified exact line | Total | 294/606 | 300/606 | 295 |
| Latest eligible, including native cache | Winner | 675/874 | 677/874 | 27 |
| Latest eligible, including native cache | Spread | 447/899 | 460/899 | 2 |
| Latest eligible, including native cache | Total | 447/900 | 446/900 | 1 |
| The Odds API, observed | Winner | 579/765 | 578/765 | 136 |
| The Odds API, observed | Spread | 318/630 | 330/630 | 271 |
| The Odds API, observed | Total | 397/765 | 383/765 | 136 |

The complete V173 owner return supplied the previously unavailable per-setting archived prediction bits. The independent recount reproduced all **27,142** original and extended scorecards from **17,854,718** archived component and selector calls in 17 panels. The new 2026 receiving test evaluated 15,073,704 candidate calls across 9,482 panel-contract rows and produced 36 cards for three selection rules. Panels overlap. Every completed weekly choice was verified by a second implementation.

The NBA registration called for a market warmup before 32 eligible settlements and a mandatory choice among the three registered families thereafter. FBS supplied its original team-price, confidence and score-error settings. Each of the 180 freezes used only contracts from earlier Pacific weeks with a signed, earlier settlement for that same ticker. The registered order resolved ties. The comparison includes a market-admissible alternative and the single best component identified after the entire season, labeled selection-exposed. The 2026 games were already examined, and this study has zero independent forward outcomes. A global best model remains unproven.

[All matched scorecards](scorecards.csv) · [Weekly lock counts](weeks.csv) · [Registration](registration.json) · [Independent recount and input hashes](verification.json)

[Every missing game in each panel](coverage-gaps.csv) · [Fixture-by-fixture subscription and exact-price evidence](../2026-12-08-historical-transfer/fixture-market-coverage.csv)

## Historical work and the transfer register

The dated register contains 182 entries. The disposition file records the FBS evidence for each. Rechecking the archives covered 9,216 model variants represented in retained artifacts, 76 held-week feature-removal tasks, 360 book and conference ablation cards, and 54 earlier football-context ablations. Row-level recounts from eight earlier datasets are reported alongside the original V173 archive regrade. Some archived decisions lack fit or projection provenance and remain in their original evidence class. Each count has its own denominator.

[Historical validation and evidence limitations](historical-register.md) · [182 transfer dispositions](register-182-dispositions.csv) · [Historical evidence counts](register-182-verification.json) · [Original archive recounts by dataset](original-archive-grade-readback.csv) · [NFL committee tested on FBS contracts](../2026-12-08-football-committee/README.md)
