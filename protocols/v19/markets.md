# Markets, line selection and decision time

Follow [target construction](target-construction.md) and the [source matrix](venue-models.md). Select Polymarket US candidates exclusively on Kalshi 2025–26 and test them on Polymarket US 2026–27 only. Use each other venue’s own prices in both phases. Keep historical leaders, validation choices and verified forward results separate.

**[Kalshi coverage first](kalshi.md).** Recover winner, spread and total pairs for every game at all nine cutoffs. Freeze source manifests for training, validation and testing before fitting. Publish gaps by season, venue, market and cutoff. Refresh the audit before selection. Test evidence never drives model choice.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) alongside sport features in training and inference. Reprice each supported question. Test the effects of movement, freshness and interactions in chronological folds. Preserve unsupported questions in the coverage report.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Use the [machine-readable contract](contracts/policy.json) and [clock and pricing reference](reference/README.md) in every sport. The schedule is independent of the offers.

Before scoring a [caucus](caucus.md), top-five lineup or [transferred method](exchange.md), seal one common target and control per decision. Every competitor sees the identical event revision, period, orientation, line, price pair, product, settlement and evidence clock. A new question needs a new target ID. Leave a reasoned gap for any method whose original prediction cannot answer it. Preserve the official [game ledger](coverage.md) independent of the number of offers.

## One selector with nine times

| Label | Key | Elapsed minutes to start |
| --- | --- | ---: |
| T−2d | T2D | 2,880 |
| T−1d | T1D | 1,440 |
| T−2h | T2H | 120 |
| T−1h | T1H | 60 |
| T−45m | T45M | 45 |
| T−30m | T30M | 30 |
| T−15m | T15M | 15 |
| T−10m | T10M | 10 |
| T−5m | T5M | 5 |

Use one fifteen-minute tab. For the two day-based deadlines search within six hours either side, for T−2h within 30 minutes and for T−1h and the minute deadlines within ten minutes. These are search priorities. Search to opening or exhaustion for earlier verified evidence and disclose its age. A later observation never counts as available at an earlier deadline. Reject withdrawn offers and resolve contradictory evidence before selecting a pair.

Calculate D = scheduled start minus elapsed duration in UTC using the schedule version known then. Respect earlier actual start, suspension, in-play transition and market close. Freeze original schedule versions and create a new revision on a reschedule. An unannounced slot has no invented deadline. Preserve Pacific display including daylight saving offsets.

### Closest observation, with its real time

Find the last valid complete pregame observation at or before D and the first valid pregame observation after D. Compare **absolute elapsed seconds**. Prefer the earlier one on an equal distance. Within the same instant prefer independently authenticated precise evidence, then recorded stable source order. Quarantine conflicting evidence that could change the target. Store signed offset in seconds (positive is later), distance, actual lead to start and a link to the observation. Search each direction independently until a closer eligible pair is ruled out or show how far the search went.

- **Closest book** is a historical comparison. Use each game’s nearest supported pair and label every positive offset as a later replay. Show the count of later observations. Nearest availability can be known only in hindsight.
- **Available at decision** is the default for model inputs, votes and deadline verification. Use the exact pair or the latest eligible state by D. If the only pair arrives later, retain the original gap. Keep this record separate from the nearest comparison.
- **Actual-time decision** uses a separately registered policy and the real time when the eligible pair became available. Keep its true lead time, the original deadline, the signed offset and a separate comparison excluding shifts. Use only features available by their declared cutoffs. Never label a reconstruction as signed.
- **Upcoming** shows the latest verified pregame pair first. Show observation time, scheduled deadline and a warning that the price may change. Reprice each candidate on the new terms. Keep saved picks with the terms under which they were made.
- **As issued** requires the actual original target, policy and signed pregame receipt. An independently preregistered wait-for-opening policy can issue at its later real clock and earns its own record. It cannot claim an earlier horizon. The real-time process never waits for a post-deadline quote to decide an earlier call.

For example, if D is 18:00 and the verified books are 17:56 and 18:01, the historical nearest is 18:01 (+60 s). An on-time issue can use 17:56 (−240 s). At 17:59 and 18:01 the earlier observation wins both. If information arrives at 18:01, it cannot enter a model frozen for 18:00. For earlier-price tradability tests, cap inputs at the earlier represented execution instant or prove the offer still existed at decision. Keep later repricing of an already frozen law distinct from a new forecast.

## The four sources

Use the existing The Odds API subscription, within its authorized quota. Resolve credentials privately. Pin the precise bookmaker allowlist and reject any unexpected key. Use decimal format, UTC and the competition key in the owner guide. Preserve raw precision privately.

