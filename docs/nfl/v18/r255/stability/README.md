# NFL R254 · How stable was the lead over the market?

The first-ranked spread picks beat the market at six of ten cutoffs in the exposed replay. The totals picks did so once. Across the ten cutoffs the replay intervals include zero for both markets. These results do not establish a repeatable edge. No picks or rankings changed.

| First displayed selection | Mean difference in percentage points | Paired 95% interval | Cutoffs ahead |
| --- | ---: | ---: | ---: |
| 2025 validation · spread | +6.69 | +1.83 to +11.84 | 10/10 |
| 2026 exposed replay · spread | +0.43 | −4.76 to +5.66 | 6/10 |
| 2025 validation · total | +11.29 | +5.52 to +17.28 | 10/10 |
| 2026 exposed replay · total | −5.27 | −11.36 to +2.09 | 1/10 |

At 15 minutes the frozen spread leader had 109/207 against 103/207 for the market in replay. Its paired difference was +2.90 points, with an interval of −5.83 to +10.89. The total leader had 106/207 against 109/207, a difference of −1.45 points, with an interval of −12.50 to +9.76. In replay each of the three voting rules beat the market once on spreads and never on totals.

## Tables

[Results by cutoff](uncertainty.csv) covers five selected roles and the popular, equal-family and validation-weighted votes in each market. Each of the 480 rows includes coverage, direct and fallback counts, paired gains and losses, whole-week resampling intervals, a Wilson interval, and the range of the advantage when one observed week is omitted. Ballot proportions have no Brier score. The market supplies the fallback for tied or empty votes. The displayed slot can differ from the original rank because duplicate decisions are skipped.

[Stability across cutoffs](stability.csv) gives each cutoff equal weight. The first slot spans four frozen policy IDs for spread and five for total. This compares the original cutoff-specific selections. It does not create a new fixed model. The common-game columns restrict each market to games graded at every cutoff. Spread and total each have 206 such replay games.

## Checks and limits

The calculation reproduces the signed comparison counts for 117,128 repeated decisions against the published panels using the sealed R254 validation and replay records. Each comparison uses identical games, lines, deadlines and grades. All 150 model identifiers and their correct counts agree with the production picks table. The 2025 schedule has 285 games and the previously reviewed 2026 snapshot has 207. No independent forward grades enter this report.

The paired intervals use 10,000 resamples of NFL weeks with replacement, separately within each season. Each draw keeps the model and market on the same games and applies the same week weights across cutoffs. Averages use the ten resampled percentages. Limits are the 2.5th and 97.5th percentiles. Fractions appear on a 0–1 scale unless marked pp for percentage points. These intervals condition on the displayed selections. They do not correct for searching many candidates or the earlier inspection of the replay.
