# Janus Forecast · NBA V18

[Game Center](https://nba.janusforecast.com/) · [Five models and three votes](research/top-five-and-votes.csv.gz) · [Leaderboards](research/README.md) · [Screen trial counts](studies/fit-counts.csv) · [Historical price gaps](coverage/refreshed/) · [Feature evidence](inputs/README.md)

**Neither market has demonstrated 75% accuracy with broad coverage.** Five minutes before tipoff had the most gradeable 2025–26 Kalshi questions for each market. Each row below compares the validation leader with the side offering the shorter payout on identical questions. An earlier quote can be hours old. The counts describe reconstructed forecasts.

| 2025–26 Kalshi | Model | Control | Graded / scheduled | Missing at deadline | More correct for 75% on graded games |
|---|---:|---:|---:|---:|---:|
| Spread, 5 min | 632/1,230 (51.38%) | 620/1,230 | 1,230/1,322 | 92 | 291 |
| Total, 5 min | 660/1,241 (53.18%) | 659/1,241 | 1,241/1,322 | 81 | 271 |

On spreads the model alone was right 249 times and the control alone 237 times. On totals those counts were 253 and 252. The paired 95% intervals for the differences were −2.60 to +4.79 and −3.27 to +3.55 percentage points, respectively. Neither gain survived correction for the search. At two days the spread model got 3/4 correct, with 1,318 games ungraded. [All ten deadlines](research/panels.csv) · [Within-week permutations](research/permutations.csv) · [Monthly stability](research/monthly.csv)

## Reading the 2026–27 results

The original 370 finals remain separate from the 11 [subsequent historical finals](research/appended.csv). A further 850 calendar slots remained when the ledger was sealed. The season includes the separate Cup final. Only known schedule entries have been enumerated. Later postseason assignments require a new calendar version.

| Kalshi at 5 min | Spread | Control | Total | Control |
|---|---:|---:|---:|---:|
| Previously exposed, 370 games | 173/355 | 174/355 | 181/355 | 196/355 |
| Later historical finals, 11 games | 5/11 | 5/11 | 9/11 | 3/11 |

The study sealed its 2025–26 ranks, cutoffs and votes before reading the appended scores. Neither cohort supplied training or selection evidence. Independent forward grades remain **zero**. Earlier standings and issues retain their original evidence labels. No challenger is promoted on the basis of the replay.

## Where the prices came from

The [initial archive](coverage/frozen/) and the [preselection refresh](coverage/refreshed/) contain 306,360 questions across four venues, three markets and ten deadlines. The refresh verified the same quote bytes before ranking. [Cohorts](coverage/final-cohorts.csv) reflect the extra final recorded since the initial archive. Source-specific tables include exact, earlier, late, missing, held and pending rows. A price after a deadline never earns deadline credit.

| 2025–26 Kalshi | Exact | Earlier | Late only | Missing | Timely / expected |
|---|---:|---:|---:|---:|---:|
| Winner | 4,605 | 13 | 6,932 | 1,670 | 4,618/13,220 |
| Spread | 4,500 | 1,735 | 6,065 | 920 | 6,235/13,220 |
| Total | 4,490 | 1,901 | 6,019 | 810 | 6,391/13,220 |

The search used 74 native archives and 173 provider requests, including alternate markets and adjacent snapshots. The [source audit](coverage/source-summary.json) recorded 4,950 credits. Minute-end bid and ask pairs do not establish executable depth. The regular DraftKings Sportsbook supplied another 19,458 timely validation questions. No timely FanDuel or Polymarket US pairs qualified. Each venue stands alone. See [quote ages](coverage/age.csv), [closest pregame results](research/nearest-prices.csv) and [ungraded reasons](research/ungraded-reasons.csv).

## What the screen tested

- Training used 6,454 games across 2020–21 through 2024–25. Three expanding folds predicted the seasons starting in 2022, 2023 and 2024. The team history stops with training. Rest, travel, opponent history, prior rotations, efficiency, shooting and turnovers are among the 133 candidate columns. The study used conservative reconstructed clocks. It cannot certify game-day lineup receipt.
- The score screen produced 132 complete configurations from 28 distinct scikit-learn methods, with 528 successful training origins. Four out-of-fold ensemble rules and 112 member omissions brought the total to 248 forecasts. The 20 other local configurations lacked framework dependencies. All five external libraries passed separate host qualification.
- Only 43 of 120 validation panels had eligible questions. The 35,960 policy comparisons include 30,499,784 individual repricings. These are applications of saved forecasts. See [algorithm standings](research/algorithms.csv.gz), [every validation policy](research/all-policies.csv.gz), [across-cutoff comparisons](research/across.csv), [calibration](research/calibration.csv) and [member and feature effects](research/ablations.csv.gz).
- The [vote study](research/caucus-turnout.csv) enforced a ceiling of 100 distinct delegates per family and market, distinct feature sets and at least 5% disagreement. On five-minute spreads, popular, equal-family and validation-weighted votes scored 605, 605 and 628 of 1,230. The same rules scored 641, 640 and 642 of 1,241 totals. [Seats](research/delegate-seats.csv) · [Disagreements](research/disagreements.csv.gz) · [Turnout by question](research/ballot-counts.csv.gz)
- In the separate [price study](studies/prices/README.md), 5,912 of 5,922 specifications succeeded. [Ten failed](studies/prices/failed.csv) during covariance estimation or convergence. Only 2024–25 had usable price training pairs. These included ordinary DraftKings lines and native Kalshi winner predicates. **No Kalshi spread or total training pairs qualified.** The model election therefore compares score estimates repriced at the actual line, with and without payouts or movement at prediction. Training with both payouts remains a separate one-season experiment. [Original 6,363 games](coverage/refreshed/training-gap-report.csv) · [91 added games](coverage/training-extra-gap-report.csv)
- The [injury study](studies/impact/README.md) ran 492 model executions and 1,022 comparisons. At five minutes the full scenario changed spreads by −5 correct on 1,085 games and totals by +8 on 1,087. Neither change was statistically reliable. Earlier rotations and reconstructed player identities leave roster and assignment gaps. The elected models do not use this scenario.
- The [five-project review](exchange/README.md) records a failed local total-distribution test and a second study blocked by missing price history. The historical bank reconciled 5,784 ordinary records and 24 negative controls. None earned new fit credit.

## Publication and remaining work

The [publication receipt](publication.json) covers the dashboard, cutoff controls, team history, original routes and offline edition. The domain was checked on desktop and at phone width. Model changes, matchup selection, theme persistence, Cutback #53 and the Porcelain reset were verified. No approved NBA graphics were present. The Stories filters remain available for future approved material.

The separate owner search is **qualified and awaiting launch**. It registers 540,144 score configurations across 1,023 subsets and 33 methods, with 2,160,576 training jobs across four origins. It checkpoints results, constructs training-only ensembles, recounts the frozen price ledger and holds the 370 and 11 historical replays apart. It does not buy fresh history, silently replace missing prices, refit after selection or publish unreviewed winners. The current site shows the completed screen. The larger search has no published performance claim.

[Execution checks](qualification.json) · [Owner instructions](../../../protocols/v18/nba/owner.md) · [Short prompts](../../../protocols/v18/short-prompts.md)
