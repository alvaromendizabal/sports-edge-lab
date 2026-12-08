# The FBS policies selected for new pregame picks

[Open the live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Weekly top-five model and feature rows](weekly-top-five.csv) · [Ranking scope and coverage](season-rank-notes.md) · [NCAA 221/222 strict-roster test](strict-roster/README.md)

Three fixed policies reproduce **695/890 winners (78.09%)**, **488/901 spreads (54.16%)** and **480/901 totals (53.27%)** on the 2026 games with a two-sided Kalshi price available by T−15. Kalshi picked 692, 460 and 447 correctly on the same games and signed contracts. Eleven other winners have known final scores and a separately sourced football direction. The combined priced-policy and unpriced-football choices reached **706/901**. Only the 890 priced games support the paired winner comparison. [All matched scores, direct calls, fallback calls and 95% intervals](fixed-serving-scorecards.csv)

The deployment policy selection was recorded at **December 8, 2026, 1:29:33 p.m. Pacific (21:29:33 UTC)** after examining 2026 validation. Every fixture uses the same market-specific policy for new issues. Historical inputs and earlier settlements can be checked at their forecast cutoff. The season-wide ranking remains exposed to the 2026 results used to choose the winners. No prospective settlement has established the selected policy’s future accuracy. [Season rankings and ties](season-top-five.csv)

| Currently deployed, winner / spread / total | Winner | Spread | Total |
| --- | ---: | ---: | ---: |
| Latest eligible pair, model vs Kalshi | 695 vs 692 of 890 | 488 vs 460 of 901 | 480 vs 447 of 901 |
| Named contract observed exactly at T−15, model vs Kalshi | 623 vs 620 of 816 | 486 vs 458 of 897 | 475 vs 444 of 892 |
| Certified selection exactly at T−15, model vs Kalshi | 623 vs 620 of 816 | 359 vs 331 of 658 | 316 vs 300 of 606 |
| Same 471 games with all three certified selections | 362 vs 357 | 250 vs 239 | 248 vs 231 |
| Direct football input, correct / graded | 688/882 | 400/747 | 473/888 |
| Policy fallback or missing-football branch, correct / graded | 7/8 | 88/154 | 7/13 |

Reranking on the 606 certified totals selects a different rule, an earlier-season opponent-pooled ridge policy at 336/606. That rule scored 479/901 on the broader season. The deployed team-residual policy has the highest broader season count. The certified spread and total selections require proof that no competing offered line has a better lower payout. [Top five on both populations](season-top-five.csv)

## Where the picks come from

| Market | Selected policy and prospective behavior |
| --- | --- |
| Winner | The preseason football stack applies a 2025-fitted logistic correction to the opposing prices and an available FBS ridge team direction. The calibrated output is a numerical winner probability. Its registered early-quote and underround branches use the shorter-payout side. Five distinct season ballots were tied on winners. The selected representative supplies an executable probability model with retained coefficients and a fully reproducible ballot. |
| Spread | The confidence gate consumes the signed margin from the V148 **book, recent form, venue and calendar ExtraTrees** model trained on 2020–2025 football. With the shorter side’s normalized price at or below 52.5%, a dated score margin can choose the team against the specific handicap. Otherwise it takes the shorter payout, including native NO on equal opposing asks. The signed spread choice has no fitted cover probability. A genuine paired team-score projection can be displayed as a separately identified component. |
| Total | The team-residual rule starts from normalized opposing asks and applies earlier native total-market errors for each team. Its weekly history uses only games and authenticated settlements strictly prior to Monday in the Pacific timezone. In future weeks an early preview uses the latest available weekly history and carries its date. This rule produces an Over/Under call on the selected line. Its adjusted direction score is not a calibrated probability or a projection of combined points. |

The source audit replayed **32,074** registered season and market rows. There were 10,041 winner settings, 11,790 spread settings and 10,243 total settings. On the full paired panel these produced **3,428**, **6,156** and **3,863** distinct direction sequences. Separate historical registrations and source releases can yield the same ballot. The top-five table collapses matching ballots on its stated panel, preserves ties and reports the number tied at the last displayed rank. It covers configurations whose complete per-game decisions could be recovered. Other independently bounded historical settings retain the limits in the earlier registry audit. [Prior methods and source gaps](../2026-12-08-v180-registered-receivers/README.md)

The archive replay verified 26,508 source cards against their individual correct, graded, direct, model-only and market-only counts. Further source data supplied 5,428 V171, V173 and NFL-reference cards and 138 receiving cards. The serving implementation independently reproduced all **2,692/2,692** chosen sides on the historical pricing panel. It enforces quote and receipt timestamps, kickoff, underlying forecast availability and the stored deployment-selection clock. Reversing the terminal week’s authenticated team-residual outcomes changed zero prior or held total decisions. Forecast input clocks on historical reconstructions do not establish publication of a prediction before that game. [Clock, scope and earlier-season fitting evidence](../2026-12-08-v180-registered-receivers/register-through-217.csv)

## How accurate were the projected team scores themselves?

The paired team points come from the actual ExtraTrees component of the selected spread rule. The preserved 2026 archive contains a numerical forecast for all 901 completed games. Of these, 893 match the official kickoff version. Their mean absolute errors were **9.07 home points**, **8.00 away points**, **11.75 margin points** and **12.18 combined points**. Comparing the raw means directly with the signed contract produced **681/882 winners**, **477/893 spreads** and **429/893 totals** against Kalshi’s **685**, **455** and **444** on identical fixtures. On the same games the three fixed market policies scored 688, 484 and 475. Eight source kickoff versions differed by one to ten minutes. They retain a separate preview scorecard. [Raw point forecasts vs deployed policies and Kalshi](point-head-validation.csv) · [Team-score and margin errors](team-score-errors.csv)

All 41 named upcoming fixtures have a pair of team point means from the same trained ExtraTrees component. Two were already in the archived model output by December 4. The other 39 were generated on December 8 with the original fitted model. Nine had a complete football-history window at issuance and 30 were early forecasts using the games then available. Seven unassigned playoff slots will require named teams before a team forecast is defined.
