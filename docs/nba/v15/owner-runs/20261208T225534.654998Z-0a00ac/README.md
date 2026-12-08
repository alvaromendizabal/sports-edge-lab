# Completed NBA games against Kalshi

## Reviewed models used for new projections

The December 8 frozen comparison covers 340 finals. This execution counted 340 official finals. Contract revisions and newly played games have a separate ledger. The owner grades original reviewed issues as subsequent games settle.

| Market | Reviewed model | Model correct / graded | Kalshi correct / graded |
|---|---|---:|---:|
| Winner | Paired team scores from Kalshi-settled games | 237/340 | 226/340 |
| Spread | NFL team-margin tail with a half-market blend | 196/340 | 185/340 |
| Total | XGBoost, rest only, half-menu fallback | 204/340 | 195/340 |

[Five highest-ranked models per market, including ties](shareable/reviewed-models.csv) · [All reviewed decisions](shareable/reviewed-game-decisions.csv.gz) · [All scheduled game projections](shareable/reviewed-season-projections.csv) · [New or revised evaluation rows](shareable/reviewed-validation-status.json) · [Original reviewed issues and grades](shareable/reviewed-prospective-grades.csv)


Each comparison grades the model and Kalshi on the same fixture, contract, side definitions and settlement. Rows are ranked retrospectively on this season. A predictive champion remains unproven.

## Best observed on all matched season contracts, including the latest registered comparisons

| Market | Model or policy | Correct / graded | Accuracy | Kalshi correct / graded | Needed for 70% |
|---|---|---:|---:|---:|---:|
| Winner | Weekly market-residual model using equally weighted archived family probabilities (tied with 208/weekly_full) | 235/340 | 69.12% | 226/340 | 3 |
| Spread | NFL team-scoring tail, half market | 196/340 | 57.65% | 185/340 | 42 |
| Total | XGBoost (B095_BB_REST_ONLY, T−60) with half-market curve fallback | 204/340 | 60.00% | 195/340 | 34 |

## Previous archive-only leaders before the latest registered comparisons

| Market | Model or policy | Correct / graded | Accuracy | Kalshi correct / graded | Needed for 70% |
|---|---|---:|---:|---:|---:|
| Winner | PyTorch neural network (B095_BB_NO_L10, T−120) with native price-curve fallback | 234/340 | 68.82% | 226/340 | 4 |
| Spread | NFL team-scoring tail, half market | 196/340 | 57.65% | 185/340 | 42 |
| Total | XGBoost (B095_BB_REST_ONLY, T−60) with half-market curve fallback (3 tied) | 204/340 | 60.00% | 195/340 | 34 |

## Rules selected using earlier seasons, evaluated on the same completed fixtures

| Market | Model or policy | Correct / graded | Accuracy | Kalshi correct / graded | Needed for 70% |
|---|---|---:|---:|---:|---:|
| Winner | Fixed NFL blend on NBA forecasts (one earlier season) | 226/340 | 66.47% | 226/340 | 12 |
| Winner | Fixed NFL blend on NBA forecasts (two earlier seasons, equally weighted) | 227/340 | 66.76% | 226/340 | 11 |
| Spread | PyTorch neural network, B095_BB_HISTORY_ONLY, T−60 (one earlier season) | 162/340 | 47.65% | 185/340 | 76 |
| Total | Kalshi shorter gross payout (one earlier season) | 195/340 | 57.35% | 195/340 | 43 |

## Subscription prices with positive size on both sides

| Market | Model or policy | Correct / graded | Accuracy | Kalshi correct / graded | Needed for 70% |
|---|---|---:|---:|---:|---:|
| Winner | PyTorch neural network · B095_BB_NO_L10 · raw · T−120 | 233/340 | 68.53% | 226/340 | 5 |
| Spread | FBS transfer · alternate-line curve with a market offset (penalty 16) | 196/340 | 57.65% | 183/340 | 42 |
| Total | Linear model · ALL_MARKET_PLUS_BASKETBALL · b095_mean_bias · T−120 (2 tied) | 203/340 | 59.71% | 194/340 | 35 |

