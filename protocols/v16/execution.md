# Live execution and owner release

Start the terminal logger before package authentication or recovery. Print a short startup line immediately. Print each stage transition and flush a heartbeat every **10–15 seconds**, including during slow startup, quiet fits, locks, network waits, packaging and final readback. The person watching the original launch terminal should see what is running, how much is done, how much is left and why a rate has changed.

## One format across owners

Use the existing shared supervisor or the owner’s integrated equivalent. Preserve the NBA’s named, numbered stages and nested study counts and the NFL’s startup, stall and failure reporting. The work plan determines the totals. This plain-text example uses illustrative contract counts.

```text
14:23:10 PT   NBA   Stage 3/6 · Validate saved forecasts   Step 2/4 · Reprice totals
              44/94 contracts done   50 left   16 new + 28 reused   0 failed
              12 workers active / 16 admitted   38 queued   1.8 contracts/s   ETA 28s
```

Use aligned fields and a compact progress bar where width permits. In a pipe, notebook or saved log, emit newline-delimited, flushed updates in plain text. Make color optional, and keep tracebacks legible. Bind every event to its invocation, producer and sequence. Maintain append-only `LIVE_EXECUTION.log` and `LIVE_EXECUTION.jsonl` and an atomic current-progress file. A dashboard can consume the same events. A new invocation receives a new log and identifies the checkpoint it resumed.

| At each stage or heartbeat | What the numbers mean |
| --- | --- |
| Stage, substage, study and work unit | Show index/total at each applicable level, current operation, elapsed time, completed/total and remaining. Discover and seal denominators early. During discovery show actual discovered work and what is still being enumerated. Version any total revision with its cause. |
| Disjoint task states | Count new success, reused success, terminal failure, dependency-deferred, queued and running against the same task set. Successful done = new + reused. Remaining runnable = queued + running. Show terminal failures and deferred separately when reconciling the total. Log retry attempts separately from task completions. |
| Actual activity | Show requested/admitted/active workers, queue depth, fit PIDs/CPU seconds, CPU utilization, RAM and I/O pressure, cache hits, source and S3 operations/latency, lock waits, throughput and ETA. Give the concrete reason if rate or ETA is unavailable. Keep reservations, completed fits and files verified in their own units. |
| Interruption and close | Show the failing step and original exit status, last successful unit, checkpoint, retry disposition and other work continuing. Finish with each stage’s elapsed time, counts, unresolved dependencies, publication and return verification. Surface a measured heartbeat gap above fifteen seconds. |

Use unbuffered output end to end, including the child and outer launcher (`python -u` or equivalent). Stream stdout and stderr while the child lives. A caller that captures output until exit fails qualification. Exercise the normal production launch chain with stdout attached to a pipe and a child held open. An independent observer must receive the first progress line and continuing heartbeats **before the child exits**. Verify terminal and durable streams grow while a silent or stalled child is alive, counters advance on real work, interval evidence survives restart, and a child error propagates through the outer command. [Shared supervisor and live tests](../../runtime/execution/README.md) · [NBA terminal example](../../docs/nba/v15/2026-12-08/progress-ee09e90cf965.md) · NFL startup and failure example (unavailable public artifact; original target: `../../tracks/nfl/current/research/v15-owner-20261209-qualified-owner-ce0eba3a2a7d/README.md`)

## Parallel work and durable progress

- Honor `--cores N|auto`, `--max-workers N` and `--max-compute-cost-usd 200`. Aim for **4–42 workers** on useful parallel work, with 42 as the hard ceiling. Honor smaller explicit limits, CPU affinity, shared leases, memory headroom, I/O pressure, ready tasks and the existing wall-time ceiling of 24 hours. Set bounded native BLAS/OpenMP/estimator thread counts so nested pools stay inside the admitted budget.
- Parallelize independent requests, authenticated cache reads, repricing, fits, folds, grades and board builds with bounded, resource-appropriate pools. Avoid duplicate API calls, repeated per-object S3 HEAD requests and redundant fits. Use indexed Arrow/Parquet and immutable, hashed objects. For shared NCAA, both divisions draw from one worker and cost budget, with separate ledgers and progress lines. Retain the existing three-minute 75% useful-occupancy check when sufficient runnable work and resources exist. Report and address sustained underuse or throttling.
- Checkpoint atomic, fingerprinted tasks as they finish. Resume only verified outputs matching the current inputs, code, terms and clocks. Use per-task locks with owner identity and bounded retries. Repair recoverable failures, respect source backoff and move on to independent work during waits. Record the exact missing dependency, scope, last attempt and retry condition for genuinely unavailable work. Publish a verified partial when useful work on other rows has finished.

## Deliver the executable the owner can actually run

1. Build the actual sport `.pyz` and its SHA-256-guarded launcher. Include the execution code, dependencies or verified resolver, target edition and readable run manifest in the private handoff. Exercise the normal entry point from an arbitrary working directory on the existing owner Space. Check compatible launch options, a bad digest, a missing or damaged local file, budget limits, a held lock and a failure before ordinary initialization.
2. Run bounded cold, warm and interrupted/resumed qualifications through that entry point with isolated qualification pointers. Verify reuse, real terminal visibility and stage accounting. On a fixed clock, exercise a future game, a game inside fifteen minutes, an in-progress game, a final with exact evidence, an earlier-only final, a missing market and a changed schedule. Test equality, closest earlier, later-only and missing evidence at 45, 30 and five minutes. Reuse eligible older books with their actual age. Compare two model ballots that disagree and verify display selection preserves both issue receipts. Inspect the public export for private recipe fields. A future deadline must allow a clean exit. Exercise the shared and single-division routes for a changed shared NCAA owner.
3. **Upload the executable for the owner.** Install it in the agreed owner Space, keep a durable private copy in the established S3 release location, and independently read back size and SHA-256. Verify the guarded launcher and its recovery path against those same bytes. Save immutable return parts of at most 512 MiB, validate each hash and the reconstructed manifest, and advance only the correct pointer after readback. Keep newer partial work discoverable.
4. Return the verified release identity, readback and qualification receipts, last completed production identity, dashboard URL, and **one copy-ready SHA-256-guarded command** that starts from the owner’s terminal with the authorized limits. Qualification and production have distinct receipts. If a release check fails, repair and repeat the failed path, publish independent available results, and name any unresolved delivery dependency. The owner alone launches the next main run. Save and exit without scheduling a wait for a game, quote or settlement.

[Runnable terminal check and cutoff code](reference/README.md)
