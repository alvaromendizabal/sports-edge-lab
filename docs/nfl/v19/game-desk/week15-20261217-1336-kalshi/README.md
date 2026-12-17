# Kalshi · Week 15 training comparison

[Next deadline for all 16 games](NFL-Kalshi-Next-Deadline.csv) · [All 284 open questions](NFL-Kalshi-All-Cutoffs.csv) · [Scores and matched comparisons](NFL-Kalshi-Source-Scores.csv) · [Original Week 15 slate and winners](../week15-20261217-1315-wider/)

**The two training sources agree on 24 of the 32 next-deadline calls.** For San Francisco at the Chargers, both pick the Chargers +9.5 and over 49.5 at the two-hour deadline. Across every open deadline the models disagree on 26 of 142 spreads and 69 of 142 totals.

The venue is Kalshi throughout. DraftKings (DK) and FanDuel (FD) identify the historical training lines. Both models receive the same Kalshi line and both quoted payouts. Quotes were observed December 17, 2026 at 1:08:05 PM Pacific and the comparison was scored at 1:36:29 PM. Lines can change. The two earliest deadlines for San Francisco at the Chargers had passed and received no new picks.

[Compare on the game desk](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=latest&hrank=0&lineup=train-best) · [DraftKings training](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=latest&hrank=0&lineup=train-dk) · [FanDuel training](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=latest&hrank=0&lineup=train-fd)

## Historical leaders by time before kickoff

Each cell shows correct calls out of **208** known Kalshi results. The weekly columns compare 1,204 models per source and deadline with verified Week 15 inputs. The full columns include other complete historical models. Each column reports its own highest count. Kalshi control uses the market’s favored side. All displayed leaders have full coverage without substitutions.

| Market | Time | Weekly DK | Weekly FD | Full DK | Full FD | Kalshi control |
|---|---:|---:|---:|---:|---:|---:|
| Spread | 2d | 127 | 131 | 132 | 131 | 122 |
| Spread | 1d | 134 | 140 | 135 | 140 | 120 |
| Spread | 2h | 127 | 131 | 133 | 140 | 107 |
| Spread | 1h | 128 | 129 | 133 | 137 | 112 |
| Spread | 45m | 129 | 133 | 129 | 133 | 115 |
| Spread | 30m | 127 | 131 | 128 | 131 | 117 |
| Spread | 15m | 132 | 133 | 132 | 133 | 104 |
| Spread | 10m | 131 | 130 | 131 | 130 | 104 |
| Spread | 5m | 132 | 132 | 132 | 132 | 116 |
| Total | 2d | 127 | 125 | 129 | 126 | 116 |
| Total | 1d | 120 | 121 | 123 | 126 | 107 |
| Total | 2h | 127 | 123 | 127 | 126 | 113 |
| Total | 1h | 122 | 123 | 127 | 127 | 112 |
| Total | 45m | 119 | 125 | 127 | 126 | 109 |
| Total | 30m | 118 | 121 | 126 | 130 | 98 |
| Total | 15m | 122 | 119 | 127 | 125 | 110 |
| Total | 10m | 119 | 120 | 124 | 126 | 102 |
| Total | 5m | 122 | 121 | 129 | 132 | 106 |

FD leads the weekly spread comparison at seven deadlines, DK leads at ten minutes, and the five-minute scores tie. FD leads five weekly totals and DK leads four. The highest FD spread scores of 140/208 (67.31%) are six correct calls below 70%. Only the one-day model has verified weekly inputs among those two high scores.

## How much does the training source matter?

Comparing the highest counts lets the winning model change with the training source. A separate check holds the algorithm, settings, features, price inputs, market and deadline fixed. The paired comparison covers 1,204 weekly model pairs at each deadline. Each pair uses the same Kalshi questions in both years.

Averaging across paired weekly models, FD has more correct spread calls at eight of nine deadlines in both 2025 and 2026. DK leads at two hours. The result depends on which models are compared. When one weekly model specification is chosen for each deadline by the combined 2025 score of its two versions, the FD version leads on two of nine 2026 spread comparisons. DK leads on four and three tie. The results give no consistent reason to change the primary source for every deadline.

The [scores file](NFL-Kalshi-Source-Scores.csv) keeps 2025 validation on 285 games separate from 2026 replay on 208 finals. For each source it reports the replay leader, that model’s validation count, and the 2026 performance of its 2025 leader. The matched columns show the same model specification chosen from both sources using 2025 alone, followed by average changes across all matched specifications. Family averages give equal weight to each of the 33 model families. Positive changes in correct calls favor FD. A lower Brier score indicates more accurate probabilities, so negative changes in that column favor FD.

## Limits

The underlying R283 fits used 2020–2024 data. These research rankings use already known 2026 outcomes, breaking ties by 2025 accuracy, then the lower 2025 Brier score and a stable identifier. The separate matched choice uses combined 2025 correct counts, then combined Brier score and a fixed model order. Repeated games across deadlines and related models are dependent.

**These are unsigned research previews with zero verified forward grades.** FanDuel training lies outside the original Kalshi election. These comparisons leave the original weekly choices, winner selections, five-model votes and [season records](../../results/r283/) intact.
