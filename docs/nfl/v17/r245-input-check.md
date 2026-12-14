# Pittsburgh at Jacksonville · What changed with the Monday prices?

At 10:58 p.m. Pacific on Sunday, December 13, Kalshi still showed Jacksonville −6.5 and a 37.5 total. The original five models favored Jacksonville and Under. **Only two of those five spread forecasts and none of those five total forecasts avoided missing weekly market inputs.** All picks here are unsigned previews.

The Pittsburgh–Jacksonville row of the weekly archive has an input timestamp of November 25 at 02:39 UTC. Its spread, total and paired moneyline presence flags are all zero. The corresponding stored fields use zeros for absent values. Repricing a saved forecast at the same line preserves those inputs. A current quote does not fill the earlier weekly record.

## Original Kalshi picks

| Market | Archived calls | Ranks retaining weekly market columns | Ranks without those columns |
| --- | --- | --- | --- |
| Spread at one hour | 5 Jacksonville −6.5 | 1, 2, 5 | 3, 4 |
| Total at five minutes | 5 Under 37.5 | All five | None |

The five rankings describe older replay models. The Monday observation precedes both deadlines. A separate caucus can reach a different conclusion because it excludes delegates that lack required inputs. Neither agreement nor the number of eligible votes supplies a calibrated win probability.

## All original model positions

| R215 input review | Spread | Total | Winner | All positions |
| --- | ---: | ---: | ---: | ---: |
| Weekly market columns retained | 54 | 108 | 149 | 311 |
| No weekly market group | 50 | 36 | 25 | 111 |
| Other model families, outside the R215 check | 11 | 6 | 25 | 42 |
| No verified call at the current DraftKings line | 35 | 0 | 0 | 35 |
| Confidence abstention | 0 | 0 | 1 | 1 |
| All | 150 | 150 | 200 | 500 |

The 500 positions include repeated models across ten deadlines and separate native and two-team Kalshi winner designs. They do not represent 500 independent predictions. The [position ledger](r245-input-check.csv) includes the alias, rank, pick, feature clock, price clock and calculation time. We checked the registered input groups against the frozen feature matrix and reproduced the training-only column selection using preceding seasons. Retaining an input does not prove it changed a particular pick. The audit does not grade a forecast or infer how it would have performed with complete weekly data.

## Prices and timing

The four native Kalshi pairs were unchanged from the prior check. Three of 12 provider pairs moved in price. FanDuel changed its winner prices. Polymarket US changed its winner and total prices. All provider lines held, and no original selection changed sides on a matched question. Polymarket US remains a price comparison only.

Of 500 positions, 464 had a saved or reconstructed call. At calculation time 322 were still ahead of their cutoff and 142 were late. We retained previous deadlines and made no change to weekly locks or the Circa sheet.

[Latest prices](pregame-prices.csv) · [Prior prices](monday-2143.csv) · [All observed provider pairs](pregame-check.json)
