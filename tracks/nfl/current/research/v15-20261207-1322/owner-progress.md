# Reading the NFL owner run

The terminal identifies the active stage and the operation within that stage. The completion line counts all 29 operations across the seven stages. Separate lines count invocation work, scientific comparisons and historical game-markets. A source gap or deferral stays in its own column so a completed local calculation cannot be mistaken for a newly graded game.

| Counter | What it measures |
|---|---|
| Stage and operation | Position in the owner workflow, such as stage 7 of 7 and operation 4 of 4 |
| Steps complete | Named workflow operations that have finished |
| Invocation | All counted jobs in this execution |
| Science | Registered model or policy comparisons |
| History | Verified native market grades across 285 historical fixtures × three markets |
| New and reused | Work completed during this run and compatible results restored from earlier runs |
| Evidence gaps, deferred, failed | Separate counts for missing evidence, work left for a later invocation, and execution failures |

The terminal includes a timestamp and the remaining step count. Its private JSON-lines journal records the same stage-level transitions for recovery and audit. Future capture or game times are reported as pending deadlines when the run has finished its available work.

The command-line interface accepts `--log-format pretty` for the readable terminal and `--log-format json` for machine-readable output. The owner’s supplied launch command includes the SHA-256 check, worker limit and $200 compute cap.

## Final warm qualification on the owner Space

At 1:38:51 p.m. Pacific on December 7, the final repeated qualification printed the following completed state.

```text
✓ 7/7 Publish  │  4/4 Write and verify return
  29/29 steps complete  ·  0 left
  Invocation  862/1,595 complete  ·  6 new  ·  856 reused  ·  7 evidence gaps  ·  726 deferred  ·  0 failed
  Science     352/352 complete    ·  3 new  ·  349 reused  ·  0 evidence gaps  ·  0 deferred    ·  0 failed
  History     123/855 complete    ·  0 new  ·  123 reused  ·  6 evidence gaps  ·  726 deferred  ·  0 failed
```

All 29 workflow steps finished. Of the 855 registered 2025 fixture-markets, 123 already had verified grades, six had specific evidence gaps and 726 still awaited native source material. The latter comprised 225 winners, 243 spreads and 258 totals. The source had no further eligible work in the bounded invocation, which saved its state and exited with 16 fixtures on the pregame board. The independent production return has its own receipt and task counts.

The verified executable contains 4,841,444 bytes. SHA-256 `23443a99abdcc6dd2bd5706959fc94a2a2b063ca0fd335e2c2b5827f6d11791e`. [Cold/warm qualification and integrity receipt](qualified-release.json)

## Owner launch

On the owner Space, run the following from the directory containing the installed executable. The checksum gates execution. Automatic worker selection is capped at 42 and the compute limit is $200.

```bash
cd /home/sagemaker-user && printf '%s  %s\n' 23443a99abdcc6dd2bd5706959fc94a2a2b063ca0fd335e2c2b5827f6d11791e NFL_V15_T15_THREE_MARKET_23443a99abdc.pyz | sha256sum -c - && python3 NFL_V15_T15_THREE_MARKET_23443a99abdc.pyz --cores auto --max-workers 42 --max-compute-cost-usd 200
```

The cold native qualification took 89.8 seconds and the warm check took 31.9 seconds. Their reconstructed returns contained 2,264 and 2,261 verified members, respectively. Both completed 29/29 steps and 352/352 bounded scientific tasks. The production pointer retained its original identity through both qualification runs.
