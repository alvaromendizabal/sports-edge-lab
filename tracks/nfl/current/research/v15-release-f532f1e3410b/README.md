# Qualified NFL owner release for validation at or before T−15

The owner Space verified the 13,818,667-byte executable in isolated cold and warm runs. Its SHA-256 is `f532f1e3410b2ceac2b14f673aa9e58a6fbc3ff9aff7071cb53be8b61e45ad7c`. Each run completed all seven stages and 31 substages. The production return remained `20261208T005332Z-916ccb40bf` throughout qualification.

## Launch the main run

Run the following command in the owner Space terminal. It verifies the executable before starting production with unbuffered progress, up to 42 workers, a $200 compute guard and a 1,380-minute wall guard. You control the production launch.

```bash
cd /home/sagemaker-user && \
printf '%s  %s\n' f532f1e3410b2ceac2b14f673aa9e58a6fbc3ff9aff7071cb53be8b61e45ad7c NFL_V15_T15_THREE_MARKET_f532f1e3410b.pyz | sha256sum -c - && \
python3 -u NFL_V15_T15_THREE_MARKET_f532f1e3410b.pyz \
  --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380
```

The default terminal format is `pretty`. Append `--log-format json` to the same launch when a tool will read the progress stream. Both modes save named transitions and unit counters in `progress-events.jsonl`, and update `HEARTBEAT.json` in the invocation directory. A verified return records its terminal status and file receipts.

## Native verification

| Native qualification | Science completed / accounted for | Science new / reused | History completed / accounted for | Verified return files | Exit |
|---|---:|---:|---:|---:|---:|
| Cold | 407/407 | 58 / 349 | 217/855 | 3,477 | 0 |
| Warm | 407/407 | 3 / 404 | 217/855 | 3,476 | 0 |

The cold run starts with an isolated cache. The warm run reuses verified checkpoints from that qualification cache. The detailed receipt gives the two run identifiers, checksums and available execution counters. [Qualification receipt](qualification.json)

## Read the progress display

The first line shows the stage number out of seven and the substage number within that stage. The step counter reports completed and remaining substages across all 31. Each named unit counter shows completed, total, percentage and remaining work for its own activity. The machine-readable event includes the next substage, the current elapsed time and concurrent counters. A unit ETA requires an advancing sample for the same task and total over at least five seconds. The terminal heartbeat also reports active workers, model work, historical work, available memory, I/O pressure and estimated compute cost when those measurements are available.


The warm qualification printed these lines.

```text
Historical checkpoint members ━━━━━━━━━━━━━━  4,637/4,637  ·  100%  ·  0 left
› 7/7 Publish  │  5/5 Write and verify return
━━━━━━━━━━━━━━  31/31 steps complete  ·  100.0%  ·  0 left  ·  2026-12-08T01:32:23+00:00
Invocation  1,683/1,683 accounted for  ·  1,011 completed  ·  6 new  ·  1,005 reused  ·  39 evidence gaps  ·  633 deferred  ·  0 failed
Science     407/407 accounted for  ·  407 completed  ·  3 new  ·  404 reused  ·  0 evidence gaps  ·  0 deferred  ·  0 failed
History     855/855 accounted for  ·  217 completed  ·  0 new  ·  217 reused  ·  5 evidence gaps  ·  633 deferred  ·  0 failed
```

| Stage | Substages in execution order |
|---|---|
| 1. Recover | 1. Locate owner and verify launch scope<br>2. Restore verified return and checkpoints<br>3. Verify pinned rulebooks |
| 2. Establish targets | 1. Replay archived native selections<br>2. Verify schedule seed, source and validation inputs<br>3. Refresh official fixture census |
| 3. Issue previews | 1. Reprice original forecasts on matching contracts<br>2. Capture current Kalshi quotes from The Odds API and issue picks |
| 4. Recover evidence | 1. Recover pregame snapshots and paired contracts<br>2. Finish prior-season quote and grading queues<br>3. Refresh fixture status and seal target manifest |
| 5. Grade | 1. Grade observed and certified contracts<br>2. Evaluate preseason EPA<br>3. Reconcile fixture and forward boards<br>4. Verify chronological model and team fits<br>5. Replay compact challenger<br>6. Grade registered transfer<br>7. Grade multiyear forecast |
| 6. Check policies | 1. Grade frozen independent forward picks<br>2. Evaluate saved weekly rules<br>3. Compare saved settings, ablations and cross-sport votes<br>4. Evaluate quarterback error correction<br>5. Evaluate quarterback model<br>6. Evaluate native price curve<br>7. Evaluate registered FBS pool<br>8. Evaluate registered close-game rule |
| 7. Publish | 1. Preserve science and native evidence<br>2. Reconcile three-market results and task counts<br>3. Validate direct family votes and weekly market offsets<br>4. Verify strict validation, fixture census and weekly publication<br>5. Write and verify return |

At completion, the invocation, science and history counters distinguish newly computed work, reused work, missing source evidence, deferred items and failures. The 855 registered historical jobs refer to the 2025 game-market frame. Qualification exercises bounded provider acquisition. The historical study covers 2,286 fixture-market rows from three seasons. The warm qualification reproduced 888 observed grades across 2,286 registered fixture-market rows.

## Historical result and the 70% target

| 2026 market | Registered weekly policy | Same-contract shorter payout | More correct for 70% | Highest observed positive-direction comparison | More correct for that comparison to reach 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 125/191 (65.4%) | 129/191 | 9 | 133/191 | 1 |
| Spread | 94/192 (49.0%) | 99/192 | 41 | 106/192 | 29 |
| Total | 105/192 (54.7%) | 101/192 | 30 | 109/192 | 26 |

The 2025 held-out model used 2024 training. It scored 84/138 winners, 47/95 spreads and 44/80 totals, against 94/138, 46/95 and 42/80 for the same-contract control.

The registered 2026 policy froze each held week using earlier-settled data. The primary uses the latest verified two-sided snapshot at or before kickoff minus 15 minutes. The study has 888 observed grades, including 313 on 209 completed 2025 games and 575 on 192 completed 2026 games. The 2024 archive supplied no eligible pair across 285 games. The 2025 exact-native subset contains 217 grades.

A further search of the 12 winner-only fixtures in 2025 Week 11 returned 91 authenticated HTTP 200 responses covering 168 fixture observations at 54 distinct snapshot times, from 10 minutes to three days before cutoff. It supplied zero additional spread or total quotes for the 11 fixtures still missing in each market. The evidence archive SHA-256 is `2387ceaad7b8c1395e1c2c16a14eb10f8fd92324035a6a90d695fb785a674fe8`.

The separate ten-policy study evaluates direct family votes and weekly market offsets on matched contracts. Its positive-direction leaders above come from retrospective family comparisons. The 45 original forward commitments had no binary settlements in the checked production return.

[Historical validation and clocks for all 762 games](../v15-at-or-before-t15-20261207/README.md) · [Exact-native verification](../v15-at-or-before-t15-20261207/exact-native-verification.csv) · [Ten-policy study and all 50 matched scores](../v15-asof-policy-transfer-20261207/README.md) · [Live NFL game cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [GitHub game cards](../../upcoming-game-cards/README.md) · [Earlier qualified release](../v15-release-ef4acc6b1310/README.md) · [NFL owner master](../../../../../protocols/v15/nfl/owner.md)
