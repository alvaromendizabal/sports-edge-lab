# FBS · verified December 6 production run

**287 correct, 257 wrong on 544 selected Kalshi spreads.** The shorter gross purchase payout was correct 272 times on the same contracts. The 2026 scores below are retrospective and selection-exposed.

[All 901 completed fixtures and named handicaps](games.csv) · [Full precision metrics and source identifiers](summary.json)

| 2026 accounting | Games |
|---|---:|
| Completed | 901 |
| Verified and settled | 544 |
| Known qualifying pair, selected strike unresolved | 204 |
| Eligibility unknown | 75 |
| Proved no qualifying pair | 78 |

The selector takes both native purchase asks at scheduled kickoff minus 900 seconds. Each reciprocal must be at least 1.86 with no upper cap. It ranks contracts by maximum distance of the two payouts from 2, then total distance, then native ticker. Every model gets the same sealed line. At least 748 games had a qualifying pair.

| Policy role | Correct | Wrong | Direct | Fallback | Only policy right | Only shorter payout right |
|---|---:|---:|---:|---:|---:|---:|
| hybrid | 287 | 257 | 489 | 55 | 105 | 90 |
| pure_market | 286 | 258 | 489 | 55 | 104 | 90 |
| sport_only | 279 | 265 | 544 | 0 | 139 | 132 |
| sport_plus_market | 287 | 257 | 489 | 55 | 105 | 90 |
| trained | 287 | 257 | 489 | 55 | 105 | 90 |
| unrestricted | 287 | 257 | 489 | 55 | 105 | 90 |
| shorter_gross | 272 | 272 | 544 | 0 | 0 | 0 |

The trained leader was `trained_dk_graph_disagreement_cdf_v154`. The owner graded 94 targets from the 2025 validation season and 0 from 2024. Two-season historical selection and the five annual weighting comparisons are unavailable. The current-season record would need 94 more correct picks on the same lines for 70%.

Owner return `a0205bfb1fe828b0cef0630239fc9921ae5cfe2fd6f35004db2cea3e81c131c2`. UTC as of 2026-12-06T20:00:35.159547+00:00.
