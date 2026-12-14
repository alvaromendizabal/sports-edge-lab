# NFL Week 14 · How well did a newly elected model caucus transfer?

The published first rank stayed ahead in **all 60 comparisons**. This is a separate three-family experiment. It does not change the 18-family caucus, the picks issued before Sunday, the weekly locks or Circa.

| Kalshi replay through 206 finals | Matched | First rank | Control | Equal vote by family | Calibrated vote |
|---|---:|---:|---:|---:|---:|
| Spread at T−1h | 194 | 124 | 106 | 106 | 107 |
| Total at T−5m | 197 | 129 | 97 | 90 | 91 |

The spread comparison excluded 12 late rows and the total comparison excluded nine. For the original 194 games alone the T−5m totals comparison was 128 for the first rank, 96 for the control and 89 for the calibrated vote. The first rank was selected after seeing season results. This replay adds zero independently signed grades.

## What changed in this test?

Each validation season had a fresh election using only the previous two seasons of out-of-fold predictions. In 2024 voters were chosen using 2022–23 results. In 2025 voters were chosen using 2023–24 results. The final 2026 election and probability calibration used 2024–25 and were frozen before this study loaded 2026 results. Earlier project work had already exposed these outcomes.

| Weekly line, excluding pushes | 2024 | 2025 | Mean of the annual rates |
|---|---:|---:|---:|
| Spread | 119/250 | 130/251 | 49.70% |
| Total | 128/248 | 133/254 | 51.99% |

These weekly validation lines differ from the ten intraday and advance deadlines. They evaluate how well the election process transferred to a later season. Calibration of the final roster on its own selection seasons can overfit.

## Voters and weighting

Four workers tested all 1,023 nonempty subsets of ten feature groups in each of three families. One used the closest past games, one assigned continuously declining weights as games grew less similar, and one used ridge regression on principal components fitted within each group. All tested four settings, two recency rules and direct or market-residual targets at each of five annual origins. Each fit produced both scoring margin and total. This yielded 245,520 annual fits plus 240 controls with training targets shuffled within season. The feature history starts in 2020. The first complete weekly training cohort is 2021.

Each family ranked 32,736 ordinary and reversed rules per market on equal-season accuracy, then Brier loss, then a stable numerical identifier. We selected 100 different group subsets per family, requiring at least 5% disagreement with every earlier seat in that family. This filled 600 seats across the two markets for 2026. The trial covers these settings only.

Family strength used the weaker annual accuracy after adding 50 wins and 50 losses. The weight was the positive excess above 50%, reduced in proportion to positive correlations with the other families. A regularized logistic fit translated the weighted share of YES votes into a probability. The final spread weights were 41.6%, 39.1% and 19.3% in the order above. The total weights were 37.3%, 19.9% and 42.8%.

All 14 complete rules trailed the first rank on every matched panel. Removing each family in turn and repeating the calibration did not reverse the result. The all-feature shuffled control had incomplete coverage and stayed unranked.

## Timing and checks

Each forecast used only active inputs available by the archived quote. If no member of a family could vote, the highest ranked available direct rule using only prior or lagged information stood in. At least one family needed this substitution on 898 of 5,747 spread rows and 991 of 5,840 total rows. The 11,587 rows reuse the same 206 outcomes. They cover Kalshi, DraftKings and FanDuel. Historical Polymarket US settlement coverage remains missing.

A second calculation reconstructed the primary decisions, original timestamps, distinct rosters, eligibility and all 900 comparison counts. It caught a backup reporting error and loss of fractional seconds in the draft evidence export. Both were corrected before publication. Neither changed predictions. The panel file gives Wilson accuracy limits and paired contrasts from 5,000 whole-week resamples. Whole-week sign reversals with Holm adjustment across 60 primary comparisons favored the first rank in three spread panels and favored the experimental blend in none. Only 14 weeks were available.

[Matched panels](nested-panels.csv) · [All comparisons](nested-comparisons.csv) · [Validation](nested-validation.csv) · [Weight sensitivity](nested-sensitivity.csv) · [Calibration bands](nested-reliability.csv)

The registration digest is `a61cf6e3005f67282f6ec25a9b14afe2c0ad59ce24fa15ed29c68f88c2beeab4`. The election digest is `a36add9b37173a488acfddbe1992c2a01b472152625cc03052e5062e67bc83c1`.
