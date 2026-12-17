# Building a target before fitting a model

**A target specifies what a person could choose, at which price, and when.** Start from the official schedule. Record the available offers before looking at predictions or results. Every model, vote and control answering a question gets the same target ID. A new line, payout, clock or settlement condition creates a new target version.

Use this procedure for each of the five competitions. Keep [season boundaries](seasons.md), [market rules](markets.md), [source assignments](venue-models.md) and [coverage checks](coverage.md) with the run.

## 1. Count games before counting prices

Pin the official schedule and finals as of a recorded UTC time. Save the sorted IDs, source revisions and SHA-256 digests. Resolve each provider event to one competition, season, game, participant pair, venue and start revision. Require independent corroboration for ambiguous IDs, swaps, time changes and same-day rematches. Preserve revisions and prior decisions. Link a bracket slot to its eventual fixture once. Keep unresolved times, postponements, cancellations, official ties and voids visible.

| Competition | Keep in scope |
| --- | --- |
| NFL | Regular season, postseason, international and neutral sites, flex revisions and original weekly locks. Keep Circa selections on their own lines and deadlines. |
| FBS | Season-specific membership, all FBS–FCS games, neutral sites, conference championships, bowls and playoff games across New Year. |
| NBA | Regular season, Cup groups and knockout slots, play-in and playoffs. Count overlapping games once and retain the separate Cup final. |
| Division I men | Season-specific membership and opponents, early events, small programs, neutral sites, conference tournaments and national postseason. |
| Division I women | Independent women's IDs and opponents, early events, small programs, neutral sites, conference tournaments and national postseason. |

Build **27 questions per game per venue** from winner, spread and total at nine deadlines. The four venues give **108 rows per game** before any alternate designs. Preserve each row even when the venue has no product or the schedule lacks a start. For each panel verify unique game IDs and compare the ID lists in both directions. Count each final once, regardless of how many sources, predictions or corrections exist.

Build a stable question key from competition, season, game ID, schedule revision, venue, market, design, cutoff and timing policy. Hash its canonical encoding together with the chosen observation, both terms, both payouts and evidence digests. Keep model IDs, grades and outcomes outside this target hash. A correction creates a linked successor, leaving previously signed issues intact.

## 2. Set the source and season

Use the year the season starts. Recover Kalshi first. Archive all four venues and report their own observed histories separately from the prices assigned to each model.

| Model venue | Training in 2020–24 | Selection in 2025 | Test in 2026 |
| --- | --- | --- | --- |
| Kalshi | Separate DraftKings and FanDuel fits, plus the original DraftKings with eligible Kalshi history | Kalshi | Kalshi |
| DraftKings Sportsbook | DraftKings | DraftKings | DraftKings |
| FanDuel Sportsbook | FanDuel | FanDuel | FanDuel |
| Polymarket US | Separate DraftKings and FanDuel fits, plus the original FanDuel with eligible US history | Kalshi only | Polymarket US only |

