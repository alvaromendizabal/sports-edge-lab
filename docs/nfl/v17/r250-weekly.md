# NFL R250 · What changed on weekly validation?

The totals leader improved by 1.23 percentage points. The spread leader slipped by 0.39 points. None of the calibration changes cleared its adjusted test. The weekly results below compare 2024 and 2025 using equal annual weights. Model selection used these seasons. The 2026 replay and issued grades are separate.

[Full results](r250-weekly.json) · [Transfer tests](r250-weekly-transfer.csv) · [Chronological blends](r250-weekly-blends.csv) · [Paired counts](r250-weekly-pairs.csv) · [Feature tests](r250-weekly-effects.csv)

| Market | R249 leader | R249 | R250 leader | R250 | Change in points |
|---|---:|---:|---:|---:|---:|
| Spread | TensorFlow | 59.27% | PyTorch | 58.89% | -0.39 |
| Total | RandomForest | 59.55% | ExtraTrees | 60.78% | +1.23 |

## Did ideas from the other sports transfer?

Two NFL tests adapted earlier work in NBA spreads and NCAA men’s totals. Each used eight families under two fixed settings. The fit used only earlier seasons. The 2024 calculation learned from 2022 and 2023. The 2025 calculation added 2024. The spread placebo shuffled earlier outcomes within weeks. The totals audit tested the reverse direction and rejected histories that included the held year.

| Market | Rule | Mean change in points | Brier change | Improved | Improved both years | Confirmed gains |
|---|---:|---:|---:|---:|---:|---:|
| Spread | logistic | +0.25 | -0.00528 | 9/16 | 3 | 0 |
| Spread | permuted | +0.09 | -0.00544 | 9/16 | 4 | 0 |
| Total | residual | -3.62 | +0.00624 | 2/16 | 1 | 0 |
| Total | inverse | -2.89 | +0.00414 | 0/16 | 0 | 0 |

Lower Brier is better. The spread placebo also improved in nine of sixteen settings. Lower Brier alone cannot establish a gain from calibration. For totals, most residual corrections reduced accuracy. None of the positive changes survived the correction across 64 tests using 10,000 week-block sign permutations. The CSV includes 95% week-bootstrap intervals and both annual records. The sixteen settings see the same games.

### Earlier weights on a later year

For this separate diagnostic, use all eight families in each fixed test. Weight only by positive performance above chance in 2024 after adding 50 wins and 50 losses. Apply those weights once to 2025. Ties take the negative side. The baseline uses its own 2024 weights. Neither test improved either setting in this comparison.

| Market | Inputs | Rule | Correct | Raw correct | Gained | Lost |
|---|---:|---:|---:|---:|---:|---:|
| Spread | All groups | logistic | 124/251 | 133/251 | 42 | 51 |
| Spread | No market group | logistic | 126/251 | 129/251 | 27 | 30 |
| Total | All groups | residual | 130/254 | 141/254 | 68 | 79 |
| Total | No market group | residual | 131/254 | 136/254 | 22 | 27 |

## Individual representatives and model combinations

Family representatives were chosen independently within each round. R249 and R250 in each row refer to the same family and can represent different models. The inputs column counts feature clocks eligible on the 207 recovered Kalshi questions at one hour for spreads and five minutes for totals. It gives input coverage only. It cannot establish a timely calculation or signed pick.

### Spread

| Family | 2024 | 2025 | R249 | R250 | Change in points | Brier | Inputs |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyTorch | 151/250 | 144/251 | 57.89% | 58.89% | +1.00 | 0.2493 | 179/207 |
| TensorFlow | 138/250 | 156/251 | 59.27% | 58.68% | -0.60 | 0.2476 | 179/207 |
| CatBoost | 147/250 | 145/251 | 56.29% | 58.28% | +1.99 | 0.2542 | 179/207 |
| RandomForest | 144/250 | 146/251 | 57.48% | 57.88% | +0.40 | 0.2486 | 179/207 |
| LightGBM | 146/250 | 143/251 | 57.89% | 57.69% | -0.20 | 0.2479 | 179/207 |
| XGBoost | 140/250 | 149/251 | 57.09% | 57.68% | +0.60 | 0.2466 | 179/207 |
| Ridge | 143/250 | 144/251 | 56.49% | 57.29% | +0.80 | 0.2480 | 179/207 |
| ExtraTrees | 149/250 | 136/251 | 57.09% | 56.89% | -0.20 | 0.2475 | 179/207 |

