# NCAA Division I women · 2026–27

The latest ledger contains 5,786 announced fixtures and 1,961 finals. The production regrade covers 1,960 finals. The subsequent Grand Canyon final added three missing market inputs and left all correct/graded counts unchanged.

[Weekly picks and clocks](week.csv) · [Following Monday–Sunday](following-week.csv) · [Full season](fixtures.csv.gz) · [Matched native validation](matched.csv) · [Source gaps](coverage.json) · [Provider-only historical validation](provider-scorecard.json)

[2026-12-07](board-2026-12-07.md) · [2026-12-08](board-2026-12-08.md) · [2026-12-09](board-2026-12-09.md) · [2026-12-10](board-2026-12-10.md) · [2026-12-11](board-2026-12-11.md) · [2026-12-12](board-2026-12-12.md) · [2026-12-13](board-2026-12-13.md) · [2026-12-14](board-2026-12-14.md)

## Provider observations and native validation

The provider scorecard uses the most recent Kalshi observation returned at or before the scheduled T−15 cutoff. Its tables give the official fixture count, model and control on identical rows, missing market evidence, and uncertainty. The exact T−15 replay first reproduced all 45 archived policy scorecards, then applied the refreshed official finals to the preserved native targets. The fixture ledger includes the provider targets, clock evidence, and missing-input reasons joined by game ID.

[Provider scorecard](provider-scorecard.md) · [All observed lines and quote clocks](provider-targets.csv) · [Registered policies and controls](provider-validation.csv) · [Missing games and inputs](provider-gaps.csv.gz) · [Exact native scorecards](exact-regrade/README.md) · [Native source gaps](exact-regrade/coverage.json) · [Provider team and instrument identity evidence](provider-identity-receipts.csv)

The season ledger uses `winner_validation_quote_utc` for the native validation snapshot. The weekly board uses `winner_quote_utc` for the quote linked to its displayed issue. An unpriced original forecast retains its original issue time and gives the missing-price reason.

## Current native validation files

[Coverage and policy scorecards](coverage.json), [every registered policy](validation.csv), [decisions by contract](validation_rows.csv.gz), [matched controls](matched.csv) and [target examples](target_examples.json) use the verified exact-T−15 regrade. The [regrade receipt](exact-regrade/regrade-receipt.json) identifies its underlying checkpoint and final census. Earlier dated boards and research receipts retain their issue dates. Use [the full-season ledger](fixtures.csv.gz) for the latest joined schedule and [the weekly board](week.csv) for current picks and quote clocks.

[All picks with individual clocks](picks-with-times.md) · [Latest signed owner execution](../../owner-runs/ncaaw/latest/README.md) · [Highest observed policies](../best-observed.md)

[Latest final and its original picks](../later-finals/2026-12-07-grand-canyon/README.md) · [All 5,258 missing provider inputs through the latest final](provider-gaps-latest.csv.gz)
