# Signed forecast recovery, December 7, 2026 Pacific

The shared owner resumed from men's return `20261208T012753647637Z` and women's return `20261208T012802343016Z`. Both return receipts and every archived member passed verification. This update records recovered inputs and the status of comparison work. All counts are per division.

| Audit item | Men | Women |
|---|---:|---:|
| Verified members of the current return | 4,102 | 2,993 |
| Signed historical checkpoint receipts | 5,635 | 1,532 |
| Checkpoints marked completed | 5,426 | 1,441 |
| Checkpoints marked failed | 206 | 91 |
| Checkpoints marked interrupted | 3 | 0 |
| Distinct saved prediction objects checked by SHA-256 | 5,316 | 1,169 |
| 2026–27 saved prediction objects | 2,497 | 990 |
| Base predictions among 2026–27 objects | 1,666 | 918 |
| Calibrations among 2026–27 objects | 831 | 72 |
| Current-season candidate forecast rows across objects | 5,368,606 | 2,045,092 |
| Frozen component/policy/market/coverage comparisons evaluated | 45 | 35 |

All 3,487 current-season objects carry the source label `unqualified_reconstruction`. Forecast row counts include repeated games across candidates. A signed object proves which bytes were committed. Counting a prediction as available before a game also requires a commitment before that game's cutoff, pregame features and labels, a matched fixture and a selected, priced contract. Reconstructed rows alone cannot establish an issued policy's accuracy.

Saved families include linear models, histogram gradient boosting, splines, LightGBM, random forests, Extra Trees, CatBoost, XGBoost and PyTorch in both divisions. Men's files also include TensorFlow. Selection and ablation artifacts cover top-64/128/256 interactions and additions or removals of efficiency, availability, opponent, schedule and score-history inputs. The project recovered point, residual, calibration and blend artifacts. Enumeration does not establish that a method beat a matched control.

The frozen first comparison evaluated individual calibrated components, an equal blend, the frozen weighted mixture and NFL-derived agreement and two-point policies. It reproduced the saved mixture's graded, correct, direct, fallback and control counts. The full archive comparison has a separate preregistration. Its final rankings and coverage require matched game-level grading. New quotes use The Odds API with `bookmakers=kalshi`. A latest provider snapshot at or before a game's cutoff is observed coverage. Exact coverage additionally needs evidence of the executable two-sided price and inventory at the cutoff.

[Component and transfer registration](registration.json) · [Archive comparison registration](archive-registration.json)
