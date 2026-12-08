# Division I basketball · 2026–27 fixture and Kalshi directory

The official ledgers contain **11,874 announced fixtures**. Across all six Kalshi full-game series, the exchange returned **9,932 distinct 2026–27 event listings**. Of these, 9,893 listings match 3,523 official fixtures. All 339 listings in the open-event queries map to 206 official games. Multiple markets can refer to the same game. The remaining 39 event listings are individually identified in the unmatched file.

[Download all 11,874 official fixtures (CSV)](https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/docs/ncaa/v15/current/2026-12-08/season-directory/fixtures.csv) · [Download every official game with Kalshi evidence (CSV)](https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/docs/ncaa/v15/current/2026-12-08/season-directory/kalshi-games.csv) · [Download every individual listing, including unmatched events (CSV)](https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/docs/ncaa/v15/current/2026-12-08/season-directory/kalshi-events.csv)

[339 open event records](open-events.csv) · [Every unresolved exchange event](unmatched-events.csv) · [Market evidence, quote times, original issues and gaps for all 35,622 fixture/market combinations](market-evidence.csv.gz) · [Eight-day men’s priced picks](../quotes-0908/ncaam.md) · [Eight-day women’s priced picks](../quotes-0908/ncaaw.md)

| Division | Official fixtures | Finals | With a matched listing | No verified matchup listing | Matched games with an open event |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 6,087 | 2,014 | 1,785 | 4,302 | 115 |
| Women | 5,787 | 1,963 | 1,738 | 4,049 | 91 |

| Division and market | All exchange events | Linked to official fixture | Unmatched | Open in scan |
| --- | ---: | ---: | ---: | ---: |
| Men · winner | 1,798 | 1,784 | 14 | 115 |
| Men · spread | 1,677 | 1,672 | 5 | 44 |
| Men · total | 1,677 | 1,672 | 5 | 44 |
| Women · winner | 1,748 | 1,738 | 10 | 91 |
| Women · spread | 1,372 | 1,371 | 1 | 22 |
| Women · total | 1,660 | 1,656 | 4 | 23 |

## Browse the full schedule by Pacific month

| Division | Announced fixtures by month |
| --- | --- |
| Men | [2026-10 (8)](months/ncaam-2026-10.csv) · [2026-11 (1,646)](months/ncaam-2026-11.csv) · [2026-12 (1,325)](months/ncaam-2026-12.csv) · [2027-01 (1,563)](months/ncaam-2027-01.csv) · [2027-02 (1,342)](months/ncaam-2027-02.csv) · [2027-03 (203)](months/ncaam-2027-03.csv) |
| Women | [2026-11 (1,625)](months/ncaaw-2026-11.csv) · [2026-12 (1,202)](months/ncaaw-2026-12.csv) · [2027-01 (1,536)](months/ncaaw-2027-01.csv) · [2027-02 (1,318)](months/ncaaw-2027-02.csv) · [2027-03 (106)](months/ncaaw-2027-03.csv) |

## Observation times and coverage

Both official D-I season ledgers were verified against their December 8, 8:54 a.m. Pacific owner manifests. The 9:06 a.m. Pacific check of all sixteen men’s and women’s scoreboard pages found the same 638 fixtures, with unchanged opponents, tip times and game statuses. Four women’s games had started. Their saved pregame decisions retain their original issue times. Named opponents and announced fixtures enter the ledger under their NCAA contest IDs. Unassigned future tournament matchups have no fixture row. [Men’s season owner return](../../../owner-runs/ncaam/20261208T165435008205Z/publication.json) · [Women’s season owner return](../../../owner-runs/ncaaw/20261208T165403782348Z/publication.json) · [Official scoreboard observations](evidence/official-refresh-0906.csv.gz) · [Official NCAA date-page source links and hashes](evidence/official-pages-0906.csv)

