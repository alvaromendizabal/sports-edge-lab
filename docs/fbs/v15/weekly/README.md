# 2026 FBS weekly board

[New receiving study](../research/2026-12-09-v185-receiving240-242/README.md): 54 fixed settings and four earlier-week elections; four season and 24 weekly top-five lists updated. There are 270 registrations in each early panel. No serving leader changed. [Complete updated rankings](horizon-top-five.csv).

[Open the live cutoff dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Top five with features and decision rules](horizon-top-five.csv) · [Every contract, issue and coverage gap](horizon-fixtures.csv)

| Forecast cutoff | Market | Season-selected policy | Correct / graded | Accuracy | Matched Kalshi | Missing finals | More correct for 70% |
|---|---|---|---:|---:|---:|---:|---:|
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 510/672 | 75.89% | 508/672 | 229 | 0 |
| T−5 days | Spread | book and form ridge from 2020 · 51.5% confidence gate | 298/549 | 54.28% | 284/549 | 352 | 87 |
| T−5 days | Total | book and form ridge from 2020 · score means | 343/647 | 53.01% | 314/647 | 254 | 110 |
| T−1 day | Winner | Joint score law with current and earlier prices | 573/749 | 76.50% | 561/749 | 152 | 0 |
| T−1 day | Spread | Football score advantage of 3 points | 323/616 | 52.44% | 298/616 | 285 | 109 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 398/749 | 53.14% | 378/749 | 152 | 127 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 579/759 | 76.28% | 571/759 | 142 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 339/625 | 54.24% | 319/625 | 276 | 99 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 411/759 | 54.15% | 392/759 | 142 | 121 |
| Just before T−15 | Winner | forecast-only preseason stack | 683/878 | 77.79% | 680/878 | 23 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 498/901 | 55.27% | 460/901 | 0 | 133 |
| Just before T−15 | Total | team_h84_s8_m2 | 480/901 | 53.27% | 447/901 | 0 | 151 |
| Exact T−15 | Winner | forecast-only preseason stack | 623/816 | 76.35% | 620/816 | 85 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 369/658 | 56.08% | 331/658 | 243 | 92 |
| Exact T−15 | Total | earlier_season/pooled_opponents/ridge_2016 | 336/606 | 55.45% | 300/606 | 295 | 89 |

[Best observed, ties, all-finals accuracy bounds and runner-up tests](horizon-proof.csv). The bounds allow each missing contract to grade either way. A unique leader is guaranteed to beat a distinct runner-up across all finals only when its matched lead exceeds the missing count. Choices and ballots here use retrospective 2026 validation.


Season-selected rules stay fixed across weeks. The top-five file also ranks the policies on each week’s own contracts. Each total uses graded 2026 games and a matched Kalshi reference. Historical model choices are retrospective.

<details><summary>Earlier T−15 release and fixture evidence</summary>

**949 FBS-involved fixtures · 901 completed.** The Odds API’s latest Kalshi menu check was Dec 9, 14:16:36 PT. All dates and kickoffs in these pages are Pacific.

| Market | Named model | Correct / graded | Accuracy | Fixed incumbent | Kalshi |
|---|---|---:|---:|---:|---:|
| Winner | Preseason winner stack | 695/890 | 78.09% | 659/890 | 692/890 |
| Spread | Confidence-gated joint margin | 488/901 | 54.16% | 448/901 | 460/901 |
| Total | Team scoring residual | 480/901 | 53.27% | 427/901 | 447/901 |

The all-season outright fallback scored 706/901. Kalshi’s separate all-game directional reference scored 703/901, including 11 trade-only games. The table uses two-sided comparisons on identical contracts.

[Open the live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Download the interactive HTML](https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/docs/fbs/v15/weekly/dashboard.html) · [Every fixture as CSV](fixtures.csv) · [Current pregame picks](../forward/week.md) · [Coverage and model evidence](../current/README.md)

## Every week

