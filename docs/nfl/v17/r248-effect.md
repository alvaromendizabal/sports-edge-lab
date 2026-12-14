# R248 · What changed when each feature group was added?

Each pair used the same family, estimator configuration, target style, age weighting, prediction rule and validation questions. The two models differed by a single group. The comparison measures the shift in equally weighted 2024 and 2025 accuracy in percentage points. Positive means higher accuracy when that group was included.

| Group | Spread mean | Total mean | Spread improved | Total improved |
|---|---:|---:|---:|---:|
| Dispersion | +0.058 | +0.051 | 49.9% | 47.3% |
| Lagged form | +0.071 | -0.034 | 49.9% | 43.9% |
| Weekly market | +0.068 | -0.029 | 50.3% | 44.4% |
| Opponents | -0.010 | +0.098 | 49.2% | 48.3% |
| Prior | -0.116 | -0.149 | 46.1% | 41.1% |
| Scoring | +0.312 | +0.224 | 55.9% | 51.8% |
| Short window | +0.427 | +0.320 | 58.8% | 55.0% |
| Strength | -0.083 | -0.076 | 47.1% | 43.1% |
| Trends | -0.148 | -0.157 | 45.2% | 41.4% |
| Venue | +0.040 | +0.001 | 49.9% | 45.1% |

Each group and market had 523,264 comparisons, from 511 nonempty starting subsets, 16 configurations, eight families and eight policies. The 15,697,920 comparisons include all three markets. Most comparisons use the same games, so the count is a measure of search coverage. Each effect is conditional on the other inputs and chosen model. Care is especially important for the market group because a residual target already uses a market level.

The [underlying counts](r248-effect.csv) split by family, policy and target. Slice totals overlap. Reversing a binary decision naturally offsets some of its unreversed counterpart’s effect. A small mean effect does not rule out useful interactions. Every decision here was made on weekly lines. The ten cutoff replays are reported separately.
