# NBA season coverage · December 8, 2026

The verified 8:15 a.m. Pacific return covers **340 completed games and 891 scheduled slots**. The download contains 3,693 unique fixture–market rows. Filter by NBA game ID to see the winner, spread and total together. Each row includes the official game status, scheduled start, and the applicable price, pick or missing evidence. [Download the full-season CSV](season-markets.csv.gz)

| Evidence | Winners | Spreads | Totals |
|---|---:|---:|---:|
| Matched exact T−15 contracts | 338/340 | 338/340 | 338/340 |
| Market-wide proof of the highest smaller payout | Winner uses the established contract | 259/340 | 126/340 |
| Positive-size pair in the latest historical subscription snapshot at or before T−15 | 337/340 | 340/340 | 340/340 |

Brooklyn at Chicago and Golden State at New Orleans on December 7 lack the exact paired asks needed for the matched comparison. In the earlier subscription data, Dallas at Phoenix, Phoenix at New Orleans, and Orlando at Detroit had displayed winner prices with insufficient positive size. All 775 historical response bodies were verified across 214 cutoff times. Each historical provider snapshot preceded its requested cutoff. The 347 distinct provider event IDs in those responses all matched official fixtures. [Immutable production scorecard and ledgers](../owner-runs/20261208T161521.737379Z-779a32/README.md)

The December 8–15 board covers 129 game–market slots. Two games had fresh picks in all three markets at 8:15. Eighteen games had an earlier issued winner selection, with its original timestamp. The remaining 105 slots identify the missing inputs. [Full slate and market details](full-eight-day-slate.csv) · [Listing and quote reconciliation](provider-listing-review-0815.md)

The prior-season portfolio election used only earlier NBA seasons to select settings before reading the 2026–27 grades. On the matched exact-clock sample the full-2025–26 election scored 227/338 winners, 184/338 observed spreads and 179/338 observed totals. The matched Kalshi totals were 225/338, 184/338 and 193/338 respectively. The current-season selection-exposed highs were 233/338, 195/338 and 202/338. The market-wide proven spreads and totals have their own denominators and scorecards. [Held validation and uncertainty](prior-portfolio/README.md) · [Full matched scorecard](owner-scorecard.md) · [Common-fixture recount](common-games/README.md)

The downloadable gzip file has SHA-256 `fcf635e82f017339ebfe90d3e801b755cc223d86a75431d19d9ac3d913419b2d`. Production return `20261208T161521.737379Z-779a32` contained 301 files. Readback reproduced them from all 265 distinct stored parts.
