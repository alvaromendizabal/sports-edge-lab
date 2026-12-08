# NBA projected scores and market decisions on 340 finals

[Open the interactive scorecard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#performance?cohort=witness) · [Inspect all games by week](../../2026-12-08/weeks/README.md) · [Original and reconstructed point forecasts](../../2026-12-08/season-point-projections.csv)

All three markets below use the same 340 completed fixtures and the same per-game contracts as Kalshi. Two games use the latest eligible earlier quote. The other 338 have exact T−15 observations.

| Validation rule | Winner | Spread | Total |
|---|---:|---:|---:|
| Matched Kalshi | 226/340 | 185/340 | 195/340 |
| Primary archive leaders, chosen separately per market | 235/340 | 196/340 | 204/340 |
| Sides chosen from archived point forecasts | 220/340 | 164/340 | 166/340 |
| Existing forward-board recipe, replayed with official timing | 225/340 | 170/340 | 189/340 |
| Paired-score distribution using official NBA score timestamps | 224/340 | 180/340 | 190/340 |
| Same rule using reconstructed scores from Kalshi settlements | **237/340** | 189/340 | 189/340 |
| Same rule using ESPN final-action timestamps | 219/340 | 182/340 | 185/340 |

The Kalshi-settlement reconstruction scored **69.71%** on winners, one correct call short of 70%. It made 152 direct decisions and got 99 right, compared with 88 for Kalshi on those games. Its market fallback accounted for 138 correct calls on the other 188 games. The exact-price subset scored 237/338 against 225/338. On the 114 fixtures with simultaneous evidence for the winner and both market-wide optimal lines, it scored 82/114 against 81/114. Selection exposure and historical source availability limit what these results establish about future accuracy.

An earlier version reported 238 correct winners. Five schedule payloads contained internal timestamps that preceded their verified receipt. Applying the retrieval times changed the historical inputs and reduced the winner total by one. Both official probabilities and ESPN probabilities used more games with direct score inputs, 262 and 253 respectively.

The 340 team-score pairs include 16 preserved pregame score issues and 324 retrospective reconstructions from dated inputs. Their mean absolute errors are 11.49 NBA points for the margin and 15.35 for combined points. For the official final-score chronology, 339 fixtures have an official NBA game end time. Golden State at Phoenix has a dated NBA recap with the final score that bounds its publication time. [Every official score clock](../../2026-12-08/season-event-census/official-final-score-clocks.csv)

The frozen transfer review through register entry 220 added 39 full-season comparisons and 13,260 game decisions after the earlier 30 comparisons. The new weekly probability correction with shrinkage scored 231/340 winners, 175/340 spreads and 163/340 totals. The earlier primary archive leaders for the three markets retained their positions. [Earlier FBS returns and paired validation](README.md)
