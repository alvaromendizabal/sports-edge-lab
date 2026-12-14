# Multicore execution, visible progress and delivery

**[Kalshi coverage first](kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Research scheduling

Reserve early work for distinct untested algorithms and the new injury inputs. Schedule bounded repeatable folds within the existing grant. Reuse only matching verified results. Commit each successful checkpoint before moving on, release idle resources and distinguish unfinished coverage from algorithm failure. Preserve editorial assets on every deployment. These requirements never enlarge a spending, access or launch authorization.

Use the [shared live supervisor](../../runtime/execution/README.md) or a proven equivalent. The [activation guide](../../runtime/execution/ACTIVATION_AND_SCOPE.md) describes the existing outer process. The [V18 reference](reference/README.md) supplies a compact display and an offline concurrency check.

## Shared storage on every invocation

Follow [V57 storage and recovery](storage.md). Review the latest whole-home inventory and current filesystem measurements. Declare the active dependencies and peak staging budget before work begins. Use authenticated recall for eligible archived dependencies before treating a file as missing. Prove the reader supports restoration before releasing an eligible local replica. Keep unresolved, protected and active dependencies in place. On closure supply a manifest of eligible outputs and a separate list of protected paths to the shared coordinator. Keep the 1 TB free-space goal and all existing storage and launch guards.

Use the [standard folders](storage.md#one-project-layout) under `~/Janus/<sport>/` for new work. Inventory legacy locations, deduplicate verified material and retain existing bindings until every reader and lock is safe. Queue fully closed eligible generations by verified closure time, oldest first, then by greater recoverable physical space. Preserve an authenticated, equally fast local path for every feature generation and every reader. Follow the [local feature checks](storage.md#local-feature-access) for compressed partitioned Parquet, exact fidelity, reader and fit parity, cold and warm throughput and any needed memory-mapped arrays. Reconcile [trial coverage](frontier.md#feature-search-coverage) before and after storage changes. If a local dependency fails, retain the candidate, flag the blockage and repair it before claiming complete evaluation.

After cleanup and headroom checks, [refresh the feature catalog](storage.md#incremental-feature-refresh) before V18 research. Append new rows only to a verified base with exact overlap and unchanged causal definitions. Isolate corrections and time-specific branches. Recheck bit widths, compression, speed and round-trip fidelity before promotion. Freeze each run’s immutable catalog and dependency identities. Resume against that snapshot even if the current selection advances. Treat verified reuse and data refresh separately from training.

## Plan and admit work

- Honor `--cores N|auto`, `--max-workers N`, `--max-compute-cost-usd 200` and the existing 24-hour ceiling. Aim for at least four genuinely busy workers when useful work and the grant permit. Apply the [shared admission rules](#workers-cost-and-launch) before expanding. Honor lower explicit limits, affinity, CPU quota, measured RAM per process, disk reserve, I/O saturation, concurrent leases and the number of eligible tasks. Count native BLAS, OpenMP and estimator threads. Set them to one for process-parallel fits unless a measured, bounded allocation replaces it. A claimed pool size is not measured parallelism.
- Use processes for independent CPU work and bounded asynchronous or thread pools for network reads. Parallelize across partitions, fixtures, venues, horizons, reprice jobs, model families, chronological folds with frozen inputs, calibration, grading, plots, page builds and verification. Serialize only causal prerequisites, per-key locks and atomic pointer changes. Deduplicate before submission. Isolate issue and publication capacity from long fits.
- Check useful occupancy over three minutes. If sufficient ready, safe CPU work exists and occupancy stays below 75%, inspect queue imbalance, nested threads, unnecessary serialization, stale locks and pressure. Repartition and report the correction. Do not consume cores just to improve a utilization number. Admit independent work while a task waits. Release leases on success, cancellation and error.
- One shared allocation serves concurrent NCAA processes. Namespace registries, tasks, costs and pointers by division. A combined service uses one budget and separate progress lines. Never let a stalled division delay the other board. Do not start a second overlapping owner.
- Project incremental compute cost and remaining time before admission, with checkpoint and upload reserves. Report elapsed, estimate, budget remaining and provider credits separately. Obey the earliest applicable ceiling. Never start unapproved paid infrastructure or silently extend a quota. Check each actual write filesystem, forecast peak usage and preserve the applicable storage floor. Never delete scientific history for space.

## Workers, cost and launch

These rules apply to **NFL, FBS, NBA, NCAAM and NCAAW**. They govern the total allocation on a host. An NCAA service running both divisions shares one worker grant, one time interval and one guard. Keep each division’s task counts and checkpoints separate.

### Admission and changes in capacity

Prefer the 48-vCPU `ml.c7i.12xlarge`. Obtain explicit approval before starting or resizing paid infrastructure. Verify the active application, instance type, region and current SageMaker Studio JupyterLab rate before each paid invocation, including a restart. The verified rate for this instance in Oregon on December 14, 2026 was **$2.57/hour**. A previous quote cannot authorize a new invocation. If verification fails, display “rate pending” and hold paid admission. If the host or rate exceeds the approved scope, hold admission and explain the change.

- **Qualified solo use.** A qualified runner with all 48 vCPUs available, verified exclusive capacity and an explicit coordinator grant may keep up to **47 workers** busy. Reserve one vCPU for coordination. Count every native worker thread against the grant. Verify compatibility with existing physical CPU locks, aliases and shared leases before enabling the larger allocation.
- **Shared use.** Under contention, an unconfirmed grant or a smaller allocation, share **42 or fewer** worker slots across projects. Subtract occupied and reserved slots and waiting foreground capacity once. Respect the lowest of the remaining grant, explicit limits, measured CPU, RAM, safe I/O, storage headroom and useful queued work. Zero is valid when blocked.
- **Adapt during work.** Sample unused CPU outside the grant and check pressure before expanding. Drain to a safe boundary, release leases and request a fresh grant. If a peer or foreground request appears, stop assigning extra work and return excess slots at the first safe boundary. Preserve completed checkpoints and other owners’ jobs. Report why the grant changed. A previous lease never proves current exclusivity.

### Estimated compute and the safety guard

Start the monotonic timer on entry, before authentication, imports, recovery or lease waits. On every startup, progress, heartbeat, retry, wait, upload, readback and completion event, show **estimated compute for this invocation** first. Until verified, show “rate pending”. On verification, include all elapsed time from entry. Compute the estimate as `elapsed_seconds × verified_hourly_usd / 3600`. Count shared wall time once. Neither worker count, CPU seconds, individual tasks, cached work nor old reservations enter this calculation. Round only for display.

Keep the **$200 safety guard** separate on each line. Preserve the existing reservation ledger across interruptions. Apply its conservative rates, baseline, earlier attempts, open reservations, proposed work and closing allowance, each exactly once. Check the projection before a grant, throughout work and before transfer. Stop at the earliest applicable guard threshold or deadline and protect checkpoint and closeout reserves. Report any used or remaining guard amount as budget information. Never label it as AWS spend or add it to the invocation estimate.

Start a new timer and recheck pricing for each cold, warm or resumed invocation. Keep the original start time within an invocation across worker changes, checkpoint reuse and uploads. Record UTC start and completion, elapsed seconds, pricing evidence, estimated compute and guard values separately in the private event log and closing receipt. Include a final timestamp and estimate **after** the last archive readback. If the archive contains an earlier summary, retain it and append the final timing record beside the signed receipt. Combine estimates only for verified, nonoverlapping intervals priced at their own rates. The estimate excludes app uptime outside this invocation, storage, transfers and provider credits. Billing records determine the final charge. Never interrupt a running job to change its display.

At $2.57/hour, ten minutes should show `Estimated compute $0.43 at $2.57/h · Elapsed 00:10:00 · Safety guard $200` with one worker or 47. Half an hour costs an estimated $1.285 before rounding. Test a warm replay, an interrupted run with prior holds, a missing rate and a guard breach using the [offline checks](reference/test_progress.py). The [reference helpers](reference/progress.py) consume verified inputs. The launcher still authenticates pricing, maintains the durable ledger and grants leases.

### Launch authority

The owner launches production by default. Only a current, explicit request for this specific production run delegates the launch. Verify the installed and uploaded bytes, scope, approval and locks. Check for an active or completed copy and use the guarded command at most once. If already running, identify the existing terminal and progress log. If already complete, verify its return. Report the live terminal and run ID for a delegated launch. Launch approval expires with that run. Do not install monitors, schedule follow-up launches or create background polling jobs.

## NFL worker and launch rules

The [shared rules](#workers-cost-and-launch) apply in full to NFL. The original NFL R248 executable retained its 42-worker ceiling. Only its requalified build and later individually qualified releases can request the larger solo grant. Preserve the [NFL owner guide](nfl/owner.md) and prior ledger when resuming.

## Progress visible in the launching terminal

Start before authentication, imports and recovery. Flush startup, progress changes, failures and **10–15 second** heartbeats throughout idle fits, locks, quiet children, network waits, upload and readback. Use an independent parent, unbuffered children and live forwarding of both output streams. A terminal may redraw its bar. Pipes, files and notebooks must receive newline-delimited text. Keep tracebacks intact and color optional.

```text
Estimated compute $0.43 at $2.57/h · Elapsed 00:10:00 · Safety guard $200
13:42:10 PT  NFL  03/08 Reprice  02/04 Totals  [███████████████·····] 36/48
             24 new + 12 reused   0 failed   0 deferred   8 running   4 queued
             8/12 active   12 left   1.5 rows/s   ETA 8 s   checkpoint 36
```

The example is illustrative. Bind every event to run, owner, producer, sequence, unit, stage/substage/study number, total and monotonic elapsed. During discovery show observed counts and the open enumeration. Version denominator corrections. Successful = new + reused. Runnable remaining = queued + running. Total = successful + failed + deferred + runnable remaining. Show attempts separately. Include requested, admitted and active workers, PIDs, CPU seconds and utilization, RAM, I/O pressure, hit rates, source credits, S3 counts and latency, lock waits, rate and ETA or a concrete wait reason. Measure and flag any gap over 15 seconds.

Maintain per-invocation append-only `LIVE_EXECUTION.log` and `LIVE_EXECUTION.jsonl`, an atomic current progress file and a closing receipt. Include the last durable unit, failed child code, suppressed duplicate work, elapsed per stage and exact resume action. Verify a silent and failing child through the real guarded launcher. Observe pipe output and durable growth before exit, with a restart and a held lock.

## Durable results and owner handoff

1. Read indexed Parquet/Arrow and verified content-addressed caches first. Batch S3 inventory and deduplicate requests. Avoid one HEAD per historical file. Bind task hashes to inputs, source clocks, fold, code, runtime, model and contract. Use owner-tagged leases, atomic checkpoints, bounded retries and immutable recovery receipts. Never execute an unverified archive or restore incompatible serialized estimators.
2. Build the actual sport executable privately. Qualify the installed package through its normal entry point on the existing owner environment from a different working directory. Run bounded cold, warm and interrupted/resumed checks with isolated qualification pointers. Test corrupt and missing copies, guard mismatch, retrieval recovery, no-write paths, resource rejection, partial failures, changed schedules and real publication readback. Test only the authorized division in production. Test all supported launcher modes in isolated qualification when changing shared code.
3. Verify the installed executable, launcher and authorized durable private copy by independently reading back bytes and SHA-256. Store immutable return parts no larger than 512 MiB, verify each part and reconstructed manifest, then conditionally advance the correct pointer. Keep production, partial, qualification and publication namespaces separate. Retain the latest good release on failure.
4. Hand back the verified dashboard, GitHub commit and downloadable edition, release identity, scope, previous production identity, evidence, launch limits and **one copy-ready SHA-256-guarded command** using the uploaded bytes. Do not present a template or old V16 command as V18. If qualification fails, repair its failing path, finish independent work, name the remaining dependency and withhold an unsafe launch claim. Follow [launch authority](#launch-authority). Exit without scheduling a future wait.

[Acceptance tests](acceptance.md) · [Every-release publication](dashboard.md)
