# NCAA Division I men · 2026–27 validation

Schedule and results through December 6, 2026 at 6:18 PM Pacific. The ledger contains **6,085 announced fixtures**, including **1,992 completed games**. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1348 | 1348 | 644 | 93/133 (69.9%) | 61.7–77.1% | 69 vs 75 / 103 | 6 / 12 | 1 |
| Spread · certified | 163 | 163 | 1829 | 49/88 (55.7%) | 45.3–65.6% | 49 vs 49 / 88 | 17 / 17 | 13 |
| Spread · best observed | 301 | 301 | 1691 | 74/129 (57.4%) | 48.7–65.6% | 74 vs 73 / 129 | 25 / 24 | 17 |
| Total · certified | 156 | 156 | 1836 | 10/25 (40.0%) | 23.4–59.3% | 10 vs 16 / 25 | 5 / 11 | 8 |
| Total · best observed | 1063 | 1063 | 929 | 54/130 (41.5%) | 33.4–50.1% | 54 vs 68 / 130 | 24 / 38 | 37 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 533/752 (70.9%) | 67.5–74.0% | 133 / 619 / 596 | 515/722 | 6 / 12 |
| Winner | Earlier-game score model | 800/1104 (72.5%) | 69.8–75.0% | 1104 / 0 / 244 | 515/722 | 57 / 84 |
| Winner | Shorter Kalshi payout | 515/722 (71.3%) | 67.9–74.5% | 722 / 0 / 626 | 515/722 | 0 / 0 |
| Winner | Score and market hybrid | 800/1104 (72.5%) | 69.8–75.0% | 1104 / 0 / 244 | 515/722 | 57 / 84 |
| Spread · certified | Original score with market fallback | 85/163 (52.1%) | 44.5–59.7% | 88 / 75 / 0 | 85/163 | 17 / 17 |
| Spread · certified | Earlier-game score model | 84/163 (51.5%) | 43.9–59.1% | 163 / 0 / 0 | 85/163 | 36 / 37 |
| Spread · certified | Shorter Kalshi payout | 85/163 (52.1%) | 44.5–59.7% | 163 / 0 / 0 | 85/163 | 0 / 0 |
| Spread · certified | Score and market hybrid | 83/163 (50.9%) | 43.3–58.5% | 128 / 35 / 0 | 85/163 | 30 / 32 |
| Spread · best observed | Original score with market fallback | 163/301 (54.2%) | 48.5–59.7% | 129 / 172 / 0 | 162/301 | 25 / 24 |
| Spread · best observed | Earlier-game score model | 156/301 (51.8%) | 46.2–57.4% | 301 / 0 / 0 | 162/301 | 68 / 74 |
| Spread · best observed | Shorter Kalshi payout | 162/301 (53.8%) | 48.2–59.4% | 301 / 0 / 0 | 162/301 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 155/301 (51.5%) | 45.9–57.1% | 250 / 51 / 0 | 162/301 | 58 / 65 |
| Total · certified | Original score with market fallback | 75/156 (48.1%) | 40.4–55.9% | 25 / 131 / 0 | 81/156 | 5 / 11 |
| Total · certified | Earlier-game score model | 91/156 (58.3%) | 50.5–65.8% | 156 / 0 / 0 | 81/156 | 42 / 32 |
| Total · certified | Shorter Kalshi payout | 81/156 (51.9%) | 44.1–59.6% | 156 / 0 / 0 | 81/156 | 0 / 0 |
| Total · certified | Score and market hybrid | 86/156 (55.1%) | 47.3–62.7% | 119 / 37 / 0 | 81/156 | 29 / 24 |
| Total · best observed | Original score with market fallback | 582/1063 (54.8%) | 51.7–57.7% | 130 / 933 / 0 | 596/1063 | 24 / 38 |
| Total · best observed | Earlier-game score model | 574/1063 (54.0%) | 51.0–57.0% | 1063 / 0 / 0 | 596/1063 | 208 / 230 |
| Total · best observed | Shorter Kalshi payout | 596/1063 (56.1%) | 53.1–59.0% | 1063 / 0 / 0 | 596/1063 | 0 / 0 |
| Total · best observed | Score and market hybrid | 575/1063 (54.1%) | 51.1–57.1% | 850 / 213 / 0 | 596/1063 | 154 / 175 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 48/86 (55.8%) | 45.3–65.8% | 86 / 0 / 77 | 47/86 | 0.255078 |
| Spread · certified | Saved distribution with market fallback | 86/163 (52.8%) | 45.1–60.3% | 86 / 77 / 0 | 85/163 | 0.255078 |
| Spread · best observed | Saved distribution | 73/126 (57.9%) | 49.2–66.2% | 126 / 0 / 175 | 71/126 | 0.25532 |
| Spread · best observed | Saved distribution with market fallback | 164/301 (54.5%) | 48.8–60.0% | 126 / 175 / 0 | 162/301 | 0.25532 |
| Total · certified | Saved distribution | 10/24 (41.7%) | 24.5–61.2% | 24 / 0 / 132 | 15/24 | 0.376683 |
| Total · certified | Saved distribution with market fallback | 76/156 (48.7%) | 41.0–56.5% | 24 / 132 / 0 | 81/156 | 0.376683 |
| Total · best observed | Saved distribution | 53/127 (41.7%) | 33.5–50.4% | 127 / 0 / 936 | 65/127 | 0.353912 |
| Total · best observed | Saved distribution with market fallback | 584/1063 (54.9%) | 51.9–57.9% | 127 / 936 / 0 | 596/1063 | 0.353912 |

## Pacific game boards

Next scheduled T−15 is Mon Dec 7, 7:45 AM Pacific for Southern Va. at Western Caro.

[12-06 (41)](board-2026-12-06.md) · [12-07 (20)](board-2026-12-07.md) · [12-08 (56)](board-2026-12-08.md) · [12-09 (52)](board-2026-12-09.md) · [12-10 (20)](board-2026-12-10.md) · [12-11 (18)](board-2026-12-11.md) · [12-12 (99)](board-2026-12-12.md) · [12-13 (39)](board-2026-12-13.md)

[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)

[Policy-family leaders on identical rows](leaders.csv) · [Three-market comparison for saved distributions](matched_distributions.csv) · [Schedule and venue coverage](census.json)

[Independent transfer tests and dispositions](transfer_results.json) · [Registered method](transfer_registration.json)
