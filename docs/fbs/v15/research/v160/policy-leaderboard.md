# FBS 2026 validation policies

This comparison uses the completed V159 owner and the same sealed V15 target for every policy in a market. All 901 completed fixtures have verified outright settlements. Certified spreads cover 621 games and certified totals cover 558. Every graded forecast in this board is a retrospective, cutoff-valid replay.

The fixed football distribution, the weekly rule using earlier settlements, and each policy family selected after seeing 2026 validation outcomes have separate rows. A market-based policy can also win an unrestricted search. Kalshi is always the shorter gross buy-ask payout, with native NO on equal asks.

## Winner

| Selection | Policy | Correct–wrong / graded | Accuracy (95% Wilson) | Matched model / Kalshi (n) | Only model / only Kalshi | Direct / fallback / missing | Extra correct for 70% |
|---|---|---:|---:|---:|---:|---:|---:|
| Fixed football | `ridge2020_local160` | 670–231 / 901 | 74.4% (71.4–77.1%) | 558 / 591 (780) | 36 / 69 | 901 / 0 / 0 | 0 |
| Kalshi control | `shorter_gross_ask_payout` | 591–189 / 780 | 75.8% (72.6–78.6%) | 591 / 591 (780) | 0 / 0 | 780 / 0 / 121 | 0 |
| Earlier-settled weekly | `earlier_settled_weekly` | 690–211 / 901 | 76.6% (73.7–79.2%) | 584 / 591 (780) | 15 / 22 | 858 / 43 / 0 | 0 |
| 2026-exposed · trained | `dk_bias_saved_cdf` | 704–197 / 901 | 78.1% (75.3–80.7%) | 593 / 591 (780) | 2 / 0 | 489 / 412 / 0 | 0 |
| 2026-exposed · sport only | `trees2020_local160` | 678–223 / 901 | 75.2% (72.3–78.0%) | 566 / 591 (780) | 36 / 61 | 901 / 0 / 0 | 0 |
| 2026-exposed · sport plus market | `dk_graph_saved_cdf` | 704–197 / 901 | 78.1% (75.3–80.7%) | 593 / 591 (780) | 2 / 0 | 489 / 412 / 0 | 0 |
| 2026-exposed · pure market | `dk_bias_saved_cdf` | 704–197 / 901 | 78.1% (75.3–80.7%) | 593 / 591 (780) | 2 / 0 | 489 / 412 / 0 | 0 |
| 2026-exposed · hybrid | `dk_graph_saved_cdf` | 704–197 / 901 | 78.1% (75.3–80.7%) | 593 / 591 (780) | 2 / 0 | 489 / 412 / 0 | 0 |
| 2026-exposed · unrestricted | `dk_bias_saved_cdf` | 704–197 / 901 | 78.1% (75.3–80.7%) | 593 / 591 (780) | 2 / 0 | 489 / 412 / 0 | 0 |

The unrestricted winner leaderboard compared 49 policies.

## Spread

| Selection | Policy | Correct–wrong / graded | Accuracy (95% Wilson) | Matched model / Kalshi (n) | Only model / only Kalshi | Direct / fallback / missing | Extra correct for 70% |
|---|---|---:|---:|---:|---:|---:|---:|
| Fixed football | `ridge2020_local160` | 314–307 / 621 | 50.6% (46.6–54.5%) | 314 / 315 (621) | 163 / 164 | 621 / 0 / 0 | 121 |
| Kalshi control | `shorter_gross_ask_payout` | 315–306 / 621 | 50.7% (46.8–54.6%) | 315 / 315 (621) | 0 / 0 | 621 / 0 / 0 | 120 |
| Earlier-settled weekly | `earlier_settled_weekly` | 304–317 / 621 | 49.0% (45.0–52.9%) | 304 / 315 (621) | 154 / 165 | 621 / 0 / 0 | 131 |
| 2026-exposed · trained | `joint_margin_a57b871ec2a9` | 337–284 / 621 | 54.3% (50.3–58.1%) | 337 / 315 (621) | 129 / 107 | 611 / 10 / 0 | 98 |
| 2026-exposed · sport only | `v153_qual_ridge_margin_2020_controls_graph_common_opponents` | 323–298 / 621 | 52.0% (48.1–55.9%) | 323 / 315 (621) | 157 / 149 | 621 / 0 / 0 | 112 |
| 2026-exposed · sport plus market | `joint_margin_a57b871ec2a9` | 337–284 / 621 | 54.3% (50.3–58.1%) | 337 / 315 (621) | 129 / 107 | 611 / 10 / 0 | 98 |
| 2026-exposed · pure market | `dk_bias_saved_cdf` | 329–292 / 621 | 53.0% (49.0–56.9%) | 329 / 315 (621) | 103 / 89 | 486 / 135 / 0 | 106 |
| 2026-exposed · hybrid | `joint_margin_a57b871ec2a9` | 337–284 / 621 | 54.3% (50.3–58.1%) | 337 / 315 (621) | 129 / 107 | 611 / 10 / 0 | 98 |
| 2026-exposed · unrestricted | `joint_margin_a57b871ec2a9` | 337–284 / 621 | 54.3% (50.3–58.1%) | 337 / 315 (621) | 129 / 107 | 611 / 10 / 0 | 98 |

