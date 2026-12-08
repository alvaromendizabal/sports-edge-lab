# Launch the shared NCAA V15 owner

Run this command from any directory in the NCAA SageMaker Space. The installed launcher verifies the executable, starts both divisions and exits after processing available work.

```bash
bash ~/sports-edge-lab/projects/ncaa_basketball/releases/v15_t15_maximin/RUN_CURRENT_V15.sh
```

The qualified executable is 2,136,481 bytes. Its SHA-256 is `dcab038cfa16486a705c1395c9da27ddd9903a7b2a59145d0bc8107d6542b03f`. To check the installed release without starting a main run, add `--verify-only`. The separate pinned download launcher can restore the executable on a fresh project Space using the project’s private release store.

All seven SageMaker scenarios passed, including cold and warm combined starts, interruption, resume, men only, women only and a production-sized combined replay. A separate read-only restore used the latest signed production checkpoints and verified 89,914 source files for men and 66,147 for women. Counts were 6,087 men’s and 5,786 women’s fixtures, including 2,014 and 1,962 completed games. The owner controls the next main launch. [Release and qualification evidence](release.json)

| Stage | Work reported by each division |
|---|---|
| 1/8 | Check release identity, locks, worker limits and compute budget |
| 2/8 | Restore signed return members, source files and completed tasks |
| 3/8 | Recover saved forecasts, fitted models and original issue times |
| 4/8 | Reconcile official fixtures, score clocks and authenticated schedule witnesses |
| 5/8 | Replay cached menus, refresh current picks and recover eligible historical alternate lines |
| 6/8 | Validate forecasts and challengers against Kalshi on matched games and contracts |
| 7/8 | Finalize scores, back up sources, verify the immutable return and deliver public files to GitHub |
| 8/8 | Verify the owner pointer and reconstruct return contents in qualification |

Each heartbeat shows the stage and substage, processed/total, remaining, new and reused items, failures, deferrals, active workers and ETA. The combined job shares 42 workers and a ceiling of 24 hours and $200. Successful delivery links each signed edition to its daily boards, season ledger and scorecard. [Men’s latest completed owner return](ncaam/latest-owner.md) · [Women’s latest completed owner return](ncaaw/latest-owner.md)

The accompanying 34-recipe comparison combines alternate-line probabilities, archived model votes and Kalshi fallback policies. Its 544 scorecards and per-game decisions are retrospective validation. The live forecast still uses its previously issued policy and clocks. The research supplement preserves the frozen registration, code, matched controls, missing inputs and outcomes for independent replay. [Alternate-line and model-vote study](../research/2026-12-07-alternate-lines/) · [Paired validation and matched controls](paired-validation-dec07/README.md) · [Best-observed comparisons](best-observed.md)
