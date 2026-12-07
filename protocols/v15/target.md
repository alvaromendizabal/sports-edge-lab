# V15 selection and coverage contract

For completed-game validation at scheduled start minus **900 seconds**, select one full-game spread contract and one full-game total contract independently for each fixture. All contenders within a comparison receive the same target. The model chooses YES or NO after selection is sealed. A full-game winner uses the established verified team-winner identity without a payout filter. Preserve the native tie, overtime, void and settlement terms for each competition and event.

For an upcoming fixture, take the latest available verified pregame snapshot at the time of this run, even hours or days before the game or inside T−15. Apply the same full-game terms, two-sided ranking and tie-breaks at that observation time. Publish the actual observation and issue clocks under a latest-available pregame label. The T−15 target IDs below apply to historical grading. [Upcoming games and owner exit](master.md#upcoming-games-and-owner-exit)

## Rank a single two-sided binary

Use the exchange's authenticated YES and NO **purchase asks** for the same native ticker in dollars per $1 winning settlement. Gross decimal payout includes returned stake and equals the exact reciprocal ask before fees. An executable opposing bid establishes an ask only when the venue's binary matching convention proves the equivalence at that instant. Reject a zero or absent offer, crossed or inconsistent evidence, stale snapshots and unverified boundary sentinels. Preserve actual quote precision using exact rational or decimal-to-rational arithmetic. Ranking uses unrounded values. Store displayed payouts separately.

For asks y and n, choose the **smallest** tuple

```text
(max(y,n), min(y,n), canonical_contract_ticker)
```

This maximizes the smaller of the two gross payouts first, then maximizes the other payout, then takes the alphabetically first canonical ticker. No floor and no upper payout cap apply. A 1.90×/1.93× pair beats a 1.80×/2.04× pair. A pair with a 1.79× side can win. Both sides must belong to one contract. Deduplicate representations of the same native contract by proven identity before ranking. If equivalent-looking tickers are genuinely different contracts, keep them distinct. Conflicting evidence requires reconciliation. Never take one side from each of two strikes.

Bind exact team names, both signed handicaps or both total predicates including equality under the native terms. Preserve overtime inclusion, event status, collateral and any nonstandard terms. A threshold in a ticker is insufficient on its own. Seal the fixture/cutoff, complete menu enumeration or enumeration gap, retained candidates, canonical identities, raw-source hashes, quote clocks, source method, selector version, ranking tuple and selected ticker before joining outcomes or model data.

## Two evidence levels, two reportable questions

| Market | Market-wide best proven | Best pair observed at cutoff |
| --- | --- | --- |
| Spread | `V15_T15_SPREAD_MAXIMIN_CERTIFIED_R1` | `V15_T15_SPREAD_MAXIMIN_OBSERVED_R1` |
| Total | `V15_T15_TOTAL_MAXIMIN_CERTIFIED_R1` | `V15_T15_TOTAL_MAXIMIN_OBSERVED_R1` |

Key every ID by competition (NFL, FBS, NBA, NCAAM or NCAAW), season, stable game ID and exact cutoff. The NFL predecessor's no-floor IDs can supply equivalent evidence after a row-by-row identity check. Preserve their original names and seals. Keep the established verified-market winner ID separate.

**Certified** requires exhaustive authenticated menu membership as of the cutoff and a verified best pair. Every competitor must have exact quotes, be proven unavailable, or have a valid bound showing it cannot beat the selected tuple including both tie-breaks. An unobserved menu member or potentially better rival leaves this status unresolved. A complete listing with no verified quotes does not establish that all offers were absent. Proving no two-sided contract requires affirmative evidence across the exhaustive menu.

**Observed** uses the best authentic, term-bound pair among available exact T−15 quotes. Record whether the menu is complete and every missing price or listing known to affect proof. It can yield a usable line when the global best remains unresolved. Certified rows must match the observed choice when supplied the same evidence. An empty observation is missing. Never choose an easier strike to gain coverage. A forecast on an unknown line cannot be graded as a V15 pick.

## Time, sources and grading

Use only an as-of schedule version with evidence it was known at T. Record reschedules and original and revised deadlines. Accept a gap-free sequence anchored to a native snapshot, or a supported native point-in-time reconstruction tied to the exact cutoff. Authenticate roster, event, terms, lifecycle and ticker receipts. Quote-based interval extrema can rule out competitors when mathematically sufficient. Trade candles, hourly extrema, later order books or an earlier displayed number cannot establish a particular pair at T. For exact-cutoff evidence already available from a source or archive, retain sequence numbers and recovery gaps, seal the menu and observations, reconcile both sides and preserve issue and receipt timestamps. Record an outage as a coverage gap. Owner runs publish current pregame observations immediately and exit after available work. Search existing caches and the authorized sources, including The Odds API when configured. A provider record can establish only fields, identities, clocks and menu breadth it actually supplies.

On the selected contract, the shorter-payout control takes the side with the higher ask. An exact tie selects native NO. Derive outcomes from Kalshi's settlement, cross-check the official final score against the native terms, and retain corrections. Record pending, void, canceled and special settlements separately. Use native binary grading for spread and total. Do not manufacture a sportsbook push. For outright team prediction retain the game's tie and the contract's payout separately and publish the winner-policy grading convention. Prices, fees and executable depth are separate measures whenever reporting trading returns.

Test on invented fixtures for a below-1.80 winner, strong-versus-weak pair, equal first ranks, swapped YES/NO, exact ticker ties, duplicates, missing offers, non-dominating and potentially dominating missing quotes, incomplete listing, T−1 leakage, an unresolved as-of schedule, and zero graded rows. Demonstrate one actual selection per competition/market when available. Publish permitted named, rounded summaries and retain exact raw audit details privately.

## Reuse a previously certified floor study

If at least one old-floor pair cleared its floor, a rival proved below that same floor on one side cannot win the new first comparison. Rerank every pair from the qualifying group under V15, including full tie breaks. Validate native identity, terms, completeness, cutoff and bounds. A floor-based winner by itself cannot establish the strongest pair. For a previously empty qualifying group, reopen the whole menu.

[Native orderbook convention](https://docs.kalshi.com/getting_started/orderbook_responses) · [Historical candle endpoint](https://docs.kalshi.com/api-reference/historical/get-historical-market-candlesticks)
