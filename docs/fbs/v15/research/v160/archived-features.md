# Archived availability and play efficiency

Two separately registered policies used existing source captures with verifiable pregame timestamps. Every figure below is a held-out 2026 replay on fixtures with direct feature coverage. January postseason remains part of the 2026 football season as played. The original full-season rows with fallback are included in the machine-readable scorecard.

## Registered previous-season efficiency transfer

CFBD supplied predicted points added per play. All 16 regular-season week archives for 2025 had content hashes, request receipts and immutable object clocks by October 15, 2026, at 5:54 p.m. Pacific. The FBS join retained 118,002 regulation plays across 888 games. The trial excluded penalty, no-play, spike and kneel identifiers, required a valid down and finite play value, and required 100 offensive and defensive plays for each team. The policy reused the fixed NFL scoring coefficients with the college play measure. Team names had to match the fixture. The chance of covering came from a fixed 14-point standard deviation. The 2026 games before the verified source clock received the registered fallback.

## Registered conference availability test

The source audit reopened the ACC, Big 12, Big Ten and SEC quality files and the October 16 early report. The four conferences yielded eligible immutable first-party report text or verified rendered tables linked to checked player-identity rows. Every source and identity record was captured and structurally verified ahead of T−15 for both teams across 27 fixtures. The Big Ten used a differently named raw-pointer field. The SEC supplied a verified, timestamped 453-row rendered table. The trial counted only players with the explicit last status Out among the matched rows. Its sole adjustment added half a point to the original opponent-graph home margin per excess opponent absence. The raw rows retained their original readiness flags. Hashes, first-party clocks, exact team/date/status and structurally matched identity checks support this limited observation. Missing report proof retained the original graph or its existing fallback. A home-margin adjustment has no total-points forecast.

| Policy | Native target | Correct / graded | Accuracy (Wilson 95%) | Matched vs Kalshi (n) | Model only / Kalshi only | Matched vs original (n) |
| --- | --- | --- | --- | --- | --- | --- |
| dated_out_count | spread / certified | 5/15 | 33.3% (15.2%–58.3%) | 5/10 (15) | 1/6 | 5/5 (15) |
| dated_out_count | spread / observed | 12/27 | 44.4% (27.6%–62.7%) | 12/13 (27) | 6/7 | 12/12 (27) |
| dated_out_count | winner / established | 16/27 | 59.3% (40.7%–75.5%) | 16/17 (27) | 1/2 | 16/16 (27) |
| prior_play_efficiency | spread / certified | 141/289 | 48.8% (43.1%–54.5%) | 141/150 (289) | 75/84 | 141/150 (289) |
| prior_play_efficiency | spread / observed | 211/426 | 49.5% (44.8%–54.3%) | 211/214 (426) | 110/113 | 211/213 (426) |
| prior_play_efficiency | total / certified | 123/274 | 44.9% (39.1%–50.8%) | 123/132 (274) | 68/77 | 123/129 (274) |
| prior_play_efficiency | total / observed | 197/422 | 46.7% (42.0%–51.5%) | 197/202 (422) | 111/116 | 197/197 (422) |
| prior_play_efficiency | winner / established | 260/427 | 60.9% (56.2%–65.4%) | 245/284 (401) | 42/81 | 260/294 (427) |

For prior-play efficiency, the original comparator is the frozen saved ridge. For availability it is the unmodified opponent-graph margin. The efficiency test lost nine correct calls to Kalshi on each certified spread and total population. Across 15 certified spreads with paired early availability reports, one formerly wrong decision became correct and one correct decision became wrong. The original and adjusted graph each got 5/15 correct. On the observed 27, both got 12 correct. These results support retaining both negative and inconclusive findings. Neither trial had 2024 or 2025 validation coverage on these snapshot clocks.

[All matched and fallback scorecards](V160_ARCHIVED_FEAT_VALIDATION.json) · [Play transfer registration](ppa_registration.json) · [Availability registration](availability_registration.json) · [Evaluation code](supplemental.py)

Both reduced source panels were independently reconstructed from the immutable owner archive. [Source reconstruction receipts](V160_SUPPLEMENTAL_REBUILD.json)
