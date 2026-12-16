# Full-season census and market recovery

Follow [target construction](target-construction.md) and the [source matrix](venue-models.md). Select Polymarket US candidates exclusively on Kalshi 2025–26 and test them on Polymarket US 2026–27 only. Use each other venue’s own prices in both phases. Keep historical leaders, validation choices and verified forward results separate.

**[Kalshi coverage first](kalshi.md).** Recover winner, spread and total pairs for every game at all nine cutoffs. Freeze source manifests for training, validation and testing before fitting. Publish gaps by season, venue, market and cutoff. Refresh the audit before selection. Test evidence never drives model choice.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) alongside sport features in training and inference. Reprice each supported question. Test the effects of movement, freshness and interactions in chronological folds. Preserve unsupported questions in the coverage report.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Apply the same full-season check separately to NFL, FBS, NBA, NCAA Division I men and NCAA Division I women. Start each edition with the official schedule and results known at a recorded UTC time. Pin their source revisions and reconcile additions, removals, changed starts and corrected results to the preceding edition. Preserve the original edition and its denominator. Never derive the game list from prices, grades, ballots or available features.

Use one stable game ID within each competition and season. Maintain dated aliases for official and provider IDs. A reschedule, renamed team, venue change, new opponent in a bracket slot or corrected score adds a revision. Link the resolved slot to its fixture and count it once. Preserve real rematches as distinct games. Retain one active revision, append-only history and all canceled, in-progress, postponed, suspended, void, tied, unknown and unannounced-time entries, including games crossing calendar years.

| Owner | Population to reconcile |
| --- | --- |
| [NFL](nfl/owner.md) | Regular season, flex changes, international and neutral sites, ties and postseason slots. Keep original weekly locks and the separate Circa contest ledger. |
| [FBS](fbs/owner.md) | Every game involving an FBS team, including FBS–FCS, neutral sites, conference championships, bowls and playoff slots. Use the FCS catalog for identity checks only. Preserve sparse opponents. |
| [NBA](nba/owner.md) | Regular season, NBA Cup including bracket slots, play-in and playoffs. Count overlapping Cup games once and retain the Cup final as a distinct standings exception. |
| [Division I men](ncaam/owner.md) | Established men's membership and opponent scope, including sparse opponents, nonconference games, neutral sites, multi-team events, same-day rematches, conference tournaments and postseason. |
| [Division I women](ncaaw/owner.md) | Established women's membership and opponent scope, including small programs, early events, neutral venues, conference tournaments and postseason. Resolve aliases against official women's IDs. |

Keep the two college basketball divisions independent through identity resolution, election, fit, grades, reporting and active pointers. A shared schedule service or a [controlled method transfer](exchange.md) never merges populations.

## Required ledger

Take **F** from the distinct official fixture and unresolved slot IDs for that sport, season and edition. Take **N** from its official finals. Save both ordered ID manifests, counts and hashes. Recompute them at each refresh. In the nine-cutoff NFL ledger the initial 207 finals yield 5,589 questions per venue. Pittsburgh at Jacksonville adds 27, giving 5,616 per venue and 22,464 across four venues for 208 finals. Other dates and competitions use their own counts.

1. Materialize or deterministically stream the full product before left-joining evidence. Winner, spread and total at **T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m** give **27F** core rows. Cross with Kalshi, Polymarket US, regular DraftKings Sportsbook and regular FanDuel Sportsbook for **108F** source rows. Follow the [four-source allowlist and pricing rules](markets.md). Unsupported products retain explicit gaps.
2. Expand each applicable design and timing view separately. Keep same-contract YES/NO, opposing-team YES, two-finalist title markets, sportsbook main and registered alternate studies distinct. Retain by-deadline, actual-time, nearest historical and as-issued records separately. A null start yields a null deadline and a schedule state.
3. At fixed sport, season, edition, venue, market, design, cutoff and timing basis require **exactly one row per stable game ID**. Compare sorted IDs with the official manifest, check uniqueness and run anti-joins both ways. Repeat against the finals manifest for every final view. Reject a missing, duplicated, substituted or extra ID even when counts agree. Isolate unknown events in the unmatched-source ledger for investigation.
4. Attach each of five model ranks, the incumbent, fixed market control, prior election and [three voting rules](caucus.md) to those same rows by sealed target and policy version. Validate one result or explicit gap per participant and game, including missing ranks, abstentions and absent contracts. A new candidate, alternate strike, receipt, correction or timing view cannot increase the number of games. Report distinct fixtures separately from repeated questions and decision slots.