| Key | Product | Primary use |
| --- | --- | --- |
| `kalshi` | Kalshi | Reference native event contracts, benchmark and direct validation |
| `polymarket_us` | Polymarket US | Independent US contract and matched-question comparisons |
| `draftkings` | DraftKings Sportsbook | Regular US moneyline, handicap and total |
| `fanduel` | FanDuel Sportsbook | Regular US moneyline, handicap and total |

Exclude global Polymarket from US counts and all primary fits. Inventory it separately for historical feasibility. Exclude both sportsbook brands’ prediction products, proxy grading and synthetic exchange books. Retain the true source of each example. Verify native contract identity, sides, lifecycle, bid/ask precision, depth, rules and settlement. A historical US chart with a genuine paired display and documented timestamp can support separately labeled replay. Unknown side updates or available size remain unknown. The sportsbooks use only The Odds API for primary prices. Confirm coverage by sport, date, product and market.

### Acquisition

- Batch shared sport snapshots for `h2h,spreads,totals`. Fetch per-event main and `alternate_spreads,alternate_totals` menus where supported. Retain all strikes. For historical work use the historical sport odds, events and event-odds routes. Follow returned previous and next snapshot timestamps with a visited set. Requests resolve to a snapshot at or earlier than the requested time. Inspect the following available snapshot separately for nearest-book research. A new observation bearing an old update timestamp cannot establish past availability.
- Match exchange event, bookmaker ID, revision, market period, side orientation and settlement using two independent identity checks where possible. Store requested time, returned snapshot, individual updates, retrieval and durable receipt separately. Use event availability and provider release as known then. Never double-count a reschedule or a team alias. Keep raw and normalized menus, fee schedule, size, freshness, hashes, rights and acquisition cost privately.
- Validate price pairs from one coherent book. No crossing venues, asynchronous snapshots, alternative strikes, periods or team listings to form an artificial pair. A single trade, midpoint, close or opposing team YES listing cannot fill a missing binary side. Preserve a separate two-team-YES population. An approved title comparison requires two confirmed finalists and both affirmative asks at the same instant. Grade its own settlement.

## Choose targets before seeing a forecast or outcome

For a winner use the registered full-game moneyline or native team predicate. Preserve tie options and refund terms. Orient home/away, YES/NO and the sign of a team handicap explicitly. For spread and total select independently within the snapshot.

1. For native event contracts require the executable buy sides of the same binary, ticker, strike, period, rules and instant. With a unit winning payoff, gross decimal payout is 1 / ask. Use a complementary bid only when the book’s matching rules establish that executable opposite ask. Preserve provider-observed payouts at their precision. Mark any uncertified precision or size.
2. Among coherent exchange strikes maximize the **smaller** gross payout, then the larger payout, then ascending canonical contract ID. No payout floor or cap. Store all candidates and selection tuple before grading. Record the best observed pair. Claim market-wide certification only when the complete active menu and tie-break are proven. Exact clock, order size and exhaustive menu are separate properties.
3. Use the book-designated main sportsbook line for its standard comparison. Resolve a genuine main-line tie using the same payout order then stable ID. Alternate-line comparisons have separate manifests. A sportsbook market with only alternate evidence cannot silently become a main line. Keep a second balanced-payout study across main and alternate lines when preregistered.
4. A fixed control takes the shorter gross payout on the sealed target. For an exact native binary price tie use NO. For paired team YES contracts use the registered home team, for sportsbook two-way ties use home or Under, and for a named draw market use a frozen outcome order. Freeze all tie rules before outcomes. The forced model side uses calibrated event probability above 0.5, or its preregistered earlier-fit decision policy. Keep native binary equality under its settlement predicate. Track sportsbook pushes/refunds separately and exclude them from binary correct/wrong. Record official ties, OT, canceled, void and disputed outcomes. Never impose sportsbook pushes on binary Kalshi contracts.

## Keep the questions comparable

Grade (a) each source on its own contract, (b) identical contracts across available sources, (c) all four sources on an identical-question intersection, and (d) the three markets on a common fixture intersection as a supplement. Identical requires game, decision basis, direction, full-game scope, strike, equality, tie, push, overtime and settlement equivalence. A mathematically equivalent foreign price is evidence for its own venue. It cannot make an absent Kalshi pair appear. If two lines differ, report line difference, sensitivity and separately repriced probabilities with both conditions. A common-game chart does not authorize a same-question superiority claim. [Scorecard rules](models.md)

## Provider references

[Bookmaker keys](https://the-odds-api.com/sports-odds-data/bookmaker-apis.html) · [Sport keys](https://the-odds-api.com/sports-odds-data/sports-apis.html) · [API reference](https://the-odds-api.com/liveapi/guides/v4/) · [Historical snapshot behavior](https://the-odds-api.com/historical-odds-data/). Recheck source support before each recovery. Do not assume historical coverage from today's catalog.
