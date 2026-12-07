# NCAA Division I women · 2026–27 validation

Schedule and results through December 6, 2026 at 6:16 PM Pacific. The ledger contains **5,785 announced fixtures**, including **1,944 completed games**. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1369 | 1365 | 579 | 93/119 (78.2%) | 69.9–84.6% | 50 vs 50 / 72 | 3 / 3 | 0 |
| Spread · certified | 65 | 65 | 1879 | 22/33 (66.7%) | 49.6–80.2% | 22 vs 17 / 33 | 10 / 5 | 2 |
| Spread · best observed | 280 | 280 | 1664 | 65/110 (59.1%) | 49.7–67.8% | 65 vs 73 / 110 | 22 / 30 | 12 |
| Total · certified | 52 | 52 | 1892 | 12/20 (60.0%) | 38.7–78.1% | 12 vs 9 / 20 | 5 / 2 | 2 |
| Total · best observed | 322 | 318 | 1626 | 77/109 (70.6%) | 61.5–78.4% | 77 vs 72 / 109 | 12 / 7 | 0 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 175/214 (81.8%) | 76.1–86.4% | 119 / 95 / 1151 | 132/167 | 3 / 3 |
| Winner | Earlier-game score model | 283/387 (73.1%) | 68.5–77.3% | 387 / 0 / 978 | 132/167 | 14 / 32 |
| Winner | Shorter Kalshi payout | 132/167 (79.0%) | 72.3–84.5% | 167 / 0 / 1198 | 132/167 | 0 / 0 |
| Winner | Score and market hybrid | 283/387 (73.1%) | 68.5–77.3% | 387 / 0 / 978 | 132/167 | 14 / 32 |
| Spread · certified | Original score with market fallback | 41/65 (63.1%) | 50.9–73.8% | 33 / 32 / 0 | 36/65 | 10 / 5 |
| Spread · certified | Earlier-game score model | 37/65 (56.9%) | 44.8–68.2% | 65 / 0 / 0 | 36/65 | 15 / 14 |
| Spread · certified | Shorter Kalshi payout | 36/65 (55.4%) | 43.3–66.8% | 65 / 0 / 0 | 36/65 | 0 / 0 |
| Spread · certified | Score and market hybrid | 37/65 (56.9%) | 44.8–68.2% | 61 / 4 / 0 | 36/65 | 14 / 13 |
| Spread · best observed | Original score with market fallback | 176/280 (62.9%) | 57.1–68.3% | 110 / 170 / 0 | 184/280 | 22 / 30 |
| Spread · best observed | Earlier-game score model | 148/280 (52.9%) | 47.0–58.6% | 280 / 0 / 0 | 184/280 | 45 / 81 |
| Spread · best observed | Shorter Kalshi payout | 184/280 (65.7%) | 60.0–71.0% | 280 / 0 / 0 | 184/280 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 154/280 (55.0%) | 49.1–60.7% | 251 / 29 / 0 | 184/280 | 39 / 69 |
| Total · certified | Original score with market fallback | 28/52 (53.8%) | 40.5–66.7% | 20 / 32 / 0 | 25/52 | 5 / 2 |
| Total · certified | Earlier-game score model | 24/52 (46.2%) | 33.3–59.5% | 52 / 0 / 0 | 25/52 | 11 / 12 |
| Total · certified | Shorter Kalshi payout | 25/52 (48.1%) | 35.1–61.3% | 52 / 0 / 0 | 25/52 | 0 / 0 |
| Total · certified | Score and market hybrid | 26/52 (50.0%) | 36.9–63.1% | 42 / 10 / 0 | 25/52 | 10 / 9 |
| Total · best observed | Original score with market fallback | 220/318 (69.2%) | 63.9–74.0% | 109 / 209 / 0 | 215/318 | 12 / 7 |
| Total · best observed | Earlier-game score model | 194/318 (61.0%) | 55.5–66.2% | 318 / 0 / 0 | 215/318 | 36 / 57 |
| Total · best observed | Shorter Kalshi payout | 215/318 (67.6%) | 62.3–72.5% | 318 / 0 / 0 | 215/318 | 0 / 0 |
| Total · best observed | Score and market hybrid | 199/318 (62.6%) | 57.1–67.7% | 254 / 64 / 0 | 215/318 | 27 / 43 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 22/33 (66.7%) | 49.6–80.2% | 33 / 0 / 32 | 17/33 | 0.239921 |
| Spread · certified | Saved distribution with market fallback | 41/65 (63.1%) | 50.9–73.8% | 33 / 32 / 0 | 36/65 | 0.239921 |
| Spread · best observed | Saved distribution | 64/108 (59.3%) | 49.8–68.1% | 108 / 0 / 172 | 71/108 | 0.260118 |
| Spread · best observed | Saved distribution with market fallback | 177/280 (63.2%) | 57.4–68.6% | 108 / 172 / 0 | 184/280 | 0.260118 |
| Total · certified | Saved distribution | 10/20 (50.0%) | 29.9–70.1% | 20 / 0 / 32 | 9/20 | 0.24438 |
| Total · certified | Saved distribution with market fallback | 26/52 (50.0%) | 36.9–63.1% | 20 / 32 / 0 | 25/52 | 0.24438 |
| Total · best observed | Saved distribution | 71/108 (65.7%) | 56.4–74.0% | 108 / 0 / 210 | 72/108 | 0.211849 |
| Total · best observed | Saved distribution with market fallback | 214/318 (67.3%) | 62.0–72.2% | 108 / 210 / 0 | 215/318 | 0.211849 |

## Pacific game boards

Next scheduled T−15 is Mon Dec 7, 7:45 AM Pacific for Charleston So. at Ga. Southern.

[12-06 (84)](board-2026-12-06.md) · [12-07 (18)](board-2026-12-07.md) · [12-08 (25)](board-2026-12-08.md) · [12-09 (44)](board-2026-12-09.md) · [12-10 (28)](board-2026-12-10.md) · [12-11 (14)](board-2026-12-11.md) · [12-12 (50)](board-2026-12-12.md) · [12-13 (81)](board-2026-12-13.md)

[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)

[Policy-family leaders on identical rows](leaders.csv) · [Three-market comparison for saved distributions](matched_distributions.csv) · [Schedule and venue coverage](census.json)

[Independent transfer tests and dispositions](transfer_results.json)