[Every season fixture, with the three markets side by side](shareable/all-games-one-row.csv) · [Every source and market gap](shareable/all-games-source-coverage.csv)

[New registered held-game tests](shareable/register194-scorecards.csv) · [Paired feature ablations](shareable/register194-feature-ablations.csv) · [Model family and calibration comparisons](shareable/register194-family-comparisons.csv)

## New held-game research and full-season venue coverage

[Archived continuous-score models](archive-continuous/scorecards.csv) · [Held decisions](archive-continuous/decisions.csv.gz) · [Weekly family selections](shareable/weekly-family-weeks.csv) · [Weekly family game decisions](shareable/weekly-family-games.csv.gz)

[All venue event identities](shareable/season-all-venue-events.csv.gz) · [Events for every official game](shareable/season-calendar-games.csv.gz) · [Calendar observation times](shareable/season-calendar-pages.csv)

[Updated season winners for each market](shareable/season-model-leaders.csv) · [Every matched game, new and previous model picks, prices and outcomes](shareable/season-model-graded-games.csv.gz) · [All 42 registered challenger cards](through-208/scorecards.csv) · [Every registered held-game decision](through-208/decisions.csv.gz) · [Weekly locks](through-208/weekly-locks.csv)

## Previously issued picks with a matched price and settlement

| Market | Correct / graded | Matched Kalshi |
|---|---:|---:|
| Winner | 2/4 | 3/4 |
| Spread | 2/4 | 4/4 |
| Total | 1/4 | 3/4 |

These are the most recent genuine published pregame issues for their original contracts. Each earlier table reprices saved forecasts for its stated validation population.

[Every completed game and matched contract](shareable/closest-all-games.csv) · [All model settings](shareable/closest-scorecards.csv.gz) · [Historical nominees and ties](shareable/closest-leaders.csv) · [Every exact-price gap and the substitute used](shareable/closest-price-gaps.csv)

[Subscription contracts, prices, named picks and results](shareable/subscription-positive-picks.csv) · [Subscription settings and scores](shareable/subscription-positive-models.csv.gz) · [Earlier two-sided winner quotes](shareable/subscription-winner-recoveries.csv)

[Full season](shareable/season-markets.csv.gz) · [Eight-day board](shareable/full-eight-day-slate.csv)

## Results of the new archived-score ensemble tests

| Market | Strongest observed method in this study | Model correct / graded | Matched Kalshi |
|---|---|---:|---:|
| Winner | calibrated/recorded by t120/eight family median vote | 228/340 (67.06%) | 226/340 |
| Spread | calibrated/chronological archive/preseason eight family offset | 190/340 (55.88%) | 185/340 |
| Total | calibrated/recorded by t120/preseason eight family and residual offset (4 tied settings) | 195/340 (57.35%) | 195/340 |

The table ranks the settings in this study on the largest matched population for each market. These retrospective results do not establish a predictive champion.

[Every method and timing lane](archive-continuous/scorecards.csv) · [Archived families and model identifiers](archive-continuous/families.csv) · [Every matched decision](archive-continuous/decisions.csv.gz) · [Weekly family choices](shareable/weekly-family-weeks.csv) · [Weekly family selections per game](shareable/weekly-family-games.csv.gz)

[December 8 full-season result and missing-input index](../../2026-12-08/season-results.md)

# NBA owner return

340/340 official finals scanned. The season ledger contains 1231 fixture slots. The first table uses verified exact T−15 prices. The separate provider table uses the latest historical snapshot at or before T−15. The highest-scoring recipes were compared on current-season results.