| Schedule group | Pacific dates | Final / games | Winner · model / Kalshi correct | Spread · model / Kalshi correct | Total · model / Kalshi correct |
|---|---|---:|---:|---:|---:|
| [Week 1](week-01.md) · Opening weeks | 2026-08-29 – 2026-09-07 | 99/99 | 87 / 87 of 96 | 55 / 49 of 99 | 54 / 52 of 99 |
| [Week 2](week-02.md) · Regular season | 2026-09-10 – 2026-09-12 | 86/86 | 72 / 74 of 84 | 56 / 46 of 86 | 39 / 42 of 86 |
| [Week 3](week-03.md) · Regular season | 2026-09-17 – 2026-09-19 | 75/75 | 61 / 61 of 70 | 43 / 40 of 75 | 36 / 36 of 75 |
| [Week 4](week-04.md) · Regular season | 2026-09-24 – 2026-09-26 | 71/71 | 61 / 60 of 70 | 34 / 35 of 71 | 40 / 33 of 71 |
| [Week 5](week-05.md) · Regular season | 2026-10-01 – 2026-10-03 | 59/59 | 45 / 45 of 59 | 32 / 31 of 59 | 32 / 31 of 59 |
| [Week 6](week-06.md) · Regular season | 2026-10-06 – 2026-10-10 | 58/58 | 39 / 38 of 58 | 36 / 28 of 58 | 32 / 30 of 58 |
| [Week 7](week-07.md) · Regular season | 2026-10-13 – 2026-10-17 | 62/62 | 43 / 43 of 62 | 35 / 36 of 62 | 34 / 29 of 62 |
| [Week 8](week-08.md) · Regular season | 2026-10-20 – 2026-10-24 | 56/56 | 37 / 37 of 56 | 33 / 27 of 56 | 28 / 34 of 56 |
| [Week 9](week-09.md) · Regular season | 2026-10-27 – 2026-10-31 | 56/56 | 44 / 45 of 56 | 27 / 28 of 56 | 31 / 24 of 56 |
| [Week 10](week-10.md) · Regular season | 2026-11-03 – 2026-11-07 | 63/63 | 45 / 44 of 63 | 21 / 30 of 63 | 34 / 34 of 63 |
| [Week 11](week-11.md) · Regular season | 2026-11-10 – 2026-11-15 | 67/67 | 45 / 46 of 67 | 34 / 35 of 67 | 48 / 30 of 67 |
| [Week 12](week-12.md) · Regular season | 2026-11-17 – 2026-11-21 | 70/70 | 55 / 52 of 70 | 37 / 38 of 70 | 29 / 35 of 70 |
| [Week 13](week-13.md) · Regular season | 2026-11-24 – 2026-11-28 | 69/69 | 53 / 52 of 69 | 39 / 31 of 69 | 39 / 30 of 69 |
| [Week 14](week-14.md) · Conference championships | 2026-12-04 – 2026-12-05 | 10/10 | 8 / 8 of 10 | 6 / 6 of 10 | 4 / 7 of 10 |
| [Week 15](week-15.md) · Army–Navy | 2026-12-12 – 2026-12-12 | 0/1 | Awaiting finals | Awaiting finals | Awaiting finals |
| [Week 16](week-16.md) · Bowls & CFP first round | 2026-12-15 – 2026-12-21 | 0/11 | Awaiting finals | Awaiting finals | Awaiting finals |
| [Week 17](week-17.md) · Bowl season | 2026-12-22 – 2026-12-28 | 0/16 | Awaiting finals | Awaiting finals | Awaiting finals |
| [Week 18](week-18.md) · Bowls & CFP quarterfinals | 2026-12-29 – 2027-01-02 | 0/17 | Awaiting finals | Awaiting finals | Awaiting finals |
| [CFP semifinals](cfp-semifinals.md) · ESPN postseason slot | 2027-01-14 – 2027-01-15 | 0/2 | Awaiting finals | Awaiting finals | Awaiting finals |
| [CFP championship](cfp-championship.md) · ESPN postseason slot | 2027-01-25 – 2027-01-25 | 0/1 | Awaiting finals | Awaiting finals | Awaiting finals |

The NCAA lists its opening weekend and the following slate together in Week 1. NCAA Weeks 16–18 retain their published postseason boundaries. The two CFP semifinals and championship are displayed from the verified ESPN postseason slots. Repeated NCAA listing IDs map back to one canonical fixture.

With exact proof the same three models score 623/816 winners, 359/658 spreads and 316/606 totals. Separately choosing the best observed total policy on that exact panel yields 336/606. Model selection used 2026 outcomes.

## Registered top five

