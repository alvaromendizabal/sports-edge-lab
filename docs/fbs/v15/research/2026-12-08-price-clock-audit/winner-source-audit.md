# Historical two-sided winner coverage

At 12:04:51 p.m. Pacific on December 8, the subscribed FBS source sweep saved its results and exited. It exhausted the documented listing windows for **11/11 missing winner pairs**, including the final 24 hours before each T−15 cutoff. All **60/60** saved checkpoint archives matched their expected SHA-256 digests. The survey recovered **zero additional two-sided winner quotes**.

| Completed survey | Count |
|---|---:|
| Provider observations | 50,099 |
| Direct requests | 49,457 |
| Previously signed owner / pilot observations | 375 / 267 |
| Successful event responses | 28,999 |
| Successful event responses with Kalshi | 0 |
| HTTP 404 event responses | 21,092 |
| HTTP 429 attempts | 8 |
| Rate-limited fixture/time requests subsequently checked | 8/8 |
| Incremental subscription credits | 0 |

The full survey had 50,071 nominal five-minute listing-window positions. Its traversal used the provider’s previous-snapshot timestamp on successful responses and nominal steps on missing events. Repeats and saved observations explain why attempts and planned positions have different units. A 404 leaves the archive state at that requested instant unresolved. The 11 directional trade references remain available, and matched two-sided winner coverage remains 890/901. [All 11 games and their response counts](winner-source-final-by-fixture.csv) · [Final checkpoint and audit digest](winner-source-final.json) · [All 901 model directions](../2026-12-08-three-market-matched/fallback-winner-calls.csv)

## Earlier survey checkpoints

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

### December 8 source update at 11:57 a.m. Pacific

The later audit verified 52 checkpoint files and completed six full listing windows. Each of the 11 final-day windows had been surveyed. Of 45,319 observations, 26,009 event requests succeeded and returned zero Kalshi winner offers. Another 19,302 returned HTTP 404 and eight returned HTTP 429. All eight rate-limited requests subsequently obtained a response for the same game and requested timestamp. This count combines 44,677 direct requests and 642 reused observations. The saved report records zero incremental subscription credits. [Later checkpoint digest and counts](winner-source-195713.json)
