# Which NBA games has Kalshi listed this season?

**360 of 1,231 official 2026–27 fixtures** have at least one event in the five full-game NBA series through 12:36:57 Pacific on December 8. This includes every one of the 340 completed games and 20 of 891 scheduled games. The remaining 871 scheduled games have no event in these calendars at that time. [All official games and event IDs](all-official-games.csv.gz)

| Venue series | Completed games | Scheduled games | Before the official opener |
|---|---:|---:|---:|
| Winner (KXNBAGAME) | 340 | 20 | 67 |
| Spread (KXNBASPREAD) | 340 | 2 | 67 |
| Total points (KXNBATOTAL) | 340 | 2 | 67 |
| Winning margin (KXNBAWINMARGIN) | 340 | 2 | 0 |
| Precise total (KXNBATOTALPRECISE) | 170 | 2 | 0 |

The five calendars returned 1,759 event IDs across 12 pages through the final cursor of each series. The query included unopened, open, closed and settled events and used a minimum close date of September 1, seven weeks before the October 20 opener. Direct calendar requests used event metadata only. Exact event identity, team orientation and game date matched all 1,558 in-season listings to official fixtures. The other 201 entries cover 67 matchups before the opener. [Every returned event](all-venue-events.csv.gz) · [Timestamps and SHA-256 receipts](page-receipts.csv)

**Available prices.** The latest eight-day board used The Odds API with `bookmakers=kalshi` and included alternate spreads and totals. Three event directory requests, one featured market batch and seven event-level requests returned two games with current prices. Five previously observed event IDs returned HTTP 404. The 11:58:54 a.m. Pacific board evaluated 100 complete opposing price pairs across the two priced games. It issued six fresh picks from the 11:58:50 a.m. quotes, retained 18 earlier picks with their original issue times and listed each missing input for the other 105 slots. All 43 fixtures and 129 slots for December 8–15 are included. The following-week board also accounts for all 55 fixtures and 165 missing quotes. [Picks and quote times](../upcoming.md) · [Every market slot](../full-eight-day-slate.csv) · [Following week](../following-week.md)

**Historical comparisons.** Each of the 340 completed games has a closest-eligible winner, spread and total grade on a matched contract. For the primary completed cohort, 338 games per market use exact-cutoff observations and two use earlier subscription snapshots. Market-wide optimality is established on 259 spreads and 126 totals. The winning-margin and precise-total series can supply related contracts whose individual terms still determine eligibility. [All 3,693 fixture–market rows, model and Kalshi selections, outcomes, clocks and missing inputs](season-game-markets.csv.gz) · [Model comparison and 70% targets](../all-season-scorecard.md)

**Directory cross-check.** At 10:48:11 Pacific, The Odds API returned 188 sports, including inactive entries. Its active NBA keys were regular games (`basketball_nba`) and the championship outright. The inactive keys covered preseason, Summer League and All-Star games. Kalshi’s sports directory returned 4,389 series. Four additional similarly named calendars were checked at 10:49:34 Pacific. The legacy NBA Games and two All-Star calendars returned zero events in the query window. NBA Game Specials returned one season-wide event. All four checks reached an empty final cursor. [Provider keys, venue series and original source checksums](catalogue-scope.json)

The winner column uses the weekly family-only model from registered study 208. It tied the full weekly model at 235/340 against 226/340 for Kalshi. On the family-only decisions, 13 calls were right only for the model and four only for Kalshi. The full weekly model had 20 and 11, respectively. Each method used 297 fitted decisions and 43 market fallbacks. Both are retrospective validation results. [Every game and selected contract](season-game-markets.csv.gz)

[Machine-readable census](counts.json)

**When earlier scores became available.** All 340 completed fixtures have a dated NBA source for the final score. The NBA game header reports an actual end time for 339. For Golden State at Phoenix on October 24, the end field is unset. The NBA recap naming Phoenix 131 and Golden State 122 was published at 10:37:13 p.m. Pacific. The row records that publication as the latest time by which the score was known. [Official score clocks and source hashes](official-final-score-clocks.csv)