<details><summary>Latest at or before T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Preseason winner stack · <code>forecast-only preseason stack</code> | 695/890 | 78.1% | 692/890 |
| Winner | 1 | Football tree ensemble · <code>trees2020_point</code> | 695/890 | 78.1% | 692/890 |
| Winner | 1 | Football ridge model · <code>v153_qual_ridge_margin_2020_controls_graph_common_opponents</code> | 695/890 | 78.1% | 692/890 |
| Winner | 1 | Confidence-gated football tree ensemble · <code>conf_0525_curve__trees2020_local160</code> | 695/890 | 78.1% | 692/890 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0525_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 695/890 | 78.1% | 692/890 |
| Spread | 1 | Confidence-gated joint margin · <code>conf_0525_kalshi__joint_margin_a57b871ec2a9</code> | 488/901 | 54.2% | 460/901 |
| Spread | 2 | Full Preseason Stack · <code>full preseason stack</code> | 487/901 | 54.1% | 460/901 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_21be93b59987</code> | 487/901 | 54.1% | 460/901 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0525_frozen_stack__joint_margin_a57b871ec2a9</code> | 487/901 | 54.1% | 460/901 |
| Spread | 5 | Joint margin model · <code>joint_margin_21be93b59987</code> | 484/901 | 53.7% | 460/901 |
| Total | 1 | Team scoring residual · <code>team_h84_s8_m2</code> | 480/901 | 53.3% | 447/901 |
| Total | 2 | Team residual adjustment · <code>team residual 28d/24/1</code> | 479/901 | 53.2% | 447/901 |
| Total | 2 | Historical probability pool · <code>earlier_season/pooled_opponents/ridge_2016</code> | 479/901 | 53.2% | 447/901 |
| Total | 4 | Team residual adjustment · <code>team residual 28d/8/0.5</code> | 478/901 | 53.1% | 447/901 |
| Total | 4 | Team residual adjustment · <code>team_h28_s24_m1</code> | 478/901 | 53.1% | 447/901 |

</details>

<details><summary>Verified exact T−15</summary>

| Market | Rank | Model and policy | Correct / graded | Accuracy | Matched Kalshi |
|---|---:|---|---:|---:|---:|
| Winner | 1 | Preseason winner stack · <code>forecast-only preseason stack</code> | 623/816 | 76.3% | 620/816 |
| Winner | 1 | Football tree ensemble · <code>trees2020_point</code> | 623/816 | 76.3% | 620/816 |
| Winner | 1 | Football ridge model · <code>v153_qual_ridge_margin_2020_controls_graph_common_opponents</code> | 623/816 | 76.3% | 620/816 |
| Winner | 1 | Confidence-gated football tree ensemble · <code>conf_0525_curve__trees2020_local160</code> | 623/816 | 76.3% | 620/816 |
| Winner | 1 | Confidence-gated football ridge model · <code>conf_0525_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_form</code> | 623/816 | 76.3% | 620/816 |
| Spread | 1 | Confidence-gated joint margin · <code>conf_0525_kalshi__joint_margin_a57b871ec2a9</code> | 359/658 | 54.6% | 331/658 |
| Spread | 2 | Confidence-gated joint margin model · <code>conf_0525_frozen_stack__joint_margin_a57b871ec2a9</code> | 358/658 | 54.4% | 331/658 |
| Spread | 3 | Confidence-gated joint margin model · <code>conf_0515_frozen_stack__joint_margin_a57b871ec2a9</code> | 357/658 | 54.3% | 331/658 |
| Spread | 4 | Confidence-gated joint margin model · <code>conf_0515_curve__joint_margin_a57b871ec2a9</code> | 356/658 | 54.1% | 331/658 |
| Spread | 5 | Full Preseason Stack · <code>full preseason stack</code> | 355/658 | 54.0% | 331/658 |
| Total | 1 | Historical probability pool · <code>earlier_season/pooled_opponents/ridge_2016</code> | 336/606 | 55.4% | 300/606 |
| Total | 2 | Historical probability pool · <code>earlier_week/pooled_opponents/ridge_2020</code> | 331/606 | 54.6% | 300/606 |
| Total | 3 | Historical probability pool · <code>earlier_week/pooled_opponents/ridge_2016</code> | 330/606 | 54.5% | 300/606 |
| Total | 4 | Historical probability pool · <code>earlier_season/pooled_opponents/team_score_transfer</code> | 328/606 | 54.1% | 300/606 |
| Total | 4 | Football ridge model · <code>earlier_week/best_opponent/ridge_2016</code> | 328/606 | 54.1% | 300/606 |

</details>

Each entry represents a distinct full-season set of signed calls. The dashboard gives input features, policy rules, registration aliases and the number tied at fifth. Scores use held 2026 outcomes. [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Whole-season top five](top-five.csv)

</details>
