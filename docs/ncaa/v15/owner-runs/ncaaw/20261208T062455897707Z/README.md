# NCAA Division I women · 2026–27 validation

Schedule and results through December 7, 2026 at 10:24 PM Pacific. The ledger contains **5,786 announced fixtures**, including **1,963 completed games**. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1564 | 1553 | 410 | 115/144 (79.9%) | 72.6–85.6% | 63 vs 64 / 88 | 3 / 4 | 0 |
| Spread · certified | 102 | 102 | 1861 | 24/36 (66.7%) | 50.3–79.8% | 24 vs 19 / 36 | 10 / 5 | 2 |
| Spread · best observed | 374 | 374 | 1589 | 76/128 (59.4%) | 50.7–67.5% | 76 vs 85 / 128 | 24 / 33 | 14 |
| Total · certified | 71 | 71 | 1892 | 14/23 (60.9%) | 40.8–77.8% | 14 vs 11 / 23 | 5 / 2 | 3 |
| Total · best observed | 377 | 377 | 1586 | 95/134 (70.9%) | 62.7–77.9% | 95 vs 90 / 134 | 12 / 7 | 0 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 207/252 (82.1%) | 76.9–86.4% | 144 / 108 / 1301 | 156/196 | 3 / 4 |
| Winner | Earlier-game score model | 353/474 (74.5%) | 70.4–78.2% | 474 / 0 / 1079 | 156/196 | 15 / 37 |
| Winner | Shorter Kalshi payout | 156/196 (79.6%) | 73.4–84.6% | 196 / 0 / 1357 | 156/196 | 0 / 0 |
| Winner | Score and market hybrid | 353/474 (74.5%) | 70.4–78.2% | 474 / 0 / 1079 | 156/196 | 15 / 37 |
| Spread · certified | Original score with market fallback | 60/102 (58.8%) | 49.1–67.9% | 36 / 66 / 0 | 55/102 | 10 / 5 |
| Spread · certified | Earlier-game score model | 55/102 (53.9%) | 44.3–63.3% | 102 / 0 / 0 | 55/102 | 24 / 24 |
| Spread · certified | Shorter Kalshi payout | 55/102 (53.9%) | 44.3–63.3% | 102 / 0 / 0 | 55/102 | 0 / 0 |
| Spread · certified | Score and market hybrid | 55/102 (53.9%) | 44.3–63.3% | 98 / 4 / 0 | 55/102 | 23 / 23 |
| Spread · best observed | Original score with market fallback | 239/374 (63.9%) | 58.9–68.6% | 128 / 246 / 0 | 248/374 | 24 / 33 |
| Spread · best observed | Earlier-game score model | 193/374 (51.6%) | 46.5–56.6% | 374 / 0 / 0 | 248/374 | 54 / 109 |
| Spread · best observed | Shorter Kalshi payout | 248/374 (66.3%) | 61.4–70.9% | 374 / 0 / 0 | 248/374 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 199/374 (53.2%) | 48.1–58.2% | 342 / 32 / 0 | 248/374 | 48 / 97 |
| Total · certified | Original score with market fallback | 43/71 (60.6%) | 48.9–71.1% | 23 / 48 / 0 | 40/71 | 5 / 2 |
| Total · certified | Earlier-game score model | 34/71 (47.9%) | 36.7–59.3% | 71 / 0 / 0 | 40/71 | 14 / 20 |
| Total · certified | Shorter Kalshi payout | 40/71 (56.3%) | 44.8–67.3% | 71 / 0 / 0 | 40/71 | 0 / 0 |
| Total · certified | Score and market hybrid | 36/71 (50.7%) | 39.3–62.0% | 57 / 14 / 0 | 40/71 | 13 / 17 |
| Total · best observed | Original score with market fallback | 259/377 (68.7%) | 63.9–73.2% | 134 / 243 / 0 | 254/377 | 12 / 7 |
| Total · best observed | Earlier-game score model | 232/377 (61.5%) | 56.5–66.3% | 377 / 0 / 0 | 254/377 | 43 / 65 |
| Total · best observed | Shorter Kalshi payout | 254/377 (67.4%) | 62.5–71.9% | 377 / 0 / 0 | 254/377 | 0 / 0 |
| Total · best observed | Score and market hybrid | 235/377 (62.3%) | 57.3–67.1% | 304 / 73 / 0 | 254/377 | 31 / 50 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 24/36 (66.7%) | 50.3–79.8% | 36 / 0 / 66 | 19/36 | 0.242983 |
| Spread · certified | Saved distribution with market fallback | 60/102 (58.8%) | 49.1–67.9% | 36 / 66 / 0 | 55/102 | 0.242983 |
| Spread · best observed | Saved distribution | 75/126 (59.5%) | 50.8–67.7% | 126 / 0 / 248 | 83/126 | 0.261539 |
| Spread · best observed | Saved distribution with market fallback | 240/374 (64.2%) | 59.2–68.9% | 126 / 248 / 0 | 248/374 | 0.261539 |
| Total · certified | Saved distribution | 12/23 (52.2%) | 33.0–70.8% | 23 / 0 / 48 | 11/23 | 0.251383 |
| Total · certified | Saved distribution with market fallback | 41/71 (57.7%) | 46.2–68.5% | 23 / 48 / 0 | 40/71 | 0.251383 |
| Total · best observed | Saved distribution | 88/132 (66.7%) | 58.3–74.1% | 132 / 0 / 245 | 89/132 | 0.204909 |
| Total · best observed | Saved distribution with market fallback | 253/377 (67.1%) | 62.2–71.7% | 132 / 245 / 0 | 254/377 | 0.204909 |

## Pacific game boards

Next scheduled T−15 is Tue Dec 8, 7:45 AM Pacific for Susquehanna at Bucknell, Chowan at Norfolk St., Stony Brook at Fla. Atlantic, St. Bonaventure at Cornell.

[12-07 (18)](board-2026-12-07.md) · [12-08 (25)](board-2026-12-08.md) · [12-09 (44)](board-2026-12-09.md) · [12-10 (28)](board-2026-12-10.md) · [12-11 (14)](board-2026-12-11.md) · [12-12 (50)](board-2026-12-12.md) · [12-13 (82)](board-2026-12-13.md) · [12-14 (18)](board-2026-12-14.md)

[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)
