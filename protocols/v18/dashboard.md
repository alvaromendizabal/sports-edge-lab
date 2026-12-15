# Janus Forecast publishing standard

Apply the [four-venue model and market-error protocol](venue-models.md) to new studies. For Polymarket US only, validate and select on FanDuel’s 2025–26 quotes alone. Freeze the choices and test on 2026–27 Polymarket US contracts alone. Use each other venue’s own quotes in both phases. Compare sport-only, market and error-corrected models. Preserve historical, validation and verified forward boards separately.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Stories and the algorithm leaderboard

Keep [Stories](stories.md) beside Game desk with approved artwork, filters, edition clocks and durable links across the live site, repository and offline builds. Require an explicit editorial review before adding a graphic. In Records provide a complete algorithm leaderboard by sport, season, market, venue and cutoff, plus the registered comparison across cutoffs. Show counts, coverage, reliability, uncertainty, stability, input groups, injury ablations, ensemble contribution and every failure or exclusion. Keep actual verified results separate from planned work and private parameters. A display update may never alter a forecast timestamp.

The product is a weekly, interactive game desk. Every invocation updates its assigned website **and** GitHub with the same edition and a verification receipt. Keep the last good dashboard available while generating a replacement. A public deployment, an authenticated data refresh and an actual forecast issue are three distinct events.

## Destinations

