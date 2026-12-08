# Shared Division I owner release

The owner launches both competitions with the following command in the project’s SageMaker Space. The checksum check must succeed before Python starts. Both competitions share the 42-worker, 24-hour and $200 compute ceilings.

```bash
digest=8bca56ba1b7d1c3257c2f41e0221247460a4c7301bbf3dc8048195f4f69dae56
owner_dir=/home/sagemaker-user/sports-edge-lab/projects/ncaa_basketball/releases/v15_t15_maximin
executable="$owner_dir/$digest/ncaa_v15_owner.pyz"
printf '%s  %s\n' "$digest" "$executable" | sha256sum -c - &&
  python "$executable" --owner both --cores auto --max-workers 42 \
    --max-hours 24 --max-compute-cost-usd 200
```

The 2,107,490-byte executable was reproduced from the sealed build inputs and read back on the Space and in the project's private S3 release directory. Its qualification receipt has SHA-256 `e284e97d078cce3be741155478f0edaa1a364428beebe7781d47c6418ad45753`. The build-input ZIP has SHA-256 `b25ce963ce01a47ccb4d06bcba5240159a04d278fc5f3614c8cfd82a414c5903`.

## Following the run

Each league prints progress independently at transitions and on a 12-second heartbeat. Read the stage and step, completed/total, remaining, worker count, reused responses, errors and source/S3 waits. The latest state and the append-only history live in `~/ncaa_v15_progress/<release SHA>/<run timestamp>/<ncaam or ncaaw>/progress.json` and `progress.jsonl`.

| Stage | Work and substages |
|---:|---|
| 1/8 | Load the protocol, limits, price source and locks. |
| 2/8 | Restore the verified owner return and its private source packs. Count and reuse completed tasks. |
| 3/8 | Recover signed fitted models and original forecast issues. |
| 4/8 | Refresh official schedule dates and score clocks. Save the census and new forecast issues. |
| 5/8 | Read current Kalshi markets and alternatives. Replay paid event receipts. Fill eligible historical cutoff and alternate-line gaps. |
| 6/8 | Grade certified and best-observed native contracts, then provider observations. Compare frozen components and signed forecast candidates. |
| 7/8 | Save scorecards, boards, original clocks and evidence receipts. |
| 8/8 | Verify the return pointer and its parts. Qualification also reconstructs the return and validates the recovered grades. |

An actual men’s qualification heartbeat reported stage 5/8, step 2/3, **2,127/2,127 completed, 0 remaining, 2,127 reused, 0 errors**. The women’s worker advances through the same stages independently. The warm shared run issued zero new provider requests.

Qualification exercised the actual combined binary cold and warm, an interrupted run and its resume, and the two single-division modes. Upcoming pregame picks stay at their recorded issue times. A later quote for completed-game validation is stored in its own field. Preparation ended with the existing production pointers preserved and the main run available to the owner.

[Qualification receipt](release.json) · [Both scorecards](README.md)
