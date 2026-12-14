# Multicore execution, visible progress and delivery

Use the [shared live supervisor](../../runtime/execution/README.md) or a proven equivalent. The [activation guide](../../runtime/execution/ACTIVATION_AND_SCOPE.md) describes the existing outer process. The [V17 reference](reference/README.md) supplies a compact display and an offline concurrency check.

## Shared storage on every invocation

Follow [V57 storage and recovery](storage.md). Review the latest whole-home inventory and current filesystem measurements. Declare the active dependencies and peak staging budget before work begins. Use authenticated recall for eligible archived dependencies before treating a file as missing. Prove the reader supports restoration before releasing an eligible local replica. Keep unresolved, protected and active dependencies in place. On closure supply a manifest of eligible outputs and a separate list of protected paths to the shared coordinator. Keep the 1 TB free-space goal and all existing storage and launch guards.

Use the [standard folders](storage.md#one-project-layout) under `~/Janus/<sport>/` for new work. Inventory legacy locations, deduplicate verified material and retain existing bindings until every reader and lock is safe. Queue fully closed eligible generations by verified closure time, oldest first, then by greater recoverable physical space. Preserve an authenticated, equally fast local path for every feature generation and every reader. Follow the [local feature checks](storage.md#local-feature-access) for compressed partitioned Parquet, exact fidelity, reader and fit parity, cold and warm throughput and any needed memory-mapped arrays. Reconcile [trial coverage](frontier.md#feature-search-coverage) before and after storage changes. If a local dependency fails, retain the candidate, flag the blockage and repair it before claiming complete evaluation.

After cleanup and headroom checks, [refresh the feature catalog](storage.md#incremental-feature-refresh) before V17 research. Append new rows only to a verified base with exact overlap and unchanged causal definitions. Isolate corrections and time-specific branches. Recheck bit widths, compression, speed and round-trip fidelity before promotion. Freeze each run’s immutable catalog and dependency identities. Resume against that snapshot even if the current selection advances. Treat verified reuse and data refresh separately from training.

## Plan and admit work

- Honor `--cores N|auto`, `--max-workers N`, `--max-compute-cost-usd 200` and the existing 24-hour ceiling. Aim for 4–42 genuinely busy workers. Never exceed 42 shared worker tokens. Honor lower explicit limits, affinity, CPU quota, measured RAM per process, disk reserve, I/O saturation, concurrent leases and the number of eligible tasks. Count native BLAS, OpenMP and estimator threads. Set them to one for process-parallel fits unless a measured, bounded allocation replaces it. A claimed pool size is not measured parallelism.
- Use processes for independent CPU work and bounded asynchronous or thread pools for network reads. Parallelize across partitions, fixtures, venues, horizons, reprice jobs, model families, chronological folds with frozen inputs, calibration, grading, plots, page builds and verification. Serialize only causal prerequisites, per-key locks and atomic pointer changes. Deduplicate before submission. Isolate issue and publication capacity from long fits.
- Check useful occupancy over three minutes. If sufficient ready, safe CPU work exists and occupancy stays below 75%, inspect queue imbalance, nested threads, unnecessary serialization, stale locks and pressure. Repartition and report the correction. Do not consume cores just to improve a utilization number. Admit independent work while a task waits. Release leases on success, cancellation and error.
- One shared allocation serves concurrent NCAA processes. Namespace registries, tasks, costs and pointers by division. A combined service uses one budget and separate progress lines. Never let a stalled division delay the other board. Do not start a second overlapping owner.
- Project incremental compute cost and remaining time before admission, with checkpoint and upload reserves. Report elapsed, estimate, budget remaining and provider credits separately. Obey the earliest applicable ceiling. Never start unapproved paid infrastructure or silently extend a quota. Check each actual write filesystem, forecast peak usage and preserve the applicable storage floor. Never delete scientific history for space.

## NFL worker and launch rules

This exception applies only to NFL. It supersedes the shared 42-worker limit and the default launch rule below for the circumstances described here. All other projects keep their existing rules.

Prefer a 48-vCPU `ml.c7i.12xlarge`. Treat $2.57 per hour as a planning estimate. Verify the actual SageMaker price for the region and workload before admission and use it for the cost guard. Obtain approval before starting or resizing paid infrastructure.

A runner must qualify for this exception explicitly. The initial R248 build retained its 42-worker limit. The requalified R248 build for `ml.c7i.12xlarge` uses the 47-worker exception. Keep all native locks and resource grants in force. When all 48 vCPUs are available to NFL and the resource coordinator confirms no competing work, reserve one vCPU for coordination and admit up to 47 workers. Keep them supplied from the rolling queue while useful work is ready. Count native threads against capacity. If contention appears, release the extra workers at the first safe task boundary and share the usual 42-worker ceiling across projects. Respect smaller grants, explicit limits, CPU quotas, memory, storage and I/O pressure. If the coordinator cannot grant the exception safely, stay within the shared limit and report the reason. Never interrupt another project to reach a target.

The owner launches production by default. Only a current, explicit request to launch this NFL run delegates that step. Verify the release and check for a running or completed copy before using the guarded command once. Report the terminal and progress. Permission for one run does not carry over to the next.

## Progress visible in the launching terminal

Start before authentication, imports and recovery. Flush startup, progress changes, failures and **10–15 second** heartbeats throughout idle fits, locks, quiet children, network waits, upload and readback. Use an independent parent, unbuffered children and live forwarding of both output streams. A terminal may redraw its bar. Pipes, files and notebooks must receive newline-delimited text. Keep tracebacks intact and color optional.

```text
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
4. Hand back the verified dashboard, GitHub commit and downloadable edition, release identity, scope, previous production identity, evidence, launch limits and **one copy-ready SHA-256-guarded command** using the uploaded bytes. Do not present a template or old V16 command as V17. If qualification fails, repair its failing path, finish independent work, name the remaining dependency and withhold an unsafe launch claim. The owner alone runs production. Exit without scheduling a future wait.

[Acceptance tests](acceptance.md) · [Every-release publication](dashboard.md)
