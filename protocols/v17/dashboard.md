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

## Release both surfaces

1. Build one private immutable ledger. Derive a separate positive allowlist projection under the [publication boundary](../../docs/PUBLICATION_BOUNDARY.md). Include selected role aliases, approved derived calls, public schedule facts and aggregate validation within each sport’s authorization. Keep unsupported fields private and show their status. Never ship private transforms, active weights, source payloads, issue archives, identifiers or credentials in HTML, JSON, source maps, CSS, downloads, Git history or browser caches.
2. Publish a versioned public manifest, safe data, coverage exceptions, change log, static navigation and downloadable offline edition in the assigned GitHub path. Record data-as-of, generation time, predecessor, source revision and hashes. Preserve existing sport links and V16 history. Reconcile active branches. Verify the actual committed bytes.
3. Deploy that edition to the correct host with the existing audience. Check HTTPS and the served sport, division, edition, hash and timestamps. Match them to GitHub, including offline export. Check every game/market/time/source count and a genuine disagreement on desktop and phone. Exercise time switches, keyboard, missing pick, pending clock, logo failure, later-only, deep link, refreshed and finished game.
4. Record both destinations, hash, commit, deployment, public URLs, verification time and failure status independently. On a partial failure, keep the last usable edition and retry only the failed step from the same immutable bundle. Publish a dated status even for unchanged data. Never advance a common success pointer on a partial release.

[Owner handoff](execution.md) · [Validation](models.md) · [Publication checklist](acceptance.md)
