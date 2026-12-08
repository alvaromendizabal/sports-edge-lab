# NBA scorecard · 2026-12-07 Pacific

Verified production return as of 2026-12-08T02:47:48.804383Z. [Live pregame board](upcoming.md) · [Immutable return](../owner-runs/20261208T024614.297597Z-8f7869/README.md)

337/337 official finals scanned. The season ledger contains 1231 fixture slots. The first table uses verified exact T−15 prices. The separate provider table uses the latest historical snapshot at or before T−15. The highest-scoring recipes were compared on current-season results.

| Target | Selected / finals | Base correct / graded | Best correct / graded | Wrong | Accuracy (95% Wilson interval) | Matched Kalshi | Model only / market only correct | More correct for 70% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Spread · proven best | 259/337 | 145/258 | 153/258 | 105 | 59.3% (53.2%–65.1%) | 147/258 | 60 / 54 | 28 |
| Spread · best observed | 337/337 | 180/336 | 195/336 | 141 | 58.0% (52.7%–63.2%) | 182/336 | 82 / 69 | 41 |
| Total · proven best | 126/337 | 70/126 | 74/126 | 52 | 58.7% (50.0%–66.9%) | 72/126 | 30 / 28 | 15 |
| Total · best observed | 337/337 | 180/336 | 200/336 | 136 | 59.5% (54.2%–64.6%) | 192/336 | 28 / 20 | 36 |
| Winner | 337/337 | 220/336 | 230/336 | 106 | 68.5% (63.3%–73.2%) | 223/336 | 17 / 10 | 6 |

The intervals describe each retrospective score on its matched games. The current-season comparison was used to select the highest-scoring recipe.

Native rival recheck at 2026-12-07T21:41:21.411276+00:00 covered 390 tickers in 82 authenticated minute responses. 389 of those tickers still match historical evidence gaps on 111 fixtures in this ledger. 341 had adjacent observations. None supplied the exact cutoff minute in that archived source check.

Spread recipes that changed at least one Kalshi call reached 195/336. That recipe needs 41 more correct on these contracts for 70%. The fixed Kalshi control needs 54.

Total recipes that changed at least one Kalshi call reached 200/336. That recipe needs 36 more correct on these contracts for 70%. The fixed Kalshi control needs 44.

Winner recipes that changed at least one Kalshi call reached 230/336. That recipe needs 6 more correct on these contracts for 70%. The fixed Kalshi control needs 13.

45 official fixtures in the eight-day Pacific window. 41 remain on the pregame board. Current contract picks cover 2 winners, 2 spreads and 2 totals.

[Full eight-day slate including frozen pregame issues for started games](../owner-runs/20261208T024614.297597Z-8f7869/shareable/full-eight-day-slate.csv) · [Upcoming picks, quote and issue times, and missing inputs](../owner-runs/20261208T024614.297597Z-8f7869/shareable/upcoming.csv) · [Following week](../owner-runs/20261208T024614.297597Z-8f7869/shareable/following-week.csv) · [Completed fixtures](../owner-runs/20261208T024614.297597Z-8f7869/shareable/completed-fixtures.csv) · [Season census](../owner-runs/20261208T024614.297597Z-8f7869/shareable/full-season-fixtures.csv) · [Individual quote gaps](../owner-runs/20261208T024614.297597Z-8f7869/shareable/target-ledger.csv.gz) · [Matched base, Kalshi and best registered model](../owner-runs/20261208T024614.297597Z-8f7869/shareable/matched-scorecard.csv) · [Base comparisons](../owner-runs/20261208T024614.297597Z-8f7869/shareable/scorecard.csv) · [Registered transfer results](../owner-runs/20261208T024614.297597Z-8f7869/shareable/transfer-validation.csv)


On December 7 The Odds API returned Kalshi alternate spreads and totals for all 336 completed games in the source review. None of its historical snapshots landed at the exact T−15 deadline.

[Every provider clock by game, market and timing](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-api-20261207.csv.gz) · [Provider audit summary](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-api-20261207.json)

