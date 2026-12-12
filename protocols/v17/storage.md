# Storage and recovery for V17

This V57 storage policy applies to NFL, FBS, NBA, NCAA Division I men and NCAA Division I women. V17 still defines the scientific work, coverage, outcomes, production launch authority and publication gates. V57 identifies the storage rules. Applying these instructions does not by itself install a cleaner or make an existing reader capable of restoring a file.

## What stays local

Use private S3 for the durable archive. Keep the active working set, recovery index, protected evidence and required local dependencies available. Aim for **1,000,000,000,000 bytes available** on the shared home filesystem. Report the measured shortfall even when other workloads are writing. The target is shared across the volume and is never permission to bypass the storage floor, research custody or launch controls.

| Material | Treatment |
| --- | --- |
| Active training, queued inputs, open files, resume state, in-flight uploads and current releases | Pin locally through the last dependent lease. Protect publications, original decisions, evidence, journals, locks, pointers, restore machinery and recovery receipts. |
| Closed runs, superseded release copies, retired checkpoints, completed qualification workspaces, old fits, verified caches and duplicates | Inventory first. Archive eligible immutable outputs by owner and generation. Release a local replica only after all checks below. |
| Unknown ownership, inaccessible paths, ambiguous references, conflict, live database or unresolved links | Hold the affected item or dependency group. Preserve the evidence and reason. Continue with other safe candidates. |

## Measure and prioritize

1. Survey the whole home filesystem read-only, including hidden storage. Stay on that device, avoid symlink traversal and count each inode once. Keep unknown or unapproved locations outside the release scope. Separate logical sizes, allocated blocks, estimated recoverable space and actual free bytes. Flag shared extents, still-open deleted files, mount boundaries, scan omissions and concurrent writes where observable. Never infer physical savings from logical size.
2. Report the largest directories, their owners, allocated bytes, recoverable estimates, existing verified private copies, and held bytes by reason. Explain the gap between the inventory and filesystem usage. Report incomplete scans as partial. Rank eligible items across allowed owners by estimated recoverable physical bytes, favoring already verified copies when savings are similar.
3. Check actual peak write requirements and reserves on each write volume before staging, restore, training, qualification or publication. Bound scratch growth and use streaming or smaller chunks when possible. If unsafe, defer only the affected work and give its remaining space requirement. Recheck available bytes after each release batch and at owner checkpoints. Stop releasing local copies when the shared target is met. If it cannot be reached, report the gap and the largest remaining holds.
4. Use the shared coordinator. Each project owns only its own outputs. Declare the exact paths, versions, dependency sets, inputs awaiting use and reader/writer leases for the run. A broad project lock may be narrowed only when complete evidence proves an unrelated group is independent and all relevant readers honor the finer lock. Retain broader protection if that proof is missing. Never clear another process's lock, stop research, or start a duplicate cleanup.

## Archive before releasing local space

- Use only approved private destinations, encryption and access controls. Never archive credentials or unauthorized data. Bind the source path, owner, run, role, generation, file metadata, size and SHA-256 to the immutable destination identity and version or content address. Preserve directory structure and the exact dependency manifest. Respect the existing part-size and budget limits.
- Reuse an authenticated matching copy first. For new or existing archives independently read back the content, verify each part and every reconstructed member against the original SHA-256, then commit the restore manifest and durable receipt. An object listing, size or ETag alone cannot establish custody. Keep publication, production and qualification namespaces separate.
- Require a tested restore path for every affected reader. Before local release, under the authorized lock, recheck process visibility, open files, pins, dependencies, path identity, generation, digest and archive evidence. Handle multi-file dependencies together. Fail closed on changes, permission errors, unsupported paths, hard-link ambiguity or missing proof. Release only the exact authorized replica. Keep the private archive intact and journal each outcome for restart.
- Do not use age, filename patterns, apparent inactivity or a full disk alone as proof. Follow the existing owner approval scope for local release. A sport prompt never authorizes an unrelated purge or a remote delete.

## Restore before use

Opt each reader into verified recall before it can depend on archived-only data. Resolve the exact version under a lease before opening a dependency or treating it as missing. Restore only the needed set from the authenticated manifest, within the disk reserve. Stage to a unique temporary path on the target filesystem. Validate paths, ownership, versions, sizes and hashes, then durably install the verified result atomically without overwriting a conflicting path. Publish a complete group only when all its members pass. Maintain the lease until consumption finishes.

If the copy is unavailable, corrupt, incompatible or fails its clock or identity check, preserve existing files and evidence. Report the exact blocked dependency and continue independent work. Never treat recall as new training, change the original data clock or replace the missing item with an unapproved paid request.

## Qualification and handoff

Test cold and warm recovery, interrupted transfer and restore, changed source, missing or corrupt archive, concurrent reader, live writer, lock conflict, insufficient disk, partial inventory and repeat execution against isolated fixtures. Verify the installed reader can actually consume the restored artifact with identical identity and results. A reader that cannot restore must retain its local dependencies.

Record the private census and receipt hashes, free bytes before and after, net change, remaining shortfall, verified archive bytes, released allocation estimate, held bytes by reason and owner, recall results and any unmeasured capacity. Distinguish transfer workers from discovery and held work in normal progress reports. Keep paths, manifests, unpublished evidence and storage details private. A qualification result does not establish production reclamation.

[Execution](execution.md) · [Acceptance checks](acceptance.md) · [Master directive](master.md)
