# NFL 2026 · all games and Kalshi listings

[Open the searchable dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/) · [December 8–15 game cards](../upcoming-game-cards/README.md) · [Historical validation and package](../research/v15-full-season-20261208/README.md)

The official schedule contains 272 regular-season games and 49 named preseason games, including the Hall of Fame game. All 193 regular-season finals have a completed-game market ledger. All 79 remaining regular-season fixtures have a dated score projection. Thirteen postseason bracket slots appear separately until the participants are determined. The 24 upcoming fixtures without a settled kickoff keep that time blank. [All 321 fixtures](season-fixture-census.csv) · [All 963 fixture–market rows](season-market-census.csv) · [79 upcoming scores and issue times](all-upcoming-score-projections.csv) · [Postseason bracket](postseason-slots.csv)

| December 8 listing evidence | Regular season | Preseason |
|---|---:|---:|
| Named fixtures | 272 | 49 |
| With a full-game Kalshi listing | 224 | 49 |
| Listed winners | 224 | 49 |
| Listed spreads | 208 | 49 |
| Listed totals | 208 | 49 |
| Individual native contracts | 10,364 | 2,240 |

The exchange listed 31 active regular-season winner games and 15 each with active spread and total contracts. The other 48 regular-season fixtures have no full-game listing in this capture. Native listing identities were checked across current and historical series. The schedule-to-exchange join had zero unmatched current events. Across all available seasons there were 609 distinct date-and-matchup keys, 1,722 full-game series events and 26,608 contracts. [Every current game and native event](native-catalog/native-season-games.csv) · [All 12,604 season tickers](native-catalog/native-season-contracts.csv.gz) · [609 all-year matchups](native-catalog/all-years-native-games.csv) · [All 26,608 tickers](native-catalog/all-years-native-contracts.csv.gz) · [Milestone match and original metadata receipts](native-catalog/README.md)

## December 8 refresh at 11:00 a.m. Pacific

The subscription returned 15 events and 14 Kalshi books. The 11:02 a.m. issue priced 28 spread and total selections from the saved forecasts. All 64 remaining future event IDs returned HTTP 404. The 15 winner picks and the two Chargers–Raiders line picks retain their previous paired quote and issue times. The season dashboard now shows each completed game’s final score and the weekly model and control grades. [Weeks 1–18 and the exact matched denominators](../upcoming-game-cards/weekly-results.md) · [15 game cards](../upcoming-game-cards/README.md) · [79 individual source checks](latest-provider-checks.csv)

## Earlier 9:11 a.m. capture

All new prices came from The Odds API with `bookmakers=kalshi`. The unfiltered NFL inventory returned 15 events. Fourteen supplied same-ticker, two-sided spreads and totals. Their winner menus showed separate team YES offers. The Chargers–Raiders event supplied no book. Across the earlier weekly cards this gave 28 new paired issues and 17 retained paired issues with their original quote and issue times. Repricing used the highest lower gross payout with no floor or cap. We tested all 64 other recovered future event IDs individually across Weeks 15–18. Each returned HTTP 404. Two additional date-filtered Week 15 requests returned successful empty lists. Across the inventory, event and bulk routes, 82 HTTP requests consumed 70 subscription credits. [Paid provider event list](provider-events.csv) · [Direct checks on all additional future IDs](additional-direct-events.csv) · [Week 15 bulk receipt](week15-supplemental-receipt.json) · [Every weekly price and issue clock](../upcoming-game-cards/week-picks.csv)

## Completed-game grading

The graded season starts with the regular season. The historical selector ranks eligible opposing asks on one native contract before joining scores or model decisions. Each reported control holds the shorter payout on the selected ticker, with native NO breaking a payout tie. Historical results use 578 binary observations at or before T−15, 575 exact native observations and 544 market-wide certified observations. The Giants–Washington tie and the earlier Dallas–Seattle prices appear in the fixture-level record. [579 completed market rows and signed grades](../research/v15-full-season-20261208/graded-2026-game-markets.csv) · [Matched counts for all nine market and timing combinations](../research/v15-full-season-20261208/matched-accuracy.csv) · [Each population-specific omission](../research/v15-full-season-20261208/validation/all-missing-by-population.csv)
