# Native Kalshi coverage and settlement reconciliation

For the December 7, 2026 FBS owner qualification, we checked all 623 fixture markets that still lacked a complete native benchmark. All 623 event requests succeeded. The event data supplied zero additional executable pairs at the exact cutoff. A separate check of native settlements and saved forecasts established 305 additional correct-or-wrong outcomes across the uncertified spread and total rows.

## What was available at kickoff minus 900 seconds

| 2026 completed cohort | Fixtures | Native proof before this check | Gaps checked | Gaps after this check |
| --- | ---: | ---: | ---: | ---: |
| Winner, expanded matched price control | 901 | 816 | 85 | 85 |
| Spread, market-wide certified selection | 901 | 658 | 243 | 243 |
| Total, market-wide certified selection | 901 | 606 | 295 | 295 |

Final scores established the winner of all 901 games. The original matched winner benchmark covered 780. The expanded control recovered another 36 earlier. The observed best exact pair covers 897 spreads and 892 totals. For 4 spreads and 9 totals, even an observed pair remains unavailable. In the other 239 spread and 286 total gaps, a rival could still outrank the observed pair.

We requested one-minute event candlesticks at the verified scheduled kickoff minus exactly 900 seconds for 243 spread events, 295 total events and 85 winner events. We retried rate-limited requests and received HTTP 200 for all 623. Among 1,851 tickers with missing evidence, 1,050 appeared in the response window. Nine had a positive executable quote on one side of a bar ending exactly at cutoff. We checked all nine against the retained individual-contract evidence. Every price and side already appeared in that evidence. The other required side was still missing. A successful HTTP request, trade price or later observation cannot establish both executable asks at the cutoff. [Kalshi event candlestick API](https://docs.kalshi.com/api-reference/events/get-event-candlesticks)

The owner ranks each signed native contract by the smaller of the two reciprocal ask prices, then by the larger reciprocal and finally ascending ticker. This uses exact payouts across the menu with no price floor or cap. On an unresolved menu, the observed line and its grade retain their own coverage denominator. [FBS target and recovery rules](../../../../../../protocols/v15/fbs/owner.md)

## What can be learned while the exact line is unresolved

For each missing spread or total, we retained the observed candidate plus every rival that could still win under the price bounds. We repriced the saved score distribution separately on each possible signed target and checked its settlement. When every possible choice yields the same correct-or-wrong answer, that answer contributes to the whole-season bounds. A fixture with no known pair or a conflicting settlement keeps its uncertainty. This procedure supplies no new historical quote or certified line.

| Fixed saved model, 2026 | Correct on certified contracts | Additional certainly correct | Additional certainly wrong | Additional ambiguous | Possible correct on all 901 |
| --- | ---: | ---: | ---: | ---: | ---: |
| ridge2020 spread | 330/658 | 70 | 75 | 98 | **400–498** |
| ridge2020 total | 284/606 | 71 | 89 | 135 | **355–490** |

The intervals are counts of possible correct calls on the full 901-game season. Their upper endpoints include every ambiguous fixture as correct. Even those upper endpoints fall below the 631 correct calls required for 70% for this fixed spread model and this fixed total model.

We checked 2,321 candidate settlements against the independent football score and contract terms. Of those, 2,319 agreed. An independent implementation checked all 2,321 candidates using signed threshold arithmetic, reproduced 2,152 fixture-policy bounds and eight season scorecards, and reproduced the saved models’ decisions on 3,792 already-certified fixture-policy rows. The native settlement source archive used for qualification has SHA-256 `896d82e1b33e015253cba448dad887901653dbe28f97e9ad610bafb2ff21778d`.

## Two conflicting settlements

Middle Tennessee beat Western Kentucky 51–42 on November 7, a nine-point margin. Two Kalshi records for Middle Tennessee returned NO with an expiration value of 3. At their posted thresholds a nine-point win clears both lines. These two contracts remain disputed wherever a possible target depends on their settlement. Existing certified grades are unaffected. [Official Western Kentucky box score](https://wkusports.com/sports/football/stats/2026/middle-tennessee/boxscore/13432)

| Native ticker | Signed line | Kalshi settlement | Official football result at that line |
| --- | --- | --- | --- |
| `KXNCAAFSPREAD-26NOV07WKUMTU-MTU5` | Middle Tennessee −4.5 | NO | Covered |
| `KXNCAAFSPREAD-26NOV07WKUMTU-MTU6` | Middle Tennessee −5.5 | NO | Covered |

## Upcoming native markets

The independent open-market census read all pages for each of the three series and checked matching events and executable depth. Across 41 named upcoming fixtures, native winner markets were available for **41/41**, native spreads for **5/41**, and native totals for **1/41**. That supplies 47 of 123 requested fixture-market combinations at this snapshot. The other 76 are 36 spreads and 40 totals. An outstanding postseason slot can acquire an opponent and new native markets later. Upcoming quote availability is evaluated at issue time. Completed-game validation keeps its fixed cutoff.
