# Launch the shared NCAA V15 owner

Run this command from any directory in the NCAA SageMaker Space. The installed launcher verifies the executable, starts both divisions and exits after processing available work.

```bash
bash ~/sports-edge-lab/projects/ncaa_basketball/releases/v15_t15_maximin/RUN_CURRENT_V15.sh
```

The qualified executable is 2,194,540 bytes. Its SHA-256 is `7be0eb8f0ca8ee2aa9ececd3a371e9ec8ea467f0273e4f21dae673b64b9e2af0`. Add `--verify-only` to verify the installed release. The launcher can recover missing or damaged launcher and executable files from the project release store.

The previous owner completed its work but lost older priced picks when a provider refresh returned empty. This release recovers issued picks from the signed checkpoint and the most recent published eight-day ledger, checks the fixture, price and clocks, and labels retained prices as last known. A newer executable quote takes precedence. An identical side, contract, quote and payout keep the earliest recorded side-issue clock. The forecast issue time identifies the score model update. The daily pages show the date, time and timezone for both the quote and issue.

All seven SageMaker qualification scenarios passed. The combined full-size qualification restored the latest authenticated production checkpoints and replayed 1,945 men's and 799 women's provider work items with zero new paid requests. Those checkpoints cover 2,014 and 1,963 completed games. The separate launcher checks exercised missing files, tampered files and an unrelated working directory. The owner launches the next main run. [Release and qualification evidence](release.json)

| Stage | Work reported by each division |
|---|---|
| 1/8 | Check release identity, locks, worker limits and compute budget |
| 2/8 | Restore signed return members, source files and completed tasks |
| 3/8 | Recover saved forecasts, fitted models and original issue times |
| 4/8 | Reconcile official fixtures, score clocks and authenticated schedule witnesses |
| 5/8 | 5.1 replay cached receipts, 5.2 refresh the current Kalshi menu, 5.3 publish original issue clocks, 5.4 recover historical alternatives |
| 6/8 | Validate forecasts and challengers against Kalshi on matched games and contracts |
| 7/8 | Finalize scores, back up sources, verify the immutable return and deliver public files to GitHub |
| 8/8 | Verify the owner pointer and reconstruct return contents in qualification |

Each heartbeat shows the stage and substage, processed/total, remaining, new and reused items, failures, deferrals, active workers and ETA. The combined job shares 42 workers and a ceiling of 24 hours and $200. Successful delivery links each signed edition to its daily boards, season ledger and scorecard. [Men’s latest completed owner return](ncaam/latest-owner.md) · [Women’s latest completed owner return](ncaaw/latest-owner.md)

The accompanying 34-recipe comparison combines alternate-line probabilities, archived model votes and Kalshi fallback policies. Its 544 scorecards and per-game decisions are retrospective validation. The live forecast still uses its previously issued policy and clocks. The research supplement preserves the frozen registration, code, matched controls, missing inputs and outcomes for independent replay. [Alternate-line and model-vote study](../research/2026-12-07-alternate-lines/) · [Paired validation and matched controls](paired-validation-dec07/README.md) · [Best-observed comparisons](best-observed.md)
