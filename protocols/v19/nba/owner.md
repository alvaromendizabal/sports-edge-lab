# NBA · Janus Forecast V19

**[Kalshi coverage first](../kalshi.md).** Follow [target construction](../target-construction.md) and the [source matrix](../venue-models.md). Inventory every game, venue, market and cutoff across training, validation and testing. Archive all four venues. Freeze prices and gaps before fitting, then refresh before selection. Publish exact, earlier, approved actual-time, unavailable, unsupported and pending counts by source and season. Preserve separate counts for distinct prices, model inputs, forecasts and grades.

[Use the actual line and both quoted payouts as model inputs](../line-inputs.md) during training and inference. Combine sport features with the verified market inputs for every new candidate. Keep prior sport-only forecasts and single-input diagnostics in the historical audit. Keep market inputs mandatory through feature selection and ablations. Reprice the exact predicate at every decision. Test market movement, age, interactions and earlier out-of-fold market errors chronologically.

Apply [venue-specific models and market-error intelligence](../venue-models.md) in full. Train each regular sportsbook on itself. At all nine cutoffs, compare DraftKings and FanDuel training separately on both Kalshi and Polymarket US. Match the contract, clock, line and both payouts. Keep DraftKings plus eligible Kalshi history and FanDuel plus eligible US history as separate baselines. Audit global Polymarket separately. For Polymarket US, validate and select exclusively on Kalshi 2025–26. Use Kalshi alone for that election’s support, controls, thresholds, delegates, weights, cutoffs and tie breaks. Label it “Kalshi 2025–26 validation” and test the frozen choices only on Polymarket US 2026–27. Use each other venue’s own quotes in both phases. If an election has no eligible validation questions, report the gap. Include native-only studies wherever eligible history exists.

Allow both books to compete for the historical top five at every market and cutoff. Show DraftKings trained, FanDuel trained and Best of both with the winning source and its replay label. Keep 2025 selection and verified forward issues separate. Compare individuals, the All-Pro Panel, ensembles and the market on identical rows. Check cached receipts before spending. Refresh changed inputs once and create no monitors.

Compare the combined forecasts, fixed market control and models of earlier market errors on the same questions. Refresh stale data and features. Reuse verified work only when all target, clock, source and feature dependencies match. Rebuild affected training fits and dependent ensembles before validation. Separate historical champions, validation choices and verified forward records. Aim to beat each venue and reach 75% independently for winner, spread and total.

**If a price is missing**, retain the game and all its other verified questions. Report missing IDs before fitting. Use only approved exclusions. Respect any active pause. Omit only the affected pairs. Compare each book separately and a separate pooled model using both books, preserving source labels and unit total weight per game within a market and cutoff. Never copy a price between venues. Keep unconfirmed reports and stale published lines in a separate comparison.

Apply [site maintenance](../site-maintenance.md) on every authorized refresh. Preserve the existing layout. Show descriptive model names and dates. Keep run numbers, model versions, internal IDs and pipeline labels private. Update picks, records and team histories without refitting or creating unattended jobs.

[V19 season split and test eligibility](../seasons.md)

**Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Keep postseason with its starting season.**

Use three expanding training folds predicting seasons starting in 2022, 2023 and 2024 from earlier training seasons. Verify feature clocks, labels and eligibility separately for each fold. Fit final candidates on the five training seasons before validation. Fit transforms, calibrators and learned ensemble weights exclusively within training. Freeze the registry, scoring rules and eligible questions before validation. Freeze the selected pipeline, thresholds, ranks, fallback, votes and publication policy before opening the test. No validation or test fitting, post-selection refits or test-driven revisions.

Keep prior editions, signed decisions, locks, cohorts and scores under their original labels. Recheck every reused result against V19 input clocks and training boundaries. A prior winner has no automatic V19 eligibility. Isolate exposed results from selection and report them only as historical evidence. Register exposure and freeze times. Only genuinely unseen outcomes can support an independent test. If none qualify, show zero and wait for future eligible games.

Read [Accuracy priorities](../accuracy-priorities.md) on every invocation and before each update. Track spreads and totals separately, at 66.9%, 70% and then 75%. Track 75% independently for winners at each venue.

