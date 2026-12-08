# Which NBA models scored best across all 340 completed games?

**Updated overall result.** A later weekly probability study scored 235/340 winners against 226/340 for Kalshi. This report preserves the results of its original comparisons. [Current season leaders and all games](../season-results.md)

The highest validation accuracies on the 340 completed 2026–27 fixtures through December 7 were **234/340 for winners (68.82%), 196/340 for spreads (57.65%) and 204/340 for totals (60.00%)**. The matched Kalshi side scored 226, 185 and 195 on those same games, lines and settlements. Reaching 70% requires 238 correct in each market. These leaders remain 4, 42 and 34 correct calls short. No model has established predictive superiority.

| Market | Best observed method | Correct/graded | Matched Kalshi | Model alone correct | Kalshi alone correct | 95% interval for model accuracy |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Winner | PyTorch MLP, basketball inputs with last-10 features removed, raw 120-minute member. Uses its signed opinion when available, then the native alternate-spread curve, then the matched market | 234/340 | 226/340 | 18 | 10 | 63.71–73.51% |
| Spread | Registered NFL team-tail transfer, nfl_team_tail_8_s5_half_market, with an equal blend of the team-score tail and the selected market probability | 196/340 | 185/340 | 83 | 72 | 52.34–62.79% |
| Total | Three archived members tied. Each takes its signed opinion when available, then a half native-curve and half market blend, then the matched market | 204/340 | 195/340 | 34 | 25 | 54.71–65.07% |

Total discordant counts refer to the first tied member. Each scorecard gives its own confusion matrix, fallback counts and nominal Wilson interval. Paired 95% intervals for the accuracy difference, resampling 47 Pacific game dates together, span −0.95 to +5.61 percentage points for winner, −3.44 to +9.83 for spread and −2.21 to +8.13 for the first tied total. The season outcomes selected the leaders. These intervals have no adjustment for that search. [All exposed and frozen selections](closest-leaders.csv) · [38,852 scorecards and confusion counts](closest-scorecards.csv.gz) · [Independent recount and paired intervals](independent-recount.json)

**Every game is available in one table.** Its 1,020 game-market rows contain both sides, actual market terms, the exposed and frozen pick, Kalshi’s pick, the result, quote and snapshot times, price quality and a source fingerprint. The companion file keeps both winner nomination windows. The selections are retrospective validation decisions. [All 340 games × three markets](closest-all-games.csv.gz) · [One row per policy selection and game](closest-fixtures.csv.gz)

## The archived members

| Market | Full immutable member ID | Archived recipe |
| --- | --- | --- |
| Winner | dcbc72add41c4bc9ce63ee085b66d2b7301c192c5126454a9be57ee2ce398c90 | PyTorch MLP, B095_BB_NO_L10, raw, 120 minutes |
| Total | 5042b77c10461ce89330c84cf9cb43125c34c926d068d6b8da92bbcac94c7478 | XGBoost, B095_BB_REST_ONLY, raw, 60 minutes |
| Total | 6de7414e7261bdcc7ed4f85942dfa0b026bdf24c48b02e1297b8ceb569bf77c9 | scikit-learn linear, ALL_MARKET_PLUS_BASKETBALL, B095 mean-bias adjustment, 120 minutes |
| Total | 75fdbf9f697237758f57c1af228092dc9c38ad444eb2a2cf515bf2ec2b3e1238 | scikit-learn linear, B095_MARKET_BB_INTERACTIONS, B095 mean-bias adjustment, 120 minutes |

The recorded-pregame lane requires the original issue clock. The separate chronological archive lane admits its registered prevalidation reconstruction. The full scorecard covers 5,808 archived model ledgers, saved score laws, archived family votes, native curve rules, NBA receiving rules and the new residual tests. Its 13,209,680 decisions overlap across settings. They represent 340 distinct games. The owner first repriced 49,082 saved source rows and matched the original calls, probabilities, settlements and lineage in the 09:49 Pacific production return. It performed zero new base-model fits. [Repricing receipt](repricing-receipt.json) · [Registration and ranking rules](closest-registration.json) · [Dispositions for the 190 entries reviewed](register-190-audit.csv)

