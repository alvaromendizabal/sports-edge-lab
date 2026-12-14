# How much did missing weekly inputs matter?

**The two original Kalshi leaders each lose one correct pick in a same-games sensitivity test.** Their published records remain unchanged. This retrospective test cannot qualify a model for promotion or establish a future hit rate.

All 14 completed Week 14 games in the 207-game snapshot lack the three weekly price indicators in the frozen R215 matrix. The preceding 193 games have all three. The missing fields affect the weekly inputs to a model even when a later sportsbook or exchange quote is available to grade the call.

For the original five positions at each market and deadline, we kept every matched game, opponent, settlement line and score. We substituted the panel’s recorded comparison pick when the weekly board was absent and an R215 forecast retained weekly market columns. Records already using the comparison pick stayed the same. This tests one possible fallback. It cannot show how the model would have performed with a complete weekly board.

## Original first-place Kalshi models

| Selection | Timing cohort | Missing boards | Picks that would change | Published result | With comparison pick |
| --- | --- | ---: | ---: | ---: | ---: |
| Spread at one hour | Deadline screen | 1 | 1 | 124/194 (63.92%) | 123/194 (63.40%) |
| Total at five minutes | Deadline screen | 5 | 3 | 130/198 (65.66%) | 129/198 (65.15%) |
| Spread at one hour | Including late calls | 14 | 11 | 129/207 (62.32%) | 128/207 (61.84%) |
| Total at five minutes | Including late calls | 14 | 6 | 135/207 (65.22%) | 135/207 (65.22%) |

In the deadline cohort the spread leader would tie the second and third positions at 123/194. The total leader would retain its one-win lead. The deadline screen checks quote timing in the 194-game archive and calculation timing for the subsequent 13 Sunday finals. It does not prove that a forecast was issued before kickoff. The cohorts overlap.

## What the ledger covers

We reproduced all 1,000 counts and the matched-game checksums for 100 panels, five positions each, in both cohorts. Of the 500 original positions, 346 retained weekly market columns, 111 omitted them, and 43 belonged to other model families outside this test. The 500 include positions where no Pittsburgh–Jacksonville call was available. Positions repeat across deadlines and do not count as independent samples.

The [sensitivity ledger](r245-market-sensitivity.csv) uses 1 for retained weekly inputs, 0 for omitted inputs and a blank for unreviewed families. A blank leaves the original call in place. The [input review](r245-input-check.md) covers the pending Pittsburgh–Jacksonville game separately.
