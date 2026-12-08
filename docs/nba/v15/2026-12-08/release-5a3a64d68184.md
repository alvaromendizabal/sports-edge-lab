# NBA V15 owner R6 · December 8, 2026

The preceding production run started at 9:20 a.m. Pacific and completed 30/30 steps. Its terminal and all 310 returned files passed SHA-256 verification. The older shell shortcuts still named earlier private releases. The public combined season table also depended on a separate handoff. R6 installs a stable launch path and generates the combined table during each owner's regular production publication. [Launch from the NBA Space](../launch.md) · [Verified production return](../owner-runs/20261208T172019.721859Z-586934/README.md)

## Qualification

| Execution | Stages | Steps | Returned files | Journal events | Elapsed |
|---|---:|---:|---:|---:|---:|
| Real NBA SageMaker Space | 5/5 | 30/30 | 325 | 641 | 238.0 s |
| Clean isolated qualification on recovered production inputs | 5/5 | 30/30 | 325 | 668 | 388.3 s |
| Warm repeat | 5/5 | 30/30 | 325 | 397 | 116.7 s |
| Restart after interruption | 5/5 | 30/30 | 325 | 639 | 370.7 s |

Each run preserved all **1,700 target and settlement rows**, 968 original forecast declarations and the prior portfolio’s 25 frozen scorecards. The warm repeat reused all 340 verified fixture tasks and all 44 immutable issue objects. The interrupted trial saved 4/7 fixtures. Its restart completed the full 340. A separate seven-game qualification also finished all 30 steps and exported all 1,231 fixture IDs. Installation tests covered a retry after an interrupted download, cache reuse, a foreign working directory and rejection of modified bytes. The Space received a qualification run. The owner launches the main run.

## What appears in the terminal

| Stage | Steps | Work |
|---|---:|---|
| 1. Recovery and picks | 6 | Verify the owner, resume the latest checkpoint, reconcile the schedule and issue the eight-day board |
| 2. Fixture ledgers | 5 | Recover exact T−15 books, identify paired sides and reconcile earlier subscription snapshots |
| 3. Forecast pricing | 4 | Recover original declarations, reprice saved score laws and grade them on the selected contracts |
| 4. Historical validation | 11 | Validate registered models and cross-project studies, then produce scorecards and the season index |
| 5. Publication | 4 | Archive sources, verify returned files, seal the manifest and verify public destination bytes |

The human display gives completed/total and remaining for the operation, the stage and the entire run. The ten studies inside validation step 4.10 have names and study counters. Worker counts, elapsed time, the real prior-run reference and progress heartbeats appear throughout. The JSON journal preserves exact counts.

## Season and source coverage

The official census contains **1,231 fixtures**, including **340 finals**. The new season export emits three market rows per fixture and retains unmatched listings, missing prices and earlier issue times in the accompanying ledgers. All 347 distinct historical provider event IDs (340 completed and seven future) matched official games. At 9:40:21 a.m. Pacific the venue scan covered five complete series with 28 open events for 20 distinct games. The Odds API returned 94 two-sided offers for two games at 9:39:28. Six picks were issued at 9:39:47. Of the other 123 market slots on December 8–15, 18 retain earlier contract picks and 105 identify the missing price or fixture input. The 22 standalone winner forecasts are labeled separately. [Every season fixture and market at 9:39](season-markets-0939.csv.gz) · [Five-series audit](season-coverage-0939.md) · [Latest board, lines and timestamps](../owner-runs/current-board.md)

Each spread and total independently maximizes the smaller of its two gross purchase-ask payouts. Ties use the larger payout and then ascending native ticker. All lines, including alternates, compete without a floor or cap. Historical subscription prices use the latest snapshot at or before T−15. None of the 775 archived subscription responses had a snapshot clock equal to its requested cutoff. Independent native evidence supplied exact pairs for 338 finals, including 259 spreads and 126 totals with sufficient proof of market-wide optimality. Brooklyn at Chicago and Golden State at New Orleans were missing exact paired prices. [Coverage by game](common-games/fixture-coverage.csv) · [Matched validation, uncertainty and missing inputs](owner-scorecard.md)

## Validation on identical games and contracts

The frozen portfolio was chosen using 2025–26 data. The retrospective high was selected after observing outcomes from 2026–27. Each row uses identical games, native contract, strike and settlement for its three counts.

| Exact native contract population | Frozen 2025–26 policy | Matched Kalshi | Retrospective high | Additional correct for the high to reach 70% |
|---|---:|---:|---:|---:|
| Winner | 227/338 | 225/338 | 233/338 (68.9%) | 4 |
| Spread, best observed line | 184/338 | 184/338 | 195/338 (57.7%) | 42 |
| Total, best observed line | 179/338 | 193/338 | 202/338 (59.8%) | 35 |
| Spread, market-wide best line proven | 140/259 | 148/259 | 155/259 (59.8%) | 27 |
| Total, market-wide best line proven | 67/126 | 72/126 | 74/126 (58.7%) | 15 |

On the separate positive-size subscription population, exploratory highs were 232/337 winner, 196/340 spread and 203/340 total. The same-contract Kalshi counts were 225/337, 183/340 and 194/340. Dallas at Phoenix, Phoenix at New Orleans and Orlando at Detroit lacked a qualifying positive-size winner pair. [Full three-market comparison](common-games/README.md) · [Earlier-season elections and coverage](prior-portfolio/README.md)

On the original published sides that also matched the exact T−15 contract, winner accuracy was 1/2 versus Kalshi’s 2/2, observed spread was 1/1 versus 1/1, and observed total was 1/2 versus 1/2. Neither certified line population had a matched original issue. The full-archive comparisons above are retrospective. [As-issued history and coverage](owner-scorecard.md)

## Historical features and cross-project models

Independent repricing reproduced **49,082/49,082 saved rows** before testing the new challengers. The available archive includes 5,808 candidate ledgers, 37 feature selections, 90 original feature ablations, 10 estimator families and 28 calibration policies. The receiving audit covers each of 187 source registry entries. The new NBA studies produced 36 family-committee scorecards and 54 native-strike/score-tail scorecards. Independent recounts reproduced 26,693 held policy decisions on overlapping games across both studies.

The weekly bracket ensemble scored 192/338 observed spreads against Kalshi’s 184/338. Strict agreement changed one observed native total and scored 194/338 against 193/338. Neither study displaced the full-archive retrospective leaders. Each has zero newly issued prospective grades. All three 70% goals and a proven-best predictive model remain open. Four historical subscription forecast matrices and seven feature lineages still lack clock-valid NBA inputs. [All 90 new scorecards, elections and missing games](family-committee/README.md) · [Disposition of each registered finding](family-committee/register-187-audit.csv)

## Private release fingerprints

| Artifact | SHA-256 |
|---|---|
| Owner executable · 274,285,690 bytes | `5a3a64d6818434a2d3aa76052d7820648016af0c34ef288f869303bd52383ff4` |
| Release launcher · 1,724 bytes | `f7b6d3aedd5217c1c40f0295fadfacb3d1d9f9d93cf245008e0f8cf5caa2b280` |
| Qualification receipt | `f1a04bcc19bd57c70587b2c0cb5c306d8ed2dcefbd69f385042909ee016416e7` |
| Stable installed shell entry | `575f990e8e49d36d8eaf98bbadcdc0b0994781a66ce3c1f26750b55a7c5e6831` |
