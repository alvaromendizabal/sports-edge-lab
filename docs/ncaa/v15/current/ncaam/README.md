# NCAA Division I men · 2026–27 validation

Schedule and results through December 7, 2026 at 11:49 AM Pacific. The refreshed ledger contains **6,086 announced fixtures** and **1,995 completed games**. The historical validation below uses the verified 11:49 a.m. owner return. Unassigned postseason matchups enter the ledger when announced.

## Saved forecasts at the V15 line

The score forecast existed before the cutoff. The spread and total sides below are retrospective repricings on the frozen contract. The control takes the shorter payout on that same contract and selects native NO on a tie. A certified row also counts in best observed.

| Market | Finals with target | Settled & verified | Finals without grade | Saved correct/graded | 95% Wilson interval | Matched correct, model vs Kalshi / n | Model-only / Kalshi-only | More correct for 70% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winner | 1377 | 1376 | 619 | 95/137 (69.3%) | 61.2–76.4% | 71 vs 77 / 106 | 6 / 12 | 1 |
| Spread · certified | 182 | 182 | 1813 | 50/89 (56.2%) | 45.8–66.0% | 50 vs 49 / 89 | 18 / 17 | 13 |
| Spread · best observed | 1068 | 1068 | 927 | 78/134 (58.2%) | 49.7–66.2% | 78 vs 75 / 134 | 27 / 24 | 16 |
| Total · certified | 179 | 179 | 1816 | 16/39 (41.0%) | 27.1–56.6% | 16 vs 23 / 39 | 8 / 15 | 12 |
| Total · best observed | 1093 | 1093 | 902 | 56/135 (41.5%) | 33.5–49.9% | 56 vs 71 / 135 | 24 / 39 | 39 |

## Validation with broader coverage

All rows below use the same selected contract for that game. The nine registered policies use a pregame forecast, an expanding history of earlier games whose final scores were already available, a market rule, or a registered combination. Current-season policy comparisons are selection-exposed. Intervals are unadjusted for policy search and repeated teams.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Model-only / control-only |
| --- | --- | --- | --- | --- | --- | --- |
| Winner | Original score with market fallback | 547/772 (70.9%) | 67.6–74.0% | 137 / 635 / 604 | 529/741 | 6 / 12 |
| Winner | Earlier-game score model | 813/1126 (72.2%) | 69.5–74.7% | 1126 / 0 / 250 | 529/741 | 59 / 89 |
| Winner | Shorter Kalshi payout | 529/741 (71.4%) | 68.0–74.5% | 741 / 0 / 635 | 529/741 | 0 / 0 |
| Winner | Score and market hybrid | 813/1126 (72.2%) | 69.5–74.7% | 1126 / 0 / 250 | 529/741 | 59 / 89 |
| Spread · certified | Original score with market fallback | 95/182 (52.2%) | 45.0–59.3% | 89 / 93 / 0 | 94/182 | 18 / 17 |
| Spread · certified | Earlier-game score model | 95/182 (52.2%) | 45.0–59.3% | 182 / 0 / 0 | 94/182 | 43 / 42 |
| Spread · certified | Shorter Kalshi payout | 94/182 (51.6%) | 44.4–58.8% | 182 / 0 / 0 | 94/182 | 0 / 0 |
| Spread · certified | Score and market hybrid | 95/182 (52.2%) | 45.0–59.3% | 146 / 36 / 0 | 94/182 | 37 / 36 |
| Spread · best observed | Original score with market fallback | 598/1068 (56.0%) | 53.0–58.9% | 134 / 934 / 0 | 595/1068 | 27 / 24 |
| Spread · best observed | Earlier-game score model | 559/1068 (52.3%) | 49.3–55.3% | 1068 / 0 / 0 | 595/1068 | 224 / 260 |
| Spread · best observed | Shorter Kalshi payout | 595/1068 (55.7%) | 52.7–58.7% | 1068 / 0 / 0 | 595/1068 | 0 / 0 |
| Spread · best observed | Score and market hybrid | 574/1068 (53.7%) | 50.7–56.7% | 922 / 146 / 0 | 595/1068 | 198 / 219 |
| Total · certified | Original score with market fallback | 85/179 (47.5%) | 40.3–54.8% | 39 / 140 / 0 | 92/179 | 8 / 15 |
| Total · certified | Earlier-game score model | 101/179 (56.4%) | 49.1–63.5% | 179 / 0 / 0 | 92/179 | 47 / 38 |
| Total · certified | Shorter Kalshi payout | 92/179 (51.4%) | 44.1–58.6% | 179 / 0 / 0 | 92/179 | 0 / 0 |
| Total · certified | Score and market hybrid | 95/179 (53.1%) | 45.8–60.2% | 138 / 41 / 0 | 92/179 | 33 / 30 |
| Total · best observed | Original score with market fallback | 596/1093 (54.5%) | 51.6–57.5% | 135 / 958 / 0 | 611/1093 | 24 / 39 |
| Total · best observed | Earlier-game score model | 591/1093 (54.1%) | 51.1–57.0% | 1093 / 0 / 0 | 611/1093 | 215 / 235 |
| Total · best observed | Shorter Kalshi payout | 611/1093 (55.9%) | 52.9–58.8% | 1093 / 0 / 0 | 611/1093 | 0 / 0 |
| Total · best observed | Score and market hybrid | 592/1093 (54.2%) | 51.2–57.1% | 871 / 222 / 0 | 611/1093 | 160 / 179 |

