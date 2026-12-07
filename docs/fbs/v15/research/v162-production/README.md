# V162 production validation and source coverage

V162 completed December 7 at 1:08:05 p.m. Pacific. The six stages finished in 76 seconds. The run reused 5,646 reconstructed fixed-policy decisions and completed all 76 registered feature-removal comparisons, including 73 newly evaluated in production. Every scored decision below is a retrospective replay. Independent settled forward grades for these comparisons remain at zero.

## Highest observed on comparable V162 validation rows

These are the highest counts observed across the V162 scorecard files on the fixed full population for each market and proof level. Each entry had to match the verified grade count, count of paired exchange asks, and exchange-control correct count. Every highest-scoring policy was also independently regraded row by row against the fixture ID, native ticker, target digest, authenticated result, and control orientation. Different winner policies can tie on all 901 finals and score differently on the 780 with paired asks. Selection uses 2026 outcomes and the results have zero independently settled issues for these policies.

| Market | Proof | Highest correct / graded | Accuracy | Matched model / Kalshi | Picks short of 70% | Highest observed policies |
|---|---|---:|---:|---|---:|---|
| winner | established | 704/901 | 78.1% | 592, 593 / 591 (780 games) | 0 | `dk_bias_saved_cdf`, `dk_graph_saved_cdf`, `native_calibration` |
| spread | certified | 337/621 | 54.3% | 337 / 315 (621 games) | 98 | `joint_margin_a57b871ec2a9` |
| total | certified | 294/558 | 52.7% | 294 / 270 (558 games) | 97 | `sport_calibration` |
| spread | observed | 482/897 | 53.7% | 482 / 458 (897 games) | 146 | `joint_margin_21be93b59987` |
| total | observed | 462/892 | 51.8% | 462 / 444 (892 games) | 163 | `opposite_score_edge` |

[Per-policy contract-set fingerprints](leader-contract-audit.json) · [Comparable V162 policies and source scorecards](comparable-2026-scorecards.csv) · [Fixed model, Kalshi and weekly policy](../../current/README.md)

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

## Source recovery after production

All 25 requests that returned HTTP 429 in V162 succeeded on a paced retry. Those calls checked every one of the 411 previously unavailable 2025 candidates. Across the original responses and the verified replacements, 415/415 native requests returned HTTP 200 for 5,318 candidates. No recovered response supplied an additional exact-cutoff pair. The production scorecards therefore keep their original fixture counts. [Aggregate retry results and receipt hashes](after-production-retry.json)

[Three V163 score-distribution policies repriced on these original V162 targets](../score-transport-20261207/README.md)
