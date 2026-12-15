# Availability and replacement production

**No change cleared the multiple-comparison check.** The five-minute Kalshi reconstruction showed a small loss on spreads and a small gain on totals. Each 95% interval included zero. Both models used the same eligible questions and earlier score history.

| Market | Games graded | No status inputs | Full availability | Change in percentage points | 95% slate interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| Spread | 1,085 | 549 | 544 | −0.461 | −2.450 to +1.668 |
| Total | 1,087 | 555 | 563 | +0.736 | −1.012 to +2.505 |

The table shows correct counts, with 5,954 earlier eligible games per fit. At 15 minutes the changes were 0 correct on 1,075 spreads and +2 correct on 1,072 totals. Reports were required to be published by the matched quote time, even if a later update still preceded tip. Every scored question required both teams, supported prior workloads and a complete scenario. Missing reports, missing priors and unresolved identities reduce this cohort below the 1,322 official games.

Pregame scenarios distribute 240 regulation minutes per team. They estimate unavailable scoring, production recovered by replacements and returning teammates, continuity and uncertainty using earlier workloads, efficiency and opponent fit. Team workload also covers creation, rebounding and defense. These estimates rely on reconstructed historical identities and publication times. They cannot certify live receipt, confirmed starting lineups, actual assignments or trades. Unreported depth is a conditional pool. Realized participation never enters these inputs.

The fixed score model trains through 2024–25 and compares each change on 2025–26. It has no market inputs and each pick is repriced against its observed line. The two supplementary DraftKings studies use the same eligible 2024–25 training games with and without the line and both payouts. These are historical diagnostics outside the ensemble election. There is no calibrated probability claim for these binary choices.

- [Eligibility](eligibility.csv) retains unsupported and pending comparisons at the ten cutoffs. At least 32 earlier cases and one eligible validation game were required.
- [Effects](effects.csv) gives the arm and reference in each row. The change is the arm minus the reference. For a removal, a negative change means that removing the feature reduced accuracy. Whole-block and single-group additions use the no-news reference. Delayed reports use their own matched current-news control. The placebo permutes earlier availability within season.
- [Summary](summary.json) reconciles 1,022 comparison records from 492 training executions. Shared score fits can supply both markets and several matched panels. The file includes reference rows for reproducibility. No model failures or fallback calls occurred.

Intervals use 1,999 paired resamples of slate dates. The exact discordance tests adjust across the whole comparison file with Holm's method. A positive change in one panel does not establish a causal injury effect.
