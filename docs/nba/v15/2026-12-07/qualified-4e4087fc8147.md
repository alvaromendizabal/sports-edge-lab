# NBA owner release · 4e4087fc8147

Run this in your SageMaker terminal from any directory.

```bash
curl -fsSL --retry 2 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/ddaa8cd6643d84ba8ac57771fe9ea239744ece46/docs/nba/v15/releases/2026-12-07/NBA-V15-4e4087fc8147.pyz' -o /tmp/nba-v15-147.pyz &&
printf '%s  %s\n' 29e5ed92589414d2de588c5e1a82ffba261767b2bc82a83b145da279c1ffd809 /tmp/nba-v15-147.pyz | sha256sum --check --strict - &&
/opt/conda/bin/python -I -u /tmp/nba-v15-147.pyz
```

The launcher verifies the owner already installed in the Space, reconstructs this exact version, and checks all 262,082,079 bytes. If the previous executable is missing, the launcher restores its verified base from the project’s S3 bucket. It writes and reads back the immutable release using the Space role, then starts the ordinary NBA owner. The hard limits are 42 workers, $200, and 24 hours. `--install-only` verifies the local installation and exits. `--publish-only` verifies both private S3 objects and exits. With no flags the owner finishes available work and exits.

## What failed

The earlier `5f0af512d68f` return builder stopped at stage 4, step 11 on a resumed seven-game test. A proven-best total had one graded decision. The score writer emitted `True` in six one-game count rows. The report expected an integer and raised `ValueError: invalid literal for int() with base 10: 'True'`. The new writer emits numeric counts for populations of any size. The reader also recovers previously saved Boolean counts. Invalid numeric strings still raise a specific error. The previous production run at 10:23 p.m. used the preceding release, finished, and returned 274 files. [Production receipt](../owner-runs/20261208T062252.803721Z-ad20bc/receipt.json)

## Historical validation

The normal owner now includes the NBA receiving studies for NFL team residuals, confidence-gated archived model votes, and point-residual priors. Across nine overlapping native and earlier subscription populations, the new tests produced 312,063 scorecards and 90,546,281 held decisions using saved forecasts. Earlier-week calibration and selection are distinct from the settings chosen after comparing the 2026–27 results. The new studies tied the existing observed winner and total highs. The per-game decisions record whether a primary model, another model or the market supplied the side. [All 147 registered findings](transfer-147/register-001-147.csv) · [Matched results, uncertainty and actual decisions](transfer-147/README.md)

## Counts in the terminal

| Stage | Steps shown in the console |
|---|---|
| 1/5 · Recover owner and issue pregame picks | 1 Release · 2 Recovery · 3 Owner state · 4 Schedule · 5 Pregame prices · 6 Board |
| 2/5 · Build fixture ledgers | 1 Cutoff books · 2 Original issues · 3 Fixture ledgers · 4 All listed strikes · 5 Provider snapshots |
| 3/5 · Reprice forecasts and validate sides | 1 Declarations · 2 Exact prices and grades · 3 Checkpoints · 4 Provider prices and grades |
| 4/5 · Validate historical research | 1 Donor catalog · 2 Registered challengers · 3 Model and feature review · 4 Pairs and family votes · 5 Neighboring strikes · 6 Team scoring policies · 7 FBS score policies · 8 Archived ensembles and weekly settings · 9 Earlier-season selections · 10 New receiving studies · 11 Scorecards and picks |
| 5/5 · Publish and verify | 1 Source archive · 2 Return files · 3 Durable manifest · 4 GitHub publication |

Installation displays completed bytes, total bytes and bytes remaining. The owner prints all 30 steps at startup. A three-level number such as `4.10.22` identifies the stage, step and activity. Each activity shows done/total and remaining units. Each step also shows the overall count. Resource updates appear every ten seconds, with measured elapsed time and the estimate from the previous run when available.

## Qualification

| Run | Fixtures | Steps | Verified return files | Elapsed |
|---|---:|---:|---:|---:|
| Cold start | 340/340 | 30/30 | 288/288 | 188.1 s |
| Warm start with a newer saved quote batch | 340/340 | 30/30 | 288/288 | 70.7 s |
| Fresh-process restart after interruption at 4/7 | 7/7 | 30/30 | 288/288 | 105.0 s |

All four aggregate research files matched byte for byte between the full cold and warm runs. The six forward picks advanced their quote and issue clocks. Thirteen independent launcher checks covered installation, recovery, immutable upload and corruption handling. [Machine-readable qualification](release-147/qualification.json) · [Exact T−15 matched results](release-147/matched-scorecard.csv) · [Earlier subscription matched results](release-147/provider-matched-leaders.csv)

The qualification used the normal owner entry point in isolated storage with an S3 test endpoint, an archived official schedule, sealed fixture and settlement evidence, and two authentic subscription batches at different clocks. The original archive represented 340 finals, 1,700 exact target rows and 1,020 earlier subscription game-markets. The separately published 10:23 p.m. board was issued by the owner using the live subscription. This chat’s AWS connection requested reauthentication before a new Space receipt could be read. A user launch records its own private S3 readback under the owner's role.

| File | SHA-256 |
|---|---|
| 145,722-byte GitHub launcher | `29e5ed92589414d2de588c5e1a82ffba261767b2bc82a83b145da279c1ffd809` |
| 262,082,079-byte NBA owner | `4e4087fc8147cd8817d033a9135b21c9bec51287d65b16ca91e6c21514526339` |

[Latest eight-day picks](../owner-runs/current-board.md) · [All 340 finals](../owner-runs/20261208T062252.803721Z-ad20bc/shareable/completed-fixtures.csv) · [Complete exact and earlier quote coverage](validation-0417/README.md)