| Target | Selected / finals | Base correct / graded | Best correct / graded | Wrong | Accuracy (95% Wilson interval) | Matched Kalshi | Model only / market only correct | More correct for 70% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Spread · proven best | 259/340 | 146/259 | 155/259 | 104 | 59.8% (53.8%–65.6%) | 148/259 | 46 / 39 | 27 |
| Spread · best observed | 338/340 | 182/338 | 195/338 | 143 | 57.7% (52.4%–62.8%) | 184/338 | 82 / 71 | 42 |
| Total · proven best | 126/340 | 70/126 | 74/126 | 52 | 58.7% (50.0%–66.9%) | 72/126 | 13 / 11 | 15 |
| Total · best observed | 338/340 | 181/338 | 202/338 | 136 | 59.8% (54.5%–64.9%) | 193/338 | 34 / 25 | 35 |
| Winner | 340/340 | 221/338 | 233/338 | 105 | 68.9% (63.8%–73.6%) | 225/338 | 18 / 10 | 4 |

The intervals describe each retrospective score on its matched games. The current-season comparison was used to select the highest-scoring recipe.

Native rival recheck at 2026-12-07T21:41:21.411276+00:00 covered 390 tickers in 82 authenticated minute responses. 389 of those tickers still match historical evidence gaps on 111 fixtures in this ledger. 341 had adjacent observations. None supplied the exact cutoff minute in that archived source check.

Spread recipes that changed at least one Kalshi call reached 195/338. That recipe needs 42 more correct on these contracts for 70%. The fixed Kalshi control needs 53.

Total recipes that changed at least one Kalshi call reached 202/338. That recipe needs 35 more correct on these contracts for 70%. The fixed Kalshi control needs 44.

Winner recipes that changed at least one Kalshi call reached 233/338. That recipe needs 4 more correct on these contracts for 70%. The fixed Kalshi control needs 12.

43 official fixtures in the eight-day Pacific window. 43 remain on the pregame board. Current contract picks cover 2 winners, 2 spreads and 2 totals.

[Full eight-day slate including frozen pregame issues for started games](shareable/full-eight-day-slate.csv) · [Upcoming picks, quote and issue times, and missing inputs](shareable/upcoming.csv) · [Following week](shareable/following-week.csv) · [Completed fixtures](shareable/completed-fixtures.csv) · [Season census](shareable/full-season-fixtures.csv) · [Individual quote gaps](shareable/target-ledger.csv.gz) · [Matched base, Kalshi and best registered model](shareable/matched-scorecard.csv) · [Base comparisons](shareable/scorecard.csv) · [Registered transfer results](shareable/transfer-validation.csv)


The complete-population scan includes additional held-game replays of the registered receiving policies on exact native contracts.

Weekly archive votes and market calibrations contributed 117 matched scorecards and 35,828 held decisions across exact and earlier provider prices. [Weekly comparison counts](shareable/weekly-archive-scorecards.csv) · [Frozen methods and coverage](shareable/weekly-archive-summary.json)

Registered FBS transfers contributed 961 historical and held scorecards, including 208,996 decisions on 2026–27 contracts.

[Prior-season validation](shareable/fbs-132-scorecards.csv) · [Earlier-only frozen choices](shareable/fbs-132-frozen.csv) · [Paired postseason validation](shareable/paired-postseason-scorecards.csv) · [Validation receipt](shareable/fbs-receiver-summary.json)

The three NFL methods generated 312,063 full-population scorecards and 90,546,281 reconstructed NBA decisions. Earlier weeks chose the weekly settings. The sensitivity high uses the current-season comparison.
[Weekly choices, preregistered settings and same-season highs](shareable/late-nfl-validation.csv) · [Research input counts and freeze receipt](shareable/late-nfl-summary.json)

The December 7 archived provider audit covered 336 completed games. 0 of its earlier fixture snapshots matched exact T−15.

[Archived provider clocks for December 7](shareable/odds-api-20261207.csv.gz) · [Archived audit counts](shareable/odds-api-20261207.json)