Kalshi’s public event metadata was retrieved between 8:26:49 and 8:28:27 a.m. Pacific. All-status and open-event scans exhausted their cursors for men’s and women’s winner, spread and total series. The 155 responses returned 29,196 events across all years in the all-status queries. Event-ticker dates select the July 2026–June 2027 season. All returned tickers had a readable date. The listing scan did not request nested markets. A positive listing identifies a market, while quote availability and a verified cutoff price each require their own evidence. [Every request, page count, response date and SHA-256](evidence/catalog-pages.csv) · [All-year event identity snapshot](evidence/catalog-events.csv.gz)

The shared owner checked all six listing series again between 9:05:22 and 9:05:44 a.m. Pacific. Twelve completed response pages covered changes since the initial scan and the full open list for each series. Women’s Texas Southern–Baylor added a spread and total event to the catalog. Its total entered the open list. The catalog now contains 29,198 events across all years and 9,932 in the season. [Source clocks, page counts and hashes](evidence/catalog-update-0905.json) · [Updated all-year event registry](evidence/catalog-events-0905.csv.gz)

The 9:08:06 a.m. Pacific issuance uses The Odds API Kalshi quotes at 9:07:01–9:07:31 a.m. for men and 9:07:45–9:07:46 for women. Retained earlier issues keep their own quote clocks. Fixture-file price columns refer to the published pick’s observed price. The detailed market file records exact-cutoff, earlier-provider and original issue times separately. Newly found event identities provide no historical price, new issued prediction or additional validation grade. [Paired scorecards and historical source coverage](../../README.md)

## Historical quote recovery

The archived and expanded The Odds API menus supplied 684 additional market observations for 252 games across both divisions. The first pass recovered seven prices from nine targeted game/market checks. The second pass checked another 1,007 candidate rows and recovered 667 two-sided prices. Those first 1,016 checks are unique by fixture and market. A third pass obtained four expanded event menus and filled ten previously unavailable prices. It added one previously unexamined spread that remained unavailable. The combined 1,017-row file records each of the 333 remaining gaps. The paid account supplied the original snapshots. The second pass reused 2,990 receipts without another API request.

| Division | Recovered winner prices | Recovered spreads | Recovered totals | Games with an additional price |
| --- | ---: | ---: | ---: | ---: |
| Men | 181 | 170 | 197 | 198 |
| Women | 42 | 40 | 54 | 54 |

The 461 recovered spreads and totals identify a common native instrument on both provider legs. The 223 winners retain two team-specific native instruments. Every recovered source has an observation time at or before the scheduled cutoff. These earlier observations add zero certified exact-T−15 contracts. Thirteen men’s decisions could be reconstructed by applying previously issued, clock-verified score forecasts to the same recovered native lines. The spreads scored **5/6 against Kalshi’s 3/6**, and totals scored **2/7 against 4/7**. Women had zero eligible reconstructed decisions. Six men’s signed winner forecasts had separate team-win tickers and lacked a verified opposing-side price on a single native contract. The original market-ticket scorecard and the frozen 16-panel comparisons retain their own grading populations.

[All 1,017 unique checks, source times, native IDs, payouts and individual gaps](evidence/recovered-provider-cutoffs-0916.csv.gz) · [Four expanded historical menus, pregame schedule witnesses and controls](expanded-menus/README.md) · [Earlier 1,016-row cache-only and targeted checks](evidence/all-recovered-provider-cutoffs.csv.gz) · [Thirteen clocked forecast reconstructions and paired controls](evidence/cache-reconstructed-grades.csv) · [Search and validation receipt](evidence/cache-inventory-receipt.json)

## Reading the CSV files

The primary key is the division-specific NCAA game ID. Each populated native event ID also appears independently in the exchange file. Games with no verified listing include both visibly absent date-level listings and genuinely unresolved identities. The listing columns use the following values.

