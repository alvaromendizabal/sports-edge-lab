# NCAA Division I men · 2026–27 validation

Schedule and results through December 6, 2026 at 8:59 PM Pacific. The ledger contains **6,085 announced fixtures**, including **1,994 completed games**. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1350 | 1350 | 644 | 94/135 (69.6%) | 61.4–76.8% | 70 vs 76 / 105 | 6 / 12 | 1 |
| Spread · certified | 164 | 164 | 1830 | 50/89 (56.2%) | 45.8–66.0% | 50 vs 49 / 89 | 18 / 17 | 13 |
| Spread · best observed | 303 | 303 | 1691 | 76/131 (58.0%) | 49.5–66.1% | 76 vs 74 / 131 | 26 / 24 | 16 |
| Total · certified | 170 | 170 | 1824 | 16/39 (41.0%) | 27.1–56.6% | 16 vs 23 / 39 | 8 / 15 | 12 |
| Total · best observed | 1065 | 1065 | 929 | 56/132 (42.4%) | 34.3–51.0% | 56 vs 70 / 132 | 24 / 38 | 37 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 534/754 (70.8%) | 67.5–74.0% | 135 / 619 / 596 | 516/724 | 6 / 12 |
| Winner | Earlier-game score model | 801/1106 (72.4%) | 69.7–75.0% | 1106 / 0 / 244 | 516/724 | 58 / 85 |
| Winner | Shorter Kalshi payout | 516/724 (71.3%) | 67.9–74.4% | 724 / 0 / 626 | 516/724 | 0 / 0 |
| Winner | Score and market hybrid | 801/1106 (72.4%) | 69.7–75.0% | 1106 / 0 / 244 | 516/724 | 58 / 85 |
| Spread · certified | Original score with market fallback | 86/164 (52.4%) | 44.8–59.9% | 89 / 75 / 0 | 85/164 | 18 / 17 |
| Spread · certified | Earlier-game score model | 84/164 (51.2%) | 43.6–58.8% | 164 / 0 / 0 | 85/164 | 36 / 37 |
| Spread · certified | Shorter Kalshi payout | 85/164 (51.8%) | 44.2–59.3% | 164 / 0 / 0 | 85/164 | 0 / 0 |
| Spread · certified | Score and market hybrid | 83/164 (50.6%) | 43.0–58.2% | 129 / 35 / 0 | 85/164 | 30 / 32 |
| Spread · best observed | Original score with market fallback | 165/303 (54.5%) | 48.8–60.0% | 131 / 172 / 0 | 163/303 | 26 / 24 |
| Spread · best observed | Earlier-game score model | 157/303 (51.8%) | 46.2–57.4% | 303 / 0 / 0 | 163/303 | 68 / 74 |
| Spread · best observed | Shorter Kalshi payout | 163/303 (53.8%) | 48.2–59.3% | 303 / 0 / 0 | 163/303 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 156/303 (51.5%) | 45.9–57.1% | 252 / 51 / 0 | 163/303 | 58 / 65 |
| Total · certified | Original score with market fallback | 81/170 (47.6%) | 40.3–55.1% | 39 / 131 / 0 | 88/170 | 8 / 15 |
| Total · certified | Earlier-game score model | 97/170 (57.1%) | 49.5–64.3% | 170 / 0 / 0 | 88/170 | 44 / 35 |
| Total · certified | Shorter Kalshi payout | 88/170 (51.8%) | 44.3–59.2% | 170 / 0 / 0 | 88/170 | 0 / 0 |
| Total · certified | Score and market hybrid | 92/170 (54.1%) | 46.6–61.4% | 130 / 40 / 0 | 88/170 | 31 / 27 |
| Total · best observed | Original score with market fallback | 584/1065 (54.8%) | 51.8–57.8% | 132 / 933 / 0 | 598/1065 | 24 / 38 |
| Total · best observed | Earlier-game score model | 576/1065 (54.1%) | 51.1–57.1% | 1065 / 0 / 0 | 598/1065 | 208 / 230 |
| Total · best observed | Shorter Kalshi payout | 598/1065 (56.2%) | 53.2–59.1% | 1065 / 0 / 0 | 598/1065 | 0 / 0 |
| Total · best observed | Score and market hybrid | 577/1065 (54.2%) | 51.2–57.2% | 850 / 215 / 0 | 598/1065 | 154 / 175 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 49/87 (56.3%) | 45.9–66.3% | 87 / 0 / 77 | 47/87 | 0.2549 |
| Spread · certified | Saved distribution with market fallback | 87/164 (53.0%) | 45.4–60.5% | 87 / 77 / 0 | 85/164 | 0.2549 |
| Spread · best observed | Saved distribution | 75/128 (58.6%) | 49.9–66.8% | 128 / 0 / 175 | 72/128 | 0.254355 |
| Spread · best observed | Saved distribution with market fallback | 166/303 (54.8%) | 49.2–60.3% | 128 / 175 / 0 | 163/303 | 0.254355 |
| Total · certified | Saved distribution | 16/38 (42.1%) | 27.9–57.8% | 38 / 0 / 132 | 22/38 | 0.367296 |
| Total · certified | Saved distribution with market fallback | 82/170 (48.2%) | 40.8–55.7% | 38 / 132 / 0 | 88/170 | 0.367296 |
| Total · best observed | Saved distribution | 55/129 (42.6%) | 34.4–51.3% | 129 / 0 / 936 | 67/129 | 0.349895 |
| Total · best observed | Saved distribution with market fallback | 586/1065 (55.0%) | 52.0–58.0% | 129 / 936 / 0 | 598/1065 | 0.349895 |

## Pacific game boards

Next scheduled T−15 is Mon Dec 7, 7:45 AM Pacific for Southern Va. at Western Caro.

[12-06 (41)](board-2026-12-06.md) · [12-07 (20)](board-2026-12-07.md) · [12-08 (56)](board-2026-12-08.md) · [12-09 (52)](board-2026-12-09.md) · [12-10 (20)](board-2026-12-10.md) · [12-11 (18)](board-2026-12-11.md) · [12-12 (99)](board-2026-12-12.md) · [12-13 (39)](board-2026-12-13.md)

[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)
