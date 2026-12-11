# NFL · Prior-season validation

December 11, 2026 · [Janus Forecast](https://nfl.janusforecast.com/)

**None of the three leaders reached 70% across the two seasons.** This study compares 30 forecasting policies on the same games within each question. The winner test uses final scores. The spread and total tests use archived weekly lines with no verified venue assignment. These results cannot establish an advantage over any exchange or sportsbook at a V17 cutoff.

| Question | Best observed family | 2024 correct | 2025 correct | Equal-weight accuracy | Prior-season scoring baseline, 2024 and 2025 |
| --- | --- | ---: | ---: | ---: | --- |
| Winner | Market information | 184/254 | 165/253 | 68.83% | 146/254 and 152/253 |
| Spread | Lagged scoring, count model | 133/250 | 136/251 | 53.69% | 123/250 and 122/251 |
| Total | Lagged scoring, count model | 138/248 | 144/254 | 56.17% | 117/248 and 126/254 |

## Which games counted

Each season had 285 games, including the playoffs. The common comparison required pregame inputs. All 13 postseason games lacked a documented weekly history snapshot, and the weekly information cutoff fell at or after kickoff for 18 regular-season games. This left 254 games in each season. One 2025 tie left 253 binary winners. The spread excluded four pushes in 2024 and three in 2025. The total excluded six pushes in 2024 and none in 2025. These exclusions apply only to this historical comparison.

The study used 2020 scores to establish team history. Missing 2020 input timestamps prevented direct use of those games as weekly training examples. Training began in 2021 and ended before each forecast season. Calibration used earlier held-out forecasts. The fits excluded 2026 outcomes. Earlier published aggregate results were already known, so this is retrospective research.

## What held up

The two point-market leaders stayed first as the weight on 2025 increased from 50% to 90%. The winner leader changed to a market-residual tree model at 70% weight on 2025. Delaying weekly inputs by a day dropped 18 eligible winners in 2024 and 19 in 2025. On games still available, the delay cost four correct calls in 2024 and gained eight in 2025.

Across 87 comparisons to prior-season scoring, one additional lagged scoring model cleared the exploratory Holm correction. On totals, it scored 137/248 and 143/254. Its equal-weight gain was 7.38 percentage points, with a paired 95% week-block interval of 4.12 to 10.61 points and adjusted p = 0.016. The highest-accuracy totals model had a larger but less consistent gain and did not clear the correction. The baseline here is a football scoring model.

## Study status

Four workers completed 108 fits across four forecast seasons. The repeat run reused all 108. The review covered scoring form, opponent strength, market effects, feature removal, calibration and blends. The current-season study also recovered gamebook pace and efficiency forecasts, projected-quarterback and team comparisons, and prior score distributions. A separate calculation reproduced all 42,032 directly supported archived model probabilities checked at one hour.

A new possession model still needs timestamped drive observations. Offensive-line continuity, snap-weighted availability, pressure, coverage, explosive plays, game situation, travel, injury updates and wind still need verified publication histories. The next checks should compare those inputs with delayed releases on identical games. The original weekly elections and Circa remain separate. No replay in this study earns independent forward credit.