[Every upcoming native strike and available size](shareable/pregame-all-strikes.csv) · [Every pregame market search](shareable/pregame-market-discovery.csv) · [Discovery receipts and counts](shareable/pregame-discovery-summary.json)

340 official finals among 1,231 season slots. Completed-game menus had 16,409/66,328 exact paired asks.

[Every final and Kalshi menu](shareable/all-games.md) · [Season game and market coverage](shareable/season-market-coverage.csv) · [All native strikes, both prices and each missing pair](shareable/exact-cutoff-strikes.csv.gz)

### Cutoff contracts with verified settlement

| Market | Fixture | Cutoff UTC | YES buy ask | NO buy ask | Native ticker | Settlement |
|---|---|---|---|---|---|---|
| Winner | Boston Celtics at Detroit Pistons | 2026-10-20T18:45:00Z | Detroit Pistons at $0.4700 | Boston Celtics at $0.5400 | KXNBAGAME-26OCT20BOSDET-DET | YES |
| Spread | Boston Celtics at Detroit Pistons | 2026-10-20T18:45:00Z | Boston Celtics -1.5 at $0.5100 | Detroit Pistons +1.5 at $0.5000 | KXNBASPREAD-26OCT20BOSDET-BOS2 | NO |
| Total | Boston Celtics at Detroit Pistons | 2026-10-20T18:45:00Z | Over 220.5 at $0.5200 | Under 220.5 at $0.4900 | KXNBATOTAL-26OCT20BOSDET-221 | YES |

[Cutoff quote counts, native evidence hashes and ranks](shareable/exact-cutoff-strikes.csv.gz)

The B101 archive contributed 5,808 model ledgers, including 24 negative controls. The replay evaluated 37 feature sets in 10 estimator families. Several outlook recipes used the shorter-payout market side on games outside their original recorded coverage.

[B101 full scorecards](shareable/b101-all-scorecards.csv.gz) · [B101 source recipe inventory](shareable/b101-recipe-inventory.csv.gz) · [Historically frozen B101 choices](shareable/b101-frozen-choices.csv)

34/34 recovered NBA score recipes supplied direct current-season decisions. The saved-method audit evaluated 389 matched pairs and reconstructed 40,539 additional current decisions. The original feature study documented 90 comparisons. The saved-method audit fitted zero models.

[Saved models and input clocks](shareable/saved-model-inventory.csv) · [Held-contract validation](shareable/saved-method-validation.csv) · [Raw, calibrated, point and feature contrasts](shareable/saved-paired-contrasts.csv) · [Historically frozen selections](shareable/saved-frozen-choices.csv) · [Original feature ablations](shareable/saved-original-feature-ablations.csv) · [Earlier training-only feature rankings](shareable/saved-feature-screen-ranking.csv.gz)

The NBA replay of FBS team scoring and weighting used 1,589 verified score histories and 197 separate weekly market snapshots. Every history ended before Monday 00:00 UTC and scores matured at least seven days after tip. The two pooled procedures and the fixed opposite-edge check used earlier named NBA ridge forecasts on the same native contracts. The six original football panel fits require separate validation.
[NBA receiving scorecards](shareable/fbs-points-validation.csv) · [Earlier-season choices](shareable/fbs-points-historical-choices.csv)

The 1,485 signed-margin settings produced 2,742,795 spread decisions on the original NBA point forecasts and exact native handicaps. The 2024–25 archive lacked qualifying spread contracts. The 2025–26-only choices have their own held 2026–27 table.
[All spread rules](shareable/fbs-grid-validation.csv) · [Earlier-season nominees](shareable/fbs-grid-historical-choices.csv)

The NFL mixture and threshold grid used 56 original NBA score-law representations and evaluated 3,787,780 fixed-setting decisions. Earlier-week selection produced 21,892 decisions. The first four weeks used the native control. Inverse-total results are diagnostic.
[Earlier-week results](shareable/nfl-week-grid-validation.csv) · [Weekly selection records](shareable/nfl-week-grid-weeks.csv) · [All original settings](shareable/nfl-week-grid-settings.csv.gz)

