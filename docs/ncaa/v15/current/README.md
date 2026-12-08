# NCAA Division I basketball · December 7, 2026

The **10:30 p.m. Pacific issue** covers December 7–14. Each division’s board gives every available pick with its original issue time, the quote time where available, and the specific missing input for each remaining market. The men’s feed supplied 109 refreshed picks from 43 games. The women’s Kalshi catalog returned zero current events. Their last verified pregame prices are preserved. The two spreads that moved from the 10:25 p.m. signed checkpoint were Loyola Maryland +7.5 to +3.5 and Idaho +1.5 to −1.5.

| Division | Season fixtures | Finals | December 7–14 | Upcoming | Priced winner / spread / total |
|---|---:|---:|---|---:|---:|
| Men | [6,087](ncaam/fixtures.csv.gz) | 2,014 | [319 games and issue clocks](ncaam/picks-with-times.md) | 299 | 87 / 30 / 43 |
| Women | [5,786](ncaaw/fixtures.csv.gz) | 1,963 | [279 games and issue clocks](ncaaw/picks-with-times.md) | 261 | 68 / 2 / 3 |

All **323 quoted decisions** now show their original numeric gross payout. Among those, 233 are upcoming and 90 are on completed games. Fourteen additional completed winner forecasts have an original issue without an attached price. Both divisions’ boards retain the source clocks for the 104 issued decisions across all 38 completed fixtures. On eight of the recovered prices, the original pregame issue authenticates the price hash and a later archive supplies its numerical terms. The initial retrieval time for those eight is unknown. [All 323 quote and issue records](pregame-quote-issue-verification-dec07-2229.csv) · [87 historical payout recoveries](historical-signed-payouts-dec07-2229.csv) · [104 as-issued grades and every missing issue](as-issued-results-dec07-2230.csv) · [As-issued scorecards](as-issued-scorecards-dec07-2230.csv)

## 2026–27 matched validation

The contract selector maximizes the smaller gross payout across both executable sides, then the other payout, then ascending ticker. It uses no floor or cap. Certified spread and total rows have full-menu proof. Best-observed native rows have a verified pair at exact T−15. The earlier-provider tier uses the latest historical snapshot returned at or before cutoff. Every accuracy result compares the same games, contracts and settlements. Winners have 1,548 men’s and 1,559 women’s verified grades, with paired Kalshi prices available for 818 and 196 respectively.

| Division | Market | Evidence | Graded targets / finals | Model correct / paired | Kalshi correct / paired | Accuracy | Model only / Kalshi only | More for 70% |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Men | Winner | Verified | 1,548/2,014 | 591/818 | 586/818 | 72.2% | 8 / 3 | 0 |
| Men | Spread | Certified | 198/2,014 | 113/198 | 100/198 | 57.1% | 23 / 10 | 26 |
| Men | Spread | Best observed | 1,189/2,014 | 693/1,189 | 671/1,189 | 58.3% | 68 / 46 | 140 |
| Men | Total | Certified | 189/2,014 | 108/189 | 99/189 | 57.1% | 50 / 41 | 25 |
| Men | Total | Best observed | 1,206/2,014 | 688/1,206 | 680/1,206 | 57.0% | 8 / 0 | 157 |
| Women | Winner | Verified | 1,559/1,963 | 160/196 | 156/196 | 81.6% | 4 / 0 | 0 |
| Women | Spread | Certified | 102/1,963 | 61/102 | 55/102 | 59.8% | 12 / 6 | 11 |
| Women | Spread | Best observed | 374/1,963 | 251/374 | 248/374 | 67.1% | 8 / 5 | 11 |
| Women | Total | Certified | 71/1,963 | 44/71 | 40/71 | 62.0% | 4 / 0 | 6 |
| Women | Total | Best observed | 377/1,963 | 259/377 | 254/377 | 68.7% | 12 / 7 | 5 |