The unrestricted spread leaderboard compared 49 policies.

## Total

| Selection | Policy | Correct–wrong / graded | Accuracy (95% Wilson) | Matched model / Kalshi (n) | Only model / only Kalshi | Direct / fallback / missing | Extra correct for 70% |
|---|---|---:|---:|---:|---:|---:|---:|
| Fixed football | `ridge2020_local160` | 257–301 / 558 | 46.1% (42.0–50.2%) | 257 / 270 (558) | 130 / 143 | 558 / 0 / 0 | 134 |
| Kalshi control | `shorter_gross_ask_payout` | 270–288 / 558 | 48.4% (44.3–52.5%) | 270 / 270 (558) | 0 / 0 | 558 / 0 / 0 | 121 |
| Earlier-settled weekly | `earlier_settled_weekly` | 269–289 / 558 | 48.2% (44.1–52.4%) | 269 / 270 (558) | 131 / 132 | 558 / 0 / 0 | 122 |
| 2026-exposed · trained | `earlier_season_ridge_market_classifier` | 287–271 / 558 | 51.4% (47.3–55.6%) | 287 / 270 (558) | 77 / 60 | 558 / 0 / 0 | 104 |
| 2026-exposed · sport only | `fbs_nfl_tree_total_reversed_q45` | 285–273 / 558 | 51.1% (46.9–55.2%) | 285 / 270 (558) | 155 / 140 | 558 / 0 / 0 | 106 |
| 2026-exposed · sport plus market | `earlier_season_ridge_market_classifier` | 287–271 / 558 | 51.4% (47.3–55.6%) | 287 / 270 (558) | 77 / 60 | 558 / 0 / 0 | 104 |
| 2026-exposed · pure market | `shorter_gross_ask_payout` | 270–288 / 558 | 48.4% (44.3–52.5%) | 270 / 270 (558) | 0 / 0 | 558 / 0 / 0 | 121 |
| 2026-exposed · hybrid | `earlier_season_ridge_market_classifier` | 287–271 / 558 | 51.4% (47.3–55.6%) | 287 / 270 (558) | 77 / 60 | 558 / 0 / 0 | 104 |
| 2026-exposed · unrestricted | `earlier_season_ridge_market_classifier` | 287–271 / 558 | 51.4% (47.3–55.6%) | 287 / 270 (558) | 77 / 60 | 558 / 0 / 0 | 104 |

The unrestricted total leaderboard compared 18 policies.

## Validation seasons

On the 2025 verified cohorts, the fixed model had 460/606 outright, 122/227 certified spreads and 99/196 certified totals. The 2024 graded population is zero. With that annual component unavailable, the two-season 50/50 ranking and its alternative weights are provisional. The 2026 same-season policy comparisons above remain expressly selection-exposed.

[All policy probabilities and records](../../current/validation-scorecards.csv) · [Observed and certified cohorts](../../current/validation-headlines.csv) · [Annual weight comparisons](../../current/historical-validation-weights.csv) · [Six transfer challengers](README.md)
