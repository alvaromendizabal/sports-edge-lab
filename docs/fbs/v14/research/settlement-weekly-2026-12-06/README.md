# Can earlier Kalshi settlements improve the next week's picks?

**FBS 2026 season through December 6, 2026.** Selecting a blend of saved football forecasts and native asks using earlier settlements yielded **277/544 spreads (50.92%)**, compared with **272/544 (50.00%)** for the shorter gross payout. Searching those same 544 outcomes selected a different blend with 296 correct (54.41%). The primary spread requires 381 correct on that population to reach 70%.

| Kalshi target | Graded | Shorter gross payout | 2025-only choice | Earlier weeks' choice | Best of 25 chosen on all of 2026 |
|---|---:|---:|---:|---:|---:|
| Winner, all paired prices on home contract | 776 | 587 (75.64%) | 587 (75.64%) | 582 (75.00%) | 588 (75.77%) |
| Winner, both payouts ≥1.86 | 34 | 18 (52.94%) | 18 (52.94%) | 18 (52.94%) | 23 (67.65%) |
| Spread, V14 | 544 | 272 (50.00%) | 266 (48.90%) | 277 (50.92%) | 296 (54.41%) |
| Total, both payouts ≥1.86 | 365 | 183 (50.14%) | 183 (50.14%) | 189 (51.78%) | 191 (52.33%) |

These are four overlapping market populations across 901 completed games. On all 901, the best retained straight-up score model picked 678 winners (75.25%) against verified settlement. The 776-game price comparison omits 125 games with unresolved paired asks. The weekly all-price winner rule finished five correct behind the native control.

Four newly recovered, settled native totals increased target coverage from 361 to 365. The original 361-game saved-model comparison was 180 correct against 181 for the exchange control. Repricing the four additions yielded 181/365 (49.59%) for the best retained trained model against 183/365 (50.14%) for the control. Across the 901 completed games, 504 totals remain unresolved and 32 had a proven absence of a qualifying pair.

## What changed on the same games

| Earlier-week choice | Correct / wrong | 95% Wilson interval | Direct / fallback / missing | Only policy correct / only control correct | More correct needed for 70% |
|---|---:|---:|---:|---:|---:|
| Winner, all paired prices | 582 / 194 | 71.84%–77.92% | 708 / 68 / 0 | 2 / 7 | 0 |
| Winner, both ≥1.86 | 18 / 16 | 36.74%–68.55% | 0 / 34 / 0 | 0 / 0 | 6 |
| Spread | 277 / 267 | 46.73%–55.10% | 544 / 0 / 0 | 128 / 123 | 104 |
| Total | 189 / 176 | 46.66%–56.86% | 312 / 53 / 0 | 71 / 65 | 67 |

The registry used two saved score distributions, four football-model weights, and three prespecified adjustments to the model's YES probability. The exchange control supplied the 25th candidate per market. Each Thursday at 00:00 UTC, the policy chose among these recipes by correct picks, Brier score and stable recipe ID. Only same-market games with a certified settlement strictly earlier than that Thursday could influence the choice. The system used the exchange control until 35 games had settled. The 2025-only choice had 94 historical spread games, 21 all-price winner games, 12 totals and one price-filtered winner. The fallback supplied every 2025-only winner and total choice. All predictions in this study are retrospective replays of forecasts whose input times preceded the relevant cutoff.

Across the 25 recipes, the best full-2026 spread recipe used the tree model with local residuals, subtracting 0.10 from its YES probability before combining 25% of that value with 75% normalized native ask. Its record was 296 correct, 248 wrong, with 137 picks right only for the model and 113 right only for the control. Its nominal 95% interval was 50.21%–58.55%. This interval omits the uncertainty introduced by choosing the best recipe on those outcomes. The full-2026 total leader scored 191/365 with 86 right only for the model and 78 right only for the control. The spread and total weekly rules had Brier scores of 0.2512 and 0.2511 respectively. The native control recorded about 0.250 on each.

## How far can quote recovery alone move 70%?

Of 901 completed fixtures, 544 spreads were verified and settled, 78 menus proved no qualifying pair, and 279 remained unresolved. Holding the 296 existing correct picks fixed, the most favorable possible recovery would bring **575/823 (69.87%)** if every unresolved game qualified and all 279 new picks were correct. At least two existing wrong picks would still have to change in that scenario. The calculation applies to the games already completed. It leaves future postseason games open.

An earlier team-specific search produced 440/544 (80.88%) when each school's policy could be chosen using the outcomes on which it was scored. Choosing that school's policy using earlier weeks yielded 214/432 (49.54%). The exploratory search and these new weekly comparisons share 2026 outcomes. The required two-season exchange validation still has zero verified primary spread grades in 2024 and 94 in 2025.

## How reliable is the Army–Navy preview model's confidence?

The early preview used the saved ridge model with 160 local residuals. On 544 settled spreads, when this model gave its chosen side 50%–60%, it was right 136/271 (50.18%). On matched all-price winners in that range, it was right 108/185 (58.38%). The early Army–Navy total model estimate was above 80%. Only one settled 2026 total reached that band on the same model and that pick lost. The quoted probability is a model output with insufficient historical examples in that band to establish its reliability.

The study reconciled all 6,876 market, game and policy rows to the existing and newly sealed target hashes, selected tickers and settlements. The machine-readable metrics include every fold's latest training settlement, confidence-band sizes, Brier scores and nominal Wilson intervals. The underlying study covers 1,719 distinct 2026 market/game combinations and 128 earlier-season combinations.

Across the same games, the earlier-week spread rule beat the market by 0.92 percentage points (95% week-block interval −4.99 to +6.85). The total rule beat the market by 1.64 points (−3.08 to +5.70). The exact two-sided McNemar p-values were 0.801 for spreads and 0.668 for totals. [Matched effects and assumptions](paired-effects.json) · [Reproduction code](paired_effects.py)

[Every week’s metrics](FBS_SETTLEMENT_WEEKLY_METRICS.json) · [All graded picks, compressed CSV](FBS_SETTLEMENT_WEEKLY_PICKS.csv.gz) · [Study registration](FBS_SETTLEMENT_WEEKLY_REGISTRATION.json) · [Replay implementation](weekly_replay.py) · [Frozen challenger](../../forward/401862844/challenger.json)
