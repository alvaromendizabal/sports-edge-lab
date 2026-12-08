# Production-checkpoint replay · 9:56 a.m. Pacific

The final qualification case matched 9,740 fixture, market and evidence combinations to a Kalshi control. Its 22,084 remaining rows each identify a missing input. Together they cover eight populations for every one of the 3,978 completed games. All 9,739 previously matched contracts remain. One earlier-provider men’s winner became available.

| Division | Finals | Matched | Missing | All combinations |
| --- | ---: | ---: | ---: | ---: |
| Men | 2,014 | 7,895 | 8,217 | 16,112 |
| Women | 1,964 | 1,845 | 13,867 | 15,712 |

[All men’s decisions and statuses](ncaam/validation-populations.csv.gz) · [Every missing men’s combination](ncaam/validation-missing.csv.gz) · [Counts by men’s market and evidence tier](ncaam/validation-populations.json)

[All women’s decisions and statuses](ncaaw/validation-populations.csv.gz) · [Every missing women’s combination](ncaaw/validation-missing.csv.gz) · [Counts by women’s market and evidence tier](ncaaw/validation-populations.json)

**West Virginia at Auburn, November 17 Pacific.** The Kalshi quote was observed at 04:40:28 UTC on November 18, in the 04:40:36 UTC provider snapshot, ahead of the 04:44 UTC cutoff. The shorter payout favored Auburn. The retrospective earlier-score policy picked West Virginia, which won. The original pregame issue clock is absent. This adds one model–control comparison to the earlier-provider winner population and zero native or exact-T−15 grades. The men’s earlier-provider winner denominator increased from 1,436 to 1,437. [Changed contract, cutoffs and control](ncaam/current-contract-changes.csv) · [Women’s zero-change ledger](ncaaw/current-contract-changes.csv)

### Replayed saved-score policy and Kalshi on identical provider rows

This policy applies a timely saved score when available and otherwise reconstructs the decision from earlier scores. The paired table includes rows with both a model decision and its matched control. Its CSV also counts eligible controls lacking a model pick and the paired rows carrying an original score clock. Published market tickets have their own issue record.

| Division | Market | Model correct / graded | Kalshi correct / graded |
| --- | --- | ---: | ---: |
| Men | Winner | 999/1,435 | 1,043/1,435 |
| Men | Spread | 669/1,300 | 702/1,300 |
| Men | Total | 787/1,554 | 812/1,554 |
| Women | Winner | 156/220 | 184/220 |
| Women | Spread | 96/190 | 109/190 |
| Women | Total | 171/312 | 173/312 |

The 38 registered winner policies and controls were then replayed on the expanded men’s cohort. The highest reviewed result scored 1,046/1,437 against 1,043/1,437 for Kalshi. The prior-season stack scored 1,029/1,437 and the weekly selector scored 1,036/1,437. Across the 38 entries, 25 picked West Virginia and 13 picked Auburn. The earlier 9,739 frozen contracts retain their original decisions. [Expanded 38-policy winner comparison, original choices and re-evaluation](../../../research/2026-12-08-prior-stack-187/qualified-winner/README.md)

[Replay policy counts and original score coverage](replay-provider-scorecards.csv) · [Frozen 9,739-row register 187 comparison](../../../research/2026-12-08-prior-stack-187/README.md) · [Earlier complete missing-game census and 106 signed-owner scorecards](../paired-validation-0938/README.md) · [Guarded release and case receipt](../shared-owner-release-187.md)
