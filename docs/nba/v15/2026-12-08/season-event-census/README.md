# Which NBA games has Kalshi listed this season?

**360 of 1,231 official 2026–27 fixtures** have at least one event in the five full-game NBA series through 10:42:47 Pacific on December 8. This includes every one of the 340 completed games and 20 of 891 scheduled games. The remaining 871 scheduled games have no event in these calendars at that time. [All official games and event IDs](all-official-games.csv.gz)

| Venue series | Completed games | Scheduled games | Before the official opener |
|---|---:|---:|---:|
| Winner (KXNBAGAME) | 340 | 20 | 67 |
| Spread (KXNBASPREAD) | 340 | 2 | 67 |
| Total points (KXNBATOTAL) | 340 | 2 | 67 |
| Winning margin (KXNBAWINMARGIN) | 340 | 2 | 0 |
| Precise total (KXNBATOTALPRECISE) | 170 | 2 | 0 |

The five calendars returned 1,759 event IDs across 12 pages through the final cursor of each series. The query included unopened, open, closed and settled events and used a minimum close date of September 1, seven weeks before the October 20 opener. Direct calendar requests used event metadata only. Exact event identity, team orientation and game date matched all 1,558 in-season listings to official fixtures. The other 201 entries cover 67 matchups before the opener. [Every returned event](all-venue-events.csv.gz) · [Timestamps and SHA-256 receipts](page-receipts.csv)

**Available prices.** At 10:55:13 Pacific the board issued 6 picks from the latest subscription observations on 2 games. The provider last updated these markets at 10:54:53 Pacific. The run checked three provider directories, the featured market batch and seven current or previously observed NBA event IDs, requesting winners, spreads, totals and alternates. Five retained IDs returned HTTP 404. The board evaluates 98 eligible opposing price pairs and accounts for all 129 market slots across the 43 December 8–15 fixtures. It retains 18 earlier issues and records the specific missing price input for 105 slots. [Latest board](../upcoming.md) · [Game-by-game missing inputs](../full-eight-day-slate.csv)

**Historical comparisons.** Each of the 340 completed games has a closest-eligible winner, spread and total grade on a matched contract. For the primary completed cohort, 338 games per market use exact-cutoff observations and two use earlier subscription snapshots. Market-wide optimality is established on 259 spreads and 126 totals. The winning-margin and precise-total series can supply related contracts whose individual terms still determine eligibility. [All 3,693 fixture–market rows, model and Kalshi selections, outcomes, clocks and missing inputs](season-game-markets.csv.gz) · [Model comparison and 70% targets](../all-season-scorecard.md)

**Directory cross-check.** At 10:48:11 Pacific, The Odds API returned 188 sports, including inactive entries. Its active NBA keys were regular games (`basketball_nba`) and the championship outright. The inactive keys covered preseason, Summer League and All-Star games. Kalshi’s sports directory returned 4,389 series. Four additional similarly named calendars were checked at 10:49:34 Pacific. The legacy NBA Games and two All-Star calendars returned zero events in the query window. NBA Game Specials returned one season-wide event. All four checks reached an empty final cursor. [Provider keys, venue series and original source checksums](catalogue-scope.json)

[Machine-readable census](counts.json)
