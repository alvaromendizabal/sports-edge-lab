# NFL owner release · 19c5b59a9ca4

The owner Space completed **7/7 stages and 32/32 substages** in both cold and warm qualification. The private executable is installed in the owner home directory. The bytes retrieved from the private executable store matched the installed file. The owner subsequently launched production at 6:40 p.m. Pacific on December 7. The resulting checkpoint `20261208T024007Z-49f5001f67` passed all 6,658 returned-file checks. The latest complete-source reconciliation covers 990 graded contracts.

[Open the NFL dashboard](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/) · [Upcoming game cards](../../upcoming-game-cards/README.md) · [Validation and every missing game](../v15-settled-contract-validation-20261207/README.md) · [Archive and cross-sport comparisons](../v15-archive-representatives-20261207/README.md)

## Launch in the owner Space

The one-file Python driver is installed in the owner SageMaker Space. The default command prints the 27 verified scorecards, same-contract controls and 2026 leader counts. With `--run-owner`, the driver verifies the model executable and starts the next main run.

```bash
python3 /home/sagemaker-user/nfl_v15.py --run-owner
```

To check the full executable hash and exit, run `python3 /home/sagemaker-user/nfl_v15.py --check-owner`. The driver itself has SHA-256 `bcc61d4b588ace2a4ac27eba76907b12dae62468d901bae55bc992d74c7a7781`. A fresh read from private storage matched the installed file. The public grade audit also ran from an empty SageMaker directory and reproduced 990 grades. [Public runnable audit](../v15-settled-contract-validation-20261207/accuracy.py) · [Latest challenger validation](../v15-transfer-validation-990-20261207/README.md)

The original shell launcher provides the same protected main entry.
 
```bash
bash /home/sagemaker-user/launch-nfl-v15-19c5b59a9ca4.sh
```

[Download the launcher](launch-owner.sh) · [Executable and launcher SHA-256](SHA256SUMS.txt)

The expanded command is equivalent.

```bash
cd /home/sagemaker-user && \
printf '%s  %s\n' 19c5b59a9ca4daeae0f52ba11c15869b7b918181afa967e832255f59859ca168 NFL_V15_T15_THREE_MARKET_19c5b59a9ca4.pyz | sha256sum -c - && \
python3 -u NFL_V15_T15_THREE_MARKET_19c5b59a9ca4.pyz \
  --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380
```

## Watch progress

[Open the completed warm qualification](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/qualified-progress.html) · [Original terminal view on GitHub](../../upcoming-game-cards/warm-terminal-progress.html) · [All 272 season fixtures](../v15-settled-contract-validation-20261207/season-fixtures-2026.csv)

Open `progress.html` in the active invocation directory in JupyterLab. It shows current and upcoming steps, elapsed time for each completed step, the next substage, work counters, remaining units and a measured ETA once an advancing sample is available. Refresh runs every 12 seconds while the invocation is active. The final view retains all stages and the historical grading coverage. The terminal prints the same named stages and work counters. Use `--log-format json` for a structured stream. Both formats also write `progress-events.jsonl` and `HEARTBEAT.json`.

Each stage has an explicit denominator. Model jobs, source rows and publication files have their own denominators. A source gap records a missing quote, missing side or unverified terms for a particular game and market. A failed execution has a separate status and reason. The saved return includes the stable view `progress-at-publication.html`, captured as publication starts. The live invocation file reaches its final state after the return is verified.

| Stage | Substages | Execution order |
|---|---:|---|
| 1. Recover | 3 | 1. Locate owner and verify launch scope<br>2. Restore verified return and checkpoints<br>3. Verify pinned rulebooks |
| 2. Establish targets | 3 | 1. Replay archived native selections<br>2. Verify schedule seed, source and validation inputs<br>3. Refresh official fixture census |
| 3. Issue previews | 2 | 1. Reprice original forecasts on matching contracts<br>2. Capture current Kalshi quotes from The Odds API and issue picks |
| 4. Recover evidence | 3 | 1. Recover pregame snapshots and paired contracts<br>2. Finish prior-season quote and grading queues<br>3. Refresh fixture status and seal target manifest |
| 5. Grade | 7 | 1. Grade observed and certified contracts<br>2. Evaluate preseason EPA<br>3. Reconcile fixture and forward boards<br>4. Verify chronological model and team fits<br>5. Replay compact challenger<br>6. Grade registered transfer<br>7. Grade multiyear forecast |
| 6. Check policies | 8 | 1. Grade frozen independent forward picks<br>2. Evaluate saved weekly rules<br>3. Compare saved settings, ablations and cross-sport votes<br>4. Evaluate quarterback error correction<br>5. Evaluate quarterback model<br>6. Evaluate native price curve<br>7. Evaluate registered FBS pool<br>8. Evaluate registered close-game rule |
| 7. Publish | 6 | 1. Preserve science and native evidence<br>2. Reconcile three-market results and task counts<br>3. Validate direct family votes and weekly market offsets<br>4. Validate four registered archived-family policies<br>5. Verify strict validation, fixture census and weekly publication<br>6. Write and verify return |

## Qualification and validation

| Run | Owner invocation | Elapsed | Science done/total | New/reused | Files checked |
|---|---|---:|---:|---:|---:|
| Cold | 20261208T021711Z-3a3670c701 | 80s | 408/408 | 62/346 | 3,490 |
| Warm | 20261208T021832Z-2f71bce87a | 47s | 408/408 | 3/405 | 3,490 |

The SHA-256 of the 13,891,512-byte executable is `19c5b59a9ca4daeae0f52ba11c15869b7b918181afa967e832255f59859ca168`. Both qualification passes read back the native return and completed with zero execution failures. The separate complete-season reproduction reused archived quotes and checked 2,286 fixture-markets. The registered 2026 policy grade counts are 125/191 winners, 94/192 spreads and 105/192 totals. The corresponding Kalshi control grades are 129/191, 99/192 and 101/192.

The complete-source replay supplied 41 certified 2025 spreads and 31 certified 2025 totals. The bounded owner verification retained 39 certified spreads and 30 certified totals from its narrower native checkpoint sample. The three differing exact-cutoff rows were the Buffalo–Denver divisional spread and total and the Seattle–New England championship spread. The bounded test had an earlier eligible paid observation for those rows. The complete-season accuracy figures use the complete-source replay.

The 2025 replay recovered 100 additional grades from already purchased Kalshi price pairs by matching finalized contract terms and settlement records. It now includes 413 grades in 231 games. The four remaining conference championship market rows in the recovered group have published contract wording for the wrong playoff round. The 2026 cohort contributed 575 grades, with the Giants–Washington tie kept in the census. The 2024 cohort contributed zero grades across 285 games. [Verification receipt](qualification.json) · [Observed and certified results, all fixture rows and clocks](../v15-settled-contract-validation-20261207/README.md) · [All challenger leaders on observed and certified contracts](../v15-settled-contract-validation-20261207/strict-family-leaders.md) · [Separate-team totals study](../v15-separate-team-totals-20261207/README.md) · [Prior qualified executable](../v15-release-f532f1e3410b/README.md)
