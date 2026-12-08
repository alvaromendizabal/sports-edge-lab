# Shared NCAA owner launch and stage guide

Run this single command from any directory in the project’s SageMaker Space. The installed launcher checks its own pinned Python launcher, verifies the executable SHA-256, and restores a missing or damaged local executable from its immutable S3 copy before invoking it.

```bash
bash "${HOME}/sports-edge-lab/projects/ncaa_basketball/releases/v15_t15_maximin/RUN_CURRENT_V15.sh"
```

Both divisions run under a combined ceiling of 42 workers, 24 hours and $200 of compute. The qualification Space exposed 16 CPUs and admitted eight worker slots per division. The launcher uses `--cores auto`. For this deployment the executable SHA-256 is `30859e98015f90f7389a2055e91ad9c249ca00c666c9ef7fe857f18c49c1d572` and its size is 2,133,033 bytes. The stable shell SHA-256 is `c8b17201d2bf5fabad91bae745a96c54b3c609541a1ad0694d7eba73cfc055cf`. An operator can pass `--verify-only` to the same launcher for an integrity check.

## What changed

The last production run reached stage 8/8 in both divisions. Its blanket partial-status label conflated missing historical evidence with a finished work queue. The standard Space entry points still named an older release, and the GitHub dashboard showed an older return. The new entry points select this qualified executable, print a separate execution outcome and retain the scientific evidence gaps. A named team with a missing school identifier stays on the census. Six fixture-specific instrument matches restore pregame prices missing from the name-only join. A second repair merges the primary and alternate offers from overlapping provider replies. It ranks the lower payout, the other payout and native ticker in order, independently of which HTTP response arrives last. The two corrected totals retain their original and amended issue clocks. [Amended decisions](pregame-issue-amendments.json) · [Seven selector regression checks](selector-regression.json) · [Completed-season comparison across both provider endpoints](../research/2026-12-07-late/endpoint-audit/README.md).

## Reading progress

| Stage | Work you can follow |
|---:|---|
| 1/8 | Load the protocol, owner locks, price source and shared limits. |
| 2/8 | Check and restore the prior return, source files and immutable packs. |
| 3/8 | Restore fitted models, registered policies and original forecast receipts. |
| 4/8 | Refresh NCAA schedules, reconcile changes, validate the score clocks and issue available score forecasts. |
| 5/8 | Read the current Kalshi market, reuse paid responses, select paired alternatives and finish the historical request queue. |
| 6/8 | Reprice saved forecasts, compare exact and provider results, and verify archive and receiver studies. |
| 7/8 | Save the decisions, coverage, board and per-division execution summary. |
| 8/8 | Verify the durable return, reconstruct the checked evidence during qualification and record publication status. |

The terminal reports each division separately at transitions and on a 12-second heartbeat. It shows stage and substage, completed/total, remaining and estimated time when enough work has completed. Worker, cache, error and wait counters identify where time is going. Current state and history are under `~/ncaa_v15_progress/<executable SHA>/<run timestamp>/<league>/progress.json` and `progress.jsonl`. The full-size qualification counted **1,941/1,941** provider tasks for men and **798/798** for women, with zero failed or pending in both queues. The full-size qualification board reproduced all 110 priced picks across 43 men’s games, including each selected instrument, quote time and offered price.

The two single-division launches, cold and warm combined launches, interruption and resume, and a seventh production-sized cold restore exercised the replacement. The production-sized test read the latest signed production inputs and wrote under its own qualification namespace. The previously launched production checkpoints remain the starting points for the owner. [Release qualification and immutable fingerprints](release.json) · [Previous launch diagnosis](launch-diagnosis.json) · [Latest game-by-game boards](README.md) · [Last verified production returns](recovery.md)

## GitHub delivery

The public results from this preparation are on GitHub. On future launches the Space writes its verified public export to S3 first. With a GitHub identity authorized for the NCAA owner it also publishes under `docs/ncaa/v15/owner-runs/<league>/` and verifies the remote commit. The terminal reports GitHub and S3 delivery individually. [Men’s latest original return](../owner-runs/ncaam/latest/README.md) · [Women’s latest original return](../owner-runs/ncaaw/latest/README.md)
