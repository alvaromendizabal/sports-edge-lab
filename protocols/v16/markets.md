# Fixtures, Kalshi contracts and decision clocks

Let **T** be the scheduled start in the schedule revision known at the decision deadline. Calculate deadlines in UTC and display Pacific time alongside UTC. Retain the original revision and cutoff after a reschedule. A later actual start cannot move an earlier decision deadline. Use the same fixture and market scope for all contenders.

## Retrieve the book

Use the existing The Odds API subscription with `bookmakers=kalshi` for all new winner, spread and total quote acquisition. Resolve the established owner credential binding privately. Use sport-level requests for shared main markets where supported and event requests for `h2h`, `spreads`, `totals`, `alternate_spreads` and `alternate_totals` as applicable. For finals, use the historical events and historical odds routes. Match provider event IDs to the official fixture and native event, including changed start times, home/away reversals and multiple venue listings. Reuse verified native records for contract terms, menu coverage, exact-state evidence and settlement. [Provider guide](https://the-odds-api.com/liveapi/guides/v4/) · [Kalshi bookmaker key](https://the-odds-api.com/sports-odds-data/bookmaker-apis.html)

Group requests by sport, source time and compatible market set. Cache responses by request identity and content hash. Use the returned snapshot time, bookmaker/market update, observed sides and receipt. A requested historical time can return an earlier snapshot. Walk applicable earlier snapshots and search existing archives for missing sides or listings within the owner’s quota. A later snapshot bearing an older update does not prove an earlier offer. Record requests, cache hits, credits reported by the provider, rate limits, empty results and recovery attempted. Publish the source gap while work on other fixtures proceeds.

## Which observation counts?

Choose a coherent usable snapshot separately for each game, market and cutoff. Resolve simultaneous evidence before comparing strikes. For every inclusive deadline, use the book at the deadline if eligible, otherwise the **closest verified book on the earlier side**. Search backward until the latest usable book is identified or the archive is exhausted. A nearer post-deadline quote is ineligible even when the game has yet to start. These eight views are available for winners, spreads and totals.

| Dashboard tab | Eligible evidence |
| --- | --- |
| T−5 days | Latest observation at or before T minus five elapsed days |
| T−1 day | Latest observation at or before T minus one elapsed day |
| At or before T−1 hour | Latest observation at or before T minus one hour. This is the one-hour tab replacing the former generic observed-T−15 tab. |
| At or before T−45 minutes | Latest observation at or before T minus 45 minutes |
| At or before T−30 minutes | Latest observation at or before T minus 30 minutes |
| Just before T−15 | Latest observation **strictly earlier** than T minus fifteen minutes. Search this view even if an exact observation exists. |
| Exact T−15 | Verified native state **at** T minus fifteen minutes, from a timestamped book or an authenticated reconstruction covering that instant. An API request time or rounded quote alone is insufficient. |
| At or before T−5 minutes | Latest observation at or before T minus five minutes |

**Default fifteen-minute season score.** Pick the exact observed contract if verified. Otherwise take the nearest usable observation strictly before the deadline. Select once per game and market and record `exact`, `earlier` or `missing`. Show the two component counts and the unique graded total. The strict and exact tabs can overlap, so adding their grade counts double-counts games. Keep elapsed quote age visible even when the only eligible earlier book is hours old. If both branches lack a usable pair, retain the game and its gap. A later pregame book can support its own live issue only. Keep older registered horizons available under their original definitions. [Executable clock reference](reference/README.md)

For a 7:00 p.m. scheduled start, the fifteen-minute deadline is 6:45 p.m. With observations at 6:43 and 6:47, the fallback uses 6:43 and displays its two-minute distance. If a native 6:45 state is recovered, the default uses it and the strictly-earlier tab still uses 6:43. The one-hour tab requires evidence by 6:00.

At **every** cutoff, start from the entire official fixture list. Publish completed, paired, graded and missing counts for each market. Each missing grade has a fixture ID and specific cause. Report the scheduled deadline, actual book time, distance from that deadline and lead to start. An older usable book keeps its actual time. Keep a market opening after the deadline, unverified pair, conflicting terms, missing forecast and unsettled contract distinguishable. Restore newly found observations to all eligible cutoffs and regrade every policy on the revised common contract manifest. A repeated book can support several cutoffs with different ages; each fixture contributes at most once per market within each view.

## Select a line before predicting its side

For a full-game winner, bind the established native team-winner contract and rules. An outright score projection may cover a fixture without a priced winner book. Show its own denominator. Where available, two opposing team YES contracts may support a separately identified comparison with their own terms and control. Keep that comparison out of the single-binary quote counts.

For spread and total, rank all valid main and alternate strikes **independently for each market**. Both executable buy sides must refer to the same full-game native binary, strike, orientation, rules and observation. Store signed team handicaps or Over/Under at one threshold, settlement predicate, overtime treatment, evidence and precision. Native gross payout per dollar staked is the reciprocal of the purchase ask per dollar of winning settlement. Preserve the provider’s displayed-payout precision when that is all the source establishes. Use one common precision basis per ranking. Use a bid complement only when native matching and the evidence establish the executable opposite ask.

1. Select the contract with the highest **smaller** gross payout across its two sides. There is no payout floor or cap.
2. Break a tie by the higher other payout, then ascending canonical ticker. Use unrounded native precision when available. A conflict that could change an exact rank stays visible.
3. Seal the observed menu, selected ticker, terms, horizon, source clocks, evidence hash and selection key independently of models and settlements. Each contender chooses one side. The fixed Kalshi control takes the shorter gross payout on that same contract and native NO on an exact payout tie. [Prior native ranking implementation and tests](../v15/reference/README.md)

**Best observed pair** is the highest-ranked verified pair actually seen in that snapshot. **Market-wide certified** requires an exhaustive active menu and evidence that every rival loses the full tie-break, or was unavailable. Exact time and completeness of the menu are independent facts. Provider observations can broaden the observed comparison to the extent their native identity and terms are established. Never join sides across snapshots or tickers, use a midpoint, trade, later close, or a different bookmaker to manufacture a Kalshi grade.

Keep schedule-as-known, menu observation, individual update, source retrieval, feature publication, training freeze, policy selection, forecast calculation, side issue, board publication and settlement times distinguishable. Backfilled source evidence retains its retrieval time. Use the native settlement and cross-check the official final. Grade binary sides under the contract’s predicate, including equality, without a sportsbook push. Show official ties, void/refund, nonbinary settlement, cancellation and pending settlement separately. Retain signed prior issues, corrections, and their distinct target editions.