[Every upcoming native strike and available size](../owner-runs/20261208T024614.297597Z-8f7869/shareable/pregame-all-strikes.csv) · [Every pregame market search](../owner-runs/20261208T024614.297597Z-8f7869/shareable/pregame-market-discovery.csv) · [Discovery receipts and counts](../owner-runs/20261208T024614.297597Z-8f7869/shareable/pregame-discovery-summary.json)

1,231 official season slots. 16,409 of 66,328 listed contracts supplied exact paired asks.

[Every final and Kalshi menu](../owner-runs/20261208T024614.297597Z-8f7869/shareable/all-games.md) · [Season game and market coverage](../owner-runs/20261208T024614.297597Z-8f7869/shareable/season-market-coverage.csv) · [All native strikes, both prices and each missing pair](../owner-runs/20261208T024614.297597Z-8f7869/shareable/exact-cutoff-strikes.csv.gz)

### Cutoff contracts with verified settlement

| Market | Fixture | Cutoff UTC | YES buy ask | NO buy ask | Native ticker | Settlement |
|---|---|---|---|---|---|---|
| Winner | Boston Celtics at Detroit Pistons | 2026-10-20T18:45:00Z | Detroit Pistons at $0.4700 | Boston Celtics at $0.5400 | KXNBAGAME-26OCT20BOSDET-DET | YES |
| Spread | Boston Celtics at Detroit Pistons | 2026-10-20T18:45:00Z | Boston Celtics -1.5 at $0.5100 | Detroit Pistons +1.5 at $0.5000 | KXNBASPREAD-26OCT20BOSDET-BOS2 | NO |
| Total | Boston Celtics at Detroit Pistons | 2026-10-20T18:45:00Z | Over 220.5 at $0.5200 | Under 220.5 at $0.4900 | KXNBATOTAL-26OCT20BOSDET-221 | YES |

[Cutoff quote counts, native evidence hashes and ranks](../owner-runs/20261208T024614.297597Z-8f7869/shareable/exact-cutoff-strikes.csv.gz)

The B101 archive contributed 5,808 model ledgers, including 24 negative controls. The replay evaluated 37 feature sets in 10 estimator families. Several outlook recipes used the shorter-payout market side on games outside their original recorded coverage.
Total · proven best reached 74/126 with 126 saved model sides and 0 market fallbacks.
Total · best observed reached 200/336 with 110 saved model sides and 226 market fallbacks.
Winner reached 230/336 with 110 saved model sides and 226 market fallbacks.

[B101 full scorecards](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-all-scorecards.csv.gz) · [B101 source recipe inventory](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-recipe-inventory.csv.gz) · [Historically frozen B101 choices](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-frozen-choices.csv)

34/34 recovered NBA score recipes supplied direct current-season decisions. The saved-method audit evaluated 389 matched pairs and reconstructed 40,338 additional current decisions. The original feature study documented 90 comparisons. The saved-method audit fitted zero models.

[Saved models and input clocks](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-model-inventory.csv) · [Held-contract validation](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-method-validation.csv) · [Raw, calibrated, point and feature contrasts](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-paired-contrasts.csv) · [Historically frozen selections](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-frozen-choices.csv) · [Original feature ablations](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-original-feature-ablations.csv) · [Earlier training-only feature rankings](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-feature-screen-ranking.csv.gz)

The NBA replay of FBS team scoring and weighting used 1,587 verified score histories and 197 separate weekly market snapshots. Every history ended before Monday 00:00 UTC and scores matured at least seven days after tip. The two pooled procedures and the fixed opposite-edge check used earlier named NBA ridge forecasts on the same native contracts. The six original football panel fits require separate validation.
[NBA receiving scorecards](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-points-validation.csv) · [Earlier-season choices](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-points-historical-choices.csv)

The 1,485 signed-margin settings produced 2,738,340 spread decisions on the original NBA point forecasts and exact native handicaps. The 2024–25 archive lacked qualifying spread contracts. The 2025–26-only choices have their own held 2026–27 table.
[All spread rules](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-grid-validation.csv) · [Earlier-season nominees](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-grid-historical-choices.csv)

