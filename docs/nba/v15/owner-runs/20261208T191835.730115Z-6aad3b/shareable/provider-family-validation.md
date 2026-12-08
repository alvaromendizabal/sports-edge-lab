# Historical choices within saved NBA model families

Each method was chosen using matched earlier-season NBA contracts. The held results use current-season Kalshi bookmaker prices reported by The Odds API at or before T−15. Each cell gives correct/graded for the earlier choice and for the market on the identical held contracts. Parentheses give direct model calls. Other calls used the shorter-payout market side.

The selection rule maximized historical accuracy, then used probability coverage, Brier score and a stable identifier to resolve ties. Two qualifying seasons receive equal weight. The provider comparisons use the original quote precision and positive size on both outcomes.

| Earlier choice | Winner, 2025–26 | Winner, two prior seasons | Spread, 2025–26 | Total, 2025–26 |
|---|---:|---:|---:|---:|
| Saved point forecast | 219/337 vs 225/337 (337 direct) | 218/337 vs 225/337 (337 direct) | 175/340 vs 183/340 (340 direct) | 164/340 vs 194/340 (340 direct) |
| Saved raw distribution | 218/337 vs 225/337 (337 direct) | 217/337 vs 225/337 (337 direct) | 165/340 vs 183/340 (340 direct) | 161/340 vs 194/340 (340 direct) |
| Saved calibrated distribution | 219/337 vs 225/337 (337 direct) | 219/337 vs 225/337 (337 direct) | 158/340 vs 183/340 (340 direct) | 166/340 vs 194/340 (340 direct) |
| Stored distribution blend | 218/337 vs 225/337 (337 direct) | 218/337 vs 225/337 (337 direct) | 163/340 vs 183/340 (340 direct) | 159/340 vs 194/340 (340 direct) |
| Two-model agreement | 223/337 vs 225/337 (282 direct) | 218/337 vs 225/337 (278 direct) | 177/340 vs 183/340 (222 direct) | 171/340 vs 194/340 (250 direct) |
| Equal-weight model pair | 221/337 vs 225/337 (337 direct) | 217/337 vs 225/337 (337 direct) | 164/340 vs 183/340 (340 direct) | 156/340 vs 194/340 (340 direct) |

The historical spread and total choices in that table used the best-observed population. The 2024–25 archive lacked matched lines for a two-season spread or total choice.

The following comparisons require the held provider ticker to equal the independently proven native selection. The displayed price and shorter-payout side still come from the earlier provider snapshot.

| Earlier choice on 2025–26 proven contracts | Identical spread | Identical total |
|---|---:|---:|
| Saved point forecast | 114/237 vs 136/237 (237 direct) | 60/122 vs 71/122 (122 direct) |
| Saved raw distribution | 117/237 vs 136/237 (237 direct) | 61/122 vs 71/122 (122 direct) |
| Saved calibrated distribution | 107/237 vs 136/237 (237 direct) | 60/122 vs 71/122 (122 direct) |
| Stored distribution blend | 117/237 vs 136/237 (237 direct) | 62/122 vs 71/122 (122 direct) |
| Two-model agreement | 120/237 vs 136/237 (140 direct) | 58/122 vs 71/122 (104 direct) |
| Equal-weight model pair | 114/237 vs 136/237 (237 direct) | 66/122 vs 71/122 (122 direct) |

### Calibration on the same held forecasts

For the raw-distribution nominee selected using 2025–26, both versions below used the same fitted model and fixture input. Only games with a direct archived probability in both versions enter these counts.

| Market | Raw | Calibrated | Matched market | Raw only / calibrated only |
|---|---:|---:|---:|---:|
| Spread | 165/340 | 165/340 | 183/340 | 14 / 14 |
| Total | 161/340 | 158/340 | 194/340 | 5 / 2 |
| Winner | 218/337 | 219/337 | 225/337 | 4 / 5 |

### Matched feature additions

Three archived pairs share estimator options, ordered training and calibration games, and validation folds. The comparison below uses the raw distribution from both fits on identical held provider contracts.

| Market | Estimator | Columns added | Original | Added features | Matched market |
|---|---|---:|---:|---:|---:|
| Spread | extra trees | 2 | 168/340 | 165/340 | 183/340 |
| Total | hist gradient boosting | 242 | 164/340 | 169/340 | 194/340 |
| Total | ridge | 242 | 161/340 | 150/340 | 194/340 |
| Winner | extra trees | 2 | 219/337 | 218/337 | 225/337 |

These comparisons reuse archived predictions. Historical training used native market targets and the price source changed for the held tests. Earlier research had already examined this season. No new base model was fitted or promoted.
