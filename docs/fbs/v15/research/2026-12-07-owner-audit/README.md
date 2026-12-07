# FBS 2026 season audit · December 7

The 10:38 a.m. Pacific V160 production return covers 901 completed FBS-involved fixtures. This independent regrade recovered every fixed-model decision from its saved probability on the selected contract. It checked each result against both the published game score and the native settlement. All grades below are retrospective cutoff-valid replays. The 48 remaining fixtures and slots stay on the season ledger.

| Market and proof | Finals | Paired asks | Selected and graded | Unresolved target | Fixed model correct–wrong | Accuracy (95% Wilson) | Matched model / Kalshi (games) | Extra correct to 70% on graded games |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Winner | 901 | 780 | 901 | 0 | 670–231 | 74.4% (71.4–77.1%) | 558 / 591 (780) | 0 |
| Certified spread | 901 | 897 | 621 | 280 | 314–307 | 50.6% (46.6–54.5%) | 314 / 315 (621) | 121 |
| Certified total | 901 | 892 | 558 | 343 | 257–301 | 46.1% (42.0–50.2%) | 257 / 270 (558) | 134 |
| Best observed spread | 901 | 897 | 897 | 4 | 446–451 | 49.7% (46.5–53.0%) | 446 / 458 (897) | 182 |
| Best observed total | 901 | 892 | 892 | 9 | 422–470 | 47.3% (44.1–50.6%) | 422 / 444 (892) | 203 |

The paired-ask column counts fixtures with at least one eligible opposing pair. A certified line also requires proof that no rival can outrank it. Of 280 unresolved spreads, 276 have an observed line and four have no exact pair. Of 343 unresolved totals, 334 have an observed line and nine have no exact pair. The rival ledger names 1,944 entries still needing an exact pair or tighter bound. The 121 missing winner controls were left out of both sides of the matched winner comparison. Full-season certified spread and total accuracy remains unavailable. [Every fixture](../../current/season.csv) · [Each pick and target](../../current/targets-and-picks.csv.gz) · [Each missing market](../../current/coverage-gaps.csv.gz) · [Rival tickers](../../current/rival-quote-gaps.csv.gz)

## Comparing the same games in all three markets

The primary figures above use all available games per market. These additional comparisons hold the set of games fixed across winner, spread and total as well as across the model and exchange. The receipt lists the fixture IDs for both intersections.

| Line proof required in both markets | Games with all three matched | Winner model / Kalshi | Spread model / Kalshi | Total model / Kalshi |
|---|---:|---:|---:|---:|
| Certified | 434 | 314 / 327 | 218 / 217 | 188 / 210 |
| At least one observed pair | 772 | 552 / 584 | 379 / 390 | 350 / 380 |

The prior unrestricted 2026 search found 704/901 winners, 337/621 certified spreads and 287/558 certified totals. Those policies were chosen after inspecting 2026 performance. Kalshi scored 591/780 outright on the matched row set (the highest-observed model scored 593/780), 315/621 on spreads and 270/558 on totals. The historical selection remains provisional because the 2024 season has zero graded native targets. [Policy search, trials, uncertainty and fallbacks](../v160/policy-leaderboard.md) · [Annual validation](../../current/historical-validation-weights.csv)

## Target and settlement checks

All 4,745 expected fixture, market and proof combinations are present. Of those, 3,869 contained selected targets, 636 had unresolved evidence and 240 were pending. A certified selection also appears in its observed cohort. The audit checked every selected contract’s signed team or total label, fixture score, native result, saved side and timing class. For every usable ask pair it checked the exact reciprocal payout, quote clock, shorter-payout control and native NO tie rule. Across certified contracts, 75 spreads and 42 totals had a lower gross payout below 1.86. Nine certified spreads and five certified totals had equal purchase asks.

For the December 4 Big 12 final, the spread audit ranked all 22 exact pairs, excluded two unavailable contracts and proved the lower ask bounds for the seven remaining rivals could not beat the leader. The selected line was Utah −1.5 against Texas Tech +1.5. The total audit ranked 12 exact pairs and ruled out seven rivals by their bounds, selecting 62.5. Utah won 34–33. The model correctly picked Utah to win and missed Utah −1.5 and Under 62.5. The higher-ask control got all three right. [Source menus, signed sides, clocks and settlement](../../current/texas-tech-utah.json)

The schedule retains the ten completed conference finals, 41 named upcoming fixtures and seven open postseason slots. Army–Navy is the only FBS-involved game December 7–14. Navy Athletics lists a noon Pacific kickoff on Saturday, December 12. The decision time is 11:45 a.m. Pacific. The first FBS bowl games are December 15. [Forward picks and original issue clocks](../../forward/week.md) · [Navy game notes](https://navysports.com/news/2026/12/7/football-the-greatest-rivalry-in-sports-returns-saturday-as-army-and-navy-meet-for-127th-time.aspx) · [NCAA bowl schedule](https://www.ncaa.com/news/football/article/2026-12-06/2026-27-college-football-bowl-game-schedule-scores-tv-channels-times)

Run the following from this commit’s repository root to reproduce the receipt. The input hashes identify the exact production files used.

```bash
python3 docs/fbs/v15/research/2026-12-07-owner-audit/reconcile.py --current docs/fbs/v15/current --out /tmp/fbs-dec07-verified.json && cmp /tmp/fbs-dec07-verified.json docs/fbs/v15/research/2026-12-07-owner-audit/receipt.json
```

[Regrade receipt and fixture IDs](receipt.json) · [Independent regrade code](reconcile.py) · [Production status](../../execution-latest.md)

## What still prevents a market-wide selection

We checked all 43,435 spread and total contracts across the 901 finals. The audit verified 2,728 native response references and intersected the quote ranges from both owner returns. No additional fixture could be certified. Among the 280 open spreads, 276 have an exact pair and a rival that could beat it. Four have no verified pair. Among the 343 open totals, 334 have an exact pair with a possible better rival and nine have no verified pair. One rival alone prevents certification for 108 observed spreads and 132 observed totals.

[Evidence by fixture](bounds/fbs-bound-audit-fixtures.csv) · [Bounds and native-source checks](bounds/fbs-bound-audit.json) · [Audit implementation](bounds/recheck_fbs_bounds.py) · [Independent 2024–26 target selection check](selector-audit.json)

## Owner release V161

V160 is the latest completed production owner. V161 passed bounded cold startup, checkpoint interruption, and resume on the FBS owner with its qualification cache set aside. Its executable and guarded launcher matched byte for byte on both durable locations. The cold entry returned 75 after 35.0 seconds. The resumed entry restored 4 checkpoint groups and exited 0 after 23.1 seconds. The reconstructed return contained 46 verified research files and 33 public files. The owner controls the production launch.

The release binds three newly registered challenger policies to the existing six-stage owner. On a new launch it refreshes the schedule and issue records, reuses native checks with identical inputs, rechecks changed targets, and recomputes the challenger comparisons when their inputs change. Negative findings remain in the transfer ledger. Earlier production, the stopped V157 invocation, and the recovered V158 auxiliary tasks retain their original evidence identities.

[Cold and resumed verification](qualification.json) · [V156–V160 recovery](owner-recovery.json) · [Two-point rule](../two-point-gate-20261207/README.md) · [Neighboring-strike tests](../native-neighbors-20261207/README.md)
