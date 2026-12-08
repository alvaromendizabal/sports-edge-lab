# NFL 2026 validation and 14 new Week 14 totals picks

The first model to improve this edition’s ordinary totals lead used an NFL team-score distribution and a correction trained on 2025 Kalshi prices and settlements. It called **118 of 193 completed-game totals correctly (61.14%)**, six more than the previous weekly stack. Kalshi’s shorter-payout side called 101 of the same 193 correctly. The model still needs 18 additional correct calls on this population to reach 70%.

| Market and best ordinary setting | Observed correct / wrong / graded | Matched Kalshi | Observed 95% Wilson interval | Exact T−15 model / control | Market-wide certified model / control |
|---|---|---|---|---|---|
| Winner · reviewed team residual | 139 / 53 / 192 (72.40%) | 130/192 | 65.68–78.23% | 138/191 and 129/191 | 138/191 and 129/191 |
| Spread · reviewed Huber/Ridge confidence | 116 / 77 / 193 (60.10%) | 100/193 | 53.06–66.75% | 115/192 and 99/192 | 108/178 and 91/178 |
| Total · prior-season price correction | **118 / 75 / 193 (61.14%)** | **101/193** | **54.11–67.74%** | **118/192 and 101/192** | **105/175 and 89/175** |

All 193 games had a paired winner, spread and total. The Giants–Washington tie has no binary winner grade. Dallas–Seattle supplied the three earlier observations. Fourteen exact spreads and 17 exact totals lack proof of the maximum payout across the entire native menu. The earlier-week winner and spread selectors scored 137/191 and 103/192 on exact T−15. No model has proven-best status. The inverse totals diagnostic reached 122/192 with a direction suggested after examining 2026. [Previous ordinary leaders and controlled feature comparisons](../../v15-owner-20261208-1100/validation/README.md) · [All omissions by fixture](../../v15-full-season-20261208/validation/all-missing-by-population.csv)

## What explains the totals gain

The score model trained through 2024 supplied the prior-season calibration inputs. A second model trained through 2025 supplied the 2026 forecasts. Repricing their saved joint distributions reproduced all 575 prior exact 2026 probabilities and 27 direct 2025 probabilities. Signed terms and time-qualified inputs also allowed fresh pricing of all three Dallas–Seattle contracts, plus 16 additional spreads and 17 totals from 2025.

Following the unadjusted model directly got 80/193 totals right. The 2025 fit learned to reduce the probability of Over when the score distribution assigned more weight to Over than the market did. Across 2026 the correction gained 50 games Kalshi missed and lost 33 it called. A market intercept alone got 102/193 right. The calibrated model called 78 of 130 Over picks correctly and 40 of 63 Under picks correctly. Its week-resampled 95% interval for the observed advantage over Kalshi spanned −0.52 to +17.35 percentage points.

Only 20 of 131 priced prior-season totals provided time-witnessed score-model inputs. The other 111 contributed a market offset and zero model signal. A second optimizer reproduced all 578 calibrated 2026 decisions across the three markets. Removing every 2025 total in turn preserved the negative coefficient in all 131 fits. Resulting 2026 scores ranged from 109 to 120 correct out of 193. This post-result sensitivity did not change the fitted policy. Its comparison still carries the exposure of a previously reviewed season.

The saved archive contained 44 sport-only probability variants in eight estimator families. At least one member had a matched, direct forecast on 179/192 winners and 180/193 spreads and totals. The new weekly combination required 32 strictly earlier current-season settlements and froze on Pacific Monday. It called 125/192 winners, 98/193 spreads and 106/193 totals, against 130, 100 and 101 for Kalshi. The preseason correction scored 128/192 winners and 87/193 spreads. The additional NFL comparisons retain the previous winner and spread leaders.

## Original issue clocks and prospective coverage

All 578 reconstructed 2026 score-law inputs passed the T−120 feature-availability gate. Historical independent T−120 issue records for this same fitted member total zero. A separate as-of incumbent had a recorded forecast by T−120 on nine contracts per market. Across older policies six independent calls have settled, all on the same three Dallas–Seattle contracts.

The new totals policy issued 14 pregame picks on December 8 at 11:37:22 a.m. Pacific using the fresh 11:32:58 a.m. paired prices. Its first forward issues all await settlement. Chargers–Raiders had no current paired total. [All 15 upcoming statuses and the 14 prospective picks](week14-totals-issues.csv)

