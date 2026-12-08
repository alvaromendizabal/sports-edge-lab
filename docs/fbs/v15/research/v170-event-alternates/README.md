# Archived Kalshi event menus on every provider spread and total gap

The verified December 7 owner had 630 subscribed spread targets and 765 subscribed total targets across 901 completed FBS games. Its earlier supplemental search checked 7,107 sport-wide snapshots. We used The Odds API’s game-specific historical endpoint to test whether alternate lines appeared when the advertised main markets lacked an eligible native pair.

| Market | Finals | Previous provider observations | Missing markets examined | Additional verified pairs | Combined observed grades |
|---|---:|---:|---:|---:|---:|
| Spread | 901 | 630 | 271 | 0 | 899 |
| Total | 901 | 765 | 136 | 0 | 900 |

Every one of the 407 fixture markets received an event-ID-specific search. The queries cover 271 unique fixtures. For each fixture we checked the snapshot at or before the verified T−15 cutoff, then the snapshots 5, 15, 30, 60 and 360 minutes earlier. All 1,626 requests completed. Each request included `bookmakers=kalshi` and both standard and alternate lines for every missing family on that game. A native pair would have triggered a continuous five-minute search forward to establish the most recent eligible snapshot. The sampled menus yielded zero pairs. The check used 1,614 new requests, 12 cached responses and zero subscription credits. The 658 market-wide certified spreads and 606 market-wide certified totals retain their existing proof.

Six sampled times per fixture leave intervening timestamps unexamined. The fixture ledger lists each game, verified cutoff, event ID, selected snapshot and all missing markets. The receipt table identifies the market parameters, snapshot clock, source SHA-256 and response status for every request.

[All 407 fixture markets](fixture-markets.csv) · [All 1,626 dated source receipts](receipts.csv.gz) · [Source counts](source-summary.json) · [Acquisition and selection code](reacquire.py) · [Original owner validation](../v169-validation/README.md)

## Recovery when featured quotes omit the fixture

A targeted qualification replay removed the cached event ID for Baylor at Auburn, then asked the historical event directory to restore the fixture using its verified teams and start time. The subscriber’s actual event response held 106 normalized offers in alternate_spreads, alternate_totals, h2h, spreads, totals. On repeat, the same event was restored byte-for-byte without another source query. This exercises the recovered-ID path for fixtures with no featured-book evidence.

[Directory and price receipts](independent-event-test.json) · [Historical resolver](historical-event-resolver.py) · [Qualification test](test-historical-event-resolver.py) · [All 27 winner gaps](../v170-winner-subscription/README.md)
