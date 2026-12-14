# Storage and recovery for V18

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

This V57 storage policy applies to NFL, FBS, NBA, NCAA Division I men and NCAA Division I women. V18 still defines the scientific work, coverage, outcomes, production launch authority and publication gates. V57 identifies the storage rules. Applying these instructions does not by itself install a cleaner or make an existing reader capable of restoring a file.

For [cross-project research](exchange.md), retain each project’s own immutable trial receipts, manifests, target keys, missingness ledger and ballot versions. Share an approved aggregate and reference. A similar method in another sport does not establish identical data, ownership or permission to release a copy. Protect both sides of every active dependency during cleanup. Keep private object paths and release artifacts out of the public exchange.

## One project layout

Write new project work beneath `~/Janus/`. Use exactly one competition root per owner, named `nfl`, `fbs`, `nba`, `ncaam` or `ncaaw`. Do not create additional research folders at the home root. Keep each competition's data, authorization and scientific identities separate.

| Location under `~/Janus/` | Purpose |
| --- | --- |
| `<sport>/features/current/` | One catalog entry per unique feature pointing to its latest verified generation and local partitions. |
| `<sport>/features/history/` | Immutable revisions, shared partitions, changes and historical indexes. Resolve an as-known view without duplicating an entire table per release. |
| `<sport>/inputs/` | Authorized inputs and immutable source references with their collection and availability clocks. |
| `<sport>/models/` | Versioned fits, transforms and required fast arrays, bound to the exact input snapshot. |
| `<sport>/runs/` | Run records, logs and checkpoints by stable run ID. |
| `<sport>/releases/` | Qualified artifacts and distinct preparation, qualification, production and publication references. |
| `<sport>/reports/` | Private audits, comparisons and handoff records. |
| `<sport>/scratch/` | Bounded, leased, run-specific staging for transient work. |
| `tools/`, `storage/`, `legacy/` | Shared utilities, coordinator records and mappings from former locations, respectively. |

Use stable IDs and a private index to locate artifacts. Save a reference when identical material already exists and custody permits reuse. Keep a single physical copy of each required representation wherever the access and protection checks allow it. Count redundancy by physical allocation. A catalog alias or shared partition must never generate a second savings claim.

For old layouts, map source paths and consumers before migration. Stage, verify and switch one dependency group at a time under the existing coordinator. Keep original paths, permissions, lock identities and launch commands intact while any reader still needs them. Verify installed readers, recovery and rollback before retiring a duplicate path. Do not relocate active work, redirect a lock, merge independent owners or silently widen the cleaner’s approved scope. Report remaining legacy paths and blockers privately.

## What stays local

Use private S3 for the durable archive. Keep the active working set, recovery index, protected evidence and required local dependencies available. Aim for **1,000,000,000,000 bytes available** on the shared home filesystem. Report the measured shortfall even when other workloads are writing. The target is shared across the volume and is never permission to bypass the storage floor, research custody or launch controls.

| Material | Treatment |
| --- | --- |
| Active training, queued inputs, open files, resume state, in-flight uploads and current releases | Pin locally through the last dependent lease. Protect publications, original decisions, evidence, journals, locks, pointers, restore machinery and recovery receipts. |
| Historical and current features, metadata, transforms and reader indexes | Maintain one current entry and immediately usable local views for each prior evidence clock. Apply the stricter feature checks below to any proposed duplicate. |
| Closed runs, superseded release copies, retired checkpoints, completed qualification workspaces, old fits, verified caches and duplicates | Inventory first. Archive eligible immutable outputs by owner and generation. Release a local replica only after all checks below. |
| Unknown ownership, inaccessible paths, ambiguous references, conflict, live database or unresolved links | Hold the affected item or dependency group. Preserve the evidence and reason. Continue with other safe candidates. |

## Measure and prioritize

1. Survey the whole home filesystem read-only, including hidden storage. Stay on that device, avoid symlink traversal and count each inode once. Keep unknown or unapproved locations outside the release scope. Separate logical sizes, allocated blocks, estimated recoverable space and actual free bytes. Flag shared extents, still-open deleted files, mount boundaries, scan omissions and concurrent writes where observable. Never infer physical savings from logical size.
2. Report the largest directories, their owners, allocated bytes, recoverable estimates, existing verified private copies, and held bytes by reason. Explain the gap between the inventory and filesystem usage. Report incomplete scans as partial. Order eligible generations across authorized owners by authenticated final closure time, oldest first. For equal closure times prefer the greater estimated recoverable physical bytes, then use stable owner and generation IDs. Keep dependent files together. Hold unknown or conflicting closure times and any generation with open work. File modification time, upload time and last access do not establish closure.
3. Check actual peak write requirements and reserves on each write volume before staging, restore, training, qualification or publication. Bound scratch growth and use streaming or smaller chunks when possible. If unsafe, defer only the affected work and give its remaining space requirement. Recheck available bytes after each release batch and at owner checkpoints. Stop releasing local copies when the shared target is met. If it cannot be reached, report the gap and the largest remaining holds.
4. Use the shared coordinator. Each project owns only its own outputs. Declare the exact paths, versions, dependency sets, inputs awaiting use and reader/writer leases for the run. A broad project lock may be narrowed only when complete evidence proves an unrelated group is independent and all relevant readers honor the finer lock. Retain broader protection if that proof is missing. Never clear another process's lock, stop research, or start a duplicate cleanup.