The NFL mixture and threshold grid used 56 original NBA score-law representations and evaluated 3,782,720 fixed-setting decisions. Earlier-week selection produced 21,862 decisions. The first four weeks used the native control. Inverse-total results are diagnostic.
[Earlier-week results](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-week-grid-validation.csv) · [Weekly selection records](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-week-grid-weeks.csv) · [All original settings](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-week-grid-settings.csv.gz)

The six FBS archive ensembles produced 30,204 NBA decisions across 197 earlier-Monday snapshots. Their agreement anchor uses the NBA ridge and opponent point model. Other pools used the declared NBA estimator families and six earlier team-score policies.
[Six ensemble rules](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-archive-pool-validation.csv) · [Source experts by week](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-archive-pool-weeks.csv)

The all-family historical selection examined 14,408 stable table-and-policy identities across 18 source tables. The report separates one-earlier-season and two-earlier-season nominees and records missing training populations.
[Historical training coverage and nominees](../owner-runs/20261208T024614.297597Z-8f7869/shareable/full-historical-choices.csv) · [Selected policy against its matched market](../owner-runs/20261208T024614.297597Z-8f7869/shareable/full-historical-validation.csv)

## Choices frozen on earlier seasons

11,802 source policies reviewed. 11,388 held decisions under three selection rules. Winner selection used two earlier seasons for 2026–27. Spread and total selection used one eligible earlier season.

| Population | Earlier-season rule | Correct | Matched market | Changed sides |
|---|---|---:|---:|---:|
| Winner | global_best_historical_policy_including_market_50_50 | 206/336 | 223/336 | 79 |
| Winner | global_majority_of_three_family_nominees_50_50 | 219/336 | 223/336 | 32 |
| Winner | global_unanimous_switch_else_market_50_50 | 223/336 | 223/336 | 0 |
| Winner | global_best_historical_policy_including_market_40_60 | 227/336 | 223/336 | 6 |
| Winner | global_majority_of_three_family_nominees_40_60 | 219/336 | 223/336 | 36 |
| Winner | global_unanimous_switch_else_market_40_60 | 223/336 | 223/336 | 0 |
| Winner | global_best_historical_policy_including_market_30_70 | 227/336 | 223/336 | 6 |
| Winner | global_majority_of_three_family_nominees_30_70 | 219/336 | 223/336 | 36 |
| Winner | global_unanimous_switch_else_market_30_70 | 223/336 | 223/336 | 0 |
| Winner | global_best_historical_policy_including_market_20_80 | 227/336 | 223/336 | 6 |
| Winner | global_majority_of_three_family_nominees_20_80 | 216/336 | 223/336 | 41 |
| Winner | global_unanimous_switch_else_market_20_80 | 223/336 | 223/336 | 0 |
| Winner | global_best_historical_policy_including_market_10_90 | 224/336 | 223/336 | 25 |
| Winner | global_majority_of_three_family_nominees_10_90 | 216/336 | 223/336 | 43 |
| Winner | global_unanimous_switch_else_market_10_90 | 223/336 | 223/336 | 20 |
| Spread · proven best | global_best_historical_policy_including_market_100 | 146/258 | 147/258 | 13 |
| Spread · proven best | global_majority_of_three_family_nominees_100 | 133/258 | 147/258 | 70 |
| Spread · proven best | global_unanimous_switch_else_market_100 | 148/258 | 147/258 | 1 |
| Spread · best observed | global_best_historical_policy_including_market_100 | 159/336 | 182/336 | 171 |
| Spread · best observed | global_majority_of_three_family_nominees_100 | 168/336 | 182/336 | 172 |
| Spread · best observed | global_unanimous_switch_else_market_100 | 169/336 | 182/336 | 83 |
| Total · proven best | global_best_historical_policy_including_market_100 | 64/126 | 72/126 | 56 |
| Total · proven best | global_majority_of_three_family_nominees_100 | 67/126 | 72/126 | 55 |
| Total · proven best | global_unanimous_switch_else_market_100 | 70/126 | 72/126 | 24 |
| Total · best observed | global_best_historical_policy_including_market_100 | 192/336 | 192/336 | 0 |
| Total · best observed | global_majority_of_three_family_nominees_100 | 186/336 | 192/336 | 94 |
| Total · best observed | global_unanimous_switch_else_market_100 | 192/336 | 192/336 | 0 |

