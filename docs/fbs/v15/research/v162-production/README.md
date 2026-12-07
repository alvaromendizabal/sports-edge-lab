# V162 production validation and source coverage

V162 completed December 7 at 1:08:05 p.m. Pacific. The six stages finished in 76 seconds. The run reused 5,646 reconstructed fixed-policy decisions and completed all 76 registered feature-removal comparisons, including 73 newly evaluated in production. Every scored decision below is a retrospective replay. Independent settled forward grades for these comparisons remain at zero.

## Feature-removal comparisons

Each comparison removes a registered feature group from the same full model and freezes weekly fits using earlier settled games. The table gives the highest observed count among the removals for each market. The same cutoff contracts and fixtures define all comparisons within a population. All ties are listed.

| Season | Market | Population | Best correct / graded | Matched model / control (games) | Feature group removed |
|---|---|---|---:|---:|---|
| 2025 | winner | established | 459/606 | 369 / 371 (505) | opponent adjusted, overround, points8 |
| 2025 | spread | certified | 118/227 | 118 / 118 (227) | overround, team8 |
| 2025 | total | certified | 111/196 | 111 / 108 (196) | adjacent strikes |
| 2025 | spread | observed | 206/391 | 206 / 198 (391) | adjacent strikes |
| 2025 | total | observed | 196/356 | 196 / 199 (356) | native confidence curvature, team8 |
| 2026 | winner | established | 700/901 | 588 / 591 (780) | opponent adjusted, overround, points8 |
| 2026 | spread | certified | 320/621 | 320 / 315 (621) | adjacent strikes |
| 2026 | total | certified | 291/558 | 291 / 270 (558) | native confidence curvature |
| 2026 | spread | observed | 453/897 | 453 / 458 (897) | overround |
| 2026 | total | observed | 448/892 | 448 / 444 (892) | team8 |

[All 76 comparisons, matched controls and week-block intervals](../../current/held-week-ablations.json) · [Original held-week panel](../held-week-panel-20261207/README.md)

## Historical native source expansion

The run used 415 native batch requests for 5,318 candidate contracts across 2025 and 2026. It reused 207 earlier 2026 responses and made 208 new 2025 requests. Of the new requests, 183 succeeded and 25 returned HTTP 429. Those 25 rate-limited requests left 411 named 2025 candidates unchecked by this route (104 spreads, 289 totals and 18 winners). The terminal reported the 208 requests and omitted the 25 rate limits.

Across both seasons, 3,670 candidates were absent from their batch response, 1,236 lacked any candle ending at the original cutoff, and one returned an already known side. The remaining 411 had unavailable requests. The production run added zero certified pairs. The 2026 counts therefore remain 621 certified spreads and 558 certified totals out of 901 completed games.

[Source coverage counts and request fingerprints](../../current/batch-native-source.json) · [All fixture outcomes, including postseason and open slots](../../current/season.csv) · [Market-wide proof gaps](../../current/coverage-gaps.csv.gz) · [Matched scorecards](../../current/README.md) · [Original V161 production receipt](https://github.com/alvaromendizabal/sports-edge-lab/blob/2b1587c25d467b77cab1151cf75c50bb33370183/docs/fbs/v15/execution-latest.md)
