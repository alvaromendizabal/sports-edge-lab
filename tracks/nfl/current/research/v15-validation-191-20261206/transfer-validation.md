# NFL validation of recent team score distributions

This NFL test uses the previous eight game scores per team and five league-average pseudo-games. NCAA women’s sparse-team scoring work inspired the method, and NCAA men’s basketball previously tested it. All team histories, targets and settlements here come from the NFL. The primary recipe uses football scores. A second prespecified recipe blends that probability equally with the native market. Teams use a shared native-market fallback when eligible histories are missing.

Each held week used score vintages available before its first cutoff. The game’s selected ticker and its two asks were bound at its own T−15. Every percentage below uses held-out games. Prior method design used the 2026 season. These forecasts are retrospective replays. A separate forward issue record is required for a future performance claim.

| Season | Market and target | Recipe | Correct / graded | Matched market | Model only / market only | More for 70% |
|---|---|---|---:|---:|---:|---:|
| 2026 | winner · verified winner | Team scores | 123/190 (64.7%) | 129/190 | 17/23 | 10 |
| 2026 | winner · verified winner | Half team scores / half market | 132/190 (69.5%) | 129/190 | 8/5 | 1 |
| 2026 | spread · best observed | Team scores | 91/191 (47.6%) | 99/191 | 41/49 | 43 |
| 2026 | spread · best observed | Half team scores / half market | 92/191 (48.2%) | 99/191 | 37/44 | 42 |
| 2026 | spread · proven market-wide best | Team scores | 87/177 (49.2%) | 91/177 | 41/45 | 37 |
| 2026 | spread · proven market-wide best | Half team scores / half market | 87/177 (49.2%) | 91/177 | 37/41 | 37 |
| 2026 | total · best observed | Team scores | 93/191 (48.7%) | 101/191 | 42/50 | 41 |
| 2026 | total · best observed | Half team scores / half market | 90/191 (47.1%) | 101/191 | 37/48 | 44 |
| 2026 | total · proven market-wide best | Team scores | 86/174 (49.4%) | 89/174 | 40/43 | 36 |
| 2026 | total · proven market-wide best | Half team scores / half market | 84/174 (48.3%) | 89/174 | 37/42 | 38 |
| 2025 | winner · verified winner | Team scores | 4/5 (80.0%) | 4/5 | 1/1 | 0 |
| 2025 | winner · verified winner | Half team scores / half market | 4/5 (80.0%) | 4/5 | 0/0 | 0 |
| 2025 | spread · best observed | Team scores | 2/2 (100.0%) | 2/2 | 0/0 | 0 |
| 2025 | spread · best observed | Half team scores / half market | 2/2 (100.0%) | 2/2 | 0/0 | 0 |
| 2025 | spread · proven market-wide best | Team scores | 2/2 (100.0%) | 2/2 | 0/0 | 0 |
| 2025 | spread · proven market-wide best | Half team scores / half market | 2/2 (100.0%) | 2/2 | 0/0 | 0 |
| 2025 | total · best observed | Team scores | 0/2 (0.0%) | 1/2 | 0/1 | 2 |
| 2025 | total · best observed | Half team scores / half market | 0/2 (0.0%) | 1/2 | 0/1 | 2 |
| 2025 | total · proven market-wide best | Team scores | 0/2 (0.0%) | 1/2 | 0/1 | 2 |
| 2025 | total · proven market-wide best | Half team scores / half market | 0/2 (0.0%) | 1/2 | 0/1 | 2 |

The dated NFL history for 2026 begins with verifiable 2020–2025 scores through December 24, 2025. It omits the end of the 2025 season from that historical base. Prior 2026 results need matching official scores, native settlements and a contemporaneous archived score snapshot. Historical 2025 validation uses only the subset played through 2024, with an archived publication before all seven previously verified target cutoffs. The 2024 native target coverage remains unavailable. No two-year canonical ranking is established.

[Scorecards, Wilson intervals and paired week-block intervals](transfer-validation.csv) · [Weekly cutoffs, input witnesses and fingerprints](transfer-frozen-weeks.csv)

**7:20 p.m. Pacific historical update.** The on-Space acceptance expanded the 2025 sample to 11 distinct native grades across seven fixtures. The transferred NFL recipes and separate NFL scoring/rest challenger each scored 6/7 winners, 2/2 spreads and 0/2 totals, versus Kalshi’s 6/7, 2/2 and 1/2. Four winner forecasts were direct and three used their registered fallback. Earlier samples on this page retain their original denominators. [Latest historical rows](historical-backfill.csv) · [Independent market checks](historical-backfill.json)
