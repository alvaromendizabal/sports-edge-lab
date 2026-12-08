# Every NFL listing in the three full-game series

On December 8, 2026, we paged to the end of the NFL winner, spread and total event series and both the current and historical contract lists. We matched their game dates and team identities against the official schedule and checked the result against all NFL game milestones returned for this season. The 273 current-season milestones matched 273 distinct named official fixtures. Every listed game in scope matched. The official schedule classifies the Hall of Fame game as preseason.

| Season scope | Named games | Any full-game listing | Winner | Spread | Total | Individual contracts |
|---|---:|---:|---:|---:|---:|---:|
| 2026 regular season | 272 | 224 | 224 | 208 | 208 | 10,364 |
| 2026 preseason | 49 | 49 | 49 | 49 | 49 | 2,240 |

At the morning scan, 31 regular-season games had an active winner contract and 15 each had an active spread or total. The other 48 regular-season fixtures have no full-game listing in this snapshot. Publication of a contract establishes its existence. Proving a purchase price at T−15 requires separate historical quote evidence. All new winner, spread and total quote acquisition uses The Odds API with `bookmakers=kalshi`.

The native scan finished at 9:11:34 a.m. Pacific and the independent milestone check at 9:12:09 a.m. Files below include all 12,604 current-season contract tickers, with base and alternate lines, and all 15,783 event links from the NFL milestones across event types. The archive also includes 1,722 series event IDs across the seasons represented by the exchange. Each event ID belongs to one market type and is counted once. The three series returned 26,608 distinct contract tickers across all years in the scan.

## Files

[All 321 named games and their listing counts](native-season-games.csv) · [Current-season event IDs](native-season-events.csv) · [All current-season contract tickers](native-season-contracts.csv.gz) · [All milestone-linked event IDs](milestone-linked-events.csv.gz) · [All-year event directory](all-years-native-events.csv.gz) · [Counts and source-clock differences](catalog-summary.json) · [Source pages and hashes](fetch-receipt.json) · [Milestone receipt](milestone-receipt.json)

## Historical eligibility check

The earlier independently audited 191-game menu archive contained 8,514 spread and total terms. All appear in the new listing census. We checked the individual open and close clocks of 632 additional tickers plus all 45 previously unresolved competitors. The additional tickers could not enter any of those historical menu rankings. The 45 unresolved rivals existed at the historical reference, so a present-day inventory supplies no new price certification. The two later games have separate source receipts.

[Additional ticker lifetimes](additional-tickers.csv) · [Unresolved rivals](unresolved-rival-lifetimes.csv) · [Historical audit receipt](lifetime-receipt.json)

## Reproduction

Run `python3 fetch_listing_metadata.py --output cache` and `python3 fetch_milestones.py --output cache` to refresh the identities. Then run `python3 build_listing_census.py --capture cache --fixtures ../official-fixtures.csv --output checked`. Counts will change if the exchange adds listings. The historical lifetime audit accepts the verified private full owner executable and the previously published rival list. The scripts use Python 3.10 or later.

The [all-year matchup index](all-years-native-games.csv) groups the 1,722 series events into 609 date-and-matchup keys. The [all-year contract directory](all-years-native-contracts.csv.gz) includes each of the 26,608 source identities. Generate both from the same capture with `python3 all_years.py --capture cache --output checked`.