| Grain | Required private fields |
| --- | --- |
| Fixture and revision | Competition, season, stable ID, official ID, week, phase, teams, venue, neutral flag, schedule publication, start as known, status, predecessor, revision hash |
| Offer observation | Source and product, event and contract identity, period, direction, strike, predicate, equality, tie, push and OT terms, precision, both sides, fees, activity, size basis, requested time, returned snapshot, updates, retrieval, durable receipt, raw hash |
| Target | Fixture revision, cutoff, question, venue, design, observation basis, selected offer ID, signed distance, menu rank, matching proof, alternatives, reason and seal |
| Model decision | Target seal, policy and fit versions, leader set and ranking basis, issue class, required inputs and their publication clocks, computation, delivery and issue times, side, score or probability, direct/fallback/abstention, reason, immutable receipt |
| Family vote | Election and policy version, delegate and family eligibility, votes, vacancies, ties, points cast and withheld, turnout flag, actual decision or gap on the same seal |
| Outcome and grade | Official result and timestamp, native settlement and revisions, control on the same target, model correctness, disagreement cell, void or missing reason, verification receipt |
| Recovery | Attempt time, query family, source partitions searched, last successful cursor, quota, blocker, next distinct action and dependency |

Preserve canonical serialization, sort order and SHA-256 at every boundary. Use separate target and outcome seals. Rebuilding targets with outcomes permuted or removed must yield identical target hashes.

## Count source coverage and model coverage separately

Start with the complete archive grid. Then count distinct required prices using each phase’s assigned sources. One Kalshi validation pair can support two elections but contributes one source observation. Report both the raw native archive and each model’s actual training, validation and testing inputs. Keep the number of complete games separate from the number of complete question rows.

