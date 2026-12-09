# Two pregame score models on the same FBS contract

We replayed the NFL joint team-score comparison using the published 2026 FBS ridge and ExtraTrees home and away forecasts. We tested each score model alone, a fixed equal-weight blend and a rule that uses the football side when both score models agree. The agreement rule uses the shorter-payout Kalshi side on disagreement. We compared all four rules on identical contracts using their original signed lines. Each missing or schedule-discordant score used the same market fallback.

| Exact T−15 | Ridge | ExtraTrees | Equal blend | Agreement rule | Matched Kalshi | Graded |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Winner | 583 | 617 | 606 | 619 | 620 | 816 |
| Spread | 327 | 354 | 328 | 334 | 331 | 658 |
| Total | 273 | 283 | 279 | 282 | 300 | 606 |

On certified spreads, the rounded ExtraTrees points beat the matched control on 137 contracts and lost to it on 114. Combining both score means at equal weight scored 328/658. Counting their agreement and using the market elsewhere scored 334/658. The established V182 spread policy used local distribution probabilities and the market and reached 369/658. The four new fixed policies retained no improvement on that leader. The exact winner comparison excludes 85 of 901 finals, spread excludes 243, and total excludes 295. No new prospectively settled issues were added.

The replay checks each market grade against the official home and away scores after signing all four calls. The public V181 weekly export used for this test has a named pair within five minutes before or at T−15 for 876 winners and all 901 spreads and totals. The V182 comparison subsequently identified two additional winners in that window. This score-head test labels its narrower source cohort in the scorecards. Its exact denominators agree with V182. Inputs use their published rounded means with one-hour feature clocks. The retained means are retrospective pregame-feature reconstructions. The experiment used zero new fits.

[All 24 scorecards, matched discordances, Wilson intervals and fallback counts](frontier-scorecards.csv) · [Every missing game](frontier-missing.csv) · [Registration](registration.json) · [Readback](frontier-verification.json) · [FBS source fixture ledger](../../weekly/fixtures.csv)
