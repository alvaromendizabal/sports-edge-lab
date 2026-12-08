# NCAA Division I men · 2026–27

The 7:49 p.m. Pacific owner return verified 6,087 announced fixtures and 2,013 finals. The December 7–14 board covers 319 fixtures. The 7:58 p.m. issue contains 37 newly priced winners, 29 spreads and 43 totals from The Odds API Kalshi market requests. The board records the original forecast time and the quote and issue time for each selection.

[Matched scores and contract coverage at exact T−15](exact-regrade/README.md) · [Highest observed policies and fallback counts](../best-observed.md) · [Latest historical-model and transfer validation](../validation-2026-12-07-1949/README.md) · [December 7 evening final scores and paid-provider evidence](../later-finals-dec07-1955.csv)

[Weekly picks and clocks](week.csv) · [Following Monday–Sunday](following-week.csv) · [Full season](fixtures.csv.gz) · [Matched native validation](matched.csv) · [Source gaps](coverage.json) · [Provider-only historical validation](provider-scorecard.json)

[2026-12-07](board-2026-12-07.md) · [2026-12-08](board-2026-12-08.md) · [2026-12-09](board-2026-12-09.md) · [2026-12-10](board-2026-12-10.md) · [2026-12-11](board-2026-12-11.md) · [2026-12-12](board-2026-12-12.md) · [2026-12-13](board-2026-12-13.md) · [2026-12-14](board-2026-12-14.md)

## Provider observations and native validation

The provider scorecard uses the most recent Kalshi observation returned at or before the scheduled T−15 cutoff. Its tables give the official fixture count, model and control on identical rows, missing market evidence, and uncertainty. The exact T−15 replay first reproduced all 45 archived policy scorecards, then applied the refreshed official finals to the preserved native targets. The fixture ledger includes the provider targets, clock evidence, and missing-input reasons joined by game ID.

[Provider scorecard](provider-scorecard.md) · [All observed lines and quote clocks](provider-targets.csv) · [Registered policies and controls](provider-validation.csv) · [Missing games and inputs](provider-gaps.csv.gz) · [Exact native scorecards](exact-regrade/README.md) · [Native source gaps](exact-regrade/coverage.json) · [Provider team and instrument identity evidence](provider-identity-receipts.csv)

## Schedule status at issuance

- Alabama St. at Oklahoma — scheduled start has passed; no new pregame issue.

The season ledger uses `winner_validation_quote_utc` for the native validation snapshot. The weekly board uses `winner_quote_utc` for the quote linked to its displayed issue. An unpriced original forecast retains its original issue time and gives the missing-price reason.

[Eight recovered school tip times and seven additional priced games](school-tip-recovery/README.md)

## Current native validation files

[Coverage and policy scorecards](coverage.json), [every registered policy](validation.csv), [decisions by contract](validation_rows.csv.gz), [matched controls](matched.csv) and [target examples](target_examples.json) use the verified exact-T−15 regrade. The [regrade receipt](exact-regrade/regrade-receipt.json) identifies its underlying checkpoint and final census. Earlier dated boards and research receipts retain their issue dates. Use [the full-season ledger](fixtures.csv.gz) for the latest joined schedule and [the weekly board](week.csv) for current picks and quote clocks.

[All picks with individual clocks](picks-with-times.md) · [Latest signed owner execution](../../owner-runs/ncaam/latest/README.md) · [Highest observed policies](../best-observed.md)
