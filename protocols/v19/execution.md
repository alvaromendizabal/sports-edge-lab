# Multicore execution, visible progress and delivery

Follow [target construction](target-construction.md) and the [source matrix](venue-models.md). Select Polymarket US candidates exclusively on Kalshi 2025–26 and test them on Polymarket US 2026–27 only. Use each other venue’s own prices in both phases. Keep historical leaders, validation choices and verified forward results separate.

**[Kalshi coverage first](kalshi.md).** Recover winner, spread and total pairs for every game at all nine cutoffs. Freeze source manifests for training, validation and testing before fitting. Publish gaps by season, venue, market and cutoff. Refresh the audit before selection. Test evidence never drives model choice.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) alongside sport features in training and inference. Reprice each supported question. Test the effects of movement, freshness and interactions in chronological folds. Preserve unsupported questions in the coverage report.

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

## Reuse before spending

Read the last verified receipt and check existing work first. Use cached source manifests, fitted states and results when their hashes and information clocks match. For a status request read one current checkpoint. For a refresh process only changed fixtures, new finals, corrections, stale inputs and changed prices. Batch missing data once across matching requests. Do not repeat paid downloads, launch another study, poll continuously or create a monitor to answer a comparison. Keep progress in the terminal and summarize only changes in chat.

During authorized research rebuild changed dependencies and run registered new challenges. Verify the remaining provider allowance and the separate compute guard first. Report new credits, reused data and elapsed compute separately. Preserve gaps when fresh data is unavailable. A previous launch, rate or allowance never transfers to a new run.

## Research scheduling

Reconcile the official schedule and archive prices before admitting fits. Expand each fixture to 108 rows across the four venues, winner, spread and total at T−2d, T−1d, T−2h, T−1h, T−45m, T−30m, T−15m, T−10m and T−5m. Pin the exact or latest eligible earlier observation, schedule revision, timing policy, settlement, actual evidence clocks and exclusions. Confirm the owner’s gap decision. Isolate later comparisons and display-only evidence. Any approved timing shift gets a separate decision at its true time.

Refresh changed features once. Assign training, validation and test inputs through the source matrix. Use expanding 2022–24 folds with prior out-of-fold predictions. Reuse only verified results with matching inputs, transforms, code and target definitions. Rebuild changed training fits and their affected calibration, stacking and voting steps under new identities. Keep prior locks and checkpoints intact. Audit changed prices before selection, freeze all choices before joining test results and never refit afterwards.

Reserve early work for distinct untested algorithms, new sport features and injury inputs. Schedule bounded repeatable folds within the existing grant. Commit each successful checkpoint before moving on, release idle resources and distinguish unfinished coverage from algorithm failure. Preserve editorial assets on every deployment. These requirements never enlarge a spending, access or launch authorization.

Use the [shared live supervisor](../../runtime/execution/README.md) or a proven equivalent. The [activation guide](../../runtime/execution/ACTIVATION_AND_SCOPE.md) describes the existing outer process. The [V19 reference](reference/README.md) supplies a compact display and an offline concurrency check.

## Shared storage on every invocation

Follow [V57 storage and recovery](storage.md). Review the latest whole-home inventory and current filesystem measurements. Declare the active dependencies and peak staging budget before work begins. Use authenticated recall for eligible archived dependencies before treating a file as missing. Prove the reader supports restoration before releasing an eligible local replica. Keep unresolved, protected and active dependencies in place. On closure supply a manifest of eligible outputs and a separate list of protected paths to the shared coordinator. Keep the 1 TB free-space goal and all existing storage and launch guards.