[Historical choices](../owner-runs/20261208T024614.297597Z-8f7869/shareable/global-historical-choices.csv) · [All held scorecards](../owner-runs/20261208T024614.297597Z-8f7869/shareable/global-historical-validation.csv)

## Kalshi prices from The Odds API at or before T−15

One Kalshi spread and one total are selected independently by their lower gross payout across both sides. Team-winner comparisons use the two listed team offers. The provider records its snapshot and market update separately.

[All completed fixtures and missing market inputs](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-snapshot-fixtures.csv)
[odds-snapshot-leaders.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-snapshot-leaders.csv)
[odds-snapshot-displayed-winner-leaders.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-snapshot-displayed-winner-leaders.csv)
[odds-snapshot-comparisons.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-snapshot-comparisons.csv)
[odds-snapshot-frozen-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/odds-snapshot-frozen-choices.csv)

The price-displayed winner group includes zero-size offers and is graded separately: 231/337 vs Kalshi 224/337.

| Market | Best tested | Matched Kalshi |
|---|---:|---:|
| spread | 192/337 | 181/337 |
| total | 201/337 | 192/337 |
| winner | 230/334 | 223/334 |

[Daily current, last-known, frozen and missing market counts](../owner-runs/20261208T024614.297597Z-8f7869/shareable/daily-market-coverage.csv)

[Earlier-season model families, controlled features and calibration on held NBA games](../owner-runs/20261208T024614.297597Z-8f7869/shareable/provider-family-validation.md)
## Saved research and transfer checks

[v166-routing-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/v166-routing-validation.csv) · [v166-routing-historical.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/v166-routing-historical.csv) · [v166-routing-summary.json](../owner-runs/20261208T024614.297597Z-8f7869/shareable/v166-routing-summary.json) · [full-historical-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/full-historical-validation.csv) · [full-historical-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/full-historical-choices.csv) · [fbs-archive-pool-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-archive-pool-validation.csv) · [fbs-archive-pool-weeks.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-archive-pool-weeks.csv) · [fbs-grid-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-grid-validation.csv) · [fbs-grid-leaders.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-grid-leaders.csv) · [fbs-grid-historical-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-grid-historical-choices.csv) · [nfl-week-grid-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-week-grid-validation.csv) · [nfl-week-grid-leaders.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-week-grid-leaders.csv) · [fbs-points-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-points-validation.csv) · [fbs-points-historical-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/fbs-points-historical-choices.csv) · [transfer-donor-dispositions.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/transfer-donor-dispositions.csv) · [pair-policy-historical-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/pair-policy-historical-choices.csv) · [saved-paired-contrasts.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-paired-contrasts.csv) · [saved-frozen-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-frozen-choices.csv) · [saved-feature-membership.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/saved-feature-membership.csv) · [womens-score-shrink-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/womens-score-shrink-validation.csv) · [four-way-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/four-way-validation.csv) · [four-way-freezes.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/four-way-freezes.csv) · [b101-all-scorecards.csv.gz](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-all-scorecards.csv.gz) · [b101-frozen-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-frozen-choices.csv) · [b101-leaders.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-leaders.csv) · [b101-recipe-inventory.csv.gz](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-recipe-inventory.csv.gz) · [b101-contract-order.csv.gz](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-contract-order.csv.gz) · [b101-calibration-contrasts.csv.gz](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-calibration-contrasts.csv.gz) · [b101-current-leader-picks.csv.gz](../owner-runs/20261208T024614.297597Z-8f7869/shareable/b101-current-leader-picks.csv.gz) · [nfl-tail-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-tail-validation.csv) · [nfl-tail-freezes.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/nfl-tail-freezes.csv) · [global-historical-choices.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/global-historical-choices.csv) · [global-historical-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/global-historical-validation.csv) · [global-historical-population-audit.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/global-historical-population-audit.csv) · [direct-family-vote-validation.csv](../owner-runs/20261208T024614.297597Z-8f7869/shareable/direct-family-vote-validation.csv)
