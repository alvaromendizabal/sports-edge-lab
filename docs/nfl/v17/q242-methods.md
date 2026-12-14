# Q242 · NFL feature subsets

The eight model families now each have one direct fit on all 1,023 combinations of the ten feature groups. This qualification adds 1,001 previously untested combinations to the [22 tested in Q241](q241-methods.md). More settings remain open on the new combinations. Weekly locks, Circa, issued picks and public model ranks remain unchanged.

| Coverage | Per family | Eight families |
|---|---:|---:|
| Q241 ordinary checkpoints | 352 | 2,816 |
| Q242 ordinary checkpoints | 1,001 | 8,008 |
| Q242 shuffled controls | 1 | 8 |
| All planned ordinary settings | 16,368 | 130,944 |
| Ordinary settings completed across Q241 and Q242 | 1,353 | 10,824 |
| Ordinary settings still open | 15,015 | 120,120 |

A checkpoint contains five annual fits, each predicting home margin and total points. Q242 finished 40,040 ordinary fits and 40 shuffled-label controls with no failures. The combined qualification covers 8.27% of the ordinary grid. Completing its other 15 configurations on each new subset would take 600,600 additional annual fits. Earlier score and classifier studies have separate counts.

## Training and checks

Feature history starts in 2020. Training for each annual origin from 2022 through 2026 used only earlier rows. There were 246, 499, 752, 1,006 and 1,260 training games respectively. The design masks 2026 outcomes. Each model received the same seeded projection used in Q241. It produced 16 components with bounded values, separate upper and lower tails and neighboring products. Training rows alone determined scaling, clipping and imputation.

Q242 used each family's first registered setting, equal training weights and direct score targets. It tried all previously unseen subsets in a fixed order, then checked voting, averaging, calibration, stacking and family ablations on the first 64 common subsets. Each family also fit one shuffled control on the same eight feature groups, with paired training labels shuffled within season. That control has four decision rules. It cannot measure the selection advantage of searching thousands of ordinary alternatives.

The 2024 and 2025 validation questions use the same archived weekly lines across all candidates. Pushes are excluded. Each input must carry a usable evidence clock. Market-dependent inputs also require all three finite readings, all three presence flags and both finite weekly levels. Only 179 of the 272 current regular-season fixtures have that complete market input. Eligibility at an actual quote also requires the input to precede kickoff and arrive no later than the observation.

## Validation audit

Each family tried 1,001 feature combinations and four decision rules per market. The rules were the model side, its reverse, logistic calibration and isotonic calibration. Calibration used earlier out-of-fold forecasts only. Ranking used equally weighted annual accuracy, mean Brier loss and then a stable model identity. The following figures are selected validation maxima. They do not establish future accuracy or qualify for a live milestone.

### Spread

| Family | 2024 | 2025 | Equal-season accuracy | Shuffled control |
|---|---:|---:|---:|---:|
| TensorFlow | 148/250 | 142/251 | 57.887% | 53.691% |
| Ridge | 145/250 | 145/251 | 57.884% | 51.098% |
| PyTorch | 152/250 | 135/251 | 57.292% | 54.290% |
| RandomForest | 142/250 | 140/251 | 56.288% | 51.097% |
| XGBoost | 147/250 | 134/251 | 56.093% | 50.701% |
| LightGBM | 142/250 | 137/251 | 55.691% | 50.700% |
| ExtraTrees | 136/250 | 143/251 | 55.686% | 50.897% |
| CatBoost | 141/250 | 133/251 | 54.694% | 51.097% |

### Total

| Family | 2024 | 2025 | Equal-season accuracy | Shuffled control |
|---|---:|---:|---:|---:|
| TensorFlow | 146/248 | 150/254 | 58.963% | 52.804% |
| Ridge | 143/248 | 143/254 | 56.980% | 50.010% |
| PyTorch | 139/248 | 147/254 | 56.961% | 54.158% |
| RandomForest | 142/248 | 143/254 | 56.779% | 52.007% |
| ExtraTrees | 145/248 | 139/254 | 56.596% | 51.181% |
| LightGBM | 131/248 | 151/254 | 56.136% | 50.216% |
| XGBoost | 143/248 | 134/254 | 55.209% | 50.178% |
| CatBoost | 136/248 | 132/254 | 53.404% | 50.595% |

The final checks rebuilt the rankings from all 8,016 verified checkpoints. For each selected forecast they reproduced the calibration, feature clocks and pregame eligibility before repricing. Each season contributes once to the average. No new independent record was earned.
