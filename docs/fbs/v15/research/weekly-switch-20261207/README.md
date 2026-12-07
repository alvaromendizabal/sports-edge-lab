# A weekly test of four FBS picking rules

Switching policies each Monday gained two correct calls over Kalshi on the 558 certified 2026 totals. The same rule lost 14 calls on the 892 observed totals. Kalshi also led on both spread populations. The results give no basis for replacing the existing forward policy.

Each Monday at 00:00 UTC the replay chose the policy with the most correct calls on earlier weeks' games that had already settled. It made the choice separately for each market and proof level. Four previously tested policies were eligible in a fixed tie order. They were the higher native ask, the fixed FBS score model, the two-point rule transferred from NCAA women and NFL, and the adjacent-strike rule transferred from NFL. This was one new registered switching rule with zero new fits. All four used the same exact T−15 native contract on each fixture. The observed and certified populations overlap.

| Validation season | Market and proof | Graded | Weekly switch | Fixed FBS model | Kalshi | Switch accuracy | Extra correct for 70% |
|---|---|---:|---:|---:|---:|---:|---:|
| 2025 | Spread, certified | 227 | 118 | 122 | 118 | 52.0% | 41 |
| 2025 | Spread, observed | 391 | 194 | 206 | 198 | 49.6% | 80 |
| 2025 | Total, certified | 196 | 103 | 99 | 108 | 52.6% | 35 |
| 2025 | Total, observed | 356 | 199 | 186 | 199 | 55.9% | 51 |
| 2026 | Spread, certified | 621 | 305 | 314 | 315 | 49.1% | 130 |
| 2026 | Spread, observed | 897 | 439 | 446 | 458 | 48.9% | 189 |
| 2026 | Total, certified | 558 | 272 | 257 | 270 | 48.7% | 119 |
| 2026 | Total, observed | 892 | 430 | 422 | 444 | 48.2% | 195 |

On 2026 certified totals, the switch got 43 games right that Kalshi missed and lost 41 games that Kalshi got right. The net difference was +0.36 percentage points. The paired 95% weekly resampling interval was −3.45 to +3.87 percentage points. On observed totals, it gained 12 calls and lost 26. On observed spreads, it gained 78 and lost 97. The published scorecards include Wilson intervals, paired intervals, Brier scores, fallback counts, and all 144 weekly choices and their prior settlement counts.

Across the archived 2024–26 menus, a separate replay reproduced the target selector on 24,791 exact native contracts and 28,795 missing-rival bounds. An independent reprice of the saved FBS score laws reproduced all 5,646 established winner and selected line decision records, including the overlapping populations and an unsettled winner. The season reconciliation reproduced its existing receipt byte for byte.

No 2024 native target could be graded across the 919 historical fixtures. This leaves the 2024–25 canonical comparison and all five annual weightings unavailable. The 2026 study used data from a season whose aggregate results informed development. All weekly choices are retrospective, with zero independently issued and settled switch picks.

A timing test changed the outcomes at and after November 16. All 3,856 assignments through that week remained identical. Twenty later assignments changed once revised settlements could enter the history. Moving 222 prior settlement records exactly to the Monday freeze excluded every one from that week's policy choice.

[All matched results and weekly decisions](results.json) · [Timing tests](timing-check.json) · [Target selection audit](../2026-12-07-owner-audit/selector-audit.json) · [Fixed model, all fixtures and missing coverage](../../current/README.md)

## Owner qualification

The updated V161 executable reprices the frozen primary and Team8 forecasts separately and includes the weekly transfer test in its normal grading stage. Its bounded qualification on December 7 checkpointed after 36.4 seconds, restored five checkpoint groups with an empty local cache, and verified a return with 49 private and 35 public files. The resumed entry exited successfully after 24.0 seconds with Army–Navy still five days away. Qualification reproduced all 144 weekly choices. V160 remains the latest completed production run.

[Release and clock checks](release-proof.json) · [New primary and challenger issues](../../forward/401862844/owner-preview/latest.json) · [Latest board](../../forward/week.md)