The six FBS archive ensembles produced 30,246 NBA decisions across 197 earlier-Monday snapshots. Their agreement anchor uses the NBA ridge and opponent point model. Other pools used the declared NBA estimator families and six earlier team-score policies.
[Six ensemble rules](shareable/fbs-archive-pool-validation.csv) · [Source experts by week](shareable/fbs-archive-pool-weeks.csv)

The all-family historical selection examined 14,408 stable table-and-policy identities across 18 source tables. The report separates one-earlier-season and two-earlier-season nominees and records missing training populations.
[Historical training coverage and nominees](shareable/full-historical-choices.csv) · [Selected policy against its matched market](shareable/full-historical-validation.csv)

## Choices frozen on earlier seasons

11,806 source policies reviewed. 11,433 held decisions under three selection rules. Winner selection used two earlier seasons for 2026–27. Spread and total selection used one eligible earlier season.

| Population | Earlier-season rule | Correct | Matched market | Changed sides |
|---|---|---:|---:|---:|
| Winner | global_best_historical_policy_including_market_50_50 | 208/338 | 225/338 | 79 |
| Winner | global_majority_of_three_family_nominees_50_50 | 221/338 | 225/338 | 32 |
| Winner | global_unanimous_switch_else_market_50_50 | 225/338 | 225/338 | 0 |
| Winner | global_best_historical_policy_including_market_40_60 | 229/338 | 225/338 | 6 |
| Winner | global_majority_of_three_family_nominees_40_60 | 221/338 | 225/338 | 36 |
| Winner | global_unanimous_switch_else_market_40_60 | 225/338 | 225/338 | 0 |
| Winner | global_best_historical_policy_including_market_30_70 | 229/338 | 225/338 | 6 |
| Winner | global_majority_of_three_family_nominees_30_70 | 221/338 | 225/338 | 36 |
| Winner | global_unanimous_switch_else_market_30_70 | 225/338 | 225/338 | 0 |
| Winner | global_best_historical_policy_including_market_20_80 | 229/338 | 225/338 | 6 |
| Winner | global_majority_of_three_family_nominees_20_80 | 218/338 | 225/338 | 41 |
| Winner | global_unanimous_switch_else_market_20_80 | 225/338 | 225/338 | 0 |
| Winner | global_best_historical_policy_including_market_10_90 | 225/338 | 225/338 | 26 |
| Winner | global_majority_of_three_family_nominees_10_90 | 217/338 | 225/338 | 44 |
| Winner | global_unanimous_switch_else_market_10_90 | 225/338 | 225/338 | 20 |
| Spread · proven best | global_best_historical_policy_including_market_100 | 147/259 | 148/259 | 13 |
| Spread · proven best | global_majority_of_three_family_nominees_100 | 134/259 | 148/259 | 70 |
| Spread · proven best | global_unanimous_switch_else_market_100 | 149/259 | 148/259 | 1 |
| Spread · best observed | global_best_historical_policy_including_market_100 | 161/338 | 184/338 | 171 |
| Spread · best observed | global_majority_of_three_family_nominees_100 | 169/338 | 184/338 | 173 |
| Spread · best observed | global_unanimous_switch_else_market_100 | 171/338 | 184/338 | 83 |
| Total · proven best | global_best_historical_policy_including_market_100 | 64/126 | 72/126 | 56 |
| Total · proven best | global_majority_of_three_family_nominees_100 | 67/126 | 72/126 | 55 |
| Total · proven best | global_unanimous_switch_else_market_100 | 70/126 | 72/126 | 24 |
| Total · best observed | global_best_historical_policy_including_market_100 | 193/338 | 193/338 | 0 |
| Total · best observed | global_majority_of_three_family_nominees_100 | 187/338 | 193/338 | 94 |
| Total · best observed | global_unanimous_switch_else_market_100 | 193/338 | 193/338 | 0 |