| Owner | Canonical public URL | GitHub edition path |
| --- | --- | --- |
| NFL | [nfl.janusforecast.com](https://nfl.janusforecast.com/) | `docs/nfl/v18/` |
| FBS | [cfb.janusforecast.com](https://cfb.janusforecast.com/) | `docs/fbs/v18/` |
| NBA | [nba.janusforecast.com](https://nba.janusforecast.com/) | `docs/nba/v18/` |
| Division I men | [ncaam.janusforecast.com](https://ncaam.janusforecast.com/) | `docs/ncaam/v18/` |
| Division I women | [ncaaw.janusforecast.com](https://ncaaw.janusforecast.com/) | `docs/ncaaw/v18/` |

Use the [activation register](status.md) before announcing a live URL. Preserve platform origins, prior URLs and history while migrating. Reserve `janusforecast.com` for navigation and `research.janusforecast.com` for public methods. Neither is a substitute for the correct sport host. When a domain is pending, update and verify the existing site and link the working address beside the pending one. Never send both college hosts to a page that defaults to the same division.

## From season to model

- **Season.** Open any week, day or playoff round. Offer today plus seven Pacific dates, the next complete Monday–Sunday week, and all announced future games. Search team, opponent or fixture. Include every official slot and all statuses. Surface projected team scores, win probability, margin and total where supported. Each week opens directly with a shareable selection.
- **Game.** Open all ten cutoffs together. The default comparison contains five separately selectable policies for the chosen venue, market and cutoff. Keep the fixture, week, source, cutoff and scroll context when switching. Support split comparison of two or more models, one-model isolation, a return to five, all reviewed in the private view, and a three-question view for a pinned model. Never replace a missing ballot with the leader’s vote. Display a shortfall when fewer than five distinct ballots qualify.
- **Prediction.** Show who picked whom, signed handicap or Over/Under threshold, actual contract side, source, selected rank and leader, probability or decision score, score model, direct or fallback, validation C/G and matched control C/G. Include price basis, both payouts, fees and model–market differences where authorized. Label the model’s broad family and feature groups. Expand for rationale, changed calls, data freshness, ablations and comparison with the same model at another horizon.
- **Performance.** Switch source, cutoff, original/preview/replay, historical/season-selected/weekly/forward, weekday or season. Display the full denominator and exclusions beside matched results. Drill into every supporting game, loss and disagreement. Filtering a week never re-elects a champion. Keep venue-specific lines and same-question comparisons separate.
- **Top picks.** Preserve full-slate and separate five-game confidence lists at T−5d and T−1d by market. Rank distinct eligible games by frozen chosen-side confidence, then stable fixture ID. Label the measure, eligible count and any shortfall. These are separate from the five competing models and the full accuracy denominator.
- **Coverage.** Reconcile to the [official census](coverage.md) for that competition and edition. For each source, market, design, cutoff and timing basis show the complete fixture count, finals, pairs, eligible votes, direct calls, fallbacks, signed issues, grades, exclusions and recoveries. Export one row per stable game ID with a status for each participant, including absent prices and missing models. Keep pending games and unresolved slots visible. A last-known issue keeps its actual age when refresh fails.

## What this model uses

Place a [brief feature summary](features.md#what-this-model-uses) next to each model and selected pick. Give one or two plain-language sentences grounded in verified fitted inputs for that version. Update the summary with every rank, market, cutoff and game switch. Name the reserve or market fallback when it supplied the decision. Distinguish features, pricing lines and missing evidence. Describe participating models in a blend or vote without implying every voter uses every group. Keep exact transformations, weights and licensed inputs private. Verify all three editions, the card, team history and comparisons against the same evidence.

## Three leaderboards for each venue

Keep **2026–27 historical champions** as the featured public records for each supported sport, venue, market and cutoff. Label them as exposed replay and show how they were chosen. Keep the original edition and question set. Only report a challenger’s historical lead after a strict improvement on matched rows. Retain the incumbent on ties and keep the original record accessible. A replay result never changes a forward policy.

Show **2025–26 validation champions** beside the historical leaders. Display the frozen ranking, training sources, validation venue, control and coverage. Label the Polymarket US row **FanDuel validation · Polymarket US transfer**. Show FanDuel controls for validation and Polymarket US controls for testing. Never claim native Polymarket US validation. Use those frozen validation choices for eligible new calls. Show **verified forward champions** only for genuine pregame issues following the freeze. With no independently settled calls, show zero grades and no champion. Keep weekly locks and contest grades separate. Show these distinctions on live, repository and offline editions.

## Compare the leader, five models and caucus

On each host compare the published leader, up to five distinct selectable models, market control, previous election and all [three caucus rules](caucus.md) on the same question. Keep the leader’s status visible when it also occupies a rank. Identify each method by stable public alias and version. Switching between the popular vote, equal families and weighted validation points must preserve the game, market, contract, cutoff and evidence basis. Show the locked weekly selection separately. Preserve NFL Circa picks and contest grading in their own view.

| Reader’s question | What to display |
| --- | --- |
| Who voted? | Side counts for each rule, eligible versus seated delegates, vacancies, missing and late inputs, family majorities, ties and absences, points allocated, unallocated, cast and withheld. Flag low turnout under the registered rule. Label a tie or empty vote as no call. Vote share measures agreement only. |
| Why did they disagree? | Show the exact line and side for each method, changes in eligibility or price, and whether each vote agreed with the leader and the majority of the five. Identify ties or missing comparisons. Separate direct picks, declared control fallbacks and abstentions. Never present a market fallback as an actual vote. |
| Who did better? | Give correct/graded and graded/official, side by side on identical eligible questions. Show both right, each alone right, both wrong, uncertainty and the underlying game list. Separate direct-only from fallback-inclusive results. Distinguish common fixtures with different strikes from the identical-question comparison. |
| What changed since the last edition? | Show retained, newly supported, changed and lost questions. Separate newly trained and reused work from repricing, reranking and coverage recovery. Preserve prior cohorts and show the matched change on shared support before interpreting a shift in the headline rate. |

Follow [accuracy priorities](accuracy-priorities.md) in summaries. Lead with separate verified spread and total records and their evidence basis. Show the separate 75% winner target and matched market control. Keep the incumbent on ties and show weaker results in the audit. A new replay, a rounded percentage or a high-turnout vote cannot establish an independent gain.

## What a reader sees as game time approaches

| State | Display requirement |
| --- | --- |
| Preview · awaiting cutoff | Show the actual best supported model for that time, its validation basis, early pick, calculation and quote times, pending deadline and countdown. Allow all five previews. If no local rank exists, identify a provisional forecast and the missing evidence. |
| Cutoff reached · unverified | Display the original preview separately, the exact missing receipt, unavailable market or clock failure and the last attempt. Never auto-promote a preview. |
| Verified at cutoff | Show original frozen side, model ID, offer time, signed offset, actual issue time and verifiable receipt. Require the cutoff to have passed and independent verification. |
| Later observation or historical replay | Give the actual time, delay and reconstruction basis. Keep it separate from the immutable issue. |
| Live, final or corrected | Freeze pregame decisions at start. Retain all versions. Append the outcome, native grade, matched control and correction history. |

At each deadline show closest pregame and available by deadline in separate columns, with the original issue beside them if one exists. Show both neighboring observations when available, signed distance, later-only count, age of the offer and lead to start. Distinguish source update, observation, retrieval, model input, calculation and delivery clocks. Store UTC and display Pacific time with date and offset. Explain a missing second side, withdrawal, stale input, unresolved terms, unverified receipt or grade exclusion at the affected game. Give the last attempt, search extent, blocker and next action without exposing private queries. A recovered quote never upgrades an earlier issue.

## Presentation and assets

Use Janus Forecast as the masthead. Keep the selected matchup, status, source, market and time controls together. Use restrained typography, generous whitespace, legible numerals and compact comparison rows. Put **both logos on every matchup surface**, including week lists, headers, schedule cards, comparison panels, completed games and exports. Key a versioned asset registry by sport, division, team ID and season. Include authorized source, retrieval, hash, official primary and secondary six-digit hex values and dark/light usage. Validate against an approved brand source. Reserve dimensions and bundle licensed assets. If a mark fails, retain the full name and a team-color monogram, report the missing asset and queue repair. Never invent a hex code or imply full brand coverage.

Preserve official colors in the marks. Use accessible neutral backgrounds, text labels as well as color, keyboard focus and touch targets. Stack comparisons on narrow phones without horizontal page overflow. Provide readable screen-reader names, dark-mode contrast and reduced motion. Keep personal names out of graphics. Load by week and game, index once and paginate deep evidence. Bound decoded memory, prevent duplicate decompression and test large seasons on a phone. Never load a whole private candidate grid in public JavaScript.

## Game Center identity and team history

Use only [Janus Cutback #53](../../docs/nfl/v17/Janus-53-Cutback.svg) on all five hosts. Preserve its geometry and aspect ratio. Apply each palette’s foreground and background to the same mark on desktop and phone, headers, palette previews, browser and home-screen icons, manifests, share graphics, GitHub and self-contained exports. Replace obsolete emblem assets, links, preferences and cached fallbacks. Keep both official team marks untouched.

**Default and reset to Porcelain**, with **#183FAD on #F2F6FE** from first paint. Use it on a fresh visit, invalid theme or unavailable preferences. Preserve the complete `Janus-Themes.json` set of **50 themes**, including the 12 Japanese-inspired choices, and additional approved host palettes. Show a swatch, current name and reset at the top. Keep stable palette IDs and the host-local `janus.gamecenter.theme.v1` key. Honor valid explicit theme links and restore a valid stored selection on reload. Reset clears stale overrides and theme parameters so Porcelain survives reload.

Theme changes must preserve selection, history filters, scroll position and the prediction and grading digests. Keep the score between both teams and show all supported choices in compact, responsive cards. Label the timing selector “Before kickoff” for football and “Before tipoff” for basketball.

Open **Team history** on every supported model card for either team. Filter by stable model and version, direction, team, season, sport, market, product, source, contract, timing basis, cutoff and evidence track. Keep explicit versions through corrections. Exclude the selected game, later outcomes and duplicate fixtures. Never join by rank or borrow another call. Show Winner and Spread for and against the team, Total Over and Under, correct/graded, percentage, W–L, frequency, direct and fallback use, matched controls and exclusions. Show a dated ledger with both marks, actual picks, signed lines, thresholds, time, score and grade. Label unavailable information. Keep held validation, season-selected replay, weekly locks, previews and independently verified forward issues separate.

Check 320, 390, 768 and 1440 pixel widths, keyboard and touch. Inspect the rendered Cutback #53 geometry, colors and icons on a first visit, at every switch, after reload and after reset. Check a stale link and unavailable storage. Verify both Porcelain colors, all 12 Japanese-inspired choices and unchanged team marks on boards, histories, ledgers and exports. Check a genuine loss, a rank change, both teams, side splits, ten cutoffs, all three votes and five choices where supported on the public site, GitHub edition and offline export. Keep private reference links and sample data outside the release.

## Research coverage

Include [search coverage](frontier.md#feature-search-coverage) in the private owner view. Show distinct attempted versus possible combinations for the declared scope, completed results, new fits, reuse, deferrals and unresolved gaps. Distinguish this search from game coverage and prospective grades. Keep version-specific history and original denominators intact when storage moves. Verify identical model choices, calls and history across editions. Publish only authorized aggregates and limitations. In the private view also show the current catalog’s refresh time, coverage, added rows, unresolved revisions and stale features. Resolve the model's original feature clock for past picks. A catalog refresh cannot rewrite a prior call or issue. Keep feature values, combinations, paths, provenance and recovery receipts private.

For each [controlled transfer](exchange.md) identify the proposing and receiving sports, method, registration, local baseline, refitted challenger and ablation. Show the receiver's matched game count, annual validation counts, accuracy change, uncertainty, negative controls, limitations and decision. Retain failed, neutral, deferred and rejected tests. Distinguish a proposal from local evidence. Never combine sports’ grades, import a fitted winner or promote a transfer on its source result alone.

## Private progress and cost

Follow the [execution rules](execution.md). Show measured active workers and granted capacity, nested stage and job counts, resource limits, checkpoint time, last heartbeat, estimated time remaining, verification state and last successfully published edition. Distinguish planned work from verified completions, remaining jobs and blocked or deferred work. Show when progress is stale.

Show **estimated compute for this invocation** first, using the verified hourly rate times monotonic elapsed seconds divided by 3,600. Display “rate pending” until verified. Count shared wall time once regardless of worker count. Show the **$200 safety guard** separately with reservations, projected use and remaining budget. Preserve prior holds across restarts. Keep provider credits, app time outside the invocation, storage, transfers and actual billing records separate. Keep these operating details private.

## Release both surfaces

1. Build one private immutable ledger. Derive a separate positive allowlist projection under the [publication boundary](../../docs/PUBLICATION_BOUNDARY.md). Include selected role aliases, approved derived calls, public schedule facts and aggregate validation within each sport’s authorization. Keep unsupported fields private and show their status. Never ship private transforms, active weights, source payloads, issue archives, identifiers or credentials in HTML, JSON, source maps, CSS, downloads, Git history or browser caches.
2. Publish a versioned public manifest, safe data, coverage exceptions, change log, static navigation and downloadable offline edition in the assigned GitHub path. Record data-as-of, generation time, predecessor, source revision and hashes. Preserve existing sport links and V16 history. Reconcile active branches. Verify the actual committed bytes.
3. Deploy that edition to the correct host with the existing audience. Check HTTPS and the served sport, division, edition, hash and timestamps. Match them to GitHub, including offline export. Check every game/market/time/source count and a genuine disagreement on desktop and phone. Exercise time switches, keyboard, missing pick, pending clock, logo failure, later-only, deep link, refreshed and finished game.
4. Record both destinations, hash, commit, deployment, public URLs, verification time and failure status independently. On a partial failure, keep the last usable edition and retry only the failed step from the same immutable bundle. Publish a dated status even for unchanged data. Never advance a common success pointer on a partial release.

[Owner handoff](execution.md) · [Validation](models.md) · [Publication checklist](acceptance.md)
