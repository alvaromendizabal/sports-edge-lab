# NBA V15 R13 · qualified December 8, 2026

The owner executable and its installer passed physical qualification in the existing NBA SageMaker Space. At 2:52:25 p.m. Pacific the prepared owner pointer advanced to R13. The last production run remains the 1:35 p.m. release, which completed 30/30 substages. The earlier candidate's startup import failed. This release opened successfully from two unrelated working directories. The six previously issued 2:27 p.m. price selections retained their original ticks, sides, model IDs, quote times and issue times in the owner replay.

| Qualification | Finals | Result | Elapsed |
|---|---:|---|---:|
| Cold cache | 340 | 32/32 substages, 5/5 stages | 299.435 s |
| Warm cache | 340 | 32/32 substages, 5/5 stages | 206.014 s |
| Deliberate interruption | 44/340 checkpointed | Saved for restart | 37.477 s |
| Restart from the interrupted checkpoint | 340 | 32/32 substages, 5/5 stages | 271.654 s |
| Bounded regression | 7 | 32/32 substages, 5/5 stages | 188.543 s |

The cold, warm and restarted full-season editions reproduced the same nine early market rankings and the identical report SHA-256. The cold run wrote 394 return files. Nine deadline perturbations rejected post-cutoff prices and schedule evidence first available one microsecond late. A corrupted executable was rejected. The approved launcher verified the installed binary from both the home shortcut and the versioned tools directory. After qualification the production and qualification locks were idle. The next production launch belongs to the owner.

| Stage | Substages |
|---|---:|
| Recover the owner, current schedule and latest pregame picks | 6 |
| Build exact and earlier fixture and price records | 6 |
| Reprice saved forecasts and validate sides | 4 |
| Compare registered models and cross-project strategies | 12 |
| Archive, publish and verify the return | 4 |

The terminal prints the stage, substage, completed / total items, remaining count and measured timing. For example, a qualification heartbeat at 2:43:56 p.m. Pacific showed stage 1/5, 5/32 overall, and 28/56 prior pregame publications recovered. The dashboard’s Run progress view shows the last published production journal.

| SHA-256 | Identity |
|---|---|
| Owner executable | `a38f590883601fa342299677f4db37317b18bd174a9934c43d71e8aa610271ae` |
| Installer | `7350dbda04515e4d607d9fa84965ca9d6df0699840552c3b40caf6cffca08d95` |
| Qualification manifest | `3c616a2fb6a198e502080ab8018f3530483c5f33a7b1f61e2cb10bd809f613d5` |
| Explicitly pinned launch script | `144b07ed8b10bd0484a762ad589be7d8219b221baab85c550bacabd7bbd3d26b` |
| Five-day, one-day and one-hour scores | `648cc3000ea2c8592f863e4824af4d8adf405f1823f815d32def3c9163c22f5a` |

[Launch the owner](../launch.md) · [Qualification summary and run-manifest digests](release-r13-checks.json) · [Verified immutable launch script](run-r13-in-sagemaker.sh) · [Held-game validation and missing inputs](../research/2026-12-08-forecast-cutoffs/README.md)
