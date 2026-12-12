# Janus Forecast · NFL 2026

## Winner replay and historical model comparison

Open the [V16 winner replay](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=winner&cutoff=T15M&basis=legacy&design=native&review=NFL-V16-W-LEGACY-T15) or use **V16 winner** on any matchup. The switch selects only **NFL-V16-W-LEGACY-T15** with the original Kalshi native market, 15 minutes before kickoff. Its season-selected replay scored **140/193** against **131/193** for the matched control, with 192 direct calls and one fallback. This full-period record includes model selection. It is separate from each team's earlier games, weekly locks and verified forward issues.

[Compare 127 methods](https://nfl.janusforecast.com/#tab=records&track=historic&market=winner) in each market or [download all five weighting choices](held-127.csv). The 48 new configurations test recent form over four, eight and sixteen games, prior-season results, opponent strength, variability, calibration and combinations of models. The 288 historical fits use the installed SageMaker release. Local histogram boosting scores differed, so this table uses the verified SageMaker results for all 48 new configurations. The strongest new spread model, a 16-game Random Forest, tied the previous correct count. The previous leader remains slightly ahead when each year gets equal weight. The table counts correct calls across both seasons and gives each season half the weight when computing accuracy.

| Market | Best of the previous 79 | Best new configuration |
|---|---|---|
| Winner | Market information (349/507, 68.829%) | Trend / Residual CDF (329/507, 64.894%) |
| Spread | Nonlinear form logistic (269/501, 53.696%) | 16 games / Random Forest (269/501, 53.690%) |
| Total | Lagged count model (282/502, 56.169%) | Trend / Random Forest (272/502, 54.181%) |

The comparison uses the same 507 winners, 501 spreads and 502 totals for each method. Weekly lines lack verified venue and cutoff stamps. The 72,480 additional historical calls count one call per method per eligible game and market. The rankings include model selection. The 2026 replay, 648 weekly locks, Circa selections and independent record retain their prior evidence. Where an earlier-only weekly comparison lacks its matched control, the board identifies the gap.

## 2026 replay through December 11 at 10:22 pm Pacific

[Open the Game Center](https://nfl.janusforecast.com/) · [Offline edition](Janus-NFL-V17.html) · [Matched comparisons](matched.csv) · [All five choices](top-five.csv) · [87 estimators](sklearn-models.csv)

This edition uses observations through December 11 at 10:22:50 pm Pacific, December 12 at 06:22:50 UTC. The board was generated 34 seconds later. The 285 fixture slots include 194 finals with one tie and 91 future slots including 13 playoff placeholders. Each game appears at ten times before kickoff for all four sources and three questions. The 34,200 cells expand into 260 comparisons across two time rules and a second Kalshi Winner design.

The 48 new configurations improved the leading count on 52 Spread and 23 Total comparisons. None displaced a historical leader on the 2024–25 equal-season comparison. The season replay includes model selection and repeated games at different times. It has no independent V17 forward grades. The price feed refreshed 3,276 preview observations across 30 games and 32 prices changed. Rechecking all earlier matched decisions found no changes to their predictions.

### Available by the decision time

At five minutes before kickoff the leading Kalshi Spread replay moved from 114 to 118 correct with 194 direct calls. Total remained at 126 correct with 192 direct calls and two fallbacks. At one hour the higher Spread count relies heavily on the fixed control. The following comparisons show the difference. A missing quote remains outside the graded denominator.

| Source | Market | Before kickoff | Correct / graded | Control | Direct | Fallback |
|---|---|---|---|---|---|---|
| DraftKings | Spread | 15m | 115/188 | 88 | 188 | 0 |
| DraftKings | Spread | 1h | 115/188 | 89 | 188 | 0 |
| DraftKings | Spread | 5d | 118/188 | 90 | 188 | 0 |
| DraftKings | Spread | 5m | 115/188 | 89 | 188 | 0 |
| DraftKings | Total | 15m | 118/194 | 102 | 191 | 3 |
| DraftKings | Total | 1h | 118/194 | 97 | 191 | 3 |
| DraftKings | Total | 5d | 115/194 | 111 | 16 | 178 |
| DraftKings | Total | 5m | 118/194 | 95 | 191 | 3 |
| DraftKings | Winner | 15m | 133/193 | 130 | 177 | 16 |
| DraftKings | Winner | 1h | 133/193 | 130 | 177 | 16 |
| DraftKings | Winner | 5d | 129/193 | 127 | 16 | 177 |
| DraftKings | Winner | 5m | 133/193 | 130 | 177 | 16 |
| FanDuel | Spread | 15m | 118/191 | 95 | 191 | 0 |
| FanDuel | Spread | 1h | 118/191 | 95 | 191 | 0 |
| FanDuel | Spread | 5d | 118/189 | 89 | 189 | 0 |
| FanDuel | Spread | 5m | 117/192 | 98 | 192 | 0 |
| FanDuel | Total | 15m | 117/194 | 104 | 194 | 0 |
| FanDuel | Total | 1h | 117/194 | 104 | 194 | 0 |
| FanDuel | Total | 5d | 114/194 | 97 | 191 | 3 |
| FanDuel | Total | 5m | 117/194 | 107 | 194 | 0 |
| FanDuel | Winner | 15m | 133/193 | 131 | 177 | 16 |
| FanDuel | Winner | 1h | 133/193 | 131 | 177 | 16 |
| FanDuel | Winner | 5d | 129/193 | 128 | 16 | 177 |
| FanDuel | Winner | 5m | 133/193 | 130 | 177 | 16 |
| Kalshi | Spread | 15m | 117/194 | 100 | 194 | 0 |
| Kalshi | Spread | 1h | 121/194 | 106 | 18 | 176 |
| Kalshi | Spread | 5d | 112/182 | 83 | 182 | 0 |
| Kalshi | Spread | 5m | 118/194 | 109 | 194 | 0 |
| Kalshi | Total | 15m | 122/194 | 101 | 194 | 0 |
| Kalshi | Total | 1h | 122/194 | 106 | 179 | 15 |
| Kalshi | Total | 5d | 106/182 | 96 | 182 | 0 |
| Kalshi | Total | 5m | 126/194 | 96 | 192 | 2 |
| Kalshi | Winner | 15m | 136/193 | 131 | 193 | 0 |
| Kalshi | Winner | 1h | 126/179 | 120 | 179 | 0 |
| Kalshi | Winner | 5d | 12/17 | 10 | 3 | 14 |
| Kalshi | Winner | 5m | 136/193 | 131 | 193 | 0 |
| Polymarket US | Spread | 15m | Unavailable | — | — | — |
| Polymarket US | Spread | 1h | Unavailable | — | — | — |
| Polymarket US | Spread | 5d | Unavailable | — | — | — |
| Polymarket US | Spread | 5m | Unavailable | — | — | — |
| Polymarket US | Total | 15m | Unavailable | — | — | — |
| Polymarket US | Total | 1h | Unavailable | — | — | — |
| Polymarket US | Total | 5d | Unavailable | — | — | — |
| Polymarket US | Total | 5m | Unavailable | — | — | — |
| Polymarket US | Winner | 15m | Unavailable | — | — | — |
| Polymarket US | Winner | 1h | Unavailable | — | — | — |
| Polymarket US | Winner | 5d | Unavailable | — | — | — |
| Polymarket US | Winner | 5m | Unavailable | — | — | — |

## Evidence and coverage

The 200 supported panels have five distinct choices each. Sixty Polymarket US panels still need native contract and settlement evidence. Prices alone do not certify a market. Earlier and nearest quotes are separate. All 52 published weekly summaries now show the matched control. The 648 election rows, original issue times and five Circa selections retain their original identities. Circa uses its own deadline, actual lines and one half of a point for a push. The public view omits private contest entries.

The current comparison ran 383,380 policy evaluations. That count includes repeated policies and equivalent choices. The five roles are distinct by their full graded side vectors. Accuracy comes first, then Brier where comparable, then stable model identity. Team history uses the model version and same market, source, cutoff and track. Games still in progress at the relevant observation and the selected game are excluded. A fallback uses the stated market control only for a known question.

The original koi artwork supplies the silhouette. The displayed fish and its background follow the selected palette. Black Gold is the default. All 32 team marks match the approved registry. Two palettes have direct club-guide references, and 30 still await that additional check.
