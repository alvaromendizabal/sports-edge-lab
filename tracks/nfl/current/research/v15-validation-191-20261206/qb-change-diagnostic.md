# Did documented pregame quarterback changes account for the model’s misses?

This retrospective diagnostic uses the December 6 production run’s fixed earlier-week selection among 36 registered trained settings per market. The same 191 observed T−15 contracts are graded against Kalshi in each market. No policy was chosen using these groups.

A change means a pregame source named a different quarterback from the one listed before that team’s immediately previous 2026 game. The source must have been published by the corresponding T−15 cutoff. One documented switch suffices. Both teams need verified back-to-back names for the unchanged group. The unknown group retains first appearances and missing or late source records. The audit identifies listed starters and cannot establish an injury, the identity of the player who took the first snap or a causal effect.

| Pregame QB comparison | Market | Model correct | Kalshi correct | Model misses | Kalshi misses | Model only / Kalshi only correct |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| At least one changed | spread | 13/22 | 14/22 | 9 | 8 | 2 / 3 |
| At least one changed | total | 10/22 | 9/22 | 12 | 13 | 4 / 3 |
| Both unchanged | spread | 64/141 | 72/141 | 77 | 69 | 13 / 21 |
| Both unchanged | total | 70/141 | 77/141 | 71 | 64 | 21 / 28 |
| Unknown | spread | 14/28 | 13/28 | 14 | 15 | 1 / 0 |
| Unknown | total | 14/28 | 15/28 | 14 | 13 | 1 / 2 |

179 of the 191 final fixtures have two usable pregame listed quarterback IDs in the inspected owner source. The first-week away/home ID mapping was checked against its immutable source. The groups sum to 91/191 model and 99/191 Kalshi spreads, and 94/191 model and 101/191 Kalshi totals.

QB source SHA-256 `91728ccabcfd00ed1cfe8677c31817c9465af1166e1bf3ff017c823778ffa9e6`. [Aggregate data](qb-change-diagnostic.csv).

## Compared with the previous completed-game starter

All 12 dated nflverse schedule snapshots were downloaded at their immutable commit and verified against their original SHA-256 digests. For each team, the reference here is the quarterback recorded for its immediately preceding, scored 2026 game in the snapshot available before the current T−15 cutoff. This differs from comparing two pregame projections. The numbers of games in each group stay the same, while several individual games change groups.

| Completed-game QB comparison | Market | Model correct | Kalshi correct | Model misses | Kalshi misses | Model only / Kalshi only correct |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| At least one changed | spread | 13/22 | 12/22 | 9 | 10 | 2 / 1 |
| At least one changed | total | 12/22 | 11/22 | 10 | 11 | 3 / 2 |
| Both unchanged | spread | 64/141 | 74/141 | 77 | 67 | 13 / 23 |
| Both unchanged | total | 68/141 | 75/141 | 73 | 66 | 22 / 29 |
| Unknown | spread | 14/28 | 13/28 | 14 | 15 | 1 / 0 |
| Unknown | total | 14/28 | 15/28 | 14 | 13 | 1 / 2 |

Against the recorded previous starter, the model gained one pick over Kalshi in each market on 22 documented changes. On 141 unchanged fixtures it lost ten spread picks and seven totals. The 28 unknown games remain in the full ledger.
