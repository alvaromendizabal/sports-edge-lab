# Shared NCAA weekly dashboard owner · December 8, 2026

Both divisions qualified at **1:00:48 PM Pacific**. The executable and its guarded launcher were uploaded to the project, and both shared launch pointers passed readback at **1:01:52 PM Pacific**. The owner launches the next main run.

[Open the weekly dashboard](../../dashboard/README.md) · [All December 8–15 picks and quote clocks](quotes-1244/README.md) · [All current NCAA games and Kalshi listings](season-1236/README.md) · [Machine-readable release verification](weekly-dashboard-owner-verification.json)

## What changed in this release

- Running the dashboard command twice can safely replace an older dashboard. After the next main run, the launcher reads both signed division returns, rebuilds the reports from those returns and prints the paths to the saved dashboard and tables.
- The dashboard shows 11,862 pairs of projected team scores across 11,878 archived fixtures. It includes every announced week, 3,624 Kalshi game entries, original picks and issue clocks, and the evidence for each compared market.
- All 157 original eligible pre-cutoff sides have a matched control and original issue time. Men's and women's original tickets total 92 and 65 respectively. The season replay uses a broader historical population.
- On the same matched contracts, the new men's weekly correction gained one correct winner and two correct spreads over the previous observed leaders. The weekly correction estimates the effect of a T−120 college score probability using outcomes already settled at each Monday lock. The women’s linear-margin winner policy used its own direction on 9/322 games, scoring 6/9 against Kalshi’s 2/9. Its spread policy supplied 24/438 directions, scoring 15/24 against 12/24. The remaining games used the market fallback.

## Current-season validation

| Division | Market | Best observed model | Correct / graded | Kalshi correct / graded | Missing finals |
| --- | --- | --- | ---: | ---: | ---: |
| Men | Winner | Weekly ridge score correction | 1,062/1,454 (73.04%) | 1,054/1,454 | 560 |
| Men | Spread | Weekly ridge score correction | 877/1,541 (56.91%) | 854/1,541 | 473 |
| Men | Total | Saved or prior team scores | 900/1,605 (56.07%) | 881/1,605 | 409 |
| Women | Winner | Linear margin, 60% market confidence ceiling | 263/322 (81.68%) | 259/322 | 1,645 |
| Women | Spread | Linear margin, 55% market confidence ceiling | 285/438 (65.07%) | 282/438 | 1,529 |
| Women | Total | Prior-season team residual | 332/519 (63.97%) | 326/519 | 1,448 |

The all-season outright replay scored 1,451 of 2,014 men's finals and 1,421 of 1,967 women's finals. For a matched market grade, the receiver also requires a same-game, same-contract Kalshi control. Of the 5,879 matched rows, 4,160 have exact T−15 quotes and 1,719 have earlier eligible observations. Market-wide proof of the highest smaller payout is available for 560 spread or total selections, and 1,014 winner controls are verified. The 6,064 other completed game-markets carry their individual reason. No spread or total model reached 70%. Comparative superiority over Kalshi remains unproven.

[Market controls, exact and certified subsets, and every missing game](../../research/2026-12-08-through-213/README.md) · [Historical features, ablations, blends, calibration and cross-sport coverage](../../research/2026-12-08-through-213/historical-methods.md) · [Original issue scorecards](../../research/2026-12-08-original-cutoff-issues/README.md)

A follow-up on NFL #214 and NBA #215 rechecked 3,981 fixture memberships and 29,395 model directions. It added 180 scorecards. Forty-seven men’s and 13 women’s games had verified winner controls and certified menus for both other markets. No leader changed. [Same-game intersection, strict median ensembles and original college score distributions](../../research/2026-12-08-through-213/post213/README.md)

The independent archive recheck reviewed 596 of 596 retained market fragments and 55 complete provider responses spanning 2,946 event occurrences. It recovered 35 earlier diagnostic prices already superseded by closer observations. The recheck verified zero additional eligible controls for missing grades. [All targets, source receipts, schedule changes and candidate pairs](../../research/2026-12-08-broad-snapshot-recheck/README.md)

## Eight-day board

At 12:44:38 p.m. Pacific the subscriber edition covered 344 men's and 294 women's games, with 272 priced picks and a named missing input for each of 1,642 other slots. The edition contains 175 fresh issues, 88 retained observations and nine original issues from games already underway. Each spread and total maximizes the smaller available gross payout across both sides among observed lines, with no floor or cap. The dashboard retains both the bookmaker quote clock and original issue clock. The verified 80-request edition reported 302 subscription credits. An earlier capture failed while saving receipts, and its credit usage could not be verified.

## Execution and saved inputs

| Stage and substage | Complete | Remaining |
| --- | ---: | ---: |
| Most recent owner-launched run, stages | 16/16 | 0 |
| Men’s provider queue | 2,181/2,181 | 0 |
| Women’s provider queue | 860/860 | 0 |
| NCAA division-date scoreboards | 392/392 | 0 |
| Kalshi listing pages | 12/12 | 0 |
| Subscriber receipt readbacks, including 76 event menus | 80/80 | 0 |
| Board slots with a pick or named gap | 1,914/1,914 | 0 |
| Completed game-market rows checked | 11,943/11,943 | 0 |
| Weekly division pages | 42/42 | 0 |
| Package tests | 47/47 | 0 |
| Real release scenarios | 7/7 | 0 |
| Independently compared replay tables | 26/26 | 0 |

Seven SageMaker cases exercised the shared start, warm restart, interruption, resume, men's only, women's only and replay of both signed production checkpoints. The release checked 353 package members. The 26 replay table comparisons cover all six leading models, game-level grades, original issues, Kalshi games and listings, and the new policies, ballots and weekly locks. The weekly fits had 249 floating-point differences between environments. The largest absolute change was 5e-16. All model directions, outcomes, controls, cutoffs and training counts matched exactly.

| File | SHA-256 |
| --- | --- |
| Shared executable | `186a37650a7f2ea03500a04cdce2ee4c2252d15aa86eb9819f9840413bd2e455` |
| Guarded launcher | `d881ee1b91918a6053d4fbf1e37a34e55ddec5b6ebe1b0ced2a46ad2d0765225` |
| Interactive dashboard | `31c0e2cd77eaa8833a88b4709c010c5f373fd6c66490ec99110063a8b9ca2a24` |
| Season table archive | `2fb0e13fd29806be772b068ab62d9ac4d19c05c449484392b759222db999142c` |
| Qualification receipt | `34548d7322a7c801c0c9c26c90699b8159e7515951981e91b433282cf793b6bb` |

[Men’s signed production input](../../owner-runs/ncaam/20261208T202609482320Z/README.md) · [Women’s signed production input](../../owner-runs/ncaaw/20261208T202542324316Z/README.md)
