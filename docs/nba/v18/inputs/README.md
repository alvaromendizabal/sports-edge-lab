# NBA V18 · Which player and team inputs were available?

The five training seasons contain 6,454 games, including play-in games, playoffs and both NBA Cup finals. A second historical source matched both teams and the date in 6,444 games and agreed on both final scores in all 6,444. Scheduled tip times agreed exactly in 6,416. The older score archive retained all of its 6,363 training identities. The separate reconstruction adds 91 games and corrects 19 nominal times among earlier matches. These are retrospective schedule and score records.

| Season start | Regular season | Play-in | Playoffs | Separate Cup final | Total |
|---|---:|---:|---:|---:|---:|
| 2020 | 1,080 | 6 | 85 | 0 | 1,171 |
| 2021 | 1,230 | 6 | 87 | 0 | 1,323 |
| 2022 | 1,230 | 6 | 84 | 0 | 1,320 |
| 2023 | 1,230 | 6 | 82 | 1 | 1,319 |
| 2024 | 1,230 | 6 | 84 | 1 | 1,321 |
| 2025 validation | 1,230 | 6 | 85 | 1 | 1,322 |

## Team comparisons

The initial score and calendar reconstruction had 93 measurements. A separate 133-column version adds possession-adjusted offense and defense, prior pace, shooting mix, rebounding, turnovers, foul pressure, rotation depth and interactions. Both use ten groups. The release checks compare strength of schedule, common and unique opponents, recent form, older prediction mistakes and short rest. Travel and altitude use the nominal host market. The actual venue and itinerary can differ. Prior team logs are subject to an assumed publication delay. Model summaries should identify the groups in each fitted version.

## Injury study

The [coverage table](impact-coverage.csv) counts report and scenario support before market matching. The archive included 304,102 report rows in the six seasons through 2025–26. At 15 minutes before tipoff in validation, both teams had a listed player in 1,278 of 1,322 games. Earlier workload information and the minute budget supported a conditional scenario in 1,225. A displaced player had a measurable role in 1,172 of those games. A returning player received some reassigned work in 329 games. No paired reports qualified at five or two days. The matched evaluation has additional checks for earlier quotes, available predictors and gradeable questions.

These scenarios estimate scoring displaced and reassigned over regulation minutes. They use earlier scoring, shot and foul usage, assists, rebounding, defensive actions, earlier team appearances and the opponent's defensive efficiency. A returner's recovered contribution is included once. Uncertain statuses receive a separate stress calculation. The analysis reports overlap in prior appearances as a proxy for continuity. Historical playing time does not establish actual starters or defensive assignments.

The validation-season reference rotation was frozen before the season. Of 10,620 player-out observations on the conditional 15-minute rows, 4,303 matched the reference rotation and 6,317 fell outside it. This includes bench players, transactions and other roster changes. The unreported depth pool is a capacity scenario. A missing report cannot certify health. The archive also reconstructs player identities from later records. The estimates are exploratory and cannot establish a causal injury effect or an independently issued prediction.

The [older 2026 status check](test-status-timing.csv) counts only publication and receipt times from a prior archive. No 2026 outcome or status entered model fitting. The 139 games in that archive have no verified player identity mapping for this comparison. Later report retrieval remains separate from original pregame custody.

## Source notes

The owner calendar and archived scores were reconciled to prior [NBA schedule and team logs](https://github.com/llimllib/nba_data/blob/main/docs/DATA_DICTIONARY.md). The same archive supplies parsed NBA injury reports and describes its retrospective matching. The independent training-season schedule check uses [hoopR's ESPN releases](https://github.com/sportsdataverse/sportsdataverse-data/releases/tag/espn_nba_schedules). Model implementation details, mappings and all player observations remain private.
