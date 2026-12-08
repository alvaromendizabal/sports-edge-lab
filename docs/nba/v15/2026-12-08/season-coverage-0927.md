# December 8 NBA season and market coverage

The official roster contains **1,231 fixtures**, including 340 finals and 891 scheduled slots. The roster observed at 09:26:57 PST uses the verified full-season schedule and ten refreshed official daily pages for December 6–15. The full-season endpoints returned HTTP 403 or timed out during this refresh. All 3,693 fixture–market rows include the scheduled time, completion status, native exact coverage and historical subscription snapshot, where available. Scheduled games in the eight-day window also carry their issued selections or specific missing inputs. [Download the full season CSV](season-markets-0927.csv.gz)

| Actual source observed on December 8 | Coverage |
|---|---:|
| Current Kalshi directory in The Odds API | 2 NBA fixtures |
| Event-specific featured and alternate lookups | 7 known IDs requested, 2 successful, 5 HTTP 404 |
| Source responses across 3 directories, featured bulk and event lookups | 11 |
| Distinct two-sided eligible candidate price pairs | 94 |
| New priced picks / retained priced picks / missing prices | 6 / 18 / 105 |
| Games / market slots on the December 8–15 board | 43 / 129 |

The latest provider update on each new pick was 09:26:59 PST. Picks were issued from 09:27:01.192234 to 09:27:01.258979 PST. The 18 retained picks have their own, earlier quote and issue times. Twenty-two missing winner prices also have a standalone forecast. The December 9 official daily page lists zero games. [Every game, priced pick, forecast and missing input](full-eight-day-slate.csv) · [Immutable 09:27 issue and checksums](../owner-runs/20261208T172659.857344Z-81fb1072/pregame/receipt.json)

| Venue open event series at 09:26:59 PST | Events | Distinct official game IDs |
|---|---:|---:|
| Two-team winner | 20 | 20 |
| Spread | 2 | 2 |
| Total | 2 | 2 |
| Win margin | 2 | 2 |
| Precise total | 2 | 2 |

All five calendars reached a terminal cursor. All 28 event IDs mapped to 20 official fixtures. Win-margin and precise-total families require independent eligibility checks on underlying contract terms before inclusion in target spread or total comparisons. The event metadata contains no quotes. All fresh prices and alternate lines came from The Odds API, filtered to Kalshi. [All venue series events](venue-listing-coverage-0927.csv) · [Per-series observations and response checksums](venue-listing-summary-0927.json) · [Kalshi event API](https://docs.kalshi.com/api-reference/events/get-events)

The historical subscription archive contains 775 successful request/response receipts and 347 distinct observed fixture IDs. All 214 requested cutoff groups returned an earlier provider grid snapshot. Archived native exact evidence supplies matched winner, spread and total prices for 338 of 340 finals. It certifies a market-wide best spread on 259 games and a market-wide best total on 126. The season CSV identifies each uncovered market and its source evidence. [Validation and named gaps](season-coverage-0815.md)