## Incremental feature refresh

After the authorized cleanup pass, verify measured headroom and refresh this owner’s catalog before the next V18 research sweep. Preserve urgent capture and issue deadlines independently. Keep work within existing cost, source, timing, access and launch limits.

1. **Identify each feature.** Use a stable ID for competition, entity and row grain, definition and transform, units, source lineage, lookback window, missingness semantics and publication and cutoff rules. Record the schema, version, dependency hashes, row keys, evidence clocks and coverage of each generation. Match by verified meaning and content. A shared name or a newer date alone cannot establish equivalence.
2. **Compare generations.** Read the latest authorized inputs under their real availability clocks. Authenticate prior data and compare complete key sets and canonical typed contents. For a proposed superset require every prior key, value, null, label, timestamp and provenance record to match exactly, with causally equivalent computation. A delta feed must reference a verified immutable base. Verify the assembled view against the base. A duplicate contributes no new rows.
3. **Extend or branch.** Append only genuinely new, unique, eligible rows to a verified base using immutable partitions. Keep revisions, changed overlaps, missing keys and incompatible definitions on separate branches. Preserve earlier as-known states. Investigate gaps and conflicting keys before promoting a branch. A revised input must never change what a historical forecast could see. Register a new identity for changed feature meaning.
4. **Promote one current entry.** Select the latest approved complete generation by verified source coverage and evidence clock. Require unambiguous precedence, lineage, fidelity and throughput checks, then update the local catalog atomically against its recorded predecessor. Retain the prior selection on any conflict. Preserve immutable manifests, generations, original locks, issue receipts and release references in private recovery. Resolve local historical views by decision clock and pinned version. Index only genuinely changed partitions for the next refresh.
5. **Audit and resume.** Privately report distinct features, duplicate representations, rows added, corrections, conflicts, stale inputs, selected generations and source freshness by owner. Record physical savings and the next unresolved dependency. Freeze a catalog snapshot for each research run. Keep missing or blocked updates visible and retain all scientifically eligible trials.

## Local feature access

Keep every historical and current feature generation immediately usable through the shared local data, indexes, dictionaries, availability records, transforms and reader dependencies. Use references, partition sharing and exact historical views instead of full duplicate snapshots. A remote copy or rebuild recipe alone cannot satisfy this requirement. Inventory every reader across training, selection, replay, scoring, qualification and recovery. Test each from its real entry point with remote access and rebuilds disabled. Hold the original if any reader, dependency, clock or compatibility claim is unverified.

