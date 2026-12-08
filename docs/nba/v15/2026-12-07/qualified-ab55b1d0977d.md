# Qualified NBA V15 owner release

Executable `ab55b1d0977d4d1d70f6df7d807487833fb1ed596778c2ed66db8c7b4f13c9ab` is installed in the NBA SageMaker Space and archived in the owner’s S3 release prefix. The owner launches production.

~~~bash
cd /home/sagemaker-user/sports-edge-lab-work/nba/tools/v15 && \
printf '%s  %s\n' d34d95cebfe83d91a626f47bfaddc647202f927453bcde8e195198388f338a8d RUN_NBA_V15_ab55b1d0977d.sh | sha256sum --check --strict - && \
./RUN_NBA_V15_ab55b1d0977d.sh
~~~

| On-Space qualification | Steps complete | Return files verified | Elapsed seconds |
|---|---:|---:|---:|
| Clean start, 337 finals | 30/30 | 265/265 | 207 |
| Cache restart, 337 finals | 30/30 | 265/265 | 78 |
| Recovery after a forced interruption, seven fixtures | 30/30 | 265/265 | 116 |

Qualification certificate SHA-256 `8f723d1ea1fc9d353513ef3f9ea3bc6fae4488408611564b91ffb0fb231e418b`. Verified production predecessor `3b077227c4c372bc48f8c025add7d7a10e6019fea53e2d56460b97c2eb2930ab`.

## Held 2026–27 results

The cutoff was 15 minutes before each official start. All 337 finals had a winner contract and an observed spread and total. Each row compares the highest same-season tested recipe against the shorter-payout side on identical graded contracts. The season leaderboard influenced recipe selection.

| Market and line evidence | Best tested | Accuracy | Matched Kalshi | Additional correct for 70% |
|---|---:|---:|---:|---:|
| Winner | 231/337 | 68.5% | 224/337 | 5 |
| Spread · proven best | 153/259 | 59.1% | 148/259 | 29 |
| Spread · best observed | 195/337 | 57.9% | 183/337 | 41 |
| Total · proven best | 74/126 | 58.7% | 72/126 | 15 |
| Total · best observed | 201/337 | 59.6% | 193/337 | 35 |

The prespecified equal-year winner selection used 68 matched winner contracts in 2024–25 and 1,060 in 2025–26. It picked the market side and scored 224/337 on the held season. The 2024–25 line sample has zero matched spreads and totals for the two-year selection. One-season nominees and current-season leaders have separate scorecards.

## Issue and settlement records

The earlier run reused the Miami–Indiana order book after the game had settled. This version holds the pregame target and prices fixed, checks terminal resolution against the official score, then grades the original side on its contract. All three latest published Miami picks lost. The quarter-hour rule and the latest-pregame issue have separate denominators. A changed line receives its own timing status.

With 337 NBA finals, the provider reported 10,379 paired spreads and 9,090 paired totals, including alternates. All 337 selected spread and total pairs were independently recomputed by maximizing their lower gross payout. The source snapshot preceded the deadline by 4m23s to 4m24s. Exact native evidence establishes the market-wide maximum on 259 spreads and 126 totals.

The terminal lists five stages and 30 steps, names each activity and reports completed, total and remaining units. An interruption identifies the active stage, step, activity, verified checkpoint and journal. A successful exit verifies the journal in S3.

[Current eight-day slate with issue and quote times](upcoming.md) · [All completed games and quote gaps](validation-0246/README.md) · [Historically frozen and current-season receiving tests](validation-0246/)
