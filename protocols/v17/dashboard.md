# Janus Forecast publishing standard

The product is a weekly, interactive game desk. Every invocation updates its assigned website **and** GitHub with the same edition and a verification receipt. Keep the last good dashboard available while generating a replacement. A public deployment, an authenticated data refresh and an actual forecast issue are three distinct events.

## Destinations

| Owner | Canonical public URL | GitHub edition path |
| --- | --- | --- |
| NFL | [nfl.janusforecast.com](https://nfl.janusforecast.com/) | `docs/nfl/v17/` |
| FBS | [cfb.janusforecast.com](https://cfb.janusforecast.com/) | `docs/fbs/v17/` |
| NBA | [nba.janusforecast.com](https://nba.janusforecast.com/) | `docs/nba/v17/` |
| Division I men | [ncaam.janusforecast.com](https://ncaam.janusforecast.com/) | `docs/ncaam/v17/` |
| Division I women | [ncaaw.janusforecast.com](https://ncaaw.janusforecast.com/) | `docs/ncaaw/v17/` |

Use the [activation register](status.md) before announcing a live URL. Preserve platform origins, prior URLs and history while migrating. Reserve `janusforecast.com` for navigation and `research.janusforecast.com` for public methods. Neither is a substitute for the correct sport host. When a domain is pending, update and verify the existing site and link the working address beside the pending one. Never send both college hosts to a page that defaults to the same division.

## From season to model

- **Season.** Open any week, day or playoff round. Offer today plus seven Pacific dates, the next complete Monday–Sunday week, and all announced future games. Search team, opponent or fixture. Include every official slot and all statuses. Surface projected team scores, win probability, margin and total where supported. Each week opens directly with a shareable selection.
- **Game.** Open all ten cutoffs together. The default comparison contains five separately selectable policies for the chosen venue, market and cutoff. Keep the fixture, week, source, cutoff and scroll context when switching. Support split comparison of two or more models, one-model isolation, a return to five, all reviewed in the private view, and a three-question view for a pinned model. Never replace a missing ballot with the leader’s vote. Display a shortfall when fewer than five distinct ballots qualify.
- **Prediction.** Show who picked whom, signed handicap or Over/Under threshold, actual contract side, source, selected rank and leader, probability or decision score, score model, direct or fallback, validation C/G and matched control C/G. Include price basis, both payouts, fees and model–market differences where authorized. Label the model’s broad family and feature groups. Expand for rationale, changed calls, data freshness, ablations and comparison with the same model at another horizon.
- **Performance.** Switch source, cutoff, original/preview/replay, historical/season-selected/weekly/forward, weekday or season. Display the full denominator and exclusions beside matched results. Drill into every supporting game, loss and disagreement. Filtering a week never re-elects a champion. Keep venue-specific lines and same-question comparisons separate.
- **Top picks.** Preserve full-slate and separate five-game confidence lists at T−5d and T−1d by market. Rank distinct eligible games by frozen chosen-side confidence, then stable fixture ID. Label the measure, eligible count and any shortfall. These are separate from the five competing models and the full accuracy denominator.
- **Coverage.** Show paired, graded, unresolved and recovered counts by source and cutoff. Give a reason, last attempt, next action and clearly labeled nearest time for every gap. Show measured worker progress, release stage and last successful edition. A last-known issue keeps its actual age when refresh fails.

## What a reader sees as game time approaches

| State | Display requirement |
| --- | --- |
| Preview · awaiting cutoff | Show the actual best supported model for that time, its validation basis, early pick, calculation and quote times, pending deadline and countdown. Allow all five previews. If no local rank exists, identify a provisional forecast and the missing evidence. |
| Cutoff reached · unverified | Display the original preview separately, the exact missing receipt, unavailable market or clock failure and the last attempt. Never auto-promote a preview. |
| Verified at cutoff | Show original frozen side, model ID, offer time, signed offset, actual issue time and verifiable receipt. Require the cutoff to have passed and independent verification. |
| Later observation or historical replay | Give the actual time, delay and reconstruction basis. Keep it separate from the immutable issue. |
| Live, final or corrected | Freeze pregame decisions at start. Retain all versions. Append the outcome, native grade, matched control and correction history. |

## Presentation and assets

Use Janus Forecast as the masthead. Keep the selected matchup, status, source, market and time controls together. Use restrained typography, generous whitespace, legible numerals and compact comparison rows. Put **both logos on every matchup surface**, including week lists, headers, schedule cards, comparison panels, completed games and exports. Key a versioned asset registry by sport, division, team ID and season. Include authorized source, retrieval, hash, official primary and secondary six-digit hex values and dark/light usage. Validate against an approved brand source. Reserve dimensions and bundle licensed assets. If a mark fails, retain the full name and a team-color monogram, report the missing asset and queue repair. Never invent a hex code or imply full brand coverage.

Preserve official colors in the marks. Use accessible neutral backgrounds, text labels as well as color, keyboard focus and touch targets. Stack comparisons on narrow phones without horizontal page overflow. Provide readable screen-reader names, dark-mode contrast and reduced motion. Keep personal names out of graphics. Load by week and game, index once and paginate deep evidence. Bound decoded memory, prevent duplicate decompression and test large seasons on a phone. Never load a whole private candidate grid in public JavaScript.

## Game Center identity and team history

**Black Gold means gold koi on black.** This correction supersedes any earlier instruction to display the green source image unchanged. Use the supplied 267 × 259 `Janus-Koi.webp` as the geometry source. Its SHA-256 is `486dbe2013296dd5a7b543064569437c4d2d0d4a8115bcc9f85a70dfbe8f60d6`. Preserve the unmodified source, fins, tails, eyes, aspect ratio and open center. Map foreground and background separately to the theme. For `gold`, render **#F5C66D on #111113** from the first paint, including reset, unavailable preferences and fallback. Never show the original green tile in Black Gold. Apply the same treatment to the header, site icons, share graphics and self-contained export. Keep both official team marks untouched.

Use the actual supplied Black Gold desktop and phone layout and the complete `Janus-Themes.json`. Offer **50 themes**, including the 12 Japanese-inspired choices, with a swatch, current name and reset at the top. Keep the stable IDs and `janus.gamecenter.theme.v1` key per host. Accept a valid explicit theme link, restore a valid preference on reload and use Black Gold for a fresh visit or invalid value. Clear stale scoreboard overrides. Theme changes must preserve selection, history filters, scroll position and the prediction and grading digests. Keep the score between both teams and show all supported choices in compact, responsive cards. Label the timing selector “Before kickoff” for football and “Before tipoff” for basketball.

Open **Team history** on every supported model card for either team. Filter by stable model and version, direction, team, season, sport, market, product, source, contract, timing basis, cutoff and evidence track. Keep explicit versions through corrections. Exclude the selected game, later outcomes and duplicate fixtures. Never join by rank or borrow another call. Show Winner and Spread for and against the team, Total Over and Under, correct/graded, percentage, W–L, frequency, direct and fallback use, matched controls and exclusions. Show a dated ledger with both marks, actual picks, signed lines, thresholds, time, score and grade. Label unavailable information. Keep held validation, season-selected replay, weekly locks, previews and independently verified forward issues separate.

Check 320, 390, 768 and 1440 pixel widths, keyboard and touch. Inspect actual rendered foreground and background colors on a first visit, during every switch, after reload and after reset. Verify the default has no green tile, the Japanese group has 12 choices and no team mark changes. Confirm both marks on boards, histories, ledgers and exports. Check a genuine loss, a rank change, both teams, side splits, ten cutoffs and five choices where supported on the public site, GitHub edition and offline export. Keep private reference links and sample data outside the release.

## Research coverage

Include [search coverage](frontier.md#feature-search-coverage) in the private owner view. Show distinct attempted versus possible combinations for the declared scope, completed results, new fits, reuse, deferrals and unresolved gaps. Distinguish this search from game coverage and prospective grades. Keep version-specific history and original denominators intact when storage moves. Verify identical model choices, calls and history across editions. Publish only authorized aggregates and limitations. In the private view also show the current catalog’s refresh time, coverage, added rows, unresolved revisions and stale features. Resolve the model's original feature clock for past picks. A catalog refresh cannot rewrite a prior call or issue. Keep feature values, combinations, paths, provenance and recovery receipts private.

## Release both surfaces

1. Build one private immutable ledger. Derive a separate positive allowlist projection under the [publication boundary](../../docs/PUBLICATION_BOUNDARY.md). Include selected role aliases, approved derived calls, public schedule facts and aggregate validation within each sport’s authorization. Keep unsupported fields private and show their status. Never ship private transforms, active weights, source payloads, issue archives, identifiers or credentials in HTML, JSON, source maps, CSS, downloads, Git history or browser caches.
2. Publish a versioned public manifest, safe data, coverage exceptions, change log, static navigation and downloadable offline edition in the assigned GitHub path. Record data-as-of, generation time, predecessor, source revision and hashes. Preserve existing sport links and V16 history. Reconcile active branches. Verify the actual committed bytes.
3. Deploy that edition to the correct host with the existing audience. Check HTTPS and the served sport, division, edition, hash and timestamps. Match them to GitHub, including offline export. Check every game/market/time/source count and a genuine disagreement on desktop and phone. Exercise time switches, keyboard, missing pick, pending clock, logo failure, later-only, deep link, refreshed and finished game.
4. Record both destinations, hash, commit, deployment, public URLs, verification time and failure status independently. On a partial failure, keep the last usable edition and retry only the failed step from the same immutable bundle. Publish a dated status even for unchanged data. Never advance a common success pointer on a partial release.

[Owner handoff](execution.md) · [Validation](models.md) · [Publication checklist](acceptance.md)
