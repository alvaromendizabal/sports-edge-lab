# What the historical prices added

Only 2024–25 supplied qualified historical training pairs for this supplementary study. Across 2020–21 through 2023–24, 5,133 prior games had no qualifying price rows in these archives. DraftKings supplied paired winners, spreads and totals at seven deadlines. Kalshi supplied only native home-win contracts, at four deadlines. There were no prior Kalshi spreads or totals eligible for this price study. FanDuel and Polymarket US had no matched training cohort here. Those gaps prevent the complete three-fold price experiment. This transfer receives no model rank.

## Both payouts added to the actual line

Mean change in percentage points on 2025–26 DraftKings questions. Each row compares 56 matched specifications of the same 28 algorithms on identical questions. The 95% intervals come from 1,999 resamples of slate dates. They do not adjust for searching many panels.

| Clock | Market | Games per specification | Change | Interval |
| --- | --- | ---: | ---: | ---: |
| 1 hour | Spread | 964 | −0.187 | −0.397 to +0.018 |
| 1 hour | Total | 964 | +0.019 | −0.176 to +0.218 |
| 15 minutes | Spread | 976 | −0.201 | −0.394 to −0.003 |
| 15 minutes | Total | 976 | −0.086 | −0.302 to +0.115 |
| 5 minutes | Spread | 1,048 | +0.077 | −0.153 to +0.320 |
| 5 minutes | Total | 1,048 | +0.063 | −0.202 to +0.318 |

The five-minute changes were small relative to uncertainty. No spread or total specification beat the market after Holm correction. The 1,211 corrected differences against the market were all losses on winner panels.

## What the checks mean

The free arm learned scores from earlier team, schedule and matchup inputs alone. Line added the home handicap or combined-points threshold. Paired added both opposing gross payouts. Market-only removed the basketball variables. Implied added price-derived information and snapshot age. Movement required an earlier observation and tracked missingness. Same-line price changes used the same source and settlement terms. Interaction combined market and basketball variables. Direct used binary cover or Over labels where supported. Each straight winner retained its named home-win predicate. Thin opening histories prevent a full menu depth and volatility comparison.

There were 5,922 registered specifications on 25 panels. Of those, 5,912 succeeded. At 15, 10 and 5 minutes, six quadratic discriminant settings could not estimate a full-rank covariance from the small native winner sample. Four Theil–Sen spread settings hit the spatial median iteration limit on DraftKings. No substitute forecasts filled these entries. All ten failures remain in the ledger.

- [Coverage](support.csv) gives actual pair counts, direct calls, pushes and gaps at the supported clocks. The broader coverage archive includes all clocks and venues.
- [Model comparisons](validation.csv.gz) gives correct and graded counts, Wilson intervals and paired results against the shorter payout. These are binary point decisions. Comparable calibrated probabilities are unavailable for this one-season transfer.
- [Paired changes](paired-changes.csv.gz) retains 5,295 same-method contrasts. [Mean changes](mean-changes.csv) reports the mean over corresponding specifications. A positive value favors the added input.
- [Failures](failed.csv) and [counts](counts.json) reconcile the attempts. The two-sided exact tests use Holm adjustments separately for comparisons with the market and comparisons between model arms. Repeated clocks and algorithms do not supply independent games.
