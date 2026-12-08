# NCAA Division I basketball · December 7, 2026

Men’s and women’s results use separate fixture ledgers and policy registries. The eight Pacific dates from December 7 through December 14 have 598 game rows. Each market shows a pick with its original issue and quote times or the input needed to issue one. The current boards were issued at 6:03:35 p.m. Pacific for men and 6:03:39 p.m. for women. Historical regrading used the official finals available that evening.

| Division | Announced / final | Games Dec 7–14 | Game-by-game picks and clocks | Full season | Exact T−15 results | Provider-observed results |
|---|---:|---:|---|---|---|---|
| Men | 6,087 / 2,003 | 319 | [Daily boards](ncaam/README.md) · [Picks and clocks](ncaam/picks-with-times.md) | [All fixture rows](ncaam/fixtures.csv.gz) | [Validation and gaps](ncaam/exact-regrade/README.md) | [Matched scorecard](ncaam/provider-scorecard.md) |
| Women | 5,786 / 1,958 | 279 | [Daily boards](ncaaw/README.md) · [Picks and clocks](ncaaw/picks-with-times.md) | [All fixture rows](ncaaw/fixtures.csv.gz) | [Validation and gaps](ncaaw/exact-regrade/README.md) | [Matched scorecard](ncaaw/provider-scorecard.md) |

[SHA-256-guarded shared launch and stage guide](launch.md) · [Release qualification](release.json) · [Delivery verification](verification.json)

## Original forecasts repriced on native T−15 evidence

Coverage counts are settled targets among completed games. Certified spread and total rows require proof that the chosen contract maximized the smaller of the two gross payouts across the whole eligible market. Best-observed rows include certified games and retain the strongest verified pair where the full menu could not be established. In the matched column, the first number is the saved model’s correct count, the second is Kalshi’s, and the denominator is identical. The selector maximized the smaller payout without a floor or cap. [Men’s contract examples](ncaam/target_examples.json) · [Women’s contract examples](ncaaw/target_examples.json).

| Division | Target | Target coverage / finals | Saved correct / graded | Saved vs Kalshi / matched | More correct for 70% on saved cohort |
|---|---|---:|---:|---:|---:|
| Men | Verified winner | 1,548/2,003 | 109/156 (69.9%) | 79 vs 86 / 119 | 1 |
| Men | Certified spread | 198/2,003 | 50/90 (55.6%) | 50 vs 50 / 90 | 13 |
| Men | Best-observed spread | 1,189/2,003 | 88/152 (57.9%) | 88 vs 86 / 152 | 19 |
| Men | Certified total | 189/2,003 | 17/40 (42.5%) | 17 vs 23 / 40 | 11 |
| Men | Best-observed total | 1,206/2,003 | 65/153 (42.5%) | 65 vs 81 / 153 | 43 |
| Women | Verified winner | 1,559/1,958 | 115/144 (79.9%) | 63 vs 64 / 88 | 0 |
| Women | Certified spread | 102/1,958 | 24/36 (66.7%) | 24 vs 19 / 36 | 2 |
| Women | Best-observed spread | 374/1,958 | 76/128 (59.4%) | 76 vs 85 / 128 | 14 |
| Women | Certified total | 71/1,958 | 14/23 (60.9%) | 14 vs 11 / 23 | 3 |
| Women | Best-observed total | 377/1,958 | 95/134 (70.9%) | 95 vs 90 / 134 | 0 |

## Kalshi through The Odds API

New requests used the existing subscription with `bookmakers=kalshi`. There were 506 men’s and 500 women’s bulk historical request times, with 1,590 and 326 event-level requests covering primary and alternate markets. For each fixture the study uses the latest eligible provider snapshot at or before the established T−15 cutoff. Its quote clock can precede T−15. These observations add no newly certified exact-cutoff prices. An independent replay reproduced all 2,531 selected historical spread and total pairs and all 59 newly quoted pregame pairs. Named complementary half-point contracts carry official-score outcomes. Equal-price controls require known native NO orientation.

| Division | Market | Paired targets | Timely saved forecast correct / graded | Saved vs Kalshi / matched | Kalshi on all price-resolved controls |
|---|---|---:|---:|---:|---:|
| Men | Winner | 1,115 | 104/154 | 104 vs 108 / 152 | 813/1,111 |
| Men | Spread | 988 | 84/146 | 84 vs 74 / 144 | 540/980 |
| Men | Total | 1,200 | 69/158 | 67 vs 87 / 156 | 611/1,179 |
| Women | Winner | 149 | 21/26 | 21 vs 21 / 26 | 128/149 |
| Women | Spread | 130 | 11/25 | 11 vs 12 / 25 | 73/126 |
| Women | Total | 213 | 22/32 | 22 vs 17 / 32 | 105/193 |

