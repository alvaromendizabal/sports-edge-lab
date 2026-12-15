# Does the lead over the market survive the model search?

**No clear advantage survived on either market.** At T−15 minutes the best single candidate gained 14 spread calls and 13 total calls over the market on 285 games. Repeating the search under the paired control often produced an apparent lead that large. The control at that cutoff returned p = 0.868 for spreads and 0.947 for totals. After scanning all ten cutoffs within each market the corresponding values were 0.988 and 0.999.

[All 20 panels and controls](placebo.csv)

For each of 999 trials, one random sign per NFL week reversed or retained that week's difference in correct counts from the market, applied to every method and cutoff together. The best gain across 21,948 eligible policies was recomputed. The all-cutoff control uses the largest gain in accuracy across ten deadlines to account for differing denominators. These are one-sided randomization diagnostics conditional on the frozen candidate set, assuming symmetry of the weekly differences. They exclude the 336 ablation controls in each panel and exclude subsequent voting. The tail includes the observed result with a plus-one correction. These values do not estimate the probability of winning a future game.

A separate control shuffled labels among games within each week before reranking, preserving weekly side frequencies and shared random orders across deadlines. At T−15 the spread leader was unusual relative to shuffled labels (p = 0.008, or 0.044 across cutoffs). The total leader was not (0.567, or 0.863). The first result can reflect information already present in the market. The more directly relevant comparison is incremental accuracy over that market on the same questions.

## Ideas from the other projects

Two NFL refits used only NFL inputs. No other sport supplied players, parameters, labels or forecasts. The point forecast fits team attack and defense from earlier NFL seasons. Proxy calibration uses 760 earlier weekly lines from the 2022, 2023 and 2024 expanding folds. Home margin thresholds are expressed in home-margin units. After equality exclusions, 738 spread and 747 total observations qualified for the direct classifiers. The residual distribution uses all 760 earlier errors independent of the line. Training through 2024 forecast the 2025 weekly cohort. Only games with a common direct forecast, matched kickoff and native Kalshi quote by the deadline entered each comparison. No saved weekly decision was replaced. R254 refers to the validation leader selected on the original full panel, carried unchanged to this subset.

| Proposed transfer | Baseline | New policy | R253 | R254 | Market |
| --- | ---: | ---: | ---: | ---: | ---: |
| NBA idea, logistic adjustment to spread, T−1h | 118/251 | 133/251 | 155/251 | 157/251 | 150/251 |
| Men's college idea, residual total probability, T−5m | 121/254 | 121/254 | 144/254 | 148/254 | 136/254 |

[Full comparisons, controls and reversals](validation.csv)

Neither transfer qualifies. At one hour 34 of the 285 games lacked common direct support, compared with 31 at five minutes for totals. In 499 within-week shuffles of the earlier calibration labels the adjusted spread count had a corrected tail of 0.386. A deliberately late label failed the timing check. The residual policy changed 74 total calls, gaining 37 and losing 37. The line-interaction classifier also used the earlier weekly strike. The equal blend uses paired payouts at inference only. All rows are retrospective reconstructions. Weekly lines cannot establish historical Kalshi payouts. These are limited local tests of the two proposals, with no change to canonical selection, locks, Circa, forward records or test exposure.