A training source identifies a fit. It never creates another target. Link both candidates to one [frozen question](venue-models.md#compare-the-two-sportsbooks) per evaluation venue, game revision, contract and deadline. The 108 base questions per game stay fixed. A different source’s price cannot fill a missing evaluation pair.

For basketball the validation and test seasons are 2025–26 and 2026–27. Use the regular sportsbook products through The Odds API. Keep global Polymarket in a separate feasibility audit. Show unavailable native training periods explicitly. A sportsbook training example retains its original source and settlement.

For Polymarket US, run a separate election on **Kalshi 2025 only**. Exclude US 2025 quotes even from support filters, fallback choices, delegate selection and tie breaks. Label the selection basis on every surface. Test frozen choices against actual US terms and controls. Shared Kalshi evidence counts once in source totals. If a sport has no eligible Kalshi validation support, report the affected elections as unavailable.

## 3. Reconstruct the decision clock

Use the start revision published by the decision time. Compute elapsed durations in UTC. Store the nominal deadline, actual decision time, publication time, provider snapshot, side updates, retrieval time and any issue receipt separately. A retrieval request for a particular time can return an earlier snapshot.

| Active keys | Time before scheduled start | Preferred search distance on either side |
| --- | --- | --- |
| `T2D`, `T1D` | 48 hours, 24 hours | 6 hours |
| `T2H` | 2 hours | 30 minutes |
| `T1H`, `T45M`, `T30M`, `T15M`, `T10M`, `T5M` | 60, 45, 30, 15, 10, 5 minutes | 10 minutes |

The window measures proximity. It never grants access to future information. Stop at the earliest applicable actual start, market closure, suspension or in-play transition. Preserve both neighboring observations, the signed offset in seconds from the nominal deadline, the true time remaining and each side's age.

1. **On time.** Use a complete pair at the deadline or the latest eligible earlier pair. Search back to opening or documented archive exhaustion. Flag observations outside the preferred window. Reject withdrawn, superseded or conflicting offers. Distinguish a historical observation from proof of executable size at decision time.
2. **Later pregame.** Preserve the original gap. Compare the nearest later pair only at its true time. An approved shifted decision needs its own policy ID and timestamp. Retain the nominal deadline, cap inputs at their declared availability clocks, and repeat comparisons excluding every shift. A shifted decision earns no on-time credit at the original deadline.
3. **Future.** Show the most recent verified pregame pair with its observation time, the upcoming deadline and a warning that the line can change. Reprice when the offer changes. An early preview cannot stand in for a later frozen issue.
4. **Revised start.** Keep the original lock. Check the official announcement, original and revised times, event ID and a second independent observation. If the feed still shows the old start, document any use of a pair that predates both deadlines. Quarantine unresolved conflicts.

For example, a price observed 2h24 before kickoff is 24 minutes early for the two-hour model. A price first observed 47h03 before kickoff is 57 minutes late for the two-day model. Only a decision made at 47h03 or later can use the latter price.

## 4. Seal both sides and the settlement

Retain both buy prices from one coherent observation, the named sides, orientation, signed line, period, overtime, draw, equality, refund and void terms, fee basis, size, contract IDs and raw receipt hashes. Verify lifecycle and team identity. Reject mixed times, books, strikes and periods. A single trade, midpoint or inferred book cannot supply a missing side.

- **Winner.** Keep sportsbook moneylines, native YES/NO, two distinct team YES contracts and named draw outcomes separate. Match the complete outcome set. An opposing team's YES can differ from the original contract's NO.
- **Spread.** For home margin `M` and signed home handicap `h`, grade the sportsbook home side by the sign of `M + h`. A home win by three covers −2.5 and loses −3.5. Apply a refund at equality only when the contract specifies it.
- **Total.** For combined points `S` and line `L`, grade the sportsbook Over by the sign of `S − L`. Preserve strict versus inclusive boundaries. For an exchange evaluate the precise named settlement predicate, including equality.

Use the sportsbook's designated main line. Keep alternate studies separate. For eligible exchange strikes maximize the smaller gross payout, then the larger, then choose the ascending canonical contract ID. Save the observed menu and its completeness. A unit payout bought at an ask of `a` gives gross return `1/a` before fees. Preserve both gross returns at source precision. The fixed control chooses the shorter return. Resolve exact price ties by NO on a native binary, home on paired team YES contracts or two-way winners and spreads, Under on a sportsbook total, and the registered order on a draw market.

Combine sport and market features in each new candidate. Recompute each model and delegate on the sealed question with both payouts. Measure line movement in one team orientation. Compare price movement only at a fixed strike and equivalent terms. Keep unavailable, stale and changed inputs explicit. A pick on another line stays attached to that line.

## 5. Recover gaps without changing the question

Check cached receipts, schedule versions, aliases, source catalogs, event IDs, native menus and archived snapshots in both directions. Deduplicate requests and log credits, search bounds, blocker and next distinct recovery action. Empty responses alone cannot prove a market never opened. Keep a dated article with both payouts and attribution in a separate comparison when the original update clock or continuing availability is unknown.

| Evidence | Treatment |
| --- | --- |
| Verified price at one book | Use it in that book's eligible studies and assigned transfers. Preserve the other book's gap. |
| Verified prices at either or both books | Test a separate pooled candidate with real source indicators and total weight one per game within each market and cutoff. Report the number of unique games. |
| Neither source has a valid pair | Skip only that unavailable question in an authorized partial study. Retain the fixture and all other verified questions. Never invent a price or substitute a later close. |
| A valid line exists and a model cannot answer | Record a model failure. A registered eligible reserve can issue under its own identity and record. |
| Archive shows both prices but lacks size or separate side clocks | Identify display-only replay explicitly. Exclude it from executable and verified forward claims. |

Publish unresolved IDs before fitting. Use only the approved exclusions. Keep any active owner pause in effect until explicitly lifted. A coverage audit, new document or changed machine grants no launch permission.

## 6. Freeze, compare and verify

1. Freeze targets, source gaps, feature clocks, controls and policies before fitting. Store outcomes separately. Removing or permuting outcomes must leave the target hashes identical.
2. Keep all sides, venues and snapshots of a game in one fold. Predict 2022 from 2020–21, 2023 from 2020–22 and 2024 from 2020–23 using settled earlier information. Use earlier out-of-fold predictions for error features, calibrators and stacks. Compare single-book and pooled candidates on identical validation questions. Fit final candidates on the training years only.
3. Refresh prices and gaps before selection. Record added, lost and changed questions. A changed training dependency requires a new training version. Preserve old checkpoints and earlier claims under their original evidence.
4. Select on the assigned 2025 source. Freeze estimators, transforms, policies, ranks, cutoffs, reserves, delegates and voting weights before joining test outcomes. Never refit after selection. Keep exposed historical leaders, validation challengers and verified forward results separate.
5. At each authorized refresh append new finals by game ID. For every venue, market and cutoff show correct over all official finals, correct over graded, matched control, direct and fallback counts, pushes, voids, ungraded reasons and missing pairs. Graded plus mutually exclusive ungraded counts must equal official finals. Compare competitors on the same target IDs. Future previews, paired quotes, delivered predictions and settled grades each get separate counts.

## NFL worked example from December 16, 2026

These are dated NFL decisions. Other competitions need their own evidence and approvals.

| Stage | Distinct source pairs under the reviewed policy | Complete games |
| --- | --- | --- |
| 2020–24 training | 75,988 of 76,032 | 1,403 of 1,408 |
| 2025 validation | 23,085 of 23,085 | 285 of 285 including 13 postseason games |
| 2026 historical replay | 22,464 of 22,464 | 208 of 208 including PIT–JAX |

Of 88 original exceptions, 12 Titans–Texans prices preceded both deadlines after a verified flex. Three DraftKings training pairs and two Eagles–Giants validation pairs used actual later times. The two conference finals and Super Bowl supplied 27 separately identified title pairs after only the two finalists remained. Each used both affirmative asks and its own title settlement. Excluding the two shifted validation pairs and 27 title pairs leaves 23,056 ordinary on-time validation pairs.

The owner approved excluding the remaining 44 unresolved price pairs from the affected NFL training fits. Keep all other evidence from those five games. The 26 dated comparisons stay separate from primary training. DraftKings covers 38 of the 41 missing FanDuel entries in a separate pooled study. Across both books 38,013 of 38,016 distinct training questions have a price. The 2026 replay includes US display history. These counts alone establish neither accuracy nor an executable trade.

[Review the dated NFL evidence and exception files](../../docs/nfl/v18/r273-coverage/README.md)