Use the [standard folders](storage.md#one-project-layout) under `~/Janus/<sport>/` for new work. Inventory legacy locations, deduplicate verified material and retain existing bindings until every reader and lock is safe. Queue fully closed eligible generations by verified closure time, oldest first, then by greater recoverable physical space. Preserve an authenticated, equally fast local path for every feature generation and every reader. Follow the [local feature checks](storage.md#local-feature-access) for compressed partitioned Parquet, exact fidelity, reader and fit parity, cold and warm throughput and any needed memory-mapped arrays. Reconcile [trial coverage](frontier.md#feature-search-coverage) before and after storage changes. If a local dependency fails, retain the candidate, flag the blockage and repair it before claiming complete evaluation.

After cleanup and headroom checks, [refresh the feature catalog](storage.md#incremental-feature-refresh) before V19 research. Append new rows only to a verified base with exact overlap and unchanged causal definitions. Isolate corrections and time-specific branches. Recheck bit widths, compression, speed and round-trip fidelity before promotion. Freeze each run’s immutable catalog and dependency identities. Resume against that snapshot even if the current selection advances. Treat verified reuse and data refresh separately from training.

## Plan and admit work

- Honor `--cores N|auto` and `--max-workers N`. Use `--max-compute-cost-usd 200` as the default safety guard. Respect the existing 24-hour ceiling. Apply each owner’s current limits separately. Keep any expressly authorized exception confined to its project and scope. Aim for at least four genuinely busy workers when useful work and the grant permit. Apply the [shared admission rules](#workers-cost-and-launch) before expanding. Honor lower explicit limits, affinity, CPU quota, measured RAM per process, disk reserve, I/O saturation, concurrent leases and the number of eligible tasks. Count native BLAS, OpenMP and estimator threads. Set them to one for process-parallel fits unless a measured, bounded allocation replaces it. A claimed pool size is not measured parallelism.
- Use processes for independent CPU work and bounded asynchronous or thread pools for network reads. Parallelize across partitions, fixtures, venues, horizons, reprice jobs, model families, chronological folds with frozen inputs, calibration, grading, plots, page builds and verification. Serialize only causal prerequisites, per-key locks and atomic pointer changes. Deduplicate before submission. Isolate issue and publication capacity from long fits.
- Check useful occupancy over three minutes. If sufficient ready, safe CPU work exists and occupancy stays below 75%, inspect queue imbalance, nested threads, unnecessary serialization, stale locks and pressure. Repartition and report the correction. Do not consume cores just to improve a utilization number. Admit independent work while a task waits. Release leases on success, cancellation and error.
- One shared allocation serves concurrent NCAA processes. Namespace registries, tasks, costs and pointers by division. A combined service uses one budget and separate progress lines. Never let a stalled division delay the other board. Do not start a second overlapping owner.
- Project incremental compute cost and remaining time before admission, with checkpoint and upload reserves. Report elapsed, estimate, budget remaining and provider credits separately. Obey the earliest applicable ceiling. Never start unapproved paid infrastructure or silently extend a quota. Check each actual write filesystem, forecast peak usage and preserve the applicable storage floor. Never delete scientific history for space.

## Workers, cost and launch

These rules apply to **NFL, FBS, NBA, NCAAM and NCAAW**. They govern the total allocation on a host. An NCAA service running both divisions shares one worker grant, one time interval and one guard. Keep each division’s task counts and checkpoints separate.

### Admission and changes in capacity

Obtain explicit approval before starting or resizing paid infrastructure. Verify the active application, instance type, region, CPU affinity, cgroup quota and current SageMaker Studio JupyterLab rate before each paid invocation, including a restart. Use the current [execution policy](contracts/policy.json) and the owner’s approved host. The following Oregon (`us-west-2`) rates are examples. A previous quote cannot authorize a new invocation. If verification fails, show “rate pending” and pause paid admission. If the host or rate exceeds the approved scope, explain the change before proceeding.

| JupyterLab instance | vCPUs | Maximum solo workers with one thread each | Example USD per hour |
| --- | ---: | ---: | ---: |
| `ml.c7i.12xlarge` | 48 | 47 | $2.570 |
| `ml.c7i.16xlarge` | 64 | 63 | $3.427 |
| `ml.c7i.24xlarge` | 96 | 95 | $5.141 |
| `ml.c7i.48xlarge` | 192 | 191 | $10.282 |

- **Qualified solo use.** Require a qualified runner, matching host and full quota, verified exclusive capacity, no waiting peers and a current coordinator grant. Reserve one vCPU for the supervisor. Limit total worker threads to the smallest of the table ceiling, effective CPU access and the available grant. Divide by native threads per worker and round down. Then apply the lower project, request, ready-work, memory, storage and I/O limits. Verify compatibility with existing physical CPU locks, aliases and shared leases.
- **Shared use.** Under contention, partial quota or unconfirmed exclusivity, share **42 or fewer** worker threads across all projects on the host. Subtract occupied and reserved slots and waiting foreground capacity once from the shared ceiling. Take the smaller of that remainder and this job’s available grant. Apply the same thread and resource checks. Zero is valid when blocked. No grant means no admission.
- **Adapt during work.** Sample unused CPU outside the grant and check pressure before expanding. Drain to a safe boundary, release leases and request a fresh grant. If a peer or foreground request appears, stop assigning extra work and return excess slots at the first safe boundary. Preserve completed checkpoints and other owners’ jobs. Report why the grant changed. A previous lease never proves current exclusivity.

Benchmark a representative mix of fast fits, high-memory fits and archive reads through the installed runner. Increase concurrency in steps while observing completed fits per second, memory peaks, I/O pressure, checkpoint latency and heartbeat gaps. Choose the fastest stable allocation within the grant. Measure speedup against the same work, cache state and stage mix on the prior host. Report end-to-end time separately from parallel fit time. A vCPU ratio alone cannot predict either.

### Estimated compute and the safety guard

Start the monotonic timer on entry, before authentication, imports, recovery or lease waits. On every startup, progress, heartbeat, retry, wait, upload, readback and completion event, show **estimated compute for this invocation** first. Until verified, show “rate pending”. On verification, include all elapsed time from entry. Compute the estimate as `elapsed_seconds × verified_hourly_usd / 3600`. Count shared wall time once. Neither worker count, CPU seconds, individual tasks, cached work nor old reservations enter this calculation. Round only for display.

Keep each project’s **safety guard** (default $200) separate on each line. Preserve the existing reservation ledger across interruptions. Record any explicit override with its scope and expiry, and retain earlier reservations. Apply the ledger’s conservative rates, baseline, earlier attempts, open reservations, proposed work and closing allowance, each exactly once. Check the projection before a grant, throughout work and before transfer. Stop at the earliest applicable guard threshold or deadline and protect checkpoint and closeout reserves. Report any used or remaining guard amount as budget information. Never label it as AWS spend or add it to the invocation estimate.

Start a new timer and recheck pricing for each cold, warm or resumed invocation. Keep the original start time within an invocation across worker changes, checkpoint reuse and uploads. Record UTC start and completion, elapsed seconds, pricing evidence, estimated compute and guard values separately in the private event log and closing receipt. Include a final timestamp and estimate **after** the last archive readback. If the archive contains an earlier summary, retain it and append the final timing record beside the signed receipt. Combine estimates only for verified, nonoverlapping intervals priced at their own rates. The estimate excludes app uptime outside this invocation, storage, transfers and provider credits. Billing records determine the final charge. Never interrupt a running job to change its display.

At $10.282/hour, the estimate is $1.71 for ten minutes and $10.28 for one hour at either one or 191 single-thread workers. At $2.57/hour the ten-minute estimate is $0.43 at one or 47. Test a warm replay, an interrupted run with prior holds, a missing rate and a guard breach using the [offline checks](reference/test_progress.py). The [reference helpers](reference/progress.py) consume verified inputs and demonstrate the default guard. The launcher still authenticates pricing, maintains the durable ledger and grants leases.

### Launch authority

The owner launches production by default. Only a current, explicit request for this specific production run delegates the launch. Verify the installed and uploaded bytes, scope, approval and locks. Check for an active or completed copy and use the guarded command at most once. If already running, identify the existing terminal and progress log. If already complete, verify its return. Report the live terminal and run ID for a delegated launch. Launch approval expires with that run. Do not install monitors, schedule follow-up launches or create background polling jobs.

## NFL worker and launch rules

For NFL prefer `ml.c7i.16xlarge` with **64 vCPUs** and a reference rate of **$3.427/hour**. A qualified exclusive run can use **63 single-thread workers plus one supervisor**. Check the $200 invocation and $800 cumulative guards including prior reservations, plus any tighter approval. Run two fresh qualification checks before a delegated main. Stop on storage pressure and verify recovery before admission. Recheck the instance, current rate, leases, effective capacity, worker and storage limits, progress forwarding and warm recovery after any resize. Keep the original NFL R248 executable’s 42-worker ceiling. Preserve R258, all checkpoint identities, the [NFL owner guide](nfl/owner.md) and the prior ledger when resuming. Each other project retains its own host approval and guard.

Refresh schedules, official finals, quotes, features and the site at each authorized run or requested update. Regrade up to 100 eligible frozen candidates per venue, market and cutoff on identical targets. Show the five historical leaders apart from the frozen validation lineup and verified forward records. Keep unattended updates off.

## Progress visible in the launching terminal

Start before authentication, imports and recovery. Flush startup, progress changes, failures and **10–15 second** heartbeats throughout idle fits, locks, quiet children, network waits, upload and readback. Use an independent parent, unbuffered children and live forwarding of both output streams. A terminal may redraw its bar. Pipes, files and notebooks must receive newline-delimited text. Keep tracebacks intact and color optional.

```text
Estimated compute $0.57 at $3.427/h · Elapsed 00:10:00 · Safety guard $200
13:42:10 PT  NFL  03/08 Reprice  02/04 Totals  [███████████████·····] 36/48
             24 new + 12 reused   0 failed   0 deferred   8 running   4 queued
             8/12 active   12 left   1.5 rows/s   ETA 8 s   checkpoint 36
```

The example is illustrative. Bind every event to run, owner, producer, sequence, unit, stage/substage/study number, total and monotonic elapsed. During discovery show observed counts and the open enumeration. Version denominator corrections. Successful = new + reused. Runnable remaining = queued + running. Total = successful + failed + deferred + runnable remaining. Show attempts separately. Include requested, admitted and active workers, PIDs, CPU seconds and utilization, RAM, I/O pressure, hit rates, source credits, S3 counts and latency, lock waits, rate and ETA or a concrete wait reason. Measure and flag any gap over 15 seconds.

Every 10–15 seconds identify the current winner, spread and total leaders or give the specific stage still awaiting scores. Include venue, source, season, cutoff, model identity, feature groups, correct over all finals, graded coverage and matched control. Keep an earlier release’s reference records clearly separate from current results. Show all official finals as the headline denominator, with matched comparisons underneath. Only begin reporting test results once selection is sealed.

Maintain per-invocation append-only `LIVE_EXECUTION.log` and `LIVE_EXECUTION.jsonl`, an atomic current progress file and a closing receipt. Include the last durable unit, failed child code, suppressed duplicate work, elapsed per stage and exact resume action. Verify a silent and failing child through the real guarded launcher. Observe pipe output and durable growth before exit, with a restart and a held lock.

## Durable results and owner handoff

1. Read indexed Parquet/Arrow and verified content-addressed caches first. Batch S3 inventory and deduplicate requests. Avoid one HEAD per historical file. Bind task hashes to inputs, source clocks, fold, code, runtime, model and contract. Use owner-tagged leases, atomic checkpoints, bounded retries and immutable recovery receipts. Never execute an unverified archive or restore incompatible serialized estimators.
2. Build the actual sport executable privately. Qualify the installed package through its normal entry point on the existing owner environment from a different working directory. Run bounded cold, warm and interrupted/resumed checks with isolated qualification pointers. Test corrupt and missing copies, guard mismatch, retrieval recovery, no-write paths, resource rejection, partial failures, changed schedules and real publication readback. Test only the authorized division in production. Test all supported launcher modes in isolated qualification when changing shared code.
3. Verify the installed executable, launcher and authorized durable private copy by independently reading back bytes and SHA-256. Store immutable return parts no larger than 512 MiB, verify each part and reconstructed manifest, then conditionally advance the correct pointer. Keep production, partial, qualification and publication namespaces separate. Retain the latest good release on failure.
4. Hand back the verified dashboard, GitHub commit and downloadable edition, release identity, scope, previous production identity, evidence, launch limits and **one copy-ready SHA-256-guarded command** using the uploaded bytes. Do not present a template or old V16 command as V19. If qualification fails, repair its failing path, finish independent work, name the remaining dependency and withhold an unsafe launch claim. Follow [launch authority](#launch-authority). Exit without scheduling a future wait.

[Acceptance tests](acceptance.md) · [Every-release publication](dashboard.md)
