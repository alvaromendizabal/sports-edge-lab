# Historical choices within saved NBA model families

Each method was chosen using matched earlier-season NBA contracts. The held results use current-season Kalshi bookmaker prices reported by The Odds API at or before T−15. Each cell gives correct/graded for the earlier choice and for the market on the identical held contracts. Parentheses give direct model calls. Other calls used the shorter-payout market side.

The selection rule maximized historical accuracy, then used probability coverage, Brier score and a stable identifier to resolve ties. Two qualifying seasons receive equal weight. The provider comparisons use the original quote precision and positive size on both outcomes.

| Earlier choice | Winner, 2025–26 | Winner, two prior seasons | Spread, 2025–26 | Total, 2025–26 |
|---|---:|---:|---:|---:|
| Saved point forecast | 217/334 vs 223/334 (334 direct) | 217/334 vs 223/334 (334 direct) | 174/337 vs 181/337 (337 direct) | 162/337 vs 192/337 (337 direct) |
| Saved raw distribution | 216/334 vs 223/334 (334 direct) | 216/334 vs 223/334 (334 direct) | 164/337 vs 181/337 (337 direct) | 160/337 vs 192/337 (337 direct) |
| Saved calibrated distribution | 217/334 vs 223/334 (334 direct) | 217/334 vs 223/334 (334 direct) | 156/337 vs 181/337 (337 direct) | 164/337 vs 192/337 (337 direct) |
| Stored distribution blend | 216/334 vs 223/334 (334 direct) | 216/334 vs 223/334 (334 direct) | 162/337 vs 181/337 (337 direct) | 158/337 vs 192/337 (337 direct) |
| Two-model agreement | 221/334 vs 223/334 (280 direct) | 216/334 vs 223/334 (276 direct) | 175/337 vs 181/337 (220 direct) | 169/337 vs 192/337 (248 direct) |
| Equal-weight model pair | 219/334 vs 223/334 (334 direct) | 215/334 vs 223/334 (334 direct) | 162/337 vs 181/337 (337 direct) | 155/337 vs 192/337 (337 direct) |

The historical spread and total choices in that table used the best-observed population. The 2024–25 archive lacked matched lines for a two-season spread or total choice.

The following comparisons require the held provider ticker to equal the independently proven native selection. The displayed price and shorter-payout side still come from the earlier provider snapshot.

| Earlier choice on 2025–26 proven contracts | Identical spread | Identical total |
|---|---:|---:|
| Saved point forecast | 114/236 vs 135/236 (236 direct) | 60/122 vs 71/122 (122 direct) |
| Saved raw distribution | 117/236 vs 135/236 (236 direct) | 61/122 vs 71/122 (122 direct) |
| Saved calibrated distribution | 107/236 vs 135/236 (236 direct) | 60/122 vs 71/122 (122 direct) |
| Stored distribution blend | 117/236 vs 135/236 (236 direct) | 62/122 vs 71/122 (122 direct) |
| Two-model agreement | 120/236 vs 135/236 (139 direct) | 58/122 vs 71/122 (104 direct) |
| Equal-weight model pair | 114/236 vs 135/236 (236 direct) | 66/122 vs 71/122 (122 direct) |

### Calibration on the same held forecasts

For the raw-distribution nominee selected using 2025–26, both versions below used the same fitted model and fixture input. Only games with a direct archived probability in both versions enter these counts.

| Market | Raw | Calibrated | Matched market | Raw only / calibrated only |
|---|---:|---:|---:|---:|
| Spread | 164/337 | 164/337 | 181/337 | 14 / 14 |
| Total | 160/337 | 157/337 | 192/337 | 5 / 2 |
| Winner | 216/334 | 217/334 | 223/334 | 4 / 5 |

### Matched feature additions

Three archived pairs share estimator options, ordered training and calibration games, and validation folds. The comparison below uses the raw distribution from both fits on identical held provider contracts.

| Market | Estimator | Columns added | Original | Added features | Matched market |
|---|---|---:|---:|---:|---:|
| Spread | extra trees | 2 | 167/337 | 164/337 | 181/337 |
| Total | hist gradient boosting | 242 | 163/337 | 168/337 | 192/337 |
| Total | ridge | 242 | 160/337 | 149/337 | 192/337 |
| Winner | extra trees | 2 | 217/334 | 216/334 | 223/334 |

These comparisons reuse archived predictions. Historical training used native market targets and the price source changed for the held tests. Earlier research had already examined this season. No new base model was fitted or promoted.
