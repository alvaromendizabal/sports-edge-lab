# FBS latest observed winner prices at or before T−15

This supplement removes the five-minute age restriction **for this separate observed-price winner comparison**. It retains the 878 original near-15 decisions and adds 12 earlier native bid/ask observations already preserved in the archive. The same fixed reviewed winner policy is replayed on each additional native contract. There is no new model election, grid search or fitted coefficient.

| Population | Correct / graded | Accuracy | Missing among 901 finals |
|---|---:|---:|---:|
| Fixed reviewed winner, broader observed cohort | **695/890** | **78.09%** | 11 |
| Kalshi shorter-payout side, same contracts | **692/890** | **77.75%** | 11 |
| Original near-15 reviewed winner, unchanged | 683/878 | 77.79% | 23 |
| Original near-15 Kalshi control, unchanged | 680/878 | 77.45% | 23 |

The additional 12 games grade 12/12 for both the model and Kalshi. This is newly exposed coverage in the comparison, not newly fetched historical data or evidence of a stronger predictive model. The five deadline panels and exact-T−15 results remain unchanged.

## What the older prices establish

Each additional pair comes from one authenticated native historical candlestick: `YES ask = yes_ask.close` and `NO ask = 1 − yes_bid.close`. Both fields use the same closed hourly period. Their reciprocal gross payouts are calculated exactly, without a payout floor or cap. No trade-price field substitutes for either purchase price. The selected close is the latest usable paired close at or before the target in its saved source response.

Kalshi’s [historical candlestick schema](https://docs.kalshi.com/api-reference/historical/get-historical-market-candlesticks) separates YES bid/ask fields from traded prices. Its [orderbook documentation](https://docs.kalshi.com/getting_started/orderbook_responses) establishes that a YES bid corresponds to a NO ask at one dollar minus that bid. These are observed native bid/ask prices with valid reciprocal gross-payout calculations.

The observations do **not** contain order size or proof that a requested quantity would fill. Their recorded time is the end of an hourly observation, not an exchange tick-update timestamp. They also do not prove the exact-T−15 price or a whole-menu maximum at that instant. They therefore qualify for this clearly labeled retrospective observed-price supplement, while execution-size and exact-target certification remain false.

## The 12 additional observations

All times below are UTC. Age is measured from the end of the observed hourly period to T−15; it is not a claim about the last exchange tick update.

| Game | Observation UTC | Age before T−15 | Model / Kalshi |
|---|---|---:|---|
| San José State at USC | 2026-08-29T16:00:00+00:00 | 2h 45m | USC / USC |
| Fordham at North Dakota State | 2026-09-05T03:00:00+00:00 | 16h 15m | North Dakota State / North Dakota State |
| Norfolk State at Old Dominion | 2026-09-05T19:00:00+00:00 | 2h 45m | Old Dominion / Old Dominion |
| Nicholls at Kansas State | 2026-09-05T19:00:00+00:00 | 3h 45m | Kansas State / Kansas State |
| Northwestern State at Louisiana Tech | 2026-09-03T23:00:00+00:00 | 48h 15m | Louisiana Tech / Louisiana Tech |
| Portland State at San Diego State | 2026-09-05T19:00:00+00:00 | 6h 15m | San Diego State / San Diego State |
| Morgan State at Arizona State | 2026-09-03T23:00:00+00:00 | 50h 45m | Arizona State / Arizona State |
| Mississippi Valley State at Sacramento State | 2026-09-05T19:00:00+00:00 | 6h 45m | Sacramento State / Sacramento State |
| UT Martin at West Virginia | 2026-09-10T01:00:00+00:00 | 63h 45m | West Virginia / West Virginia |
| Stony Brook at Ball State | 2026-09-12T17:00:00+00:00 | 45m | Ball State / Ball State |
| Cal Poly at San José State | 2026-09-13T00:00:00+00:00 | 45m | San José State / San José State |
| UT Martin at Memphis | 2026-09-19T22:00:00+00:00 | 45m | Memphis / Memphis |

Every added model input precedes the final T−15 decision time. Forecast inputs may be newer than the retained price, which is explicit in the CSV; the evaluation asks what the fixed policy would decide at T−15 using the latest retained eligible observation. Native terms, native settlement and official winner are checked independently of the price. Historical issue times remain blank because these are retrospective replays.

## Why 11 winners remain unpriced

All 23 original near-15 gaps have complete two-member native winner listings. None has an authenticated eligible winner pair in the corrected T−5-day, T−1-day or T−1-hour registry. Twelve have the older native bid/ask observations above. The remaining 11 have listed markets but no retained opposing purchase pair; they are not identity conflicts or games removed from the census.

The final saved event-specific subscription survey for those 11 contains 50,099 observations: 28,999 successful event responses, 21,092 event-not-found responses and eight rate-limit attempts subsequently recovered. None of the successful event responses included a Kalshi bookmaker, offer or pair. Last-trade direction exists separately for all 11 and is excluded from this price-matched comparison. These findings describe the retained survey, not proof that no quote ever existed.

| Remaining fixture | Game ID |
|---|---|
| Ball State at Ohio State | 401858432 |
| Tennessee State at Georgia | 401856658 |
| Missouri State at Texas A&M | 401856668 |
| Norfolk State at Virginia | 401858220 |
| Grambling at TCU | 401856789 |
| Portland State at Oregon | 401858455 |
| Kent State at Ohio State | 401858454 |
| Buffalo at Penn State | 401858456 |
| Murray State at Oklahoma State | 401856803 |
| Delaware State at South Florida | 401862777 |
| Central Arkansas at Florida State | 401858237 |

## Reproduction and evidence

The guarded owner’s `older_observed185.verify` reopens the 12 SHA-verified quote sources, 12 native terms objects and two native settlement responses; verifies the same-period bid/ask conversion, exact reciprocal gross prices, pregame cutoffs and source identities; and reruns the unchanged `forecast-only preseason stack` policy. It checks that all 878 original near-15 decisions and clocks remain identical, then regrades the 12 additional decisions. The local adapter passed in 0.73 seconds. Final assembled native owner qualification is recorded with the owner release.

This supplement has zero new provider calls, zero new base-model fits and zero independent prospective grades. The count 695/890 is validation-only and does not establish an independently proven predictive champion.

[All 901 finals and every missing reason](latest-observed-winner-all901.csv) · [Twelve native source proofs](older-native-12-proof.csv) · [Remaining eleven](remaining-eleven.csv) · [Source hashes and result verification](verification.json) · [Local owner-adapter check](adapter-check.json)