| Voting diagnostic | 2024 | 2025 | R249 | R250 | Change in points |
|---|---:|---:|---:|---:|---:|
| Equal families | 160/250 | 148/251 | 64.28% | 61.48% | -2.79 |
| Equal blocs | 153/250 | 148/251 | 61.08% | 60.08% | -1.00 |
| Restricted representatives | 134/250 | 139/251 | 54.89% | 54.49% | -0.40 |

The short-window group produced the largest average improvement of +0.249 points. The smallest average change came from dispersion at -0.178 points. Each comparison holds the rest of the model configuration fixed, with 523,264 matched comparisons per group.

### Total

| Family | 2024 | 2025 | R249 | R250 | Change in points | Brier | Inputs |
|---|---:|---:|---:|---:|---:|---:|---:|
| ExtraTrees | 156/248 | 149/254 | 58.58% | 60.78% | +2.20 | 0.2482 | 179/207 |
| RandomForest | 152/248 | 150/254 | 59.55% | 60.17% | +0.62 | 0.2473 | 179/207 |
| LightGBM | 147/248 | 155/254 | 57.77% | 60.15% | +2.38 | 0.2466 | 179/207 |
| XGBoost | 151/248 | 150/254 | 58.99% | 59.97% | +0.98 | 0.2476 | 179/207 |
| TensorFlow | 147/248 | 152/254 | 58.98% | 59.56% | +0.58 | 0.2453 | 179/207 |
| CatBoost | 144/248 | 153/254 | 58.55% | 59.15% | +0.60 | 0.2488 | 179/207 |
| PyTorch | 149/248 | 145/254 | 58.61% | 58.58% | -0.02 | 0.2474 | 179/207 |
| Ridge | 150/248 | 141/254 | 57.18% | 58.00% | +0.82 | 0.2478 | 179/207 |

| Voting diagnostic | 2024 | 2025 | R249 | R250 | Change in points |
|---|---:|---:|---:|---:|---:|
| Equal families | 163/248 | 162/254 | 62.58% | 64.75% | +2.17 |
| Equal blocs | 159/248 | 159/254 | 62.20% | 63.36% | +1.15 |
| Restricted representatives | 135/248 | 138/254 | 54.38% | 54.38% | +0.00 |

The short-window group produced the largest average improvement of +0.195 points. The smallest average change came from prior at -0.159 points. Each comparison holds the rest of the model configuration fixed, with 523,264 matched comparisons per group.

The equal-family rule gives each representative a ballot. The bloc rule gives a vote to each of the linear, forest, neural and boosting groups, with tied groups abstaining. The restricted rule removes the weekly market group and market-residual target. Final ties take the negative side. All these diagnostics reuse representatives selected on the same two years, so apparent gains can reflect selection. They are separate from the full delegate election and its established tie rules.

## Completeness and limits

R250 verified 656,000 annual fits across 131,200 batches, including 256 shuffled batches. It completed 9,364 supplemental groups and 15,697,920 matched feature comparisons. The production receipt records 352 blend settings. Their full scores were outside this weekly extract. The new blend diagnostics here were calculated separately. This audit adds zero signed grades.

A separate [R249 regrade](r249-six.md) checked all 207 scheduled IDs in each of 580 panels. It confirmed 79,081 graded rows and 40,979 exclusions, with all 207 graded in 101 panels. All five published historical ranks beat the six tested challengers on the two broader original samples. Those ranks had already seen 2026 outcomes. Do not combine these repeated panels into one season percentage.
