# Shared NCAA V15 owner release

The installed release passed all seven SageMaker qualification scenarios and 18 function tests. Its executable is 2,133,876 bytes. SHA-256 is `3510439435faaca20ecf91bb4161b1b59d36f9ae723a72f4878046ca9d9c38a1`.

The owner can start this exact release from any directory in the project Space. The shell verifies the Python launcher, which checks the executable bytes before use and can restore a missing or damaged local executable from its verified durable copy.

```bash
bash "$HOME/sports-edge-lab/projects/ncaa_basketball/releases/v15_t15_maximin/3510439435faaca20ecf91bb4161b1b59d36f9ae723a72f4878046ca9d9c38a1/RUN_VERIFIED.sh"
```

The combined owner enforces a shared ceiling of 42 workers, 24 hours and $200. It preserves an existing league’s owner lock and continues with the available division. A cold combined launch, warm combined launch, interrupted and resumed launches, both single-division launches and an isolated production-sized replay all passed. The full-size rehearsal restored 89,801 men’s and 66,128 women’s source members and reused all 2,739 priced acquisition tasks. The genuine owner-run exports were separately published using the repaired repository identity. [Release evidence](release.json) · [Latest production returns](recovery.md).

| Stage | Work shown in the terminal |
|---:|---|
| 1/8 | Check release integrity, locks, shared worker limit and cost budget |
| 2/8 | Restore signed returns and check source-cache members |
| 3/8 | Recover original forecasts and model receipts |
| 4/8 | Reconcile official fixtures, scores and original issues |
| 5/8 | Reprice saved forecasts, publish available pregame prices and recover historical alternate menus |
| 6/8 | Compare matched native and provider grades, saved components, calibrations and challengers |
| 7/8 | Save the independent men’s and women’s boards and coverage |
| 8/8 | Verify immutable returns and delivery |

Each division reports its stage and substage, processed/total, remaining, new, reused, failed, deferred, active workers, queue and ETA on transitions and on a 12-second heartbeat. Deferred work stays in the remaining count. The owner exits when available work finishes without scheduling a future market check.
