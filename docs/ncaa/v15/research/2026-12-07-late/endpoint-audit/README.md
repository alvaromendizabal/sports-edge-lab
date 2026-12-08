# Cross-check of every cached completed-game market

The 6:47 p.m. production return and the 7:06 p.m. qualification addition account for 3,972 finished games. We checked each winner, spread and total across both historical endpoints. The earlier [selected-source verification](../pair-replay.json) checked executable prices within the chosen response. This second check includes every paid historical bulk and event-specific response in the verified owner cache. It used 1,006 bulk and 1,981 event requests, with zero new market requests.

The cohort includes all 11,916 game–market combinations. Each event had to bind to one official competition, fixture and schedule known by cutoff. For a given event and eligible snapshot, we combined all primary and alternate contracts. Each strike kept the freshest permissible observation. Simultaneous conflicting pairs were excluded. The strongest pair had the highest smaller gross payout, then the highest other payout, then the first native ticker in ascending order. No floor or cap applied. A new complete two-sided quote required the same native ticker on both opposing spread or total outcomes. A bulk-alone result would carry explicit limited-menu status. The available data produced zero additional bulk-alone results.

| Division | Finals / market rows | Selected winners / spreads / totals | Rows with two-sided offers on both endpoints | Event-only two-sided rows | Different best standalone surface¹ | Changes to previously published picks or quote clocks |
|---|---:|---:|---:|---:|---:|---:|
| Men | 2,011 / 6,033 | 1,248 / 1,132 / 1,378 | 3,758 | 0 | 186 | 0 |
| Women | 1,961 / 5,883 | 179 / 157 / 289 | 585 | 40 | 80 | 0 |

¹ This counts different winning tickers or prices or their quote clocks when each endpoint is interpreted separately. The combined choice preserved every published selected ticker, both gross payouts, shorter-payout control and quote clock. All 4,383 provider selections and their graded results remained identical. Forty women’s lines had a valid two-sided offer only in the full event response. No snapshot or quote in the selected cohort equaled the exact native cutoff.

[Men’s complete audit](ncaam/all-fixture-surfaces.csv.gz) · [Women’s complete audit](ncaaw/all-fixture-surfaces.csv.gz) · [Raw endpoint differences for men](ncaam/different-by-endpoint.csv) · [Raw endpoint differences for women](ncaaw/different-by-endpoint.csv) · [Forty women’s event-only lines](ncaaw/one-endpoint-priced.csv) · [Evidence summary](summary.json) · [Replay code](replay.py)
