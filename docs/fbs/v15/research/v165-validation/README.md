# FBS V165 expanded held-game validation

The December 7 research edition adds 37 certified spreads and 47 certified totals on the 901 completed 2026 games. Another eight 2025 spreads and 13 totals qualify. The underlying observed contracts already had both native asks at exact T−15. Historical one-cent instrument rules, the binary book’s executable order condition and the signed strike on each game now bound all previously unresolved rivals on these menus. Each certificate specifies the rival and the source. The owner still has 243 unresolved 2026 spreads and 295 unresolved totals.

| 2026 target | V164 fixed / Kalshi | Expanded fixed / Kalshi | New games |
|---|---:|---:|---:|
| Winner | 558 / 591 on 780 | 558 / 591 on 780 | 0 |
| Certified spread | 314 / 315 on 621 | 330 / 331 on 658 | 37 |
| Certified total | 258 / 271 on 559 | 284 / 300 on 606 | 47 |

All 901 winners have an authenticated settlement. The fixed model got 670/901 overall. The observed populations still contain 897 spreads and 892 totals. Certified results require the best contract across the native menu. Each selection maximizes the lower of the two reciprocal purchase asks, with the other payout and canonical ticker as tie-breakers.

[105 native certificates](new-native-certificates.json) · [Native source and independent bounds checks](source-and-replay-summary.json) · [Added games, control and fixed forecast results](expanded-fixed-additions.csv) · [198 expanded frozen-model scorecards](expanded-frozen-scorecards.csv) · [39,232 repriced historical model scorecards and timing classes](expanded-historical-model-summary.json) · [132 further rival exclusions on 83 open menus](additional-excluded-rivals.json)

## Historical model votes

Earlier weekly policies required 50 time-qualified prior calls from a candidate. On the expanded cohorts all 60 prior policies were reproduced; the certified spread and total portfolios again used their original fixed fallback throughout. [Expanded replay of all 60 earlier policies](expanded-prior-60.json) All V164 weekly certified-line selections defaulted to the fixed model. This study instead gives each family one vote from its directly available, timestamp-qualified archive predictions. It compares raw and calibrated forecasts with their combination, a flat vote over experts and agreement among multiple families. Ties use the original fixed forecast. Independent checks reproduced 45 decision digests and tested 243 availability and tie cases. On the expanded populations there were zero original as-issued V15 sides.

| Combined, one vote per family | Correct / graded | Direct / fallback | Direct model / Kalshi | Direct matched games |
|---|---:|---:|---:|---:|
| Winner · established | 665/901 | 122 / 779 | 82 / 87 | 115 |
| Spread · certified | 328/658 | 91 / 567 | 47 / 47 | 91 |
| Total · certified | 291/606 | 86 / 520 | 51 / 42 | 86 |
| Spread · observed | 445/897 | 120 / 777 | 62 / 59 | 120 |
| Total · observed | 429/892 | 121 / 771 | 70 / 60 | 121 |

On certified totals the combined family vote was 51/86 on its directly matched games versus 42/86 for Kalshi. The remaining 520 calls used the common fixed forecast. The resulting all-game score was 291/606 against 300/606 for Kalshi. The flat expert vote reached 292/606. These results retain the full denominator.

[Registration and decision rules](family-consensus-registration.json) · [All 45 scorecards, matched uncertainty and direct/fallback counts](family-consensus-scorecards.json)

## Postseason history transfer

The local transfer tests the NCAA women’s last-four postseason idea against FBS bowl history, regular-season history, the fixed forecast and the native price control. The date audit matched postseason final scores to sources available before the held fixture. Original V15 issues for these historical replays are zero. The comparison includes winning and losing variants across both seasons.

| Best of the registered postseason policies after examining 2026 | Correct / graded | Matched model / Kalshi | Matched games |
|---|---:|---:|---:|
| Winner · bowl4 market equal | 671/901 | 559 / 591 | 780 |
| Spread · bowl4 defense only | 337/658 | 337 / 331 | 658 |
| Total · bowl2 distribution | 308/606 | 308 / 300 | 606 |

The highest count within these postseason policies was selected after viewing the held results. The expanded frozen-model table and other research families have separate comparisons. The missing 2024 native targets still prevent a canonical two-season historical ranking.

[Full transfer study](postseason/README.md) · [All postseason scorecards and paired uncertainty](postseason/postseason-scorecards.csv) · [Historical clock evidence](postseason/postseason-source-audit.json) · [Last completed production return](../../execution-latest.md) · [Dated weekly picks](../../forward/week.md) · [V156–V158 recovery](../../../v14/owner-status.md)

## Coverage of earlier research

The retained winner audit covered 7,992 policies on 901 completed fixtures. Another 64 scorecards reprice original pregame scalar forecasts against the current held contracts. The scalar cohort has zero original V15 exact-contract-side issues.

Of 269 registered V074 model states, 265 have 2026 rows. The source classifies 102,897 V074 rows as later-fitted reconstructions and 444 as missing or unqualified. The 2,724 retained 2024 files have no native FBS contracts for grading. These timing, target and archive gaps limit the historical claim.

[Winner and observed-contract archive audit](retained-winner-and-observed-archive-audit.json) · [Early issue sources, coverage and timing](early-issues-repriced-summary.json) · [64 repriced early-issue scorecards](early-issues-repriced-scorecards.csv) · [Verified package and production handoff](../v165-qualification/README.md)
