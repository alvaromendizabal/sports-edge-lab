# What a 1.80× payout floor changes

This comparison uses the same 189 official NFL finals as the December 6, 2026, 4:16 p.m. Pacific scorecard. A lower floor admitted 33 more spreads and nine more totals. Every previously selected line stayed the same. The published R11 spread policy went 14–19 on the added games. The original-direction totals policy went 3–6. Both policies remain below their separate 70% goals.

| Both sides must pay | Spread correct / graded | Kalshi control | Total correct / graded | Kalshi control |
|---|---:|---:|---:|---:|
| 1.86× | 84/143 (58.74%) | 69/143 | 90/164 (54.88%) | 83/164 |
| 1.80× | 98/176 (55.68%) | 91/176 | 93/173 (53.76%) | 88/173 |

The market control chooses the shorter gross payout on the identical line, and native NO on a tie. At 1.80, the spread policy got 46 picks right that the control missed and gave back 39. Totals gained 44 and gave back 39. The spread result includes 167 direct picks and nine registered market fallbacks. Totals include 164 direct picks and nine fallbacks. Descriptive 95% Wilson intervals are 48.3–62.8% for spreads and 46.3–61.0% for totals. These intervals omit the effect of retrospective policy selection.

## Every completed game

| Market | Floor | Selected | Complete menu with no qualifying pair | Unresolved with retained evidence | All finals |
|---|---:|---:|---:|---:|---:|
| Spread | 1.86× | 143 | 34 | 12 | 189 |
| Total | 1.86× | 164 | 9 | 16 | 189 |
| Spread | 1.80× | 176 | 0 | 13 | 189 |
| Total | 1.80× | 173 | 0 | 16 | 189 |

The 1.80 comparison retained the original unresolved menus. Denver–San Francisco had enough evidence to rule out every spread at 1.86, but one contract's missing exact quote could matter at 1.80. The membership of the target population was fixed before matching any new model picks or settlements. All 42 additional lines had verified native settlements consistent with the game scores. [Game-by-game comparison and picks](payout-floor-games.csv)

## Detroit at Atlanta

The Sunday cutoff was 9:45 a.m. Pacific, 17:45 UTC. Kalshi had 19 native full-game totals. Ten had exact paired asks. The other nine were ruled out at both floors by authenticated quote ranges. On the 53.5-point line, Over's ask of $0.54 returned 50/27 (1.851852×) gross. Under's ask of $0.47 returned 100/47 (2.127660×). It was the only qualifying total at 1.80. Detroit's selected −6.5 spread was a separate contract.

Detroit won 20–12 and Under 53.5 settled correctly. The scorecard's registered fallback selected the shorter payout, Over, and was wrong. Separately, the dated December 4 score forecast assigned 71.47% to Under when repriced on this line. That was a retrospective replay of an issued distribution. [Kalshi native market](https://external-api.kalshi.com/trade-api/v2/markets/KXNFLTOTAL-26DEC06DETATL-54) · [NFL Week 13](https://www.nfl.com/schedules/2026/by-week/week-13)

## Choosing the line

The published target ranks qualifying native contracts by the larger distance of their two gross payouts from 2.00, then the sum of those distances, then the native ticker. The comparison also tested maximizing the smaller payout first, breaking ties by the original ranking. On every resolved 1.80 game, both ranking methods chose the same contract in this sample. With hypothetical 1.80/2.04 and 1.90/1.93 pairs, both methods select 1.90/1.93. The model then chooses which side to take.

## Interpreting the inverted totals result

The original-direction hybrid blends the saved model probability of Over with the market and selects Over above a 40% threshold. The diagnostic uses the same underlying totals model, replaces its probability of Over with its complement and selects Over when that value exceeds 45%. Both rules take their registered fallback when the model input is missing. The diagnostic scored 104/164 (63.41%) at 1.86 and 109/173 (63.01%) at 1.80. This is a separate policy examined after exposure to 2026 outcomes. Its counts cannot be inferred by subtracting the original hybrid's correct count from the denominator.

The primary spread and total target IDs remain `V14_T15_MIN186_UNCAPPED_R1` and `V14_T15_TOTAL_MIN186_UNCAPPED_R1`. The 1.80 results are retrospective sensitivity analyses. They use the same T−900 seconds, unrounded reciprocal buy asks, no upper payout cap and frozen R11 decision rules. One half-point strike was selected per game and market when evidence allowed. The comparison reproduced every published 1.86 status, ticker and aggregate grade on this snapshot. It made 39 new retrospective inferences using the original fitted pipelines and checked the additional features' publication clocks. Three added Sunday game-markets used the same shorter-payout fallback as the published Sunday extension. No model was refitted.

[Primary scorecard](season-to-date.md) · [Frozen decision rules](challenger-freeze.json)
