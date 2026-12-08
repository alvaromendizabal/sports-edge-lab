# Historical two-sided winner coverage

The FBS source audit checked each of the 11 fixtures lacking an opposing winner quote. The final 24 hours ending at T−15 were surveyed for all 11. The retained checkpoint also includes earlier portions of the listing windows. At 11:48 a.m. Pacific on December 8 the complete saved survey contained 37,589 provider observations. All 43 checkpoint files matched their saved SHA-256 digests. None of the 23,555 successful event observations contained Kalshi. The sweep recovered zero additional two-sided winner quotes.

| Observation | Count |
|---|---:|
| Direct HTTP attempts | 36,947 |
| Earlier signed owner records reused | 375 |
| Pilot records reused | 267 |
| Successful event responses | 23,555 |
| Event requests returning HTTP 404 | 14,026 |
| Attempts returning HTTP 429 | 8 |
| Additional subscription credits | 0 |

Each final-day window has 289 nominal five-minute positions including both endpoints. Successful responses supplied a provider timestamp for the previous snapshot. The cursor stepped backward at nominal spacing after a missing event. Rate-limited requests kept their cursor for retry. A missing event response leaves that requested instant unresolved. Last-trade directions were available for all 11 games. These support the separate all-season directional reference.

[Report digest and checkpoint counts](winner-source-checkpoint.json) · [Every affected fixture](../2026-12-08-complete-season-v178/eleven-trade-only-fixtures.csv) · [All matched three-market scores](../2026-12-08-three-market-matched/README.md)