For the [December 2026 NFL review](target-construction.md#nfl-worked-example-from-december-16-2026), the owner approved excluding the 44 unresolved training pairs from their affected price-dependent fits. Each book retains its own eligible observations. Keep every unaffected row for the same game, train a separate game-weighted pooled comparison and keep dated reports outside the primary fits. The training count is 75,988 of 76,032 across two source books. These exclusions leave five games partially priced. Validation covers 23,085 distinct assigned pairs after the approved title and actual-time adjustments. Report the original on-time count and each adjustment beside the revised total. Apply no blanket exception to other sports or new gaps.

## Recover gaps at all nine times

1. Diff every final and future fixture against each source at all nine cutoffs. Export unresolved IDs with the two neighboring observations when present, signed offsets, pairing state, actual opening when known and the last search attempted. Investigate repeated gaps across venues before blaming a book.
2. Check UTC and Pacific conversions, season boundaries, neutral sites, changes of team names and abbreviations, ID splits, duplicate dates, swapped home sides, games crossing midnight and announcement dates. Recover the schedule revision first. Never move a deadline to gain a line.
3. Scan indexed raw responses, prior season editions, signed offers, native menus and authorized historical archives. Search relevant sport/event catalogs and alternate IDs before issuing unique requests. Use returned snapshot links in both directions and all authorized main/alternate endpoints within quota. Source the regular sportsbooks exclusively from The Odds API. For exchanges verify native identity, sides, lifecycle and settlement. Keep provider-only evidence labeled. For each recovered snapshot, update every supported time, market and policy. Preserve native originals and recompute the full matched replay edition once.
4. If only later pregame offers exist, surface the nearest with its positive offset and preserve any on-time gap. For an earlier quote, show its age even when the only available book is days old. Prove an unopened market using lifecycle evidence. An empty response, incomplete archive or `EVENT_NOT_FOUND` alone establishes only a search result.
5. Validate publication, feature, offer, selection, delivery and native settlement clocks. Reconcile on-time pair count, verified issue count, direct versus fallback, graded count and exclusions separately. A valid market with no surviving prediction is a model gap. A tied or void game remains a fixture.
6. Persist all attempts and next cursors. Reopen a failed search with new identity, newly accessible coverage or a distinct authenticated source. Prioritize the largest recoverable deficits without selecting on outcomes. Do not repeatedly purchase an exhausted query. During owner-authorized operation capture pregame menus around all nine boundaries, opening and withdrawals with synchronized clocks. Report future capture dependencies. An offline dashboard never collects prices.

For each target record both neighboring times when present, the chosen observation, signed offset from the deadline, actual lead to start and age of each side at observation and decision. Keep the earlier observation on equal distance. Show positive offsets and incomplete search ranges. Follow evidence to opening or documented exhaustion without an arbitrary age cutoff. Reject withdrawn offers and mixed instants. A new receipt with an old update time cannot prove historical availability.

## Repair missing decisions

Group missing decisions by required feature, family, market, source and cutoff. Separate missing or invalid values, unpublished inputs, late inputs, unavailable models, late calculations, abstentions, failed delivery and missing receipts. Record affected games and delegate counts. Check the original feature payload, units, orientation, finite values, required availability flags, feature order, transforms and publication time against the model version and represented decision time. A current catalog entry or plausible timestamp alone cannot supply a missing historical value.

Recover exact local history and use [verified recall](storage.md) for archived dependencies. Rebuild from authenticated point-in-time sources only. Correct mappings, fill eligible inputs and reprice every compatible frozen law against the same sealed questions. If a feature remains unavailable, test a predeclared locally fitted reduced-input model that still uses sport features, the actual line when applicable and both payouts on earlier folds and label its calls separately. Do not give its vote to the absent model. Preserve the original decision, election, issue and grade. Report before/after availability, target changes and the next feasible action for every unresolved group.

## Counts that must balance

Assign one primary state per final in each participant view, preserving secondary causes. Use **graded, unresolved schedule, unmapped event, verified unopened, later only, unpaired or unknown terms, source gap, no valid decision, unresolved settlement, official tie or push, void or nonbinary**. Apply the target’s native equality, tie, push, overtime and refund terms before excluding a grade. A later-only gap belongs to the deadline view even if a closest replay is gradeable. A paired cell can still have no grade. Each issued decision carries its own status. For nonfinal fixtures use scheduled, pending time, live, suspended, postponed, canceled or unresolved as applicable.

- In each panel, graded + mutually exclusive ungraded counts = **N**. Correct + wrong = direct + declared fallback = graded. On that same support, control correct + control wrong = graded. Record the actual direct and fallback numerators separately. Zero support means unavailable.
- For each head-to-head test intersect the exact eligible target seals, then rescore both sides and the control on that intersection. Report matched correct/graded, both right, each alone right and both wrong, excluded IDs and causes on each side. Publish direct-only and separately registered fallback-inclusive replays. A tie or empty vote has no direct call. Allow a declared control fallback only under the [caucus replay rule](caucus.md).
- Keep separate panels for each venue’s own questions, identical-question intersections across available and all four venues, and the supplementary common-game intersection across markets. Require equivalent lines, predicates, settlement terms, clocks and evidence to compare accuracy. If the old and new supports differ, show retained, gained, lost and changed questions before attributing any improvement. Keep the original fixed cohort visible.

Every release reports final count, upcoming count, paired/official, graded/official, missing by cause, recovered rows and the full exception list. Lead with correct calls over all official finals. Show matched accuracy beside that count. Distinguish a price gap from a prediction failure and an unresolved settlement. Preserve the source evidence and give a plain-language reason when no qualifying line exists. Never fill missing native quotes with a different venue or assign a fake loss to an unoffered question.

[Clock and pair selection](markets.md) · [Executable checks](reference/README.md) · [Acceptance cases](acceptance.md)