| Listing value | Meaning at the recorded scan |
| --- | --- |
| open | The linked event was present in the open-series response. The game may already have started. |
| listed | The all-status response contains the event. It was outside the open result. |
| earlier | A saved native or historical Kalshi record identified the game and market. |
| none_on_date | No event for this matchup matched in the full series scan on its recorded schedule dates. |
| unresolved | At least one unassigned event in that series shares the date or has an unknown date. |
| no_date | The official fixture lacks a usable date for a listing check. |

For spreads and totals, **certified** requires full-menu maximin proof at exact T−15 and **observed_exact** identifies a verified pair at exact T−15. Eligible earlier provider snapshots retain a separate quote time. Winner records distinguish verified settlement, verified settlement plus paired cutoff price, and an observed price with unverified outcome. Blank prices indicate that a price for the applicable pick was unavailable in the saved return. Columns ending in `_gross` contain gross decimal payout or its exact rational representation. The detailed file names missing inputs and the separate source of a score-only winner forecast.

Identity joins use recorded native event and fixture IDs, both named opponents on the dated official schedule, or a companion series on the same date with the same named teams. The team aliases include links corroborated after games using dated team identities or the official final score, opposing identity and schedule. These retrospective joins serve the directory. A nearby-date match without conclusive rescheduling evidence is listed with its candidate fixture IDs. [Event identity records](kalshi-events.csv) · [Unmatched event evidence](unmatched-events.csv)

## Reproduce the directory

All 48 records that lacked an official binding in the initial scan were queried against the native milestone service. Forty-seven events identified 28 distinct native game milestones. Nine listings resolve to five official games by both team identities and the identical UTC tip. Three of these fixtures already had other matched markets. The remaining 39 records retain their individual event IDs, source responses and any supplied game status. These assignments supply additional fixture identity. The full-alternate cached receipts yielded seven earlier price observations across three of the games: three winners and two spread/total pairs. West Virginia at Auburn returned only the winner market. SIU Edwardsville at North Dakota and Houston at Kansas already had earlier provider winner observations. The three newly recovered winner observations retain each team’s own native ticker. Each selected spread or total in the recovered file identifies both labels, both payouts and the number of observed pairs. Their snapshots precede the official T−15 cutoff, leaving exact-cutoff pricing unverified for the nine milestone-recovered listings. The production forecast register contained no eligible original issue or contemporaneously frozen score distribution for any of the three games. Seven observed prices were recovered with zero new model grades and zero exact-T−15 certifications. [Original issue and score audit by game](evidence/recovered-original-issue-checks.csv) [All nine historical provider checks, with quote times, menu counts and source hashes](evidence/recovered-provider-cutoffs.csv) [Recovered game and contract evidence and specific missing inputs](milestone-market-evidence.csv) [Audit of the initial 48 records](evidence/milestone-identities.csv) · [Original unmatched records before the audit](evidence/pre-milestone-unmatched.csv) · [Reconcile milestone identities](scripts/reconcile_milestones.py)

The Python scripts use the standard library. The first command rebuilds the all-status and open metadata snapshot. The second uses the saved metadata with the two owner fixture CSVs and the included historical evidence.

```sh
python scripts/fetch_catalog.py --output fresh-catalog
python scripts/build_directory.py --men-fixtures ncaam-fixtures.csv.gz --women-fixtures ncaaw-fixtures.csv.gz --catalog evidence/catalog-events-0905.csv.gz --official evidence/official-refresh-0906.csv.gz --evidence evidence --men-week ../quotes-0908/ncaam-week.csv --women-week ../quotes-0908/ncaaw-week.csv --milestones evidence/milestone-identities.csv --recovered-provider evidence/recovered-provider-cutoffs-0916.csv.gz --out reproduced
python scripts/reconcile_milestones.py --fixtures fixtures.csv --events kalshi-events.csv --evidence evidence --unmatched evidence/pre-milestone-unmatched.csv --cache milestone-cache --out milestone-identities-new.csv
```

[SHA-256 hashes and file sizes](manifest.json) · [Listing acquisition](scripts/fetch_catalog.py) · [Fixture and market join](scripts/build_directory.py)
