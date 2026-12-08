# NBA V15 owner release · December 8, 2026

The R5 owner recovered all **338 matched exact T−15 grades** for winners, spreads and totals across 340 NBA finals. A fresh qualification of R4 had graded 333 in each market. R5 restored three missing settlements and two fixtures’ paired asks and settlements. All five restored spread grades matched the original native contracts.

## Qualification

The full qualification run on the existing NBA SageMaker Space finished **5/5 stages and 30/30 steps** in 245.4 seconds. The release recovered 968 original forecast declarations, recorded 604 progress events, and verified the SHA-256 of all 309 returned files assembled from 273 distinct parts. The owner ran in qualification mode.

A warm preparation reused **340/340** fixture tasks and **5/5** research checkpoints. It finished 30/30 steps in 145.6 seconds and recorded 368 progress events. In the interruption test, four workers committed 4/7 fixtures before the process stopped. A fresh process resumed and completed all 340 fixtures, recording 605 events.

| Restored matchup | Evidence recovered |
|---|---|
| Los Angeles Clippers at Minnesota Timberwolves | Native settlement |
| Los Angeles Lakers at Oklahoma City Thunder | Native settlement |
| Sacramento Kings at Denver Nuggets | Native settlement |
| Miami Heat at Indiana Pacers | Exact paired offers and native settlement |
| Charlotte Hornets at Toronto Raptors | Exact paired offers and native settlement |

The owner recovers the verified production source in an empty qualification directory and reconciles it with later eligible evidence. A change in participants, start or score triggers a new check. Conflicting cutoff prices or terminal results leave the affected selection or grade unresolved. Isolated tests verified all five recovered grades on cold and warm starts, interrupted restart, concurrent launch protection and rejection of a corrupt executable.

Progress reports the stage, substage, completed and remaining units, active workers and elapsed time. Three startup checks cover NBA storage, the return-store connection and the compute rate. The owner publishes available picks and validation, saves the return and exits. [Owner launch instructions](../launch.md)

## Validation on identical games and contracts

The strongest retrospective results below were selected after the 2026–27 outcomes had been examined. The final column gives the additional correct calls needed for 70% at each existing denominator. Market-wide certification establishes whether the selected contract maximized the smaller payout across the whole menu. The comparative accuracy of a predictive model still requires prospective evidence.

| Native exact T−15 population | Best model correct / graded | Accuracy | Matched Kalshi correct / graded | Additional correct for 70% |
|---|---:|---:|---:|---:|
| Winner with exact priced control | 233/338 | 68.9% | 225/338 | 4 |
| Spread, best observed contract | 195/338 | 57.7% | 184/338 | 42 |
| Total, best observed contract | 202/338 | 59.8% | 193/338 | 35 |
| Spread, market-wide best proven | 155/259 | 59.8% | 148/259 | 27 |
| Total, market-wide best proven | 74/126 | 58.7% | 72/126 | 15 |

Brooklyn at Chicago and Golden State at New Orleans lacked the exact paired prices needed for matched three-market validation. The 775 historical subscription responses cover 214 cutoff times. The latest provider snapshots all preceded their requested T−15 cutoffs. Among positive-size pairs, the best retrospective winner model scored 232/337 against Kalshi’s 225/337, spreads 196/340 against 183/340, and totals 203/340 against 194/340. The spread and total selectors maximize the smaller gross payout, break ties by the larger payout and then the canonical ticker, and apply no floor or cap. [Matched scorecards and source timing](owner-scorecard.md) · [Every completed fixture and its gap](common-games/fixture-coverage.csv)

## Scope of cross-project validation

The donor review covered **185 registry entries**. For the preseason portfolio, the NBA replay reconstructed 310,455 setting-and-panel combinations from earlier seasons. It locked the choices before scoring the 2026–27 games, then reproduced 25 held-season scorecards and 7,286 policy decisions. The full 2025–26 selection scored 227/338 winners, 184/338 observed spreads and 179/338 observed totals. The same-contract Kalshi counts were 225/338, 184/338 and 193/338. The NCAA nearest-strike component and its half-market blend also reproduced all 2,122 NBA decisions in eight existing scorecards. [Preseason portfolio and scope](prior-portfolio/README.md) · [Recount through registry entry 185](native-bracket-185/README.md)

Four provider-specific earlier forecast and contract matrices remain unavailable. NCAA’s mixed-clock test needs official score-publication times, and its full committee needs the corresponding archived ballots. The NFL committee uses drive-profile and forecast-agreement inputs. These configurations still lack a complete matching NBA replay. The preseason portfolio and latest bracket recount have **0 independently graded prospective issues**. The held-season comparisons do not establish a proven-best model. [Published donor dispositions](prior-portfolio/reviewed-donors.csv) · [Common-game model and control comparison](common-games/README.md)

## Release verification

| Private handoff artifact | Bytes | SHA-256 |
|---|---:|---|
| Full owner | 274,212,910 | `6edf1cd85ecacba25eb26dedd3d9b496d064e8bde16b2f3bf8630663bc0dcbfb` |
| Launcher | 1,721 | `15723ff098b2e7f5081143e85f9ef2ec8640b65728395dba9d325060c39f1a57` |

The consolidated private qualification receipt has SHA-256 `903fd9fa3b8b41eac3521043baba7600af218c27d99a64472642bd2677c3aa98`. The launcher verifies the complete owner before starting it on the Space.

The 9:04 a.m. Pacific issue covered 43 fixtures. Its six current picks used 9:04:15 quotes and were issued at 9:04:22. The board retained 18 earlier winner picks with their original clocks and identifies the missing inputs for 105 market slots. The season file gives every fixture three market rows and identifies historical provider, current provider and observed venue listings separately. [Immutable 9:04 board and prices](../owner-runs/20261208T170412.517532Z-3976a5/pregame/upcoming.md) · [All 3,693 fixture–market rows](season-markets-0904.csv.gz)
