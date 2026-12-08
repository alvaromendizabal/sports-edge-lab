# NCAA Division I men · 2026–27 validation

Schedule and results through December 7, 2026 at 10:25 PM Pacific. The ledger contains **6,087 announced fixtures**, including **2,014 completed games**. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1536 | 1523 | 491 | 109/156 (69.9%) | 62.3–76.5% | 79 vs 86 / 119 | 6 / 13 | 1 |
| Spread · certified | 198 | 198 | 1816 | 50/90 (55.6%) | 45.3–65.4% | 50 vs 50 / 90 | 18 / 18 | 13 |
| Spread · best observed | 1189 | 1189 | 825 | 88/152 (57.9%) | 49.9–65.5% | 88 vs 86 / 152 | 31 / 29 | 19 |
| Total · certified | 189 | 189 | 1825 | 17/40 (42.5%) | 28.5–57.8% | 17 vs 23 / 40 | 9 / 15 | 11 |
| Total · best observed | 1206 | 1206 | 808 | 65/153 (42.5%) | 34.9–50.4% | 65 vs 81 / 153 | 29 / 45 | 43 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 609/855 (71.2%) | 68.1–74.2% | 156 / 699 / 668 | 586/818 | 6 / 13 |
| Winner | Earlier-game score model | 962/1327 (72.5%) | 70.0–74.8% | 1327 / 0 / 196 | 586/818 | 64 / 100 |
| Winner | Shorter Kalshi payout | 586/818 (71.6%) | 68.5–74.6% | 818 / 0 / 705 | 586/818 | 0 / 0 |
| Winner | Score and market hybrid | 962/1327 (72.5%) | 70.0–74.8% | 1327 / 0 / 196 | 586/818 | 64 / 100 |
| Spread · certified | Original score with market fallback | 100/198 (50.5%) | 43.6–57.4% | 90 / 108 / 0 | 100/198 | 18 / 18 |
| Spread · certified | Earlier-game score model | 102/198 (51.5%) | 44.6–58.4% | 198 / 0 / 0 | 100/198 | 48 / 46 |
| Spread · certified | Shorter Kalshi payout | 100/198 (50.5%) | 43.6–57.4% | 198 / 0 / 0 | 100/198 | 0 / 0 |
| Spread · certified | Score and market hybrid | 102/198 (51.5%) | 44.6–58.4% | 162 / 36 / 0 | 100/198 | 42 / 40 |
| Spread · best observed | Original score with market fallback | 673/1189 (56.6%) | 53.8–59.4% | 152 / 1037 / 0 | 671/1189 | 31 / 29 |
| Spread · best observed | Earlier-game score model | 627/1189 (52.7%) | 49.9–55.6% | 1189 / 0 / 0 | 671/1189 | 247 / 291 |
| Spread · best observed | Shorter Kalshi payout | 671/1189 (56.4%) | 53.6–59.2% | 1189 / 0 / 0 | 671/1189 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 641/1189 (53.9%) | 51.1–56.7% | 1024 / 165 / 0 | 671/1189 | 218 / 248 |
| Total · certified | Original score with market fallback | 93/189 (49.2%) | 42.2–56.3% | 40 / 149 / 0 | 99/189 | 9 / 15 |
| Total · certified | Earlier-game score model | 108/189 (57.1%) | 50.0–64.0% | 189 / 0 / 0 | 99/189 | 49 / 40 |
| Total · certified | Shorter Kalshi payout | 99/189 (52.4%) | 45.3–59.4% | 189 / 0 / 0 | 99/189 | 0 / 0 |
| Total · certified | Score and market hybrid | 102/189 (54.0%) | 46.9–60.9% | 146 / 43 / 0 | 99/189 | 34 / 31 |
| Total · best observed | Original score with market fallback | 664/1206 (55.1%) | 52.2–57.8% | 153 / 1053 / 0 | 680/1206 | 29 / 45 |
| Total · best observed | Earlier-game score model | 648/1206 (53.7%) | 50.9–56.5% | 1206 / 0 / 0 | 680/1206 | 236 / 268 |
| Total · best observed | Shorter Kalshi payout | 680/1206 (56.4%) | 53.6–59.2% | 1206 / 0 / 0 | 680/1206 | 0 / 0 |
| Total · best observed | Score and market hybrid | 653/1206 (54.1%) | 51.3–56.9% | 965 / 241 / 0 | 680/1206 | 179 / 206 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 49/88 (55.7%) | 45.3–65.6% | 88 / 0 / 110 | 48/88 | 0.257682 |
| Spread · certified | Saved distribution with market fallback | 101/198 (51.0%) | 44.1–57.9% | 88 / 110 / 0 | 100/198 | 0.257682 |
| Spread · best observed | Saved distribution | 87/149 (58.4%) | 50.4–66.0% | 149 / 0 / 1040 | 84/149 | 0.255441 |
| Spread · best observed | Saved distribution with market fallback | 674/1189 (56.7%) | 53.9–59.5% | 149 / 1040 / 0 | 671/1189 | 0.255441 |
| Total · certified | Saved distribution | 17/39 (43.6%) | 29.3–59.0% | 39 / 0 / 150 | 22/39 | 0.359986 |
| Total · certified | Saved distribution with market fallback | 94/189 (49.7%) | 42.7–56.8% | 39 / 150 / 0 | 99/189 | 0.359986 |
| Total · best observed | Saved distribution | 64/150 (42.7%) | 35.0–50.7% | 150 / 0 / 1056 | 78/150 | 0.356662 |
| Total · best observed | Saved distribution with market fallback | 666/1206 (55.2%) | 52.4–58.0% | 150 / 1056 / 0 | 680/1206 | 0.356662 |

## Pacific game boards

Next scheduled T−15 is Tue Dec 8, 2:45 PM Pacific for Bucknell at UMBC.

[12-07 (20)](board-2026-12-07.md) · [12-08 (56)](board-2026-12-08.md) · [12-09 (53)](board-2026-12-09.md) · [12-10 (20)](board-2026-12-10.md) · [12-11 (17)](board-2026-12-11.md) · [12-12 (101)](board-2026-12-12.md) · [12-13 (38)](board-2026-12-13.md) · [12-14 (14)](board-2026-12-14.md)

[Eight-day board and original issue clocks](week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Native contract examples](target_examples.json) · [Historical validation](../historical.md) · [Both competitions](../README.md)
