# Four venues, ten deadlines and three markets

The [question ledger](questions.csv.gz) reconciles all 68,400 official slots in the two seasons. Each season has 285 scheduled games or playoff slots, 10 deadlines, four venues and three markets. The replay includes 207 earlier finals and PIT–JAX separately. A late observation cannot create an on-time decision. These are the archived R260 clocks. Newer Week 15 previews sit outside the election.

[Counts by status](counts.csv) · [Before fitting](prefit-pairs.csv) · [Before selection](preselect-pairs.csv) · [Late Kalshi pairs](kalshi-late.csv)

The [original archive reports](../coverage/preselect/) describe the intake before adding recovered playoff, bookmaker and native evidence. Use the resolved files here for model support. Both resolved snapshots matched byte for byte after decoding. The question ledger includes initial timing and resolved timing, the source used, the selected observation’s offset in seconds, grading status and validation venue. For future and unresolved events it retains the intake state only.

## Validation, season starting 2025

| Venue | Timely pairs of 8,550 | Graded | Excluded |
|---|---:|---:|---|
| Kalshi | 8,466 | 8,418 | 84 later only, 26 winner contract holds, 12 schedule holds, 10 ties or pushes |
| DraftKings | 8,487 | 8,462 | 63 missing pairs, 25 ties or pushes |
| FanDuel | 7,464 | 7,453 | 1,086 missing pairs, 11 ties or pushes |
| Polymarket US | 0 native | — | Selection exclusively on FanDuel. No independent US validation grades |

Kalshi's 84 late pairs comprise 80 at five days and four at two days. Of the 8,466 timely pairs, 6,583 were exact and 1,883 were earlier. A pair can be timely but fail another eligibility check.

## Historical replay, season starting 2026

| Venue | Timely pairs of 6,240 | Graded | Excluded |
|---|---:|---:|---|
| Kalshi | 6,238 | 6,228 | 2 later only, 10 ties or pushes |
| DraftKings | 6,240 | 6,173 | 67 ties or pushes |
| FanDuel | 6,240 | 6,202 | 38 ties or pushes |
| Polymarket US | 1,733 | 1,733 | 4,402 missing pairs and 105 later only |

Both late Kalshi pairs were at T−5 days for the Week 5 Chicago–Green Bay spread and total. The first later observations were 94,020 seconds past the cutoff. Kalshi supplied 2,882 exact pairs and 3,356 earlier pairs across the 208 finals. No other venue filled either gap.
