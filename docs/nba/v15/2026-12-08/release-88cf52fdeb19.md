# NBA owner R11 qualification

R11 publishes a stable SHA-256 manifest for the season dashboard, all weekly fixtures and the three market scorecards. At exit it verifies the final journal in S3 and publishes a compact public copy with measured progress for every step. A later edition and a completed journal retain their place when an older writer retries.

## Actual owner run that preceded this release

The first December 8 journal entry is at 12:22:35 p.m. Pacific. The owner assigned the run ID at 12:22:38 p.m. and recorded its final journal entry at 12:26:56 p.m. It completed 5/5 stages and 30/30 steps in 261.209 seconds, verified 378 files from 343 content-addressed parts and read back 165 public GitHub files. The final journal counted zero failures. The previous dashboard lacked a stable season feed. [Production scorecard](../owner-runs/20261208T202238.547884Z-3163cf/README.md) · [All 30 measured steps and nested studies](../owner-runs/20261208T202238.547884Z-3163cf/terminal/progress.json) · [All 201 activities, counts and first/last update times](../owner-runs/20261208T202238.547884Z-3163cf/terminal/activities.csv)

| Stage | Completed steps | Recorded step time |
|---|---:|---:|
| Recover the owner and issue pregame picks | 6/6 | 24.656 s |
| Build exact and provider-observed fixture ledgers | 5/5 | 28.962 s |
| Reprice saved forecasts and validate sides | 4/4 | 34.468 s |
| Validate saved research and cross-project strategies | 11/11 | 118.146 s |
| Archive, publish and verify the return | 4/4 | 54.728 s |

## R11 on the physical NBA SageMaker Space

The normal qualification entry point ran against the newest verified production checkpoint. The clock was fixed for the historical exercise. Private source captures and score laws stayed in owner storage. The terminal reports the work completed, total, remaining, active stage, numbered step, study, measured elapsed times and verified prior reference times.

| Qualification | Completed or checkpointed | Overall steps | Elapsed |
|---|---:|---:|---:|
| Cold full season | 340/340 | 30/30 | 277.848 s |
| Interrupted after checkpoint | 44/340 | 6/30 | 34.657 s |
| Resumed full season | 340/340 | 30/30 | 249.658 s |
| Warm full season | 340/340 | 30/30 | 94.890 s |
| Bounded seven-game run | 7/7 | 30/30 | 183.991 s |

Cold qualification reconstructed and checked 382 private return files from 347 distinct S3 parts. The resume reused 340 or more previously completed fixture tasks. The warm invocation reused 340 fixture tasks. The research stage completed 17/17 registered studies in step 4.10. Its last study produced 30 new full-season scorecards and 10,200 matched decisions across the three markets. No prior base models were refitted in that study. The leaders within R11’s register through entry 213 are 235/340 winners, 196/340 spreads and 204/340 totals, against 226/340, 185/340 and 195/340 for Kalshi. The later through-220 review adds 39 scorecards and 13,260 individual decisions. A separate historical test with Kalshi settlement timestamps scored 237/340 winners. R11 updates the production scorecard and feed from its frozen register through 213. The dashboard retains the later historical comparison on matching contracts and links its dated report. Each later study can be reviewed directly after an owner launch. [Through-220 scorecards](../research/2026-12-08-fbs-return/register-220-scorecards.csv) · [Later historical score tests](../research/2026-12-08-fbs-return/projection-performance.md) · [Decisions with source times](../research/2026-12-08-fbs-return/score-source-decisions.csv)

The production lock remained available during qualification. The launcher rejected a corrupted test copy. Wall-time, cost and competing-owner guards passed. Two dated subscription captures verified refresh and retention across 18 contract cases. Three isolated Git round-trips verified the packaged publisher's monotonic season pointer, idempotent retry and final file readback. The two installed launch shortcuts also passed SHA checks from separate working directories. The next main execution belongs to the owner.

| Artifact | SHA-256 |
|---|---|
| Owner executable | `88cf52fdeb19f1bb0875863bf16eae3ca1a02b72bf866c5bc608b94434dd658e` |
| Guarded launcher | `56a56a905e5a0f72f5a32db926a89a144e8ad148b59a70cb307f73cf62495259` |
| SHA-256 qualification receipt | `5bc70f06be04fb03b2be354d5e5d608041667ca2c2a55e121835a0afe30bc47e` |
| Private immutable launch shell | `269d88efb3586e0faa9aa6a95320a332d8161d0de7da55514cd8ac2747438bd0` |
| Recovered production manifest | `223284f8e0de3139d0e85429c3e390b0b4ddb3008b5d4a297964c5ff7f7468b6` |

[Launch the verified owner](../launch.md) · [Season dashboard manifest](../owner-runs/current-season.json) · [Current pregame board](../owner-runs/current-board.md)
