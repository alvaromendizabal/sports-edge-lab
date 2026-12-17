# NFL · Janus Forecast V20

[Copy a prompt](../short-prompts.md) · [Track comparison](../venue-models.md) · [Timing and records](../target-construction.md) · [Checks](../acceptance.md)

Resume NFL only. Apply this guide and its linked V20 rules in full. They supersede conflicting [V19 NFL instructions](../../v19/nfl/owner.md). Retain the [accuracy priorities](../../v19/accuracy-priorities.md), source rights, signed issues, original selections, weekly locks, Circa, flex revisions and postseason identity. Work in the existing NFL project.

## Priorities

1. Read the latest receipts, active jobs and current site edition. Recover validated work. Retain the original 208 finals including PIT–JAX once. Append later verified finals once and version corrections. Keep 140/208 as the minimum and 146/208 as the 70% goal separately on spreads and totals. Recompute thresholds on a larger census. Winners stay separate.
2. Maintain both [training tracks](../venue-models.md) concurrently. Give B the same research as A, including the historical backlog. Register each new trial for both tracks together. Account for the full registry, including failures and missing inputs. Publish how much remains to reach parity.
3. Across both tracks show the top eligible 2026 replay models and actual picks on [the NFL site](https://nfl.janusforecast.com/) at every selected deadline. Give readers the two clocks, each model’s weekly records and both teams’ histories. Preserve a model’s historical place if its estimator is unavailable. Name the next eligible model that made the pick. Keep 2025 validation and signed forward grades separately accessible.
4. Verify live, GitHub and disconnected offline versions. Retain Cutback #53, Porcelain default and reset, team marks and approved Stories. Apply the [site checklist](../../v19/site-maintenance.md) and [public boundary](../../../docs/PUBLICATION_BOUNDARY.md). Show readable names, feature summaries and missing-data reasons. Keep private identifiers, recipes, licensed input arrays and fitted states private.

## Compute and storage

Use the existing qualified **ml.c7i.12xlarge**, reference **$2.57/hour**, up to **47 single-thread workers plus one coordinator** for exclusive use. Verify live rate, available cores, quotas and competing jobs. Share one work queue and one grant across both tracks. Count native threads and respect tighter limits, including the 42-thread shared ceiling. Never duplicate reservations or run two independent full-host jobs. Inspect active work before resizing. Requalify after any host change.

Keep the $200 invocation and $800 cumulative safeguards, all prior reservations and the current approved time and credit limits. Report actual elapsed compute estimates separately from provider credits. Reuse verified inputs and refresh only the changes. Apply [V57 recovery](../../v19/storage.md), target 1 TB free and verify private S3 restoration before releasing redundant cold files. Protect active states, locks, indexes and current features. Report free space and unresolved dependencies.

Follow the [execution checks](../../v19/execution.md). Run two fresh qualification passes including warm resume, verify the uploaded bytes and produce one SHA-256-guarded command. The owner launches by default. A current explicit delegation authorizes one qualified production launch under the stated limits. Execute it once, report the terminal and preserve the completion receipt. Never replay an already used command. Keep terminal progress visible every 10–15 seconds with both tracks’ counts. Create no monitors or unattended relaunches. For a [site-only refresh](refresh.md), use saved states and receipts without launching a study.