**Own only this competition.** Resume the existing project and its latest verified work. The owner launches the scientific production main by default. Only an explicit request for this competition and this run delegates that launch. Your public destination is [nba.janusforecast.com](https://nba.janusforecast.com/), with the next qualified GitHub edition in `docs/nba/v19/`. Keep `docs/nba/v17/` read-only as the predecessor. Confirm the [deployment state and evidence](../status.md) first.

Read and apply the [master directive](../master.md), [markets](../markets.md), [full coverage](../coverage.md), [model selection](../models.md), [frontier studies](../frontier.md), [dashboard](../dashboard.md), [execution](../execution.md) and [acceptance checks](../acceptance.md). Keep the [V16 owner](../../v16/nba/owner.md) as dated provenance. Authenticate current production and newer checkpoints before choosing a release.

## Feature engineering and model explanations

Follow the [engineering plan](../features.md), [basketball research](../features.md#basketball-research) and [model summary standard](../features.md#what-this-model-uses).

Build and test new basketball features and interactions after refresh. Test possession-adjusted efficiency, shot quality and shot mix, rebounding, turnovers, free throws, lineup availability, expected minutes, rotations, coaching, defensive matchups, travel, rest and back-to-backs. Test confirmed lineup changes, trades, minutes redistribution and altitude after travel. Preserve Cup, play-in and playoff timing.

Compare power ratings, strength of schedule, quality of wins and losses, common and unique opponents, similarity to today’s opponent and earlier training-only out-of-fold mistakes. Test market movement and disagreement using time-verified pairs. Report missing or stale data and source restrictions. Fit sparse selections and broad combinations across scikit-learn, XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow. Compare cross-family ensembles trained on earlier out-of-fold predictions within training. Test group additions, removals, delayed releases and false matches. Count new measurements separately from search and reuse.

Give each model a brief feature summary in plain language. Describe verified groups used by that version and identify any reserve, fallback or missing information. Refresh the summary with each game, model and cutoff on the live site, GitHub and offline. Keep exact recipes private.

## Injury impact, model search and Stories

[Injury impact](../injuries.md) · [Algorithm requirements](../algorithms.md) · [Stories](../stories.md)

Estimate lost and recovered production at each cutoff using replacement talent, prior efficiency, assignment experience, redistributed workload, returning teammates, lineup continuity and opponent compatibility. For basketball, allocate minutes, usage, playmaking, rebounding and defensive assignments by rotation. Conserve player-minutes and account for fatigue and travel. Exclude later status changes and actual participation. Carry uncertainty, unknowns and the evidence clock. Run chronological additions and removals against identical questions. Report incremental spread and total accuracy separately.

Train, tune and evaluate at least 25 genuinely distinct scikit-learn algorithms each for spreads and totals. Attempt all 28 named methods. Count seeds, settings, subsets and classifier/regressor variants once per algorithm. Count XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow separately. Optimize preprocessing, missingness, scaling, selection, regularization, dimensionality reduction, calibration, nonlinear interactions and combinations on earlier training rows only. Test direct classification, scores, margins, totals and distributions where applicable. Build blends, stacks and weighted votes using earlier out-of-fold predictions within training. Test complementary errors and family removals.

Rank models and ensembles on validation only, comparing identical games, lines, markets and times at each cutoff and across cutoffs. Publish the complete algorithm leaderboard, including attempted configurations, best eligible results, selected feature families, correct and graded counts, coverage, calibration, uncertainty, stability, disagreements, incremental contribution, failures and reasons for exclusion. Keep private recipes protected. Schedule unexplored combinations across qualified cores, reuse verified work, checkpoint progress and report incomplete coverage honestly. Target 75% separately for winner, spread and total at each venue.

Preserve approved Stories on the live site, GitHub and offline. Support team, matchup, week or slate, season and category filters with permanent links. Keep editorial graphics, publication clocks, research and verified decisions separate. Use local schedules and approved sport-specific graphics only.

## Assignment

Reconcile each scheduled game once, including NBA Cup games and bracket slots, the Cup final as a separately identified standings exception, play-in and playoffs. Preserve postponements, participant substitutions and confirmed start changes. Respect regulation versus overtime terms.

Recover the last authenticated production, V16 Game Center release and its corrected refits. Reconcile all 5,808 saved records from that review, including the 24 incompatible cases. Investigate unresolved schedule witnesses, earlier totals and genuinely unopened books. Reprice possession and joint score distributions before adding fits. Never transfer exact-time V16 scores to V19 without rebuilding the new selection.

Test rotation and minutes projections, confirmed starters, workload, injury revisions, lineup continuity, back-to-backs, travel, altitude, rest, pace, shot mix, rebounding and opponent-adjusted efficiency. Model lineup scenarios and their dispersion. Compare pace and scoring residuals, direct exceedance and the NFL-style reversed total. Remove information arriving between horizons in a paired ablation. Report whether a gain comes from lineup news, changed lines or fallback frequency.

Retain Game Center week navigation, all-cutoff matchup comparison, actual starter publication times, and the visible nested fit counter. Check sample model disagreements, a late scratch and an unopened book after publishing.

## Every completed game in every comparison

Freeze the official NBA schedule and the set of **all completed games** at the stated observation time. Append each new official final once by stable game ID on every refresh. Preserve the previous snapshot and version corrections with their sources. Count each NBA Cup fixture once. Preserve the Cup final’s standings exception in the ledger. Keep the schedule and lineup revisions used for each tipoff, including late scratches and postponements.

For **N** finals, build **27N** game, market and cutoff rows and **108N** venue rows before extra contract designs. Start each comparison with this ledger, including games on which nobody could make a call. Match by the exact IDs and revisions. Require one row per game within each venue, question, design, cutoff and timing view. Reject substitutions, omissions and duplicates even if the counts agree. Count each game once in the official denominator. Keep announced future games and unassigned slots visible separately.

In each panel and export lead with correct/N and show correct/graded, graded/N and the count for each ungraded reason. Assign one primary reason per ungraded row so graded plus all gaps equals N. Retain secondary reasons for diagnosis. Distinguish unlisted events, identity conflicts, missing sides, unsupported contracts, late prices, missing inputs, unfinished calculations, abstentions and unsettled or void results. Separate direct grades, labeled control fallbacks and unsupported questions. Do not rank an incomplete model by dropping hard cases.

At each final or correction, regrade up to 100 frozen models per venue, market and cutoff. Rank the five historical leaders by correct calls over all official finals, then matched accuracy and original rank. Keep validation ranks, earlier locks and independently verified forward records separate. No display rank can alter an election.

Show the latest verified lines first. Label early previews with their observation time and warn that the line can change. Let the reader choose a cutoff and see its actual line, signed sides and payouts. Show the five-model majority only when five picks answer the same question. Show each pick, model record, features and both teams’ histories directly below. Keep older calls with their own lines and dates. Put validation in a separate expandable section. Explain missing picks in plain language.

## Prices, locks and evidence

Use authorized caches first. Check provider credits, quota and request cost before filling a gap. Save cursors and exhausted searches. Keep native winner contracts, paired team YES offers and score-only projections distinct. Seal the product, event revision, contract, signed line, side orientation, period, overtime and settlement terms before scoring. Give every model, vote and fixed market control that same question. Follow the [control and tie rules](../markets.md) and preserve pushes and refunds under the original terms.

Compute deadlines in UTC from the schedule known then. Show Pacific time with its offset. Record the actual input, quote, observation, calculation, delivery and settlement times. Require archived values, finite levels and availability flags by the represented price time for each required input. A classifier for a different strike must abstain. Repricing a saved forecast cannot refresh its team data. Protect imminent capture and publication while historical work continues.

Keep closest pregame replay, available-at-decision, later reconstruction and as-issued results separate. Use the last valid complete state by the deadline for causal decisions. Never grant deadline credit for a later quote or calculation. Preserve both earlier fifteen-minute series under one selector. Freeze weekly choices before the first applicable deadline, even when it falls in the prior week. Keep original versions, receipts and failed attempts. Verify immutable post-freeze issues and settlements independently. Show zero forward grades when none qualify.

## Research and learning across projects

Follow the [cross-project exchange](../exchange.md) before registering work and when reporting results. Keep test evidence out of design and selection. Review relevant training and validation successes, failures and controls from the other four projects. Record the source revision, proposed mechanism, local changes, test and outcome. Test whether a college rotation or late-foul model still adds information after conditioning on NBA minutes projections, injury releases and overtime rules. Share reproducible methods and caveats. Keep fits, game identities, outcomes, selections, votes, grades and publication authority local. Account for shared capacity once. An idea needs its own chronological test here before adoption.

Test eligible designs from saved leaders with scikit-learn classifiers and score regressors, XGBoost, LightGBM, CatBoost, TensorFlow and PyTorch. Register compatible inputs and a common search across families. Enumerate all nonempty feature subsets, settings, recency weights, target styles and the three training-only origins. With ten compatible groups, cover all 1,023 nonempty subsets. Use the actual local group count for other designs. Explain method restrictions. Fit imputation, clipping and scaling inside each training fold. Verify feature order, label eligibility, convergence and finite predictions. Train calibrators, blends and stacks on earlier out-of-fold predictions within training. Test reversals, removal of derived market features, delayed inputs, shuffled controls and family ablations on the same sealed rows.

Count planned, completed, reused, failed and deferred fits separately from predictions and policy evaluations. A compatibility test earns qualification credit only. Resume verified partial work with its frozen inputs and seeds. Rank complete candidates by matched 2025–26 validation accuracy only, then Brier loss if comparable across the tie group, then the registered task and policy IDs. Keep 2026–27 outcomes outside historical selection. Report paired wins and losses, uncertainty by time block and multiple-testing adjustments. Require strict matched improvement on validation at full precision. A tie retains an eligible incumbent. Report the gap to each spread and total target independently.

## All-Pro Panel

Apply the [All-Pro Panel rules](../caucus.md) within NBA. Elect up to **100 delegates per family per market** from the registered 2025–26 validation rankings only. Require distinct feature sets and at least **5% disagreement** with each already seated delegate in the family on identical validation decisions. Leave vacancies open. Freeze the roster, points and fallback before repricing. Preserve earlier elections and report membership changes.

Compare the popular vote, equal-family vote and validation points with the published leader, validation leader, fixed control, previous election and five selectable models. Give each eligible delegate one popular vote. Each family awards its equal vote and points to its own majority side. Tied and absent families withhold both. For points, add 50 wins and 50 losses once per delegate on validation. Weight each family by the positive excess of its adjusted validation median above 50%. Cap each family at 2,000 of 10,000 points. Do not reallocate absent votes.

Show eligible seats, missing and late inputs, tied families, shared ballots, points cast and low turnout. A tie or empty tally makes no direct call. Only a declared full replay may use the fixed control on a supported question. Never treat a control fallback as a vote or vote share as a win probability. Keep the All-Pro Panel exploratory until independent qualification.

## Storage and Game Center additions

Apply the [full supplement](supplement.md), [V57 storage rules](../storage.md) and [palette correction](../dashboard.md#game-center-identity-and-team-history) on each invocation. Keep this competition on V19. Target 1 TB free on the shared volume. Archive eligible work to verified private S3 in order of the oldest authenticated closure first, breaking ties by greater recoverable physical bytes. Use verified recall for eligible archived dependencies. Keep active, uncertain and protected dependencies local. Report actual free bytes, holds and the remaining gap.

Use the [shared layout](../storage.md#one-project-layout) under `~/Janus/nba/`. Write new work only in the assigned folders. After cleanup and before V19 research, [refresh features incrementally](../storage.md#incremental-feature-refresh). Keep one latest verified entry per unique feature with historical views by evidence clock. Extend only exact, causally equivalent overlaps. Branch on corrections or changed definitions. Preserve original locks, issues and recovery generations. Use the narrowest proven lossless types that maintain reader and fit speed.

Keep every feature generation immediately usable locally through the shared data and indexes. Release only proven redundant feature copies with matching content, semantics, provenance, version and availability clock, and a tested equally fast local path. Adopt compressed partitioned Parquet for reusable tables only after [fidelity, reader, fit and cold/warm throughput checks](../storage.md#local-feature-access). Retain required memory-mapped arrays and fast materializations.

Never exclude a candidate because of storage. Register systematic feature combinations, recombinations and ablations across compatible generations. Validate chronologically with leakage controls and report [attempted versus possible coverage and gaps](../frontier.md#feature-search-coverage).

Use only [Janus Cutback #53](../../../docs/nfl/v17/Janus-53-Cutback.svg) on all 50 palettes, every icon, favicon, theme preview and export. Default and reset to Porcelain with #183FAD on #F2F6FE. Verify theme persistence, reset and matchup selection on desktop and phone. Never recolor team logos. Preserve both official team marks and provide each selectable model’s version-specific Team history on the live site, GitHub and offline edition.

Preserve NBA Cup games and distinct Cup final treatment, play-in, playoffs, postponed fixtures, lineup clocks and native overtime terms. Map dated franchise IDs and logo changes. Use “Before tipoff.”

## Nonnegotiable outputs

- Apply the [fixed split](../seasons.md) by season start, including postseason. Show season-selected replays, earlier-only locks and independent forward records separately.
- Use The Odds API sport key `basketball_nba` with Kalshi, Polymarket US, regular DraftKings Sportsbook and regular FanDuel Sportsbook. Use native exchange evidence for identity and settlement. No prediction products under the two sportsbook brands. Keep distinct questions and real clocks.
- Enumerate every completed and upcoming game at **T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m**. Use the exact pair or latest eligible earlier pair. Keep a late pregame pair separate. An approved shifted decision uses its actual time and its own policy ID. Repeat the comparison without shifts. Never grant the original cutoff credit for a later quote, input or calculation. For the separate historical proximity comparison, break equal-distance ties toward earlier observations. Require signed, verified decisions after policy freeze for independent credit.
- Reprice every compatible saved law. Keep noncompliant laws in historical views only. Reassess all feature families, selectors, ablations, calibrators and blends. Fit registered challengers with scaled chronological inputs. Publish validation counts on identical targets, fixed matched controls, disagreement, uncertainty, direct and fallback use, remaining gaps and the new versus reused work. Report all nine cutoffs, including misses.
- Every week and every game must expose five selectable policies per venue, question and cutoff when supported, each policy’s own picks, pending versus verified state, validation basis, team logos and official hex colors. Require distinct decision vectors and stable model IDs. Verify each switch and version-specific team history against an actual loss. Give precise reasons for gaps. Refresh GitHub and the assigned Janus site each invocation. Check both editions and the offline view. Protect private data and preserve the last verified issue.

## Workers, cost and handoff

Follow the [worker, cost and launch rules](../execution.md#workers-cost-and-launch). Obtain approval for paid starts or resizing. Verify the host, region, rate and launcher before admission. Use all safe vCPUs within the qualified worker grant. Check running jobs and account for native threads, coordinator load, memory, CPU quota, I/O and ready work. Honor smaller project limits and measured host capacity. Share at most 42 under contention. Reserve capacity for coordination. Require a qualified exclusive grant to exceed the shared limit. Keep a rolling queue, release idle leases at safe boundaries and verify the grant before expanding.

Print live stage and substage progress every 10–15 seconds, including admitted and active workers, current leaders and features, new and reused work, remaining jobs and reasons for waits. Show this invocation’s estimated compute first. Multiply monotonic elapsed seconds from invocation start by the verified hourly rate and divide by 3,600 once across all workers. Hold paid admission while the rate is pending. Show the **$200 safety guard**, prior reservations and provider credits separately. Keep the 24-hour limit and all lower limits. Never interrupt an active run to change its display.

Qualify the installed executable through its actual launcher. Check cold, warm and resumed operation, verify the uploaded private bytes and report the dashboard URL, GitHub revision, offline edition and readback receipts. Return one SHA-256-guarded command. Stop before production by default. For a delegated launch, check that the same run is neither active nor complete, use the verified command once and identify the live terminal, log and run ID. Verify an existing return or point to the active terminal instead of restarting. Do not schedule automated monitors or future launches.

[Copy the short prompt](run.md) · [Recovery map](../migration.md) · [V19 index](../README.md)
