# NFL • Kalshi and four-venue observations

The first freeze uses December 14, 2026 at 7:20:12 p.m. Pacific. The post-fit refresh uses 7:25:48 p.m. The two 34,200-row ledgers and their separate source checks matched byte for byte. No game was declared final because its scheduled time passed. These are archived observations. An exact timestamp alone cannot establish depth, a complete menu or an on-time issue.

| Kalshi questions | Expected | At deadline | Earlier | Later only | No observed pair | Schedule holds on prior pairs | Eligible before settlement |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2025 validation | 8,550 | 6,573 | 1,892 | 85 | 0 | 12 | 8,453 |
| 2026 previously examined finals | 6,210 | 2,857 | 3,351 | 2 | 0 | 0 | 6,208 |
| 2026 other games, reached deadlines only | 39 | 0 | 36 | 0 | 3 | 0 | 36 |

For each venue 1,341 deadlines were still in the future and 960 had no scheduled time. All four venues together contributed 28,947 by-deadline observations against 68,400 scheduled opportunities, including repeated use of earlier receipts. There were 20,737 distinct combinations of observation time, contract or provider ID and receipt hash. One game can produce multiple observations. The counted opportunities include future games, historical gaps and holds. As of the freeze, the 2025 provider data supplied no qualified pairs at the other three venues. The 2026 exposed schedule had 6,210 at each of the regular sportsbooks and 1,709 at Polymarket US. See [all cutoff panels](quality-by-cutoff.csv) and [cohort subtotals](quality-by-cohort.csv).

## Source identity

[Contract ID cross-check](sid-identity.csv)

A second pass matched earlier provider archives against the selected Kalshi provider records by event, both clubs, kickoff, market, snapshot time, actual update time, strike and both quoted payouts. Matches on these fields may come from different requests. Only direct body matches also reproduce the selected receipt's SHA-256 from a retained raw body. A match at the same timestamp alone is insufficient.

For 357 matched winner observations, both offered sides referenced distinct identifiers. Of these, 351 referenced separate game contracts for the two teams. The other six concerned two conference-title identifiers per game. Preserve those as separate products with settlement unverified. No matched winner pair established a common binary contract. The matched 371 spread and 369 total observations had one shared identifier per pair. Identity alone cannot establish fees, fill size or market-wide optimality. Missing source IDs remain unknown. The prior rankings and locks remain intact.

## Separate schedule reconstruction

[Earlier kickoff review](flex-reconstruction.csv) · [Source clocks and links](notice-log.csv)

On January 4 the [Chargers](https://www.chargers.com/news/afc-wild-card-matchup-finalized-2025-new-england-patriots) announced an 8 p.m. Eastern start against New England on January 11. The [league notice](https://media.nfl.com/football-information/2025/weekly-preview---capsules/nfl-playoffs-preview---wild-card-capsules) and the [January 11 injury report](https://amp.nfl.com/news/nfl-wild-card-weekend-injury-report-player-statuses-for-all-six-games-2025) also listed 8 p.m. The [game-day team notice](https://www.chargers.com/news/omarion-hampton-patriots-inactives-wild-card-playoffs) published at 3:45 p.m. Pacific listed 5:15 p.m. Pacific. This evidence establishes an earlier published schedule and a later documented start. The exact first release of the change remains uncertain.

For this sensitivity check, use the earlier announcement through the two-hour deadline and retain the later start from the one-hour cutoff onward. The four early deadlines move 15 minutes earlier. Eleven of the twelve market rows have observations exactly at those earlier deadlines. The two-hour winner's last prior observation was 22 hours old. Two-hour totals have only two recovered strikes at the chosen time. The paired native bid and ask at the end of an interval are distinct from average trade prices. The reconstructed schedule has incomplete order-book and publication evidence. The primary edition still holds all twelve rows and retains the original 207 test games.

## Additional search

Two more V16 archives indexed 37,147 provider snapshot entries. The audit matched unresolved game IDs and retained 192 Chicago–Green Bay observations by the five-day deadline. All 192 had only winner prices, including 147 requests explicitly seeking both alternate markets. The latest eligible observation was 264 seconds before the deadline. For San Francisco–Los Angeles, the 20 earlier receipts contained no eligible pair. They were from September and cannot resolve an unsearched December interval. No missing by-deadline pair qualified from this additional archive pass. Missing evidence does not establish that a market never traded.
