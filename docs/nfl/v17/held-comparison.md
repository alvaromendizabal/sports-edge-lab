# NFL · Held-out results for 2024 and 2025

**No question reached 70% with equal weight on each season.** The comparison uses 65 policies on the same games within each question and season. Final scores determine the winning team. Spreads and totals use archived weekly lines with no verified venue assignment. This study cannot establish an advantage at any specific book or decision time.

[Download every policy and all five weighting schemes](held-comparison.csv)

| Question | Best observed method | 2024 correct | 2025 correct | Equal weights | Gain vs baseline, points | Paired 95% interval, points |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Winner | Market information | 184/254 | 165/253 | 68.83% | +10.05 | +4.87 to +15.29 |
| Spread | Lagged count model | 133/250 | 136/251 | 53.69% | +4.79 | -0.18 to +9.84 |
| Total | Lagged count model | 138/248 | 144/254 | 56.17% | +7.78 | +3.71 to +11.90 |

The fixed baseline uses prior-season scoring. Its 2024 and 2025 records were 146/254 and 152/253 for winner, 123/250 and 122/251 for spread, 117/248 and 126/254 for total.

## What the added models changed

The 65 policies include the original 30, 12 additional score regressors, two new blends and 21 direct classifiers. The earlier methods still lead all three equal-weight comparisons.

| Question | Best added regressor | Rank | Accuracy | Best classifier | Rank | Accuracy |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Winner | ExtraTreesRegressor | 17 | 64.50% | CatBoost | 18 | 64.49% |
| Spread | BayesianRidge | 11 | 51.70% | XGBoost | 8 | 52.29% |
| Total | BayesianRidge | 3 | 55.55% | GaussianNB | 8 | 53.98% |

## Five additional classifiers

Each cell gives the rank among all 65 policies and the equal-weight accuracy. The 16 other classifiers use scikit-learn.

| Engine | Winner | Spread | Total |
| --- | ---: | ---: | ---: |
| XGBoost | 26 · 63.51% | 8 · 52.29% | 40 · 50.77% |
| LightGBM | 47 · 61.34% | 31 · 49.70% | 52 · 49.37% |
| CatBoost | 18 · 64.49% | 63 · 48.10% | 57 · 49.18% |
| PyTorch | 61 · 57.59% | 9 · 51.70% | 53 · 49.20% |
| TensorFlow | 62 · 57.59% | 10 · 51.70% | 54 · 49.20% |

The 65 methods produced 63 distinct sets of winner calls, 63 for spread and 63 for total across both seasons. PyTorch and TensorFlow chose the same sides for all three questions. Their probabilities can still differ.

## Sensitivity to season weights

Each column gives the relative weights for 2024 and 2025. The CSV includes all ranks, annual counts, Brier scores and paired differences.

| Question | 50/50 | 40/60 | 30/70 | 20/80 | 10/90 |
| --- | --- | --- | --- | --- | --- |
| Winner | Market information | Market information | Market residual trees | Market residual trees | Market residual trees |
| Spread | Lagged count model | Lagged count model | Lagged count model | Lagged count model | XGBoost |
| Total | Lagged count model | Lagged count model | Lagged count model | BayesianRidge | KNeighborsClassifier |

## Graded games and exclusions

Each season included 285 scheduled games. All 13 postseason games lacked weekly history snapshots. The weekly cutoff was at or after kickoff for 18 regular-season games. The common set then excluded ties, pushes and any game without forecasts from every policy.

| Season | Question | Graded | Excluded | Ties or pushes | Other exclusions after the 31 timing gaps |
| --- | --- | ---: | ---: | ---: | ---: |
| 2024 | Winner | 254 | 31 | 0 | 0 |
| 2024 | Spread | 250 | 35 | 4 | 0 |
| 2024 | Total | 248 | 37 | 6 | 0 |
| 2025 | Winner | 253 | 32 | 1 | 0 |
| 2025 | Spread | 251 | 34 | 3 | 0 |
| 2025 | Total | 254 | 31 | 0 | 0 |

## How to interpret the ranks

Each forecast season used models fitted only on earlier seasons. The comparison omits the delayed-input diagnostic. Probabilities above one half select the home side or over. Exactly one half selects the away side or under. Rank follows weighted annual accuracy, then lower weighted Brier score, then a stable method order. The ranking uses unrounded scores.

The intervals use 25,000 paired resamples of whole weeks within each season. The two-sided tests flip the sign of each weekly difference from the fixed baseline, assuming symmetric independent week effects. Holm correction covers the 192 equal-weight comparisons with that baseline.

Only **Lagged scoring** for the total question cleared the exploratory 5% threshold. It scored 137/248 in 2024 and 143/254 in 2025. The gain was +7.38 points with a paired interval from +4.12 to +10.70 and adjusted p = 0.0333.

Earlier aggregate results were already known. Model selection and dependence across weeks can overstate apparent gains. These retrospective rankings earn no independent forward credit.