1. **Prove equivalence.** Before releasing any redundant feature copy, authenticate both identities and the surviving local location. Require identical feature content, row keys, units, definitions, provenance, source revisions, generation and as-known clocks. Preserve all original identities, including byte hashes and reader bindings. Distinct definitions or vintages remain independent even when their values match. Verify no proposed releases would collectively remove the last working copy. The private archive and custody checks below still apply.
2. **Store reusable tables efficiently.** Use compressed partitioned Parquet for reusable tabular features after qualification. Partition for actual reader filters, such as competition, season, date and immutable feature version. Retain schema and partition metadata, stable keys and ordering, null masks, categorical dictionaries, numeric precision, time zones and original timestamp resolution. Record source, publication, revision and cutoff clocks separately. Select the smallest lossless physical representation that meets measured speed requirements. Test bounded integer widths with explicit range and overflow checks, bit-packed flags and null masks, and dictionary codes where they preserve semantics. Keep exact floating-point and timestamp precision. Reject silent casts, lossy quantization, rounding and incompatible missing values. Recheck all bounds on incremental updates and widen safely before appending out-of-range values. Benchmark codecs, partitioning, row groups and selective reads on actual feature engineering and modeling workloads. Keep indexed memory-mapped arrays and fast materializations wherever a reader needs them.
3. **Qualify side by side.** Build a separate candidate under the write reserve. Verify complete partition membership and exact typed values and metadata against the source, including missing values and timestamp boundaries. For a different encoding, compare exact canonical values independently of the file hashes. Authenticate each physical encoding separately. Run every installed reader, fixed-seed fits, replay and scoring with identical inputs and clocks. Require identical selected rows, transforms, fit inputs and predictions. Measure repeated cold and warm reads and end-to-end fit throughput on the same hardware and workload, including concurrent access. Record timings, throughput, memory and scratch peaks. Require parity for every reader. Keep existing fast paths on regressions or inconclusive results.
4. **Switch safely.** Pin at least one independently verified fast local copy throughout. Switch the verified index atomically under the owner lease, preserve rollback and repeat the offline reader checks before releasing any duplicate. Honor readers that require original paths or bytes. Preserve the [scientific search space](frontier.md#feature-search-coverage) and compare candidate and row identities across the change. Resolve missing access as a storage defect. Keep impacted comparisons pending with their original denominator.

### Retire the larger local original

For all five sports, use the smaller verified Parquet representation as the sole local copy of a replaceable feature once the checks above and the archive checks below pass. Remove the superseded local original under the same coordinator lease after the switch and the final offline readback. Do not keep an extra full local copy for convenience. Preserve the original identity, generation, clocks and verified private rollback path.

- Compare the decoded bits for every member, including the dtype, shape, order, validity masks, signed zeros and NaN payloads. Check row keys, labels, schema and provenance separately. If a consumer authenticates the source file, reconstruct its entire original byte stream from the replacement and verify its original SHA-256.
- Count all required Parquet parts, indexes and sidecars. Require a smaller local allocation and a positive marginal saving after accounting for shared blocks and other live references. Release eligible originals oldest closed generation first within the shared storage target.
- If an active reader still requires the original path, the exact file or its memory mapping, identify that reader and the remaining test. Switch and verify the reader before retiring the original. If the alternative is larger or fails verification, keep the working input and discard only unreferenced temporary output created by this conversion.
- In the terminal, report inspected, already Parquet, newly encoded, reused, bitwise verified, switched, originals removed and held separately. Show the hold reasons, actual free space and net change. Conversion alone releases no original bytes.

## Archive before releasing local space

- Use only approved private destinations, encryption and access controls. Never archive credentials or unauthorized data. Bind the source path, owner, run, role, generation, file metadata, size and SHA-256 to the immutable destination identity and version or content address. Preserve directory structure and the exact dependency manifest. Respect the existing part-size and budget limits.
- Reuse an authenticated matching copy first. For new or existing archives independently read back the content, verify each part and every reconstructed member against the original SHA-256, then commit the restore manifest and durable receipt. An object listing, size or ETag alone cannot establish custody. Keep publication, production and qualification namespaces separate.
- Require a tested restore path for every affected reader. Before local release, under the authorized lock, recheck process visibility, open files, pins, dependencies, path identity, generation, digest and archive evidence. Handle multi-file dependencies together. Fail closed on changes, permission errors, unsupported paths, hard-link ambiguity or missing proof. Release only the exact authorized replica. Keep the private archive intact and journal each outcome for restart.
- Do not use age, filename patterns, apparent inactivity or a full disk alone as proof. Follow the existing owner approval scope for local release. A sport prompt never authorizes an unrelated purge or a remote delete.

## Restore before use

Use archived-only storage for eligible non-feature dependencies. Opt each reader into verified recall first. For features, use recall to repair a missing replica and requalify its local path before use. Resolve the exact version under a lease before opening a dependency or treating it as missing. Restore only the needed set from the authenticated manifest, within the disk reserve. Stage to a unique temporary path on the target filesystem. Validate paths, ownership, versions, sizes and hashes, then durably install the verified result atomically without overwriting a conflicting path. Publish a complete group only when all its members pass. Maintain the lease until consumption finishes.

If the copy is unavailable, corrupt, incompatible or fails its clock or identity check, preserve existing files and evidence. Report the exact blocked dependency and continue independent work. Never treat recall as new training, change the original data clock or replace the missing item with an unapproved paid request.

## Qualification and handoff

Test cold and warm recovery, interrupted transfer and restore, changed source, missing or corrupt archive, concurrent reader, live writer, lock conflict, insufficient disk, partial inventory and repeat execution against isolated fixtures. Verify the installed reader can actually consume the restored artifact with identical identity and results. A reader that cannot restore must retain its local dependencies.

Record the private census and receipt hashes, free bytes before and after, net change, remaining shortfall, verified archive bytes, released allocation estimate, held bytes by reason and owner, recall results and any unmeasured capacity. Distinguish transfer workers from discovery and held work in normal progress reports. Keep paths, manifests, unpublished evidence and storage details private. A qualification result does not establish production reclamation.

[Execution](execution.md) · [Acceptance checks](acceptance.md) · [Master directive](master.md)
