# NBA V18 R1 · Full score search

[Game Center](https://nba.janusforecast.com/) · [All panels](panels.csv) · [Top five](top-five.csv.gz) · [Algorithm leaders](algorithm-leaders.csv.gz) · [Votes](votes.csv) · [Price gaps](source-coverage.csv) · [Checks](verification.json)

**Neither spreads nor totals demonstrated 75% with broad coverage.** At five minutes before tipoff, the cutoff covering the most 2025–26 Kalshi games, the larger search added 21 correct spread calls and 17 correct total calls over the earlier screen on identical questions. The uncertainty intervals include zero. The reported leaders were selected on this validation season. Independent forward grades remain zero.

## Kalshi at five minutes

| 2025–26 validation | Spread | Total |
|---|---:|---:|
| Ranked model | Theil–Sen | RANSAC |
| Correct / graded | 653/1,230 (53.09%) | 677/1,241 (54.55%) |
| Graded / all finals | 1,230/1,322 (93.04%) | 1,241/1,322 (93.87%) |
| 95% Wilson interval | 50.30% to 55.86% | 51.77% to 57.30% |
| Exact and earlier quotes | 1,134 and 96 | 1,134 and 107 |
| Earlier screen | 632/1,230 | 660/1,241 |
| R1 alone right / screen alone right | 170 / 149 | 128 / 111 |
| Change vs screen, percentage points | +1.71 (−1.27 to +4.44) | +1.37 (−1.07 to +3.87) |
| Market control | 620/1,230 | 659/1,241 |
| R1 alone right / market alone right | 282 / 249 | 260 / 242 |
| Change vs market, percentage points | +2.68 (−0.56 to +6.05) | +1.45 (−2.09 to +4.78) |
| Model / control Brier loss, lower is better | 0.25781 / 0.24975 | 0.25213 / 0.24898 |
| Additional correct for 66.9%, 70%, 75% | 170, 208, 270 | 154, 192, 254 |

The control takes the shorter payout on the same contract. The model picked more correct sides, but the market assigned probabilities with lower mean squared error on both panels. The score forecasts used team history through 2024–25. Both five-minute leaders used the two quoted payouts at prediction time. The [model table](top-five.csv.gz) describes which input groups each version received.

**Correction to the earlier screen.** Recounting the actual calls gives 261 spread wins for the prior leader alone and 249 for the control alone. The corresponding total counts are 254 and 253. The earlier narrative misstated those cells. The prior correct counts and grades are unchanged.

## All Kalshi spread and total cutoffs

Each row starts with 1,322 finals. The market and R1 used the same games, line, settlement terms, paired prices and deadline within that row. Change from the earlier screen is measured in additional correct calls. A zero shortfall here means the percentage was reached only on the graded subset.

| Market | Before tipoff | R1 correct / graded | Market correct / graded | Ungraded | Change vs screen | More correct for 75% |
|---|---:|---:|---:|---:|---:|---:|
| Spread | 5d | — | — | 1,322 | — | — |
| Spread | 2d | 4/4 (100.00%) | 1/4 | 1,318 | +1 | 0 |
| Spread | 1d | 29/43 (67.44%) | 16/43 | 1,279 | +4 | 4 |
| Spread | 2h | 194/354 (54.80%) | 175/354 | 968 | +16 | 72 |
| Spread | 1h | 251/456 (55.04%) | 226/456 | 866 | +28 | 91 |
| Spread | 45m | 263/484 (54.34%) | 241/484 | 838 | +22 | 100 |
| Spread | 30m | 650/1,213 (53.59%) | 611/1,213 | 109 | +22 | 260 |
| Spread | 15m | 663/1,225 (54.12%) | 631/1,225 | 97 | +25 | 256 |
| Spread | 10m | 651/1,226 (53.10%) | 609/1,226 | 96 | +27 | 269 |
| Spread | 5m | 653/1,230 (53.09%) | 620/1,230 | 92 | +21 | 270 |
| Total | 5d | — | — | 1,322 | — | — |
| Total | 2d | 6/7 (85.71%) | 4/7 | 1,315 | +1 | 0 |
| Total | 1d | 37/53 (69.81%) | 29/53 | 1,269 | +5 | 3 |
| Total | 2h | 221/384 (57.55%) | 216/384 | 938 | +9 | 67 |
| Total | 1h | 277/495 (55.96%) | 267/495 | 827 | +12 | 95 |
| Total | 45m | 294/525 (56.00%) | 280/525 | 797 | +14 | 100 |
| Total | 30m | 678/1,216 (55.76%) | 652/1,216 | 106 | +18 | 234 |
| Total | 15m | 683/1,234 (55.35%) | 677/1,234 | 88 | +15 | 243 |
| Total | 10m | 680/1,236 (55.02%) | 671/1,236 | 86 | +18 | 247 |
| Total | 5m | 677/1,241 (54.55%) | 659/1,241 | 81 | +17 | 254 |

At two days the leaders had prices for only 4 spread and 7 total questions. At five days neither market had any qualifying questions. No venue and market combination qualified for a ten-cutoff ranking. The [available-cutoff comparison](available-clocks.csv) averages each fixed procedure equally over supported cutoffs and lists the counts behind those averages. [Cutoff support](cutoff-support.csv) lists the gaps. Repeated observations on a game are dependent. The [intersection checks](intersections.csv) distinguish shared games from common contract comparisons.

## Price and schedule audit

The archived calendar comprises 1,322 validation games and 1,231 test-season entries including the separate Cup final. Each game has 120 records across four venues, three markets and ten cutoffs. Recounting the 306,360 records found **36,702 gradeable validation questions across 43 of 120 panels**. Both archive checks used the same frozen quotes. The R1 run rechecked input files before election and did not request new prices. The earlier recovery pass used native bid/ask history and The Odds API, including alternate markets. [Archive sources](../coverage/source-summary.json) · [Preselection files](../coverage/refreshed/)

| Validation venue | Exact | Earlier | Late only | Missing | Timely / expected |
|---|---:|---:|---:|---:|---:|
| Kalshi | 13,595 | 3,649 | 19,016 | 3,400 | 17,244/39,660 |
| DraftKings Sportsbook | 0 | 19,458 | 20,202 | 0 | 19,458/39,660 |
| FanDuel Sportsbook | 0 | 0 | 0 | 39,660 | 0/39,660 |
| Polymarket US | 0 | 0 | 0 | 39,660 | 0/39,660 |

No venue filled another venue's gaps. Earlier quotes can be stale. Timely describes the quote snapshot in this reconstruction. A snapshot alone cannot certify live receipt, full menu coverage, executable depth or on-time delivery. For winner contracts, only the exact supported predicate is graded. [All source counts](source-coverage.csv) separate merged, provider and native histories. Use merged rows alone for totals. [Ungraded reasons](ungraded.csv) include priced questions with no eligible validation model. [Competition phases](by-phase.csv) keep the Cup final, play-in and playoffs distinct.

## What was trained

The 6,454 training games cover 2020–21 through 2024–25. Expanding training folds predicted seasons starting in 2022, 2023 and 2024. The last origin fit uses all five training seasons. Eligibility and selection use only 2025–26 results. The selection was frozen on December 15, 2026 at 03:30:46 Pacific (UTC−08:00) before the two historical replay calculations. There was no refit after selection.

- The 33 base algorithms each attempted 16 settings on every one of 1,023 nonempty subsets of ten feature groups. The registered grid covered 540,144 configurations. Of those, 540,132 succeeded as new work, 12 failed, zero were reused and zero remain pending. Across the four origins, 2,160,560 jobs succeeded and 16 failed. All 12 [excluded configurations](exclusions.csv) were Theil–Sen fits whose spatial median reached its iteration limit at one or more origins. The other 16,356 Theil–Sen configurations qualified.
- All 28 scikit-learn algorithms and the five additional families participated on each of the 16 supported spread panels and 16 supported total panels. The same score forecasts were repriced on supported winner questions. Classifier variants, targets and cutoffs earn no additional algorithm credit. Three expensive algorithms used training-only row caps. The grid included alternative preprocessing and target settings. It does not establish that every possible estimator, target or calibration method was optimized.
- Four cross-family rules and 132 member omissions produced 136 additional forecasts using earlier out-of-fold training evidence. The 816 meta fits are counted separately. The resulting 540,268 forecast procedures generated 78,338,860 validation policy rows and 66,443,779,444 repeated individual evaluations. The [algorithm counts](algorithm-counts.csv) and [algorithm leaders](algorithm-leaders.csv.gz) distinguish these units. Full numerical rank matrices and trial evidence remain private. The owner export lists every configuration and provides a read-only lookup for all native ranks.
- The score grid used **no prices during training**. It applied actual signed spreads, total thresholds and supported winner predicates when repricing. The [prediction variants](price-variants.csv) compare the score forecast, both payouts, earlier same-contract movement where available and a reversed total control. The [training-price audit](training-prices.csv) has 19,347 timely pairs out of 774,480 opportunities, with 21,143 late-only and 733,990 missing. Only 2024–25 contributed usable pairs, including 330 Kalshi winner observations and no Kalshi spread or total pairs. The [earlier paired training study](../studies/prices/README.md) is separate. A five-season paired-price training result is unavailable.
- The [earlier availability experiment](../studies/impact/README.md) changed five-minute Kalshi spreads from 549 to 544 correct among 1,085 matched grades (−0.461 percentage points) and totals from 555 to 563 among 1,087 (+0.736 points). Both intervals included zero. That conditional study used reconstructed player identities and availability clocks. Current injuries, confirmed starters, trades and assignment-level changes were outside the R1 score grid. See [input limitations](../inputs/README.md).

## Elections, disagreements and contributions

The five displayed candidates are distinct validation decision vectors, so their global ranks can skip numbers. The rank order uses correct count, comparable Brier loss and the registered stable tie break. The election permits up to 100 distinct feature subsets per family, with at least 5% pairwise disagreement among seated delegates in the same family. The audit checks the recorded election counts, selected identities, unique subsets, weighted points and ballot arithmetic. The compact export omits individual delegate decisions needed to repeat every diversity check.

Both five-minute Kalshi panels seated 3,300 delegates across 33 families. Each had 100 groups of identical ballots shared across families. The popular, equal-family and validation-weighted votes scored **620, 615 and 623 of 1,230** spreads, and **664, 658 and 660 of 1,241** totals. The equal-family total vote made 1,238 direct calls with 656 correct. A tied tally used the market fallback three times and got two right. The other five vote records at that cutoff had no fallback. A market fallback never earns direct vote credit. No vote fraction is treated as a win probability.

- [Votes](votes.csv) · [Turnout](turnout.csv) · [Question-level counts](ballot-counts.csv.gz) · [Family points](family-seats.csv) · [Delegate ranks](delegate-seats.csv.gz)
- [Paired comparisons](paired-comparisons.csv) · [Direct and full disagreements](disagreements.csv.gz) · [Removing a voting family](vote-contribution.csv.gz)
- [Drop-one ensemble contributions](ensemble-omissions.csv.gz) · [Feature removal summaries](feature-removals.csv.gz) · [Family stability](family-stability.csv) · [Monthly stability](by-month.csv.gz) · [Calibration bands](reliability.csv)

The report checks 784,740 matched removal comparisons, including 19,140 ensemble-member contrasts. At five minutes on Kalshi, keeping a member improved 124 of 396 spread comparisons, hurt 111 and tied 161. For totals it improved 137 of 528, hurt 183 and tied 208. Each comparison holds the forecast rule and eligible games fixed. These are repeated contrasts. They cannot be counted as independent replications.

## Uncertainty and selection pressure

The summary above uses 1,999 paired bootstrap samples by Pacific slate date, with all games on the date sampled together. The paired table applies two-sided slate sign tests and Holm correction within each cohort. For the 645 displayed validation contrasts, no spread or total comparison survived a 5% threshold. With one slate, no interval is reported. Sparse dates and repeated search limit the interpretation of every interval. The embedded R1 model rows retain their original 999-draw, source-date uncertainty fields. Their Holm correction is also limited to displayed comparisons.

The [registered shuffle audit](shuffle-check.csv) skipped all 43 panels because each exceeded its 10,000-policy limit. A [separate post hoc diagnostic](fixed-five-shuffle.csv) held the five displayed models and the market fixed, permuted outcomes within Pacific weeks 1,999 times and compared the largest gain over the market. At five minutes, raw one-sided values were 0.187 for spreads and 0.4555 for totals. No panel survived Holm adjustment. This narrower diagnostic leaves the full selection search uncorrected. The Bonferroni sensitivity column applies the full policy count to the slate-test p-values and has very low resolution. No result is evidence of an independently verified edge.

## 2026–27 historical replay

| Kalshi at five minutes | R1 spreads | Market | R1 totals | Market |
|---|---:|---:|---:|---:|
| 370 earlier finals | 171/355 | 174/355 | 179/355 | 196/355 |
| 11 later finals | 6/11 | 5/11 | 7/11 | 3/11 |

These games were already exposed. Neither cohort entered model or cutoff selection. On the original 370 games, 8,527 questions had timely prices but just 6,851 also had frozen model selections. On the 11 additions, the corresponding counts were 174 and 162. The 1,688 questions with prices and no qualifying selection stay ungraded for models. At the frozen snapshot 850 other calendar entries had no final in this study. Later assignments and results need their own dated evidence. No new weekly lock or verified forward issue was created.