[Historical choices](shareable/global-historical-choices.csv) · [All held scorecards](shareable/global-historical-validation.csv)

[Matched provider leaders across registered methods](shareable/provider-matched-leaders.csv)

This run reviewed 340 completed games using subscription snapshots. 0 games had a provider snapshot at exact T−15. The provider supplied 337 winner, 10,466 spread and 9,164 total paired contracts.

## Kalshi prices from The Odds API at or before T−15

One Kalshi spread and one total are selected independently by their lower gross payout across both sides. Team-winner comparisons use the two listed team offers. The provider records its snapshot and market update separately.

[All completed fixtures and missing market inputs](shareable/odds-snapshot-fixtures.csv)
[odds-snapshot-leaders.csv](shareable/odds-snapshot-leaders.csv)
[odds-snapshot-displayed-winner-leaders.csv](shareable/odds-snapshot-displayed-winner-leaders.csv)
[odds-snapshot-comparisons.csv](shareable/odds-snapshot-comparisons.csv)
[odds-snapshot-frozen-choices.csv](shareable/odds-snapshot-frozen-choices.csv)

The price-displayed winner group includes zero-size offers and is graded separately: 233/340 vs Kalshi 226/340.

| Market | Best tested | Matched Kalshi |
|---|---:|---:|
| spread | 196/340 | 183/340 |
| total | 203/340 | 194/340 |
| winner | 232/337 | 225/337 |

[Daily current, last-known, frozen and missing market counts](shareable/daily-market-coverage.csv)

[Earlier-season model families, controlled features and calibration on held NBA games](shareable/provider-family-validation.md)

## New NBA checks on shared findings 148–165

The saved contracts yielded 39 matched scorecards and 11,113 replayed decisions. Weekly selections used 68 earlier-data freezes. These are retrospective validation results.

[Matched counts](shareable/register-165-scorecards.csv) · [Per-finding review](shareable/register-165-dispositions.csv) · [Exact winner quote gaps](shareable/register-165-winner-gaps.csv) · [Evidence receipt](shareable/register-165-summary.json)

A second check used independently corroborated scores and yielded 27 matched scorecards from 8,268 replayed decisions. Only 1 held weeks had sufficient documented score history.

[Corroborated score study](shareable/score-tail-165-scorecards.csv) · [Score and settlement evidence](shareable/score-tail-165-summary.json)
## Saved research and transfer checks