The December 8 production return at 11:15 a.m. Pacific supplied 993 distinct settled game-markets across 2025 and 2026. Thirteen registered rules supplied 117 scorecards and 7,514 held decisions. Reversing the final held week’s outcomes preserved all predictions. The 2024 archive still has no verified pricing for canonical two-season selection. NCAA transfer records 196–197 and FBS record 200 supplied the two-hour gate and earlier-only calibration comparison. FBS 198 and NFL 199 supplied the reference for prior-only elections and matched feature comparisons. [Trial registration published before scoring](registration.json)

## Download the verified tables

[All 117 scorecards](scorecards.csv.gz) · [7,514 held calls](game-votes.csv.gz) and [their column order](policy-order.json) · [39 NFL market-week freezes for three variants](weekly-freezes.csv.gz) · [Forecast input support by season](support-summary.csv) · [Live ledger verification for all 993 graded rows](custody.json) · [Full original issue and settlement ledger, including prices, source hashes and clocks](original-total-issues.csv)

## Supplemental comparison of NCAA records 201–202

The NCAA men's and women's records returned a policy that uses a sport forecast when a direct archived component is missing. After registering the NFL version, all 44 full-weight, original-direction archived probability variants were evaluated with the same recovered NFL team-score model as their common fallback. They cover 16 winner, 20 spread and eight total settings. At least one direct model opinion was available on 179 winners and 180 spreads and totals. Every game with a graded contract received a pick.

The best measured settings within this group scored **120/192 winners**, **106/193 spreads** and **85/193 totals** against Kalshi's 130, 100 and 101. The first-listed tied or winning settings were the raw football-control ridge for winners, the calibrated football-control ridge for spreads and raw Extra Trees for totals. The spread setting used its archive opinion on 180 games, with the sport fallback on 13. It recovered 56 Kalshi misses while giving up 50 Kalshi wins. The separate Monday nominee, selected from earlier settled matches, scored 113/192 winners, 100/193 spreads and 81/193 totals. The primary season leaders remain unchanged. The test produced 141 population scorecards and 39 weekly nominations. It issued zero forward picks. [Preregistration](sport-fallback-registration.json) · [All 141 scorecards](sport-fallback-cards.csv) · [Every fixture, direct flag and fallback pick](sport-fallback-votes.csv.gz) · [Member order](sport-fallback-order.json) · [Weekly nomination clocks](sport-fallback-weekly.csv)

### Challenger intake and replay

The main score-law study froze its challenger list at 19:32:14 UTC on December 8. The supplemental intake closed at 19:45:38 UTC when [registration #824](https://github.com/alvaromendizabal/sports-edge-lab/pull/824) merged. The ledger then contained NCAA donor records 201 and 202 and our own primary result. Its exact Git blob was `b114259b1bd7ea395b1174cabed6cd0fdbbda85e`. The two NCAA donors specified the same transferring method. The NFL comparison therefore ran one set of 44 archived objects and three Monday nominees.

| Later donor | Disposition for this frozen NFL release |
| --- | --- |
| NBA `NBA_V15_CONTINUOUS_120_PRIOR_RECEIVER_V1` | Entered after cutoff. The primary study already tested a prior-year T−120 calibration on the NFL score/rest law. The NBA report included 24 paired comparisons of raw and calibrated variants. An equivalent NFL vector for every family has not been established. |
| NBA `NBA_V15_WEEKLY_ARCHIVED_FAMILY_ELECTION_R1` | Entered after cutoff. The NFL supplement already tested an earlier-settled 32-match Monday election. NBA used two timing lanes and a different family roster. Numerical equivalence is unestablished. |
| NCAA `NCAA_V15_POST200_NBA204_PRIOR_NOMINATED_THREE_FAMILIES_R1_NCAAM` and `NCAA_V15_POST200_NBA204_PRIOR_NOMINATED_THREE_FAMILIES_R1_NCAAW` | Both reports appeared at 19:56:04 UTC. They applied the same three-family design to different college datasets, with full, forecast-only and residual-only prior calibration and separate recorded and chronological timing lanes. The NFL registration did not include this joint procedure. There are zero comparable NFL grades for that specific method in this release. |

The standalone replay opens the qualified private owner and cold-return votes, checks their SHA-256 digests and verifies every new table against its published Git blob. Qualification reproduced all four outputs from a fresh directory and an existing directory and rejected each altered parent. [Qualification receipt](late-transfer-qualification.json)

```bash
python3 late_transfer_replay.py \
  --owner NFL_V15_FULL_OWNER_37e3655a799d.pyz \
  --votes game-votes.csv \
  --output NFL_201_202_fallback_results
```
