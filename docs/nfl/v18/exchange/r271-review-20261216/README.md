# NFL evidence review for R271

[Reviewed revision c712d893](https://github.com/alvaromendizabal/sports-edge-lab/tree/c712d893a9e3256a36af9d2aaa30d71c66855c00) · [Catalog](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/protocols/v18/contracts/exchange.csv) · [Current event rows](events.csv) · [Evidence log](../index.csv)

The previous review covered the repository before publication of R269. This revision adds 35 NFL files and leaves the other four projects unchanged. The review verified all 266 entries in the older ledger, ten catalog proposals and 16 indexed events across the NFL and NBA. The three missing V18 indexes remain pending. The review adds no fits, grades or approvals.

## What the NFL learned

[The R269 leaderboards](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/nfl/v18/r269-results/README.md) cover 285 games in 2025, including the 13 playoff games, and 208 exposed finals in 2026. Models used NFL training data only. The 2025 selections remain distinct from the historical maxima. There are zero independent forward grades in these results. R270 has no verified validation or replay ranking in this publication.

| Kalshi replay | 2025 first choice | Popular | Equal family | Validation points | Control | Active families |
|---|---:|---:|---:|---:|---:|---:|
| Spread, one hour | PyTorch 103/208 | 115/208 | 113/208 | 115/208 | 112/208 | 33 of 33 |
| Total, five minutes | ARDRegression 115/208 | 110/208 | 110/208 | 110/208 | 102/208 | 33 of 33 |

The [spread panel](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/nfl/v18/r269-results/R269-panels.csv) seated 3,227 delegates. The three votes agreed on 194 games. On totals the panel seated 3,273 delegates and the votes agreed on 200 games. The equal-family total used one control fallback. Both other totals votes were direct on all 208 games. Enlarging a roster can leave shared mistakes untouched. For the receiving FBS trial X18-FBS-01, compare the two voting rules on the same questions, record disagreement and count gains that come solely from fallback availability.

## Earlier NFL transfer trials

[The original R254 comparison](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/nfl/v18/exchange/r254-review-20261214/events.csv) used 2025 validation and weekly proxy lines without historical paired payouts. [R262](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/nfl/v18/exchange/r262-review-20261215/events.csv) retained the negative results. Both candidates made direct calls on all graded questions. The count gained or lost is relative to the market.

| Trial | Correct / graded | Incumbent | Market | Gained | Lost | Missing of 285 |
|---|---:|---:|---:|---:|---:|---:|
| X18-NFL-01 · One-hour spread, logistic recalibration | 133/251 | 155 | 150 | 42 | 59 | 34 |
| X18-NFL-02 · Five-minute total, residual calibration | 121/254 | 144 | 136 | 53 | 68 | 31 |

The spread permutation check gave an adjusted tail of 0.386. The total verifier correctly rejected a late record. Neither candidate qualifies for adoption. Keep the incumbent, ordinary direction and independent benchmark. Testing a price-aware correction to spread odds under X18-NFL-01-P1 or a total residual conditional on movement and age under X18-NFL-02-P1 requires its own new signed registration. Both designs remain proposals. Neither has a claimed result.

## What to carry forward

- [FBS V194](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/fbs/v17/status/v194-recovery-20261212.json) restored 257 cold starts in a study of 1,853 fixtures. No result cleared the multiple-test adjustment. Measure restored coverage separately from improved decisions on shared games.
- [NBA R1](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/nba/v18/production/README.md) selected Theil–Sen at 653/1,230 spreads and RANSAC at 677/1,241 totals on five-minute Kalshi validation. The [NBA dispersion transfer](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/nba/v18/exchange/r1-review-20261214/events.csv) scored 591/1,154 versus 604 pooled, 596 shuffled and 611 market. The shuffled control won against the transfer. Keep both pooled and shuffled alternatives.
- [NCAA men](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/ncaa/v15/research/2026-12-08-reviewed-225-transfer/README.md) recorded 882/1,605 for an inverse probability rule compared with 900 for the incumbent. The rule made five direct calls and none on exact quotes. Keep ordinary and reversed predictions paired on identical questions.
- [NCAA women R003](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/docs/ncaaw/v17/manifest.json) recorded 209/363 totals versus 187 for the control. Spread accuracy of 131/225 versus 129 relied on 165 fallbacks. These one-hour native Kalshi results came from the season used for selection. Report direct performance and its support alongside the complete record.

Only NFL data available at the decision time may enter a new local fit. Use expanding folds for the years 2022 through 2024. Freeze selections from 2025 before applying them to 2026. Polymarket US uses FanDuel alone for selection and its own US contracts for testing. Preserve weekly locks, flex versions and Circa. The [local evidence standard](https://github.com/alvaromendizabal/sports-edge-lab/blob/c712d893a9e3256a36af9d2aaa30d71c66855c00/protocols/v18/exchange.md) requires matched gains over both baselines, week-level uncertainty, adjustment for multiple comparisons, passing controls and an independently verified forward review before adoption.