[Provider listings matched to the official season](shareable/provider-listing-coverage.csv) · [market-receiver-validation.csv](shareable/market-receiver-validation.csv) · [market-receiver-week-locks.csv](shareable/market-receiver-week-locks.csv) · [market-receiver-summary.json](shareable/market-receiver-summary.json) · [receiver-held-validation.csv](shareable/receiver-held-validation.csv) · [receiver-family-votes.csv](shareable/receiver-family-votes.csv) · [representative-validation.csv](shareable/representative-validation.csv) · [intake-100-scorecards.csv](shareable/intake-100-scorecards.csv) · [intake-100-public.md](shareable/intake-100-public.md) · [v166-routing-validation.csv](shareable/v166-routing-validation.csv) · [v166-routing-historical.csv](shareable/v166-routing-historical.csv) · [v166-routing-summary.json](shareable/v166-routing-summary.json) · [full-historical-validation.csv](shareable/full-historical-validation.csv) · [full-historical-choices.csv](shareable/full-historical-choices.csv) · [fbs-archive-pool-validation.csv](shareable/fbs-archive-pool-validation.csv) · [fbs-archive-pool-weeks.csv](shareable/fbs-archive-pool-weeks.csv) · [fbs-grid-validation.csv](shareable/fbs-grid-validation.csv) · [fbs-grid-leaders.csv](shareable/fbs-grid-leaders.csv) · [fbs-grid-historical-choices.csv](shareable/fbs-grid-historical-choices.csv) · [nfl-week-grid-validation.csv](shareable/nfl-week-grid-validation.csv) · [nfl-week-grid-leaders.csv](shareable/nfl-week-grid-leaders.csv) · [fbs-points-validation.csv](shareable/fbs-points-validation.csv) · [fbs-points-historical-choices.csv](shareable/fbs-points-historical-choices.csv) · [transfer-donor-dispositions.csv](shareable/transfer-donor-dispositions.csv) · [pair-policy-historical-choices.csv](shareable/pair-policy-historical-choices.csv) · [saved-paired-contrasts.csv](shareable/saved-paired-contrasts.csv) · [saved-frozen-choices.csv](shareable/saved-frozen-choices.csv) · [saved-feature-membership.csv](shareable/saved-feature-membership.csv) · [womens-score-shrink-validation.csv](shareable/womens-score-shrink-validation.csv) · [four-way-validation.csv](shareable/four-way-validation.csv) · [four-way-freezes.csv](shareable/four-way-freezes.csv) · [b101-all-scorecards.csv.gz](shareable/b101-all-scorecards.csv.gz) · [b101-frozen-choices.csv](shareable/b101-frozen-choices.csv) · [b101-leaders.csv](shareable/b101-leaders.csv) · [b101-recipe-inventory.csv.gz](shareable/b101-recipe-inventory.csv.gz) · [b101-contract-order.csv.gz](shareable/b101-contract-order.csv.gz) · [b101-calibration-contrasts.csv.gz](shareable/b101-calibration-contrasts.csv.gz) · [b101-current-leader-picks.csv.gz](shareable/b101-current-leader-picks.csv.gz) · [nfl-tail-validation.csv](shareable/nfl-tail-validation.csv) · [nfl-tail-freezes.csv](shareable/nfl-tail-freezes.csv) · [global-historical-choices.csv](shareable/global-historical-choices.csv) · [global-historical-validation.csv](shareable/global-historical-validation.csv) · [global-historical-population-audit.csv](shareable/global-historical-population-audit.csv) · [direct-family-vote-validation.csv](shareable/direct-family-vote-validation.csv) · [prior-portfolio-scorecards.csv](shareable/prior-portfolio-scorecards.csv) · [prior-portfolio-coverage.csv](shareable/prior-portfolio-coverage.csv) · [prior-portfolio-summary.json](shareable/prior-portfolio-summary.json) · [reviewed-top-five.json](shareable/reviewed-top-five.json) · [reviewed-models.csv](shareable/reviewed-models.csv) · [reviewed-game-decisions.csv.gz](shareable/reviewed-game-decisions.csv.gz) · [horizons.json](shareable/horizons.json) · [horizon-fixtures.csv](shareable/horizon-fixtures.csv) · [horizon-top-five.csv](shareable/horizon-top-five.csv) · [horizon-finalist-decisions.csv.gz](shareable/horizon-finalist-decisions.csv.gz) · [horizon-scorecards.csv.gz](shareable/horizon-scorecards.csv.gz) · [reviewed-season-projections.csv](shareable/reviewed-season-projections.csv) · [reviewed-validation-status.json](shareable/reviewed-validation-status.json) · [reviewed-prospective-grades.csv](shareable/reviewed-prospective-grades.csv) · [reviewed-cross-project-replay.json](shareable/reviewed-cross-project-replay.json) · [season-all-venue-events.csv.gz](shareable/season-all-venue-events.csv.gz) · [season-calendar-games.csv.gz](shareable/season-calendar-games.csv.gz) · [season-calendar-pages.csv](shareable/season-calendar-pages.csv) · [season-calendar-summary.json](shareable/season-calendar-summary.json) · [weekly-family-summary.json](shareable/weekly-family-summary.json) · [weekly-family-weeks.csv](shareable/weekly-family-weeks.csv) · [weekly-family-nominees.csv](shareable/weekly-family-nominees.csv) · [weekly-family-games.csv.gz](shareable/weekly-family-games.csv.gz) · [ncaa202-sport-only-summary.json](shareable/ncaa202-sport-only-summary.json) · [ncaa202-sport-only-scorecards.csv](shareable/ncaa202-sport-only-scorecards.csv) · [ncaa202-sport-only-decisions.csv.gz](shareable/ncaa202-sport-only-decisions.csv.gz) · [all-games-one-row.csv](shareable/all-games-one-row.csv) · [all-games-source-coverage.csv](shareable/all-games-source-coverage.csv) · [closest-scorecards.csv.gz](shareable/closest-scorecards.csv.gz) · [closest-fixtures.csv](shareable/closest-fixtures.csv) · [closest-summary.json](shareable/closest-summary.json) · [closest-leaders.csv](shareable/closest-leaders.csv) · [closest-missing.csv](shareable/closest-missing.csv) · [closest-donor-scorecards.csv](shareable/closest-donor-scorecards.csv) · [closest-donor-locks.csv](shareable/closest-donor-locks.csv) · [closest-all-games.csv](shareable/closest-all-games.csv) · [closest-price-gaps.csv](shareable/closest-price-gaps.csv) · [subscription-positive-leaders.csv](shareable/subscription-positive-leaders.csv) · [subscription-positive-models.csv.gz](shareable/subscription-positive-models.csv.gz) · [subscription-positive-picks.csv](shareable/subscription-positive-picks.csv) · [subscription-winner-recoveries.csv](shareable/subscription-winner-recoveries.csv) · [subscription-positive-summary.json](shareable/subscription-positive-summary.json) · [register194-summary.json](shareable/register194-summary.json) · [register194-scorecards.csv](shareable/register194-scorecards.csv) · [register194-decisions.csv.gz](shareable/register194-decisions.csv.gz) · [register194-weekly-locks.csv](shareable/register194-weekly-locks.csv) · [register194-family-comparisons.csv](shareable/register194-family-comparisons.csv) · [register194-feature-ablations.csv](shareable/register194-feature-ablations.csv) · [season-markets.csv.gz](shareable/season-markets.csv.gz) · [season-market-index.json](shareable/season-market-index.json) · [venue-listing-coverage.csv](shareable/venue-listing-coverage.csv) · [venue-listing-summary.json](shareable/venue-listing-summary.json) · [family-committee-scorecards.csv](shareable/family-committee-scorecards.csv) · [family-committee-summary.json](shareable/family-committee-summary.json) · [family-committee-week-locks.csv](shareable/family-committee-week-locks.csv) · [family-committee-missing.csv](shareable/family-committee-missing.csv) · [bracket-tail-scorecards.csv](shareable/bracket-tail-scorecards.csv) · [bracket-tail-summary.json](shareable/bracket-tail-summary.json) · [bracket-tail-week-locks.csv](shareable/bracket-tail-week-locks.csv) · [archive-continuous/summary.json](archive-continuous/summary.json) · [archive-continuous/families.csv](archive-continuous/families.csv) · [archive-continuous/scorecards.csv](archive-continuous/scorecards.csv) · [archive-continuous/decisions.csv.gz](archive-continuous/decisions.csv.gz) · [shareable/season-model-leaders.csv](shareable/season-model-leaders.csv) · [shareable/season-model-graded-games.csv.gz](shareable/season-model-graded-games.csv.gz) · [through-208/summary.json](through-208/summary.json) · [through-208/scorecards.csv](through-208/scorecards.csv) · [through-208/weekly-locks.csv](through-208/weekly-locks.csv) · [through-208/decisions.csv.gz](through-208/decisions.csv.gz) · [through-213/scorecards.csv](through-213/scorecards.csv) · [through-213/decisions.csv.gz](through-213/decisions.csv.gz) · [through-213/support.csv](through-213/support.csv) · [through-213/prior-family-ranks.json](through-213/prior-family-ranks.json) · [through-213/summary.json](through-213/summary.json)