## The six earlier quotes

Each market had **338 native two-sided prices verified at the exact official T−15 and two earlier positive-size pairs**. Brooklyn at Chicago and Golden State at New Orleans both had a 00:45:00 UTC December 8 cutoff. The Odds API’s Kalshi market update was 00:40:27 UTC and its snapshot was 00:40:36. The next provider snapshot was 00:45:36, after cutoff. Those six observed prices predate T−15 by 4 minutes 33 seconds. The exact native archive supplies zero two-sided price pairs for those two games. All six earlier selections retain their original sides, tickers, term predicates, timestamps and prices. [The six exact-price gaps](closest-price-gaps.csv) · [Games missing every matched input](closest-missing.csv)

Each side’s gross payout is the reciprocal of the buy ask. For spreads and totals the selection maximizes the smaller gross payout across the two sides, then the larger payout for ties, then ticker order. There is no floor or cap. Kalshi’s control picks the shorter payout on the same pair, with literal ties to NO. Full-market proof at exact T−15 covers 259 native spreads and 126 native totals. The 340-game cohort uses the best observed exact native lines and earlier paired provider prices. Provider-only selection can choose another line even on a game with native coverage. Displayed provider winner prices exist for all 340. The nearest provider snapshots had two positive winner sizes for 337. The three other games required earlier positive quotes for the separate provider-only executable-price board.

## Policies chosen before 2026–27

| Nomination window | Winner vs Kalshi | Spread vs Kalshi | Total vs Kalshi |
| --- | ---: | ---: | ---: |
| One earlier NBA season | 226/340 vs 226/340 | 162/340 vs 185/340 | 195/340 vs 195/340 |
| Two earlier NBA seasons, equally weighted | 227/340 vs 226/340 | No eligible earlier line election | No eligible earlier line election |

The one-season winner nominee was a fixed NFL blend of a raw archived score and the market at equal weights, with a 1/2 decision threshold. The two-season winner nominee used a calibrated archived score at 1/4 weight and an 11/20 threshold. The spread nominee was the chronological B101 member 6d053168e14638bf01d7368702851f49b5e8a993ab8e34a191828c14fa3bb87b. The earlier total election chose the shorter gross payout itself. Both full fixed NFL model IDs and thresholds are in the leaders file. [Every frozen identity and matched result](closest-leaders.csv)

## New NCAA receiving tests

Both NCAA receipts, entries 189 and 190, carry the donor’s 27 predeclared team-residual settings, the residual-only market-offset logistic model, a previous-season fixed election and an earlier-settled weekly election. Each residual stack used independently priced and settled 2025–26 NBA rows only, with 1,060 winner, 1,071 spread and 1,066 total training rows. The prior archive has zero direct cutoff-qualified original score directions under this rule. The forecast coefficient, interaction and full donor stack lack the necessary earlier NBA input. The residual-only model and fitted market-offset intercept comparator are separately identified.

| Receiver | Winner vs Kalshi | Spread vs Kalshi | Total vs Kalshi |
| --- | ---: | ---: | ---: |
| Prior-only residual stack | 226/340 vs 226 | 182/340 vs 185 | 163/340 vs 195 |
| Earlier-settled weekly election | 223/340 vs 226 | 187/340 vs 185 | 194/340 vs 195 |
| Best exposed in this receiving study | 230/340 vs 226 | 194/340 vs 185 | 194/340 vs 195 |

The team impacts for any week use earlier weeks’ outcomes whose witnesses precede Monday midnight Pacific. Missing numerical price pairs or unbound teams invoke the registered control. All 93 receiving cards and 24 held-week locks disclose the preceding-season sample, parameter hash where applicable, selected member and latest admitted result. [All donor cards](closest-donor-scorecards.csv) · [Every weekly lock](closest-donor-locks.csv) · [NCAA transfer specification](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/docs/ncaa/v15/research/2026-12-08-prior-stack-187)