The newest signed evidence adds 19 earlier-provider pairs. That raises observed provider coverage to 3,777 men’s and 630 women’s priced game–markets. The six provider cohorts and all ten native cohorts account for **9,054 matched rows and 22,762 specifically identified gaps** across 3,977 finals. Some markets belong to multiple evidence classes. [All 16 paired scorecards and intervals](paired-validation-dec07/leaders.csv) · [All controls and contract IDs](paired-validation-dec07/cohorts.csv.gz) · [Every missing game, market and evidence class](paired-validation-dec07/missing-games.csv.gz) · [Missing-input counts by reason](paired-validation-dec07/missing-reasons.csv) · [Six native contract examples](native-contract-examples.csv)

## Historical model and transfer checks

All 3,487 signed 2026–27 forecast objects and 13,122 archive scorecards were checked against the newest signed returns, with separate men’s and women’s outcomes. The historical archive covers feature arms, feature selection, ablations, ensembles, calibrations and market blends. The women’s paired feature audit still has zero games with usable direct votes from both editions. [Historical archive](validation-2026-12-07-2020/README.md) · [Paired ablations](../research/2026-12-07-paired-features/README.md)

Three new receiving families tested team residuals, score-pair errors and confidence gates. The confidence search inspected 354,294 settings. The full-season maxima are selection-exposed retrospective results. Most of the best-observed men’s total model’s 688 correct calls came from its Kalshi fallback: it used its own model on 16 of 1,206 games and the control on 1,190. On 2024–25, the required spread and total samples have zero eligible pairs. The two-prior-season model champion remains unproven. [New challengers and weekly frozen choices](../research/2026-12-07-nfl-market-residuals/README.md) · [Proven contract selections](proven-best.md) · [Current leaders by contract class](best-observed.md)

A separate test chose curves using only 2025–26 results and then applied the choices to 2026–27. The men’s earlier regular-season spread leader tied Kalshi 17/34 in the subsequent tournament, then went 102/198 against 100/198 on current certified spreads. The newest edition independently repriced the retained challengers on all 19 newly observed contracts. [Earlier-season selections](../research/2026-12-07-prior-cohort-selectors/README.md) · [34 curve and eight earlier-score policies](../research/2026-12-07-2230-repricing/README.md) · [20 further retained policies](../research/2026-12-07-expanded-provider-cohort/README.md)

## Shared owner release

The replacement restores completed-game issues after a refresh, retains a verified winner settlement when an unchanged tip acquires a new schedule witness, and updates the combined progress display while both workers run. All seven qualification scenarios passed. The full-size replay processed 1,945/1,945 men’s and 799/799 women’s provider tasks with zero failed or remaining. The live owner reader verified all 323 priced entries on the merged boards. [Launch command, SHA-256 and progress display](launch.md) · [Qualification receipt](release.json) · [Newest signed production checkpoints](recovery.json) · [GitHub readback](verification.json)

## Actual pregame decisions on the 38 finals in this issue

The 20 men’s finals had 18/20 correct original winners, 11/17 spreads and 10/17 totals. The 18 women’s finals had 16/18 correct original winners, 6/16 spreads and 12/16 totals. At the original issue price, the men’s spread comparison was 11/17 against Kalshi’s 10/17 and the women’s spread comparison was 6/16 against 10/16. All 90 priced original issues have matched controls in the issue-time audit. These grades use actual pregame terms at their own source clocks. [All 114 decision slots](as-issued-results-dec07-2230.csv) · [Issued, priced and correct counts](as-issued-scorecards-dec07-2230.csv)

The complementary winner-market audit examined 26,670 native objects. It recovered zero additional bilateral exact-cutoff winner controls among 2,963 unpaired winner fixtures. The paired native winner populations remain 818 men’s and 196 women’s. Thirty-eight earlier-provider winner gap descriptions now identify the missing two-sided quote after schedule evidence was recovered. [Winner price and method audit](../research/2026-12-07-nfl-market-residuals/register-closeout.md) · [Missing inputs by market](paired-validation-dec07/missing-reasons.csv)

The closing FBS study tested three registered score-based policies independently on the men’s and women’s panels. Its 48 scorecards cover 27,162 decisions. The late NBA and FBS additions left every leading score and tie count unchanged. The final inventory verifies 15,576 complete comparisons from 18 families through external register entry 151. [Closing FBS validation](../research/2026-12-07-fbs173-binary-score-tail/README.md) · [Complete comparison inventory and verification](paired-validation-dec07/README.md)
