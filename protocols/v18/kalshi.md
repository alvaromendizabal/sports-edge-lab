# Kalshi coverage comes first

Follow [target construction](target-construction.md) and the [source matrix](venue-models.md). Select Polymarket US candidates exclusively on Kalshi 2025–26 and test them on Polymarket US 2026–27 only. Use each other venue’s own prices in both phases. Keep historical leaders, validation choices and verified forward results separate.

Before fitting, recover native history for the five training seasons, build validation and test ledgers, and issue a dated gap report. Refresh the ledgers before selection. Work separately for NFL, FBS, NBA, Division I men and Division I women under the [season boundaries](seasons.md).

| Competition | Validation only | Testing only |
| --- | --- | --- |
| NFL | 2025 season, 272 regular games and 13 postseason games | 2026 season, 208 exposed finals, keeping the first 207 and the 208th distinct, then append new finals |
| FBS | 2025 season, including FBS–FCS, bowls and playoffs | 2026 season, same scope |
| NBA | 2025–26, including the Cup final, play-in and playoffs | 2026–27, same scope |
| Division I men | 2025–26, including neutral sites and postseason | 2026–27, same scope |
| Division I women | 2025–26, including neutral sites and postseason | 2026–27, same scope |

## Count the questions first

Start with the [official schedule](coverage.md), including unresolved slots. Preserve the edition, official IDs, status and every start-time revision. Keep upcoming, pending and unannounced games separate from finals. Append new finals without changing prior snapshots. Preserve canceled and excluded games with reasons.

For each game create **winner, spread and total** rows at **T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m**. Use the start known at each deadline in UTC. For future deadlines show the latest verified pair as a changeable preview and mark the deadline as pending. Keep unknown starts unscheduled. A missing quote never removes a row.

NFL validation requires 285 games and 7,695 Kalshi questions across nine cutoffs. The first 207 exposed test finals require 5,589 questions. Pittsburgh at Jacksonville adds 27 for 5,616 across 208 finals. Add 27 per additional game and reconcile IDs before counting. Preserve weekly locks, flex revisions and Circa independently. Never fill a Kalshi gap with their lines.

The December 2026 NFL validation review verified 7,666 ordinary on-time pairs. Separately it admitted 27 exact title-market pairs, one per cutoff in the two conference finals and Super Bowl, and two later Eagles–Giants observations at their actual decision times. The resulting 7,695 covered questions retain these distinct labels. Recompute the strict comparison without the 29 exceptions. The [dated exception policy](target-construction.md#nfl-worked-example-from-december-16-2026) applies only to those games.

## Recover the missing windows now

1. Reuse authenticated private receipts first. Match the event and contract, period, orientation, strike, settlement, schedule version and trading window. Search prior editions and archived responses. Queue the remaining windows for all applicable seasons and all nine cutoffs before any fitting.
2. Within authorized quota, use [The Odds API historical routes](https://the-odds-api.com/liveapi/guides/v4/) with the [Kalshi key](https://the-odds-api.com/sports-odds-data/bookmaker-apis.html). Filter requests with `bookmakers=kalshi` and require `kalshi` on the returned book. Request `h2h,spreads,totals`. Check event menus including `alternate_spreads,alternate_totals` wherever supported. Save every eligible strike. Batch shared snapshots and deduplicate requests.
3. Record the requested deadline, returned snapshot, individual updates, publication, retrieval and receipt clocks. Follow both `previous_timestamp` and `next_timestamp`, recording visited cursors and failures. Find the last eligible pair by the deadline and the first later pregame pair. Search older observations back to opening or documented exhaustion. Stop at pregame closure in the other direction. A later snapshot with an old update time cannot prove earlier availability.
4. Check native Kalshi archives independently for bids, asks, ticker lifecycle, active menus, withdrawals, fees, precision and depth. A binary needs both buy sides of the same contract and instant under the [pricing rules](markets.md). A trade, midpoint, candle range or another team's YES cannot fill a missing binary side. Keep raw bids, asks and bar endpoints. Distinguish displayed pairs from verified execution capacity.
5. For a separately approved two-finalist title comparison, require the official matchup and proof that every other competitor was eliminated by that deadline. Record both named YES asks at the same instant, both contract IDs and full terms. Grade the title predicates on their own settlements. Never infer equivalence to a game contract from a price match.
6. Before the next stage, archive the dated grid, source manifests, query receipts, unresolved IDs, last cursors, quota costs and hashes under the [private storage rules](storage.md). Retain both raw and normalized history. Report quota or access limits and the next distinct recovery action. Never publish licensed payloads.

## Preserve the model inputs

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) alongside sport features in training and inference. Reprice each supported question. Test the effects of movement, freshness and interactions in chronological folds. Preserve unsupported questions in the coverage report.

## Report what was actually found

For each sport, season, cohort, market and cutoff show expected, due, pending, excluded, covered and unresolved counts. Reconcile the IDs as well as totals. Split native-only, provider-only and independently verified overlaps. Count each supported question once. Show timing and source quality separately.

| Evidence | Treatment |
| --- | --- |
| Exactly at deadline | Record the supported pair at zero offset. |
| Earlier eligible | Record the latest valid pair by the deadline, age and signed offset. Keep separate from an exact timestamp. |
| Closest pregame | Compare both neighbors, earlier on a tie. Label a later choice with its positive offset. It cannot fill an on-time gap. |
| Too early or no contract | Require lifecycle proof of opening after the cutoff or proven absence. Keep unknowns separate. |
| Missing or excluded | Give a reason such as incomplete archive, unavailable side, identity conflict, unsupported market or void. An empty response alone proves no absence. |
| Pending | Retain future deadlines, schedule uncertainty and unsettled outcomes separately. |

Keep as-issued calls, verified forward issues, by-deadline reconstructions and nearest replays separate. Quote coverage, prediction coverage and graded counts each need a denominator. Show direct calls, fallbacks and exclusions. Publish the permitted aggregate gap report before training and refresh it before selection. Freeze the report and its hashes. A partial study may proceed within a documented owner-approved scope after this audit. Never describe a complete grid as complete pricing when a required quote is absent.

Keep test outcomes sealed from training and selection. Do not use test coverage patterns to choose models, cutoffs, policies, features or delegates. Use only 2025 validation for selection and freeze before testing. Previously exposed games remain historical replay. Continue the full four-venue ledger for Kalshi, Polymarket US, DraftKings and FanDuel with separate prices, gaps and matched comparisons.
