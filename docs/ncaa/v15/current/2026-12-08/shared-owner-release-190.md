# Shared NCAA basketball owner release · December 8, 2026

The release completed all seven SageMaker qualification runs at 10:24:37 AM Pacific. The two divisions produced twelve recorded returns. At 10:25:59 AM Pacific, the shared execution environment and encrypted object store agreed on the release and guarded launcher. The next production run remains with the owner.

| Verification | Result |
| --- | --- |
| Executable SHA-256 | `acddceed6d6ac71baa0b65825459e6915c8e4f6fd8108aa61a697052019bedb0` |
| Executable size | 10,746,518 bytes |
| Launcher SHA-256 | `e460c31b24bfdd7e5e0127243e155b7ccf1ed383ef26646d3881cca11479f01d` |
| Canonical qualification receipt SHA-256 | `9e264d0a4f8e497cae43fb6d311ba977dbae030ec1affca7b08db8825cd9d9c1` |
| Package integrity | 296 checked members, 39 passing tests |
| Readiness | Empty-directory verification, launcher readiness, authenticated object-store receipt and shared pointer readback passed |
| Production-checkpoint replay | Men 2,152/2,152 provider tasks and women 859/859 |

### Recorded qualification cases

| Case | Division returns |
| --- | ---: |
| Combined cold start | 2 |
| Combined warm start | 2 |
| Interrupted run | 2 |
| Combined resume | 2 |
| Men only | 1 |
| Women only | 1 |
| Combined production-checkpoint replay | 2 |

The interrupted case returned a resumable checkpoint for each division. Both final replay queues completed with zero failed and zero remaining tasks. Running `bash RUN_NCAA.sh --scorecard` verifies the saved return and displays the men’s and women’s winner, spread and total results. Running `bash RUN_NCAA.sh --check-ready` verifies the guarded launch before the next run.

### Progress in the main run

Each division reports eight numbered stages. The shared display shows completed division stages out of sixteen, returns out of two, the current substage and the actual number of items processed out of its total. It also shows how many remain, were newly acquired, came from cache, failed or were deferred. The owner retains a detailed log while the terminal shows a readable progress summary.

| Stage | Task |
| ---: | --- |
| 1 | Check release and shared limits |
| 2 | Restore verified returns and source caches |
| 3 | Recover signed forecasts and policies |
| 4 | Refresh fixtures and original score issues |
| 5 | Refresh pregame prices and recover historical menus |
| 6 | Reprice saved forecasts and validate challengers |
| 7 | Save decisions, coverage and boards |
| 8 | Verify durable returns and delivery |

The release contains all 392 checked NCAA date pages and six full-game Kalshi series. Its game index covers 3,559 distinct games and all 9,946 native listings. For winners, spreads and totals, each division has a separate full-season row per game and market. The closest eligible source supplies 5,848 matched decisions from 11,937 fixture/market slots. The eight overlapping source populations have 9,821 matched entries and 22,011 missing inputs after native settlement rules recovered 81 earlier-provider controls. [All six scorecards, exact cutoff and certified results](../../research/2026-12-08-closest-season/README.md) · [All 81 control recoveries and every missing source input](control-recoveries.md) · [Season fixture and listing directory](season-directory/README.md)

The prior release completed the user-launched 10:00 a.m. Pacific production run, with 2,152/2,152 provider tasks for men and 859/859 for women. The later 10:07 pregame issue supplied 114 new positions and retained the original clocks on all 239 priced markets. [Prior release and its original qualification](shared-owner-release-187.md) · [Men’s signed return](../../owner-runs/ncaam/20261208T180059242682Z/publication.json) · [Women’s signed return](../../owner-runs/ncaaw/20261208T180024139294Z/publication.json) · [Latest pregame boards](quotes-1007/README.md)