[All policy scores and fixed-denominator goals](validation.csv) · [Matched three-market and common-row comparisons](matched.csv) · [Every policy decision](validation_rows.csv.gz) · [Coverage and missing reasons](coverage.json)

## Recovered pregame scoring distributions

The two additional comparisons retain each league’s fitted residual distribution, original integer rounding and mixture weights. The score-model training and uncertainty calibration ended in spring 2026. Brier scores cover direct predictions with a verified probability.

| Market | Policy | Correct/graded | 95% interval | Direct / fallback / missing | Matched control | Direct Brier |
| --- | --- | --- | --- | --- | --- | --- |
| Spread · certified | Saved distribution | 49/87 (56.3%) | 45.9–66.3% | 87 / 0 / 95 | 47/87 | 0.2549 |
| Spread · certified | Saved distribution with market fallback | 96/182 (52.7%) | 45.5–59.9% | 87 / 95 / 0 | 94/182 | 0.2549 |
| Spread · best observed | Saved distribution | 77/131 (58.8%) | 50.2–66.8% | 131 / 0 / 937 | 73/131 | 0.253293 |
| Spread · best observed | Saved distribution with market fallback | 599/1068 (56.1%) | 53.1–59.0% | 131 / 937 / 0 | 595/1068 | 0.253293 |
| Total · certified | Saved distribution | 16/38 (42.1%) | 27.9–57.8% | 38 / 0 / 141 | 22/38 | 0.367296 |
| Total · certified | Saved distribution with market fallback | 86/179 (48.0%) | 40.8–55.3% | 38 / 141 / 0 | 92/179 | 0.367296 |
| Total · best observed | Saved distribution | 55/132 (41.7%) | 33.6–50.2% | 132 / 0 / 961 | 68/132 | 0.359245 |
| Total · best observed | Saved distribution with market fallback | 598/1093 (54.7%) | 51.7–57.6% | 132 / 961 / 0 | 611/1093 | 0.359245 |

## Pacific game boards

Updated 2026-12-07T20:21:41Z. The season ledger now contains 6,086 fixtures after the addition of Northwest Indian at Idaho on December 18. All 1,995 final scores remain in the recovered season ledger. The December 7–14 board contains 318 fixtures. Open native prices were matched to 102 winner picks, 21 spread picks and 21 total picks. Winner forecasts without an open native quote retain a named market gap. The CSV records each source and decision clock. Spread and total probabilities on the displayed policy use the owner's prequential score-error scale. The official Division I slate restored Baptist U. (FL) at Jacksonville to upcoming status. Frozen-distribution probabilities appear alongside the displayed score policy where available.

[12-07](board-2026-12-07.md) · [12-08](board-2026-12-08.md) · [12-09](board-2026-12-09.md) · [12-10](board-2026-12-10.md) · [12-11](board-2026-12-11.md) · [12-12](board-2026-12-12.md) · [12-13](board-2026-12-13.md) · [12-14](board-2026-12-14.md)

[December 7–14 board](week.csv) · [Following Monday–Sunday, December 14–20](following-week.csv) · [Full fixture ledger](fixtures.csv.gz) · [Open-market receipt](pregame-receipt.json)
