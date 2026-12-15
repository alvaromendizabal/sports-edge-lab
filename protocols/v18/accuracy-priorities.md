# Janus Forecast accuracy priorities

Apply the [four-venue model and market-error protocol](venue-models.md) to new studies. For Polymarket US only, validate and select on FanDuel’s 2025–26 quotes alone. Freeze the choices and test on 2026–27 Polymarket US contracts alone. Use each other venue’s own quotes in both phases. Compare sport-only, market and error-corrected models. Preserve historical, validation and verified forward boards separately.

**[Kalshi coverage first](kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Read this document before starting or resuming a project and before every progress update, release or handoff. It applies to NFL, FBS, NBA, NCAA Division I men and NCAA Division I women. Carry it forward when creating a new project or protocol edition.

## Three independent goals per venue

| Market | First checkpoint | Second checkpoint | Goal |
| --- | ---: | ---: | ---: |
| Winner | Separate objective | Separate objective | 75% |
| Spread side | 66.9% | 70% | 75% |
| Total side | 66.9% | 70% | 75% |

Track each venue and market independently. A claim covering all three markets requires each to qualify separately on the stated evidence. Never pool sports, venues or markets, or let one result count toward another target.

Preserve winner predictions, ranks, histories and frozen records. Report winner accuracy against the matching venue and its own 75% objective. Give the version, cutoff, denominator, grading rule and explanation of differences. Keep earlier records under their original definitions.

## Report the incumbent until a challenger beats it

Lead with the best verified winner, spread and total records by venue for the project. Name a challenger in a progress update only when it strictly beats the incumbent on the same eligible games, market, lines, settlement rules, timing and evidence basis. A tie retains the incumbent. If there is no improvement, say so and leave lower scores in the detailed audit. Keep negative findings and controls available for review. Distinguish a new record from reaching a milestone.

As a dated baseline for the first 194 NFL finals, retain these original Kalshi records from the [published comparison](https://github.com/alvaromendizabal/sports-edge-lab/blob/80ea54669f13a0c5d6dda78b1565f2077955c0b4/docs/nfl/v17/top-five.csv).

| Market | By-deadline cutoff | Record | First improvement | First milestone | Next milestone |
| --- | --- | ---: | ---: | ---: | ---: |
| Spread | T−1h | 121/194 | 122/194 | 130/194 | 136/194 |
| Total | T−5m | 126/194 | 127/194 | 130/194 | 136/194 |

These are season-selected replays. Compare a new model against these records on the original questions. Another cutoff can lead its own panel. When the season grows, keep the original comparison and also rescore the incumbent and challenger on the expanded matched cohort. A different denominator, historical fold or restricted subset cannot displace a published record.

## Distinguish the comparison from the target

[The NFL R248 audit](../../docs/nfl/v17/r248-207.md) recorded 124/194 one-hour spreads and 130/198 five-minute totals on questions by the deadline. The broader 207-game replay included 13 late spreads and nine late totals. Its published leaders scored 129/207 and 135/207. Neither comparison is an independent issue ledger. Later reconstructions stay in their own edition. Each sport must load its own latest verified records and schedule.

For a binary panel with N graded calls, the 75% threshold is `ceil(3 × N / 4)`. With 207 grades, it takes 156 correct. Always display graded calls divided by eligible finals as coverage beside the accuracy. Freeze gate criteria before reviewing results. A full schedule with partially graded lines cannot establish full-season accuracy. A control filling an empty election cannot be counted as a direct caucus call.

## How to answer a progress question

1. Give the latest verified time, phase, completed and remaining jobs, and what the count covers. Distinguish the current phase estimate from time to verified publication. If the remaining work cannot be timed yet, say so.
2. Lead with winner, spread and total correct counts by venue and denominators. Give the matched gain only for an improvement. Keep lower-scoring challengers out of the summary. Flag any evidence problem that could invalidate a claimed gain.
3. State the season, venue or weekly line, cutoff where applicable, sample size, correct calls, missing coverage and selection method. Separate chronological validation, season-selected replay, original weekly locks, independent forward grades and Circa.
4. For an incomplete search, report how much was searched. Label a comparable new leader provisional and check it against shuffled-label controls. Never present a selected maximum as an independently verified gain.

## When a threshold counts

Use unrounded correct divided by graded for each separate market and phase. Validation is a single season. Keep historical annual-weight scores only as dated evidence. Include coverage and unresolved calls alongside every result.

A subset, a single cutoff or a season-selected replay can inform research. State its limits and never generalize it to full coverage or independent performance. Do not announce a threshold based on training accuracy, a rounded display, an ungraded market or a favorable subset chosen after grading. A result for one market does not change the other market's status.

[Scoring and evidence](models.md) · [Acceptance checks](acceptance.md) · [Project guides](README.md)
