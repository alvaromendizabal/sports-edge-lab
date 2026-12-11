# Full-season census and market recovery

Start with an immutable, time-versioned official schedule. Normalize to one stable game per competition and season. Include games crossing calendar years and preserve earlier IDs. Link a resolved bracket slot to its future fixture and suppress duplicate counting. Preserve canceled, in-progress, postponed, suspended, void, tied, unknown and unannounced-time entries. Maintain one active schedule revision per fixture and an append-only change history.

## Required ledger

For **F** distinct visible fixtures the core has **30F** fixture × time × question rows and **120F** source-specific rows. For **N** official finals every single venue/time/question view reconciles to **N**. A secondary design, an alternate book, an issue update or a fifth model adds evidence to a cell, never another game. Materialize or deterministically stream the full product before left-joining evidence. The owner matrix can address five role slots per source row. Give every empty slot an explicit reason. Include slots without a start with a null deadline and a schedule state. Do not silently drop them.

| Grain | Required private fields |
| --- | --- |
| Fixture and revision | Competition, season, stable ID, official ID, week, phase, teams, venue, neutral flag, schedule publication, start as known, status, predecessor, revision hash |
| Offer observation | Source and product, event and contract identity, period, direction, strike, predicate, tie and OT terms, precision, both sides, activity, size basis, snapshot/update/retrieval clocks, raw hash |
| Target | Fixture revision, cutoff, question, venue, design, observation basis, selected offer ID, signed distance, menu rank, matching proof, alternatives, reason and seal |
| Model decision | Target seal, policy and fit versions, leader set and ranking basis, issue class, actual input and computation clocks, side, score or probability, direct/fallback, reason, immutable receipt |
| Outcome and grade | Official result and timestamp, native settlement and revisions, control on the same target, model correctness, disagreement cell, void or missing reason, verification receipt |
| Recovery | Attempt time, query family, source partitions searched, last successful cursor, quota, blocker, next distinct action and dependency |

Preserve canonical serialization, sort order and SHA-256 at every boundary. Use separate target and outcome seals. Rebuilding targets with outcomes permuted or removed must yield identical target hashes. An event absent from the official census enters the unmatched-source ledger and receives an identity investigation.

## Close gaps, starting with one hour and five days

1. Diff the **entire** final and future census against each source. At T−1h and T−5d export every unresolved fixture with two neighboring observations, signed offsets, pairing state, actual open and the last search attempted. Repeat at the other eight times. Investigate any repeated gap across venues before blaming a book.
2. Check UTC and Pacific conversions, season boundaries, neutral sites, changes of team names and abbreviations, ID splits, duplicate dates, swapped home sides, games crossing midnight and announcement dates. Recover the schedule revision first. Never move a deadline to gain a line.
3. Scan indexed raw responses, prior season editions, signed offers, native menus and authorized historical archives. Search nearby sport/event catalogs and alternate IDs before issuing unique requests. Use returned snapshot links in both directions and all authorized main/alternate endpoints. For each recovered snapshot, update every supported time, market and policy. Preserve native originals and recompute the full matched replay edition once.
4. If only later pregame offers exist, surface the nearest with its positive offset and preserve any on-time gap. For an earlier quote, show its age even when the only available book is days old. Prove an unopened market using lifecycle evidence. An empty response, incomplete archive or `EVENT_NOT_FOUND` alone establishes only a search result.
5. Validate publication, feature, offer, selection, delivery and native settlement clocks. Reconcile on-time pair count, verified issue count, direct versus fallback, graded count and exclusions separately. A valid market with no surviving prediction is a model gap. A tied or void game remains a fixture.
6. Persist all attempts and next cursors. Reopen a failed search with new identity, newly accessible coverage or a distinct authenticated source. Prioritize the largest recoverable deficits without selecting on outcomes. Do not repeatedly purchase an exhausted query. During owner-authorized operation capture pregame menus around all ten boundaries, opening and withdrawals with synchronized clocks. Report future capture dependencies. An offline dashboard never collects prices.

## Counts that must balance

Assign one primary state for each final, preserving secondary causes. Use **graded, unresolved schedule, unmapped event, verified unopened, later only, unpaired or unknown terms, source gap, no valid decision, unresolved settlement, official tie or push, void or nonbinary**. Their sum equals official finals. A paired cell can still have no grade. Each issued decision carries its own status. Within graded, correct + wrong = direct + declared fallback = graded. Control correct + control wrong = graded. For nonfinal fixtures use scheduled, pending time, live, postponed or canceled as applicable.

Every release reports final count, upcoming count, paired/official, graded/official, missing by cause, recovered rows and the full exception list. Reconcile full-season accuracy only when the declared population is resolved. If a source offered no qualifying line, publish unavailable and the source evidence beside the all-game score forecast. Never fill missing native quotes with a different venue or assign a fake loss to an unoffered question.

[Clock and pair selection](markets.md) · [Executable checks](reference/README.md) · [Acceptance cases](acceptance.md)
