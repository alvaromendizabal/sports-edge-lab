# Launch the verified NBA V15 owner

Run this in your SageMaker terminal from any directory. The command downloads the published launcher, checks its exact bytes, and uses your project's AWS role to verify and install the owner. It prints the selected version and research coverage before starting your main run.

```bash
curl -fsSL --retry 2 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/e61c6513469b6a595447c9c2e81f45f9a740a4ce/docs/nba/v15/2026-12-07/launch-support/launch-newest-verified.py' -o /tmp/nba-v15-launch.py &&
printf '%s  %s\n' 8f65b959a8c8105655d6346097139903cbddd512a404879a596e396edb99c2ff /tmp/nba-v15-launch.py | sha256sum --check --strict - &&
/opt/conda/bin/python -I /tmp/nba-v15-launch.py
```

The preferred executable is `5f0af512d68f`, which integrates the registered research through entry 132. The launcher reads the SageMaker qualification evidence, verifies the cold and warm 340-game returns, verifies the interruption and fresh-process recovery, then records the prepared certificate. If the job has not written a passing receipt, it can start the already qualified `1f6d34aa7f61` release covering entry 131. A damaged artifact or denied S3 read produces a specific error. Repeating the same command reuses verified installed files. Both versions finish available work and exit.

**Qualification verified from this session.** The `1f6d34aa7f61` release passed cold and warm 340-game runs and interruption recovery, with 274 checked files per completed return. For `5f0af512d68f` we verified the installed program, restored a damaged launcher, tested malformed provider responses, and observed the interruption checkpoint after four of seven fixtures. Independent tests of the exact executable reproduced the new receiver scores through a cold start, warm start and damaged-cache recovery. This session's AWS connection expired before the final remote receipt could be read. The launcher verifies that receipt directly with the SageMaker role. The release-selection code passed 13 tests, including a receipt that arrived during the check. [Verified release and timings](2026-12-07/qualified-1f6d34aa7f61.md) · [Per-finding NBA research coverage](2026-12-07/weekly-experts-0530/register-001-132.csv)

The prior production run completed all 30 steps and verified 270 return files. Its 339 unit updates produced zero resource heartbeats because each counter update reset the timer. The replacement emits a heartbeat every 10 seconds during active work and shows stage, step, completed units, total units and remaining work. Invalid subscription responses are recorded at the affected market or event while healthy records in the batch remain usable. An interrupted run saves and verifies its progress journal.

## Progress during the run

| Stage | Steps shown in the console |
|---|---|
| 1/5 · Recover owner and issue pregame picks | 1 Release · 2 Recovery · 3 Owner state · 4 Schedule · 5 Pregame prices · 6 Board |
| 2/5 · Build fixture ledgers | 1 Cutoff books · 2 Original issues · 3 Fixture ledgers · 4 All listed strikes · 5 Provider snapshots |
| 3/5 · Reprice forecasts and validate sides | 1 Declarations · 2 Exact prices and grades · 3 Checkpoints · 4 Provider prices and grades |
| 4/5 · Validate historical research | 1 Donor catalog · 2 Registered challengers · 3 Model and feature review · 4 Pairs and family votes · 5 Neighboring strikes · 6 Team scoring policies · 7 FBS score policies · 8 Archived ensembles and weekly settings · 9 Earlier-season selections · 10 New receiving studies · 11 Scorecards and picks |
| 5/5 · Publish and verify | 1 Source archive · 2 Return files · 3 Durable manifest · 4 GitHub publication |

[Latest picks and issue times](owner-runs/current-board.md) · [Completed fixtures and missing quotes](2026-12-07/validation-0417/completed-fixtures.csv) · [Matched model accuracy](README.md) · [New historical validations](2026-12-07/weekly-experts-0530/fbs-132-results.md)
