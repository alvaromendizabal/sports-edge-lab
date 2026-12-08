# What the subscription returned for 2026 FBS

The owner retained 901 completed fixtures. All 271 games in this additional search matched a historical event ID from The Odds API. We queried the Kalshi bookmaker for the missing markets on each game, from T−15 back six hours on a five-minute grid. Requests combined markets by fixture and timestamp and included alternate spreads and totals.

| Coverage check | Result |
|---|---:|
| Missing markets checked | 516 (109 winners, 271 spreads, 136 totals) |
| Event requests completed | 19,637/19,637 |
| New / reused event lookups | 17,863 / 1,774 |
| Event responses / event absent at requested archive time | 19,636 / 1 |
| Additional eligible two-sided prices / additional credits | 0 / 0 |
| Other cached bulk fixture-market observations checked | 9,551, with zero offers |

Among 19,637 event checks, 18,022 returned a matched event with none of the requested Kalshi prices, 1,614 retained checks had no eligible offer, and one historical lookup returned an absent event. Another 219 market timestamps already had specific search receipts. An earlier seven-day search covered all 27 missing broad winner controls. These are measured archive gaps for specific markets and times. The source check has zero outstanding tasks.

[All 516 checked markets](v173-six-hour-missing.csv) · [Full request and cache counts](v173-six-hour-source.json) · [Prior seven-day winner search](../v172-coverage/winner-history/winner-history.md) · [Subscription API timing](https://the-odds-api.com/liveapi/guides/v4/#get-historical-event-odds)

## Two different market observations on the same fixture

We reconstructed all 2,703 subscription target rows from the two-sided offers, source clocks and native tickers. We also repriced every available fixed-model call with the saved football distribution. The table below restricts both sources to the same game and fixes the forecast, kickoff vintage and model rule. Each model is compared with the favorite on that source's selected contract. Outright winners concern equivalent team outcomes on differently constructed order books.

| Market | Same games | Same strike | Different strike | Exact T−15 model / Kalshi | Subscription snapshot model / Kalshi |
|---|---:|---:|---:|---:|---:|
| Winner | 707 | — | — | 502 / 522 | 502 / 521 |
| Spread | 451 | 433 | 18 | 229 / 228 | 228 / 234 |
| Total | 517 | 497 | 20 | 241 / 265 | 241 / 263 |

The different strikes changed one spread pick. None of these 38 strike changes crossed the final scoring margin or total on its game. Across all common games the shorter-payout side changed five times for winner, 28 for spread and 42 for total. Eight rescheduled games had a stored score forecast tied to an earlier kickoff vintage. Requiring the same kickoff for both sources switched 24 native decisions from direct prediction to the registered fallback. Three picks changed. Archived grades and source-specific analyses retain their original rules.

For Texas Tech and Utah in the Big 12 championship, the native menu contained 31 spread contracts. Twenty-two supplied both cutoff asks, seven had price bounds below the incumbent's payout and two had no offer. Both sources selected Utah −1.5 / Texas Tech +1.5. The cutoff asks were 0.50 and 0.51, for a lower gross payout of 100/51. The subscription carried 29 paired lines and quoted the same selection at 2.00 / 1.96 before cutoff. Utah won 34–33. The verified contract settled NO, making Texas Tech +1.5 the winning side.

[Rebuilt targets and Texas Tech–Utah settlement witness](v173-menu-replay.json) · [Every common selection with quote times](v173-common-contracts.csv) · [Fixed-model comparisons and vintage differences](v173-common-reprice.json)

## Why 85 winners lack an exact market control

Every one of these fixtures had two identified outright contracts. Of the 170 contracts, 60 had only a YES ask, 30 had only a NO ask and 80 had neither at T−15. Thirty fixtures had a one-sided price on both contracts, 30 on one and 25 on neither. The fixed model still has a graded winning-team prediction on all 901 games.

[Every missing exact winner and each available side](v173-exact-winner-quote-gaps.csv) · [Quote evidence counts](v173-exact-winner-quote-gaps.json) · [Source and comparison registration](../v173-source-and-targets/registration.json)
