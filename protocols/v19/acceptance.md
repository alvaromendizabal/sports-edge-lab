# V19 acceptance checklist

Follow the [four-venue model and market-error protocol](venue-models.md). Train DraftKings and FanDuel on their own lines. Compare separate DraftKings and FanDuel fits on both exchanges at every cutoff. Keep the original native-history recipes as controls. Follow the [training comparison](venue-models.md#compare-the-two-sportsbooks). Select Polymarket US models, policies, delegates and cutoffs on **Kalshi 2025 only**. Freeze and test on **Polymarket US 2026 only**. Use each other venue’s own quotes for selection and testing. Keep historical, validation and verified forward boards separate.

**[Kalshi coverage first](kalshi.md).** Follow [target construction](target-construction.md) for every season, venue and game. Freeze winner, spread and total prices and gaps at all nine cutoffs before fitting. Refresh before selection. Keep each approved shift at its actual pregame time and repeat the comparison without shifts. Never select on test data.

Combine sport features with [the actual line and both quoted payouts](line-inputs.md) in every new candidate. Reprice every supported target at its decision time. Test movement, freshness, interactions and earlier out-of-fold market errors on matched questions. Report training gaps separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Additional release checks

Apply [site maintenance](site-maintenance.md) on every authorized update. Verify the same picks and records on all three surfaces. Check old links, corrections and rollback. Reject exposed run numbers, model versions, internal IDs or pipeline labels in the fan experience.

- Verify availability clocks, replacement attribution, returns, conserved roles and missing data. Rebuild matched ablations separately for spreads and totals. Reject any use of later participation to reconstruct an earlier lineup.
- Reconcile the 28-method register, at least 25 distinct eligible scikit-learn identities per sport for each of spread and total, extra libraries, held cohorts, all cutoff comparisons and the full algorithm leaderboard. A gap keeps research partial. Never hide an unsuccessful trial.
- Reconcile approved Stories, original digests, team and matchup links, publication dates, both phone and desktop navigation, and the disconnected export. Reject any retired artwork or change to a forecast or grade from a display-only edit. An editorial build can ship independently while research remains incomplete.

Use this on each sport’s own release. Record **pass**, **failed**, **blocked** or **not applicable**, with the evidence hash and a reason for anything other than pass. A protocol test is not a substitute for an installed owner test.

| Gate | Evidence required | What must fail |
| --- | --- | --- |
| [Venue models](venue-models.md) | Four source-specific elections per sport where supported, training-source and age ablations, direct market-error checks, three distinct leaderboards and signed freeze | Selection outside the source matrix, hidden staleness, future error feature, non-Kalshi selection for Polymarket US, Kalshi validation presented as native Polymarket US accuracy, replay driving forward policy |
| [Accuracy priorities](accuracy-priorities.md) | Report spread and total progress independently at 66.9%, 70% and 75%, plus the independent 75% winner objective per venue, with denominators, matched controls, selection status and unrounded evidence | Tied or lower score billed as an improvement, winner credit toward a spread or total milestone, pooled markets, threshold crossed only by rounding, missing grades counted as correct, or an incomplete search presented as final |
| Custody | Latest signed production, later partials, qualified package, current public edition and failure journal identified separately | An older handoff overwriting a newer return or a qualification advancing production |
| Population | Official unique game ledger, all future slots, postseason, nine times, three questions, four sources, 108 source rows per fixture | Lost games, one duplicate counted as two, guessed start time or unmatched source silently dropped |
| Timing | For each time test exact, earlier, later-nearer, equidistant, missing, old, withdrawn, early start, changed schedule and DST | A positive offset receiving earlier credit, two fifteen-minute tabs or hindsight assigned to a pending time |
| Coverage | Per-game searches at all nine cutoffs, next snapshot cursors, history and all remaining deficits | Missing called zero, cross-source fill, ended search presented as proof of absence |
| Product identity | Four approved keys, regular books, US exchange, official settlement, opposite-side pairing and complete menu evidence | Global product, crossed snapshots, different predicates, quote precision promoted, void or push forced into binary scoring |
| Target seal | Outcomes masked or permuted, candidates removed, same target hashes, all ties deterministic | Outcome-informed line choice, invented opposite side, midpoint or result-conditioned exclusions |
| Matched scores | Identical sorted row hashes and controls, three-market and four-venue supplements, both disagreement counts, trials and uncertainty | Same length with different fixtures, broad and narrow cohorts mixed, missing votes ranked |
| Research | Old and new counts, training-only transformations, chronological validation, ablations, transfers, convergence, negative controls | Training result described as validation or current season used for historical election |
| [Feature engineering](features.md) | New inputs and interactions, source and release timestamps, opportunity counts, chronological component tests, falsifiers and explicit blockers | Search-only activity counted as new features, backfilled ratings, prior errors formed from future outcomes or unverified clocks |
| [Model explanations](features.md#what-this-model-uses) | Actual fitted groups, available game inputs, selected version, contributing voters and fallback path on all three surfaces | Generic catalog presented as model inputs, stale summary after switching, invented attribution or leaked private recipe |
| Forward | Independent recomputation of timing, target and native grade plus original signed issue | Automatic preview promotion, late data, reelected weekly lock or corrected replay in prospective record |
| Model switch | Compare differing model calls at fixed fixture/time and across all nine times, each with its own validation and issue | Five duplicates, moving the game when changing models, another model’s pick filling a missing role |
| Display | All dates, teams, verified hex colors and logos, asset exceptions, keyboard, phone, large-slate load and offline export | Blank asset without fallback, unreadable labels, private fields present in any distributed bytes |
| Release | Live stdout and stderr, heartbeat during a blocked child, new/reused/failed/deferred counts, actual workers, limits, resume and guard rejection | Silent launcher, false CPU counts, broken error propagation, lost checkpoint or unauthorized main |
| Dual publication | GitHub bytes, matching served host, correct sport and division, same edition hash, UTC and Pacific times and offline readback | Claiming deployment from a commit alone, stale host, wrong division, mismatched data or hidden partial failure |
| Delivery | Cold/warm/resume tests on actual package, installed and remote readback SHA-256, verified return parts, one guarded command | Local-only package called uploaded, obsolete command or unverified recovery |

### Coverage, voting and transfer tests

- Test a verified earlier pair, a later offer with an approved actual-time decision, a revised start and a future preview. Demand distinct clocks and hashes. Exclude later offers from nominal on-time results. Require the strict comparison without shifts. Check both team YES asks for any title pair after finalists were known, independent settlement and a comparison without title pairs.
- Mask Polymarket US 2025 observations and perturb test outcomes. Both operations must leave the Kalshi-only election for Polymarket US unchanged. Require true sportsbook provenance and total weight one per game in each pooled market and cutoff. Reject a pooled price filling a missing native row.
- Refresh the historical top 100 on the same questions and switch among the best five. Verify majority, features, both team ledgers and running records without changing signed picks or the validation freeze. Check reasons and full denominators for losses, unavailable lines, pushes and voids.

- Compare the official final IDs with every expected panel, independently of offers or picks. Reject a duplicate paired with a missing ID even if counts match. Test an entirely absent panel, an unannounced game, a revision and a late-only quote. Check 108 base rows per fixture before additional designs and require direct grades + fallback grades + reasoned gaps = all finals for every method.
- Check [election](caucus.md) identity, mask uniqueness, one validation season and a separate locked test, exactly 5% disagreement, the 100-seat limit, ties, empty families, zero weight, withheld points and turnout. Retain a no-call on unsigned previews. The selected fallback needs a known eligible line. Reject weights or rosters fitted to the evaluation season.
- Recreate the paired disagreements and direction counts against both incumbent and control. Inspect full-turnout losses and repeated errors. Require independent verification before promotion. Record each [receiver trial](exchange.md), even when deferred, rejected or blocked. Reject imported weights, another sport’s game IDs, unverified champions and duplicated evidence.
- Verify [cost and capacity](execution.md#workers-cost-and-launch) at one and at the granted worker limit (NFL on an approved exclusive 64-vCPU host allows at most 63 single-thread workers plus one supervisor), at zero workers during archive, with a shared host and on retry. Equal elapsed times on the same host must give equal estimates. Prior reservations remain in the applicable safety check. Verify that the limit still stops admission and that a restart cannot erase guard history.

### Storage, logo and history checks

- Apply the [storage rules](storage.md). Reconcile the private inventory to measured home free space and the shared 1 TB goal. Show protected, recoverable, archived and released bytes separately. Test a live dependency, an unrelated eligible group, a changed source, bad readback, interrupted recall, disk pressure and atomic restore. A missing restore path or uncertain custody must block that release. Report any capacity shortfall without inventing a new scientific eligibility rule.
- Test ordering with an older small eligible generation, a newer large one, tied closure times, a missing closure and an open dependency. Require the older eligible generation first and greater recoverable physical bytes only as the tie-breaker. Hold missing or ambiguous closure evidence.
- Check the [standard layout](storage.md#one-project-layout) for all five owners, no new home-root research directories, separate competition indexes, safe path migration and rollback with legacy readers. Confirm exactly one verified current entry per feature. Reject duplicate trials or votes from a second encoding of identical data.
- Test [incremental refresh](storage.md#incremental-feature-refresh) with an exact duplicate, a strict superset, an unchanged re-run, a missing key, a changed old value, a corrected publication clock and an incompatible definition. Verify only the genuine extension appends rows. Keep conflicting generations separate and old locks, calls and as-known views unchanged. Test stale pointer races, interrupted publication and rollback.
- Exercise exact bit widths at lower and upper bounds, new values needing wider storage, nulls, categorical changes, floating-point precision and timestamp units. Reject truncation or lossy casts. Compare compressed size, feature-building latency and model throughput against the existing local path.
- Run [feature access checks](storage.md#local-feature-access) on every reader offline. Reject a remote-only feature, stale index, missing fast path, incompatible clock or provenance, or joint release of all equivalent copies. For compressed partitioned Parquet compare full typed contents, partition membership, schema, time precision, version, source lineage, fit inputs and predictions. Require cold and warm throughput parity. Keep fast local arrays and originals on any failed or inconclusive check.
- Compare candidate, feature, fold and row hashes before and after migration. Verify [attempted versus possible coverage](frontier.md#feature-search-coverage) for combinations, recombinations and ablations. Require explicit gaps, chronology, leakage tests and independent forward evidence. Reject a denominator reduced by archiving, repeated attempts counted as new candidates or an unverified exhaustive claim.
- Apply the [Game Center checks](dashboard.md#game-center-identity-and-team-history) on desktop and phone across all three editions. Verify all core and additional palettes, saved choices and reset. Require Cutback #53 on every surface, icon and preview. First visit and reset must select Porcelain, #183FAD on #F2F6FE. Reconcile both official team marks and colors on every matchup surface, including ledgers. Report real exceptions.
- Recompute the pinned model's team history and controls from eligible prior rows. Reconcile all side counts, a real loss, direct and fallback use and exclusions. Reject mixed identities, changed grades after a palette switch, future results or borrowed calls.

### Sport-specific regressions

- NFL keeps ties, original weekly selections and the distinct Circa contest denominator.
- FBS includes FBS–FCS and an unannounced bowl opponent without dropping another team.
- NBA keeps the Cup final and postseason scope distinct and handles a timestamped late scratch.
- Men and women each verify their own division on the bare hostname, a deep link, a missing market, a late bracket assignment and no unintended change to the other study.

Run [offline tests](reference/README.md) first. Store detailed receipts privately and publish the bounded aggregate status and remaining work. Partial scientific evidence can be published with its limitations. The guarded launch command requires passed delivery and recovery checks.

## Training comparison checks

- Reconcile both books on the same game, venue, deadline, terms and prices. Change one book’s training inputs and verify the other’s fit is unchanged. Remove a target quote and require a gap for both. Count the game once.
- Reverse a 2026 result. Only the replay grade, subsequent historical ranking and dependent summaries may change. Check that states, validated choices, signed issues and the previously displayed preview are unchanged. Removing US 2025 must leave both elections intact. Removing Kalshi 2025 must block both exchange elections.
- Check the per-cutoff leader on a tie, split wins, unsupported terms and incomplete support. Confirm that the combined result cannot count the winning side of each past disagreement. Compare the historical top five, individual models, majority, three panel votes, ensembles and control on matched questions.
- Verify the NFL 208-game snapshot separately from later finals. A 140/208 result passes the requested floor. A 145/208 result still misses 70%. A 146/208 result clears 70% on that replay only. No historical pick earns an independent forward grade.
