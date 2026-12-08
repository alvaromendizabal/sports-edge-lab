# NCAA Division I women · 2026–27 validation

Schedule and results through December 7, 2026 at 10:23 PM Pacific. The ledger contains **5,786 announced fixtures**, including **1,963 completed games**. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1564 | 1552 | 411 | 114/143 (79.7%) | 72.4–85.5% | 62 vs 63 / 87 | 3 / 4 | 0 |
| Spread · certified | 101 | 100 | 1863 | 23/34 (67.6%) | 50.8–80.9% | 23 vs 18 / 34 | 10 / 5 | 1 |
| Spread · best observed | 374 | 373 | 1590 | 76/127 (59.8%) | 51.1–68.0% | 76 vs 85 / 127 | 24 / 33 | 13 |
| Total · certified | 71 | 70 | 1893 | 14/22 (63.6%) | 43.0–80.3% | 14 vs 11 / 22 | 5 / 2 | 2 |
| Total · best observed | 377 | 376 | 1587 | 95/133 (71.4%) | 63.2–78.4% | 95 vs 90 / 133 | 12 / 7 | 0 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 206/251 (82.1%) | 76.9–86.3% | 143 / 108 / 1301 | 155/195 | 3 / 4 |
| Winner | Earlier-game score model | 352/473 (74.4%) | 70.3–78.1% | 473 / 0 / 1079 | 155/195 | 15 / 37 |
| Winner | Shorter Kalshi payout | 155/195 (79.5%) | 73.3–84.6% | 195 / 0 / 1357 | 155/195 | 0 / 0 |
| Winner | Score and market hybrid | 352/473 (74.4%) | 70.3–78.1% | 473 / 0 / 1079 | 155/195 | 15 / 37 |
| Spread · certified | Original score with market fallback | 59/100 (59.0%) | 49.2–68.1% | 34 / 66 / 0 | 54/100 | 10 / 5 |
| Spread · certified | Earlier-game score model | 55/100 (55.0%) | 45.2–64.4% | 100 / 0 / 0 | 54/100 | 24 / 23 |
| Spread · certified | Shorter Kalshi payout | 54/100 (54.0%) | 44.3–63.4% | 100 / 0 / 0 | 54/100 | 0 / 0 |
| Spread · certified | Score and market hybrid | 55/100 (55.0%) | 45.2–64.4% | 96 / 4 / 0 | 54/100 | 23 / 22 |
| Spread · best observed | Original score with market fallback | 239/373 (64.1%) | 59.1–68.8% | 127 / 246 / 0 | 248/373 | 24 / 33 |
| Spread · best observed | Earlier-game score model | 193/373 (51.7%) | 46.7–56.8% | 373 / 0 / 0 | 248/373 | 54 / 109 |
| Spread · best observed | Shorter Kalshi payout | 248/373 (66.5%) | 61.6–71.1% | 373 / 0 / 0 | 248/373 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 199/373 (53.4%) | 48.3–58.4% | 341 / 32 / 0 | 248/373 | 48 / 97 |
| Total · certified | Original score with market fallback | 43/70 (61.4%) | 49.7–72.0% | 22 / 48 / 0 | 40/70 | 5 / 2 |
| Total · certified | Earlier-game score model | 34/70 (48.6%) | 37.2–60.0% | 70 / 0 / 0 | 40/70 | 14 / 20 |
| Total · certified | Shorter Kalshi payout | 40/70 (57.1%) | 45.5–68.1% | 70 / 0 / 0 | 40/70 | 0 / 0 |
| Total · certified | Score and market hybrid | 36/70 (51.4%) | 40.0–62.8% | 56 / 14 / 0 | 40/70 | 13 / 17 |
| Total · best observed | Original score with market fallback | 259/376 (68.9%) | 64.0–73.4% | 133 / 243 / 0 | 254/376 | 12 / 7 |
| Total · best observed | Earlier-game score model | 232/376 (61.7%) | 56.7–66.5% | 376 / 0 / 0 | 254/376 | 43 / 65 |
| Total · best observed | Shorter Kalshi payout | 254/376 (67.6%) | 62.7–72.1% | 376 / 0 / 0 | 254/376 | 0 / 0 |
| Total · best observed | Score and market hybrid | 235/376 (62.5%) | 57.5–67.2% | 303 / 73 / 0 | 254/376 | 31 / 50 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 23/34 (67.6%) | 50.8–80.9% | 34 / 0 / 66 | 18/34 | 0.233239 |
| Spread · certified | Saved distribution with market fallback | 59/100 (59.0%) | 49.2–68.1% | 34 / 66 / 0 | 54/100 | 0.233239 |
| Spread · best observed | Saved distribution | 75/125 (60.0%) | 51.2–68.2% | 125 / 0 / 248 | 83/125 | 0.258447 |
| Spread · best observed | Saved distribution with market fallback | 240/373 (64.3%) | 59.4–69.0% | 125 / 248 / 0 | 248/373 | 0.258447 |
| Total · certified | Saved distribution | 12/22 (54.5%) | 34.7–73.1% | 22 / 0 / 48 | 11/22 | 0.242678 |
| Total · certified | Saved distribution with market fallback | 41/70 (58.6%) | 46.9–69.4% | 22 / 48 / 0 | 40/70 | 0.242678 |
| Total · best observed | Saved distribution | 88/131 (67.2%) | 58.7–74.6% | 131 / 0 / 245 | 89/131 | 0.203092 |
| Total · best observed | Saved distribution with market fallback | 253/376 (67.3%) | 62.4–71.8% | 131 / 245 / 0 | 254/376 | 0.203092 |

## Pacific game boards

Next scheduled T−15 is Tue Dec 8, 7:45 AM Pacific for Susquehanna at Bucknell, Chowan at Norfolk St., Stony Brook at Fla. Atlantic, St. Bonaventure at Cornell.

[12-07 (18)](board-2026-12-07.md) · [12-08 (25)](board-2026-12-08.md) · [12-09 (44)](board-2026-12-09.md) · [12-10 (28)](board-2026-12-10.md) · [12-11 (14)](board-2026-12-11.md) · [12-12 (50)](board-2026-12-12.md) · [12-13 (82)](board-2026-12-13.md) · [12-14 (18)](board-2026-12-14.md)

[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)
