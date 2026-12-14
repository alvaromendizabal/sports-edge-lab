# R246 · What changed when each feature group was added?

Each pair used the same family, estimator configuration, target style, age weighting, prediction rule and validation questions. The two models differed by a single group. The comparison measures the shift in equally weighted 2024 and 2025 accuracy in percentage points. Positive means higher accuracy when that group was included.

| Group | Spread mean | Total mean | Spread improved | Total improved |
|---|---:|---:|---:|---:|
| Dispersion | -0.023 | -0.249 | 48.6% | 44.1% |
| Lagged form | -0.030 | -0.224 | 48.2% | 43.1% |
| Weekly market | -0.220 | +0.036 | 44.1% | 49.4% |
| Opponents | -0.137 | +0.240 | 45.7% | 54.6% |
| Prior | -0.140 | +0.012 | 45.5% | 48.0% |
| Scoring | +0.241 | +0.310 | 55.0% | 55.8% |
| Short window | +0.278 | +0.351 | 56.0% | 57.5% |
| Strength | +0.063 | +0.429 | 51.2% | 57.9% |
| Trends | -0.076 | +0.083 | 47.7% | 50.2% |
| Venue | +0.067 | +0.235 | 51.0% | 54.1% |

Each group and market had 523,264 comparisons, from 511 nonempty starting subsets, 16 configurations, eight families and eight policies. The 15,697,920 comparisons include all three markets. Most comparisons use the same games, so the count is a measure of search coverage. Each effect is conditional on the other inputs and chosen model. Care is especially important for the market group because a residual target already uses a market level.

The [underlying counts](r246-effect.csv) split by family, policy and target. Slice totals overlap. Reversing a binary decision naturally offsets some of its unreversed counterpart’s effect. A small mean effect does not rule out useful interactions. Every decision here was made on weekly lines. The ten cutoff replays are reported separately.