[Men’s selected provider targets](ncaam/provider-targets.csv) · [Men’s missing games and inputs](ncaam/provider-gaps.csv.gz) · [Women’s selected provider targets](ncaaw/provider-targets.csv) · [Women’s missing games and inputs](ncaaw/provider-gaps.csv.gz)

At 6:36:55 p.m. Pacific, qualification had five more men’s official finals. Their 14 observed selections add five winners, four spreads and five totals. That brings the later men’s coverage to 1,120 winners, 992 spreads and 1,205 totals. The later selections have individual outcomes, controls and clocks. [Five later finals](later-finals/README.md).

**Schedule repair.** Pregame school publications resolved eight historical men’s tip times. Seven games yielded a winner, spread and total selection. Those 21 provider targets are included above. The dated target and source tables explain the unresolved Liberty–High Point minute and the missing Bethesda–Hawaiʻi market. [School schedule evidence and incremental results](ncaam/school-tip-recovery/README.md)

## What the model archive showed

[Best observed accuracy on the full common control populations](best-observed.md) · [Receiver transfer results and all 86 source records](../research/2026-12-07/receiver-panel/README.md)

The audit verified 6,485 distinct signed forecast files. Of the 3,487 covering 2026–27, 1,027 men’s and 73 women’s standalone files supplied a direct graded decision, with 18 more men’s and one women’s paired team-score recipe. The archive comparison covered feature selection and ablations, saved fits, calibrated predictions, blends and family ensembles. A separate frozen-component comparison tested residual distributions, single components, weighted and equal blends, agreement rules and a two-point gate. Each receiver kept its own cutoffs and contracts. Current-season rankings are selection-exposed. The evidence has yet to establish a two-holdout-season predictive winner for either division.

[Best archive and matched-control results](../research/2026-12-07-evening/results.md) · [Recovered historical receipts](../research/2026-12-07-evening/recovery-audit.md) · [Earlier weekly transfer results](../research/2026-12-07/README.md)

The receiver panel added 56 comparisons across both divisions. The separately registered NFL separate-team total rule added 12 more, with five-game shrinkage as its primary setting. [Separate-team total test](../research/2026-12-07-evening/separate-team-totals/README.md). The independent two-season tournament study accounts for 268 games across four brackets. The 2024–25 spread and total products were unlisted. In 2025–26, historical provider observations supported 35 men’s spreads and 41 totals, and 36 women’s spreads and 64 totals. Each prior season has its own fixture accounting, clock checks and control results. [Historical tournament scorecards](../research/2026-12-07/historical-tournament/README.md)

## Why games have no certified grade

| Division | Target | Finals missing a grade | Specific evidence missing |
|---|---|---:|---|
| Men | Verified winner | 455 | native winner identity missing (441), unknown tip time (9), native and official settlement not jointly verified (5) |
| Men | Certified spread | 1,805 | market-wide choice unresolved (991), as-of schedule witness missing (699), native event/menu mapping unavailable (50), known native event and schedule; paired ask recovery deferred (44), no verified two-sided cutoff quote (12), unknown tip time (9) |
| Men | Best-observed spread | 814 | as-of schedule witness missing (699), native event/menu mapping unavailable (50), known native event and schedule; paired ask recovery deferred (44), no verified two-sided cutoff quote (12), unknown tip time (9) |
| Men | Certified total | 1,814 | market-wide choice unresolved (1,017), as-of schedule witness missing (699), no verified two-sided cutoff quote (45), native event/menu mapping unavailable (44), unknown tip time (9) |
| Men | Best-observed total | 797 | as-of schedule witness missing (699), no verified two-sided cutoff quote (45), native event/menu mapping unavailable (44), unknown tip time (9) |
| Women | Verified winner | 399 | native winner identity missing (391), native and official settlement not jointly verified (8) |
| Women | Certified spread | 1,856 | as-of schedule witness missing (1,504), market-wide choice unresolved (272), native event/menu mapping unavailable (41), no verified two-sided cutoff quote (34), known native event and schedule; paired ask recovery deferred (5) |
| Women | Best-observed spread | 1,584 | as-of schedule witness missing (1,504), native event/menu mapping unavailable (41), no verified two-sided cutoff quote (34), known native event and schedule; paired ask recovery deferred (5) |
| Women | Certified total | 1,887 | as-of schedule witness missing (1,504), market-wide choice unresolved (306), no verified two-sided cutoff quote (54), native event/menu mapping unavailable (23) |
| Women | Best-observed total | 1,581 | as-of schedule witness missing (1,504), no verified two-sided cutoff quote (54), native event/menu mapping unavailable (23) |

The school-source repair identifies the proven start for eight games counted as missing a tip in the exact archive. The associated new provider snapshots still precede the required exact price clock. Every ungraded game retains its identifier and evidence gap in the linked ledgers. The available NCAA schedules include announced fixtures and named postseason games. Newly announced games and unresolved tournament slots can change the census.
