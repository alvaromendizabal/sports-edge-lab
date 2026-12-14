# R247 · What changed when each feature group was added?

Each pair used the same family, estimator configuration, target style, age weighting, prediction rule and validation questions. The two models differed by a single group. The comparison measures the shift in equally weighted 2024 and 2025 accuracy in percentage points. Positive means higher accuracy when that group was included.

| Group | Spread mean | Total mean | Spread improved | Total improved |
|---|---:|---:|---:|---:|
| Dispersion | -0.122 | -0.035 | 46.7% | 46.7% |
| Lagged form | -0.026 | -0.315 | 48.8% | 40.3% |
| Weekly market | -0.279 | +0.132 | 43.6% | 50.9% |
| Opponents | +0.080 | +0.439 | 51.7% | 57.1% |
| Prior | +0.096 | -0.176 | 51.5% | 43.4% |
| Scoring | +0.175 | +0.304 | 52.9% | 54.9% |
| Short window | +0.400 | +0.028 | 58.3% | 48.9% |
| Strength | -0.241 | +0.114 | 44.6% | 50.3% |
| Trends | +0.170 | -0.207 | 53.6% | 42.9% |
| Venue | +0.147 | +0.360 | 52.9% | 55.5% |

Each group and market had 523,264 comparisons, from 511 nonempty starting subsets, 16 configurations, eight families and eight policies. The 15,697,920 comparisons include all three markets. Most comparisons use the same games, so the count is a measure of search coverage. Each effect is conditional on the other inputs and chosen model. Care is especially important for the market group because a residual target already uses a market level.

The [underlying counts](r247-effect.csv) split by family, policy and target. Slice totals overlap. Reversing a binary decision naturally offsets some of its unreversed counterpart’s effect. A small mean effect does not rule out useful interactions. Every decision here was made on weekly lines. The ten cutoff replays are reported separately.
