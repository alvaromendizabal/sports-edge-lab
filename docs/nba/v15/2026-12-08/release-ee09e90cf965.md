# NBA V15 R10.1 qualification

R10.1 is the prepared NBA owner release. The executable, launcher and qualification receipt match the hashes in the prepared-release pointer. The release includes the transfer register through finding 208 and reproduces the two tied weekly winner models at 235/340, the spread leader at 196/340 and the total leaders at 204/340. These are retrospective comparisons. [Launch R10.1](../launch.md) · [Full results on all 340 finals](season-results.md)

## SageMaker qualification

The owner used the normal qualification entry point, a separate run directory, the verified production return and authenticated saved provider responses. The following rows are separate executions. Each case recorded its own terminal and journal.

| Case | Exit code | Progress | Fixtures verified | Seconds | Journal events |
|---|---:|---:|---:|---:|---:|
| Cold recovery | 0 | 30/30 | 340/340 | 282.813 | 765 |
| Deliberate interruption | 1 | 6/30 | 44/340 | 34.630 | 82 |
| Resume after interruption | 0 | 30/30 | 340/340 | 249.678 | 728 |
| Warm repeat | 0 | 30/30 | 340/340 | 99.276 | 475 |
| Seven-game subset | 0 | 30/30 | 7/7 | 169.835 | 709 |

The interruption stopped after 44/340 verified fixtures with 296 left to check. The resumed run finished 340/340. Cold, warm and resumed output checksums matched across the recorded research products. The cold run verified 377 returned files and reconstructed 342 S3 parts.

The guard checks rejected an altered executable, kept the newer price when an older batch was replayed, and advanced the issue on a genuine newer price. The wall-time ceiling, compute-cost ceiling and one-owner lock were exercised. The portable shell command passed both verification-only and help checks from the filesystem root. After release promotion, both installed launcher paths verified the same executable with exit code 0. All four owner locks were idle, and the production return still pointed to the saved checkpoint.

## Owner output on the same settled contracts

The executable emitted 1,020 graded rows covering all 340 completed games. Each row names the teams, contract, selected side, result, model grade, Kalshi grade and quote time. An independent comparison verified 12,240 identity, price, pick and grade values against the published game data.

[Three-market owner leaderboard](qualification-ee09e90cf965/season-model-leaders.csv) · [All 1,020 graded owner predictions, compressed CSV](qualification-ee09e90cf965/season-model-graded-games.csv.gz) · [Season report and coverage](season-results.md)

## Release identities

| Artifact | SHA-256 |
|---|---|
| Owner executable (273,981,945 bytes) | `ee09e90cf96532a43f83ba225abf37a76886e28bda8a8297e5b3f84604fdd3bd` |
| Guarded launcher (1,722 bytes) | `3689b085f2ff05bf521bd5711f277a5a51039d3a368b65bb3e5bb33d43e454c4` |
| Private portable launch command | `556cf96320005a80faadff7ac6cb7ab306317270daa36eac24780c0963e9e067` |
| Qualification receipt | `f4dbab41979bd57cb997f7636a15ade19e51a40ab6af0e83315388153e0862ef` |
| Prepared-release pointer readback | `57f013d2ff4ec00cad6b8aef3704da12eb1f1f253583cdde811650141363a4d2` |
| Production checkpoint used | `0420c21a6c43506491b7910dc3d34eacac4f1c0adb961953800890870954ec66` |

[Five stages and all 30 steps](progress-ee09e90cf965.md) · [Available picks with quote and issue times](upcoming.md) · [All official games and matched results](all-games-and-results.csv)
