# Five reviewed NCAA basketball policies per market

The comparisons use the signed December 8 production returns completed at 1:22 p.m. Pacific. Each division has its own ranking for winners, spreads and totals. Every model in a market faces the same games, selected instrument, price snapshot, outcome and Kalshi control. The six leaders’ serving formulas separately reproduced all 5,879 historical sides. At 1:37:34 p.m. Pacific they issued 261 new reviewed decisions on the December 8–15 board. Forty-four of those changed an already-priced side on the earlier score-based board. Original issues keep their own clocks.

The rankings use current-season outcomes retrospectively. Point or archive inputs, price inputs and weekly training settlements must have existed by the policy's deadline on each held game. The two new men's weekly models have no settled as-issued track record. The selected model can be different for each market, and a side probability or market fallback does not define a pair of projected team scores.

Across the six markets, the audit examined 141,924 previously scored settings, 5,065 priced archive-committee settings and 84 additional policy/market combinations. The five entries in every panel have five different game-by-game prediction vectors. Identical ballots count once, even if different estimators or tuning choices produced them. Correct count ranks first. On a tie the previously selected leader is retained, followed by a larger directly supported sample and fixed registration order by family, policy and object. On the women’s winner panel five different ballots tie at 263/322. The men’s weekly joint and score-only winner policies made identical decisions on all 1,454 games.

## Men’s Division I

| Market | Rank | Model or policy | Correct / graded | Kalshi | Direct | Exact correct / graded | Certified or verified correct / graded |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| Winner | 1 | Weekly ridge · score and market | 1,062/1,454 (73.04%) | 1,054 | 1,158 | 589/818 | 589/818 |
| Winner | 2 | PyTorch neural network · win · core all sources | 1,061/1,454 (72.97%) | 1,054 | 79 | 591/818 | 591/818 |
| Winner | 3 | native Monday 2 | 1,060/1,454 (72.90%) | 1,054 | 206 | 592/818 | 592/818 |
| Winner | 4 | Weekly ridge · archive and market | 1,060/1,454 (72.90%) | 1,054 | 91 | 589/818 | 589/818 |
| Winner | 5 | PyTorch neural network · margin · drop efficiency | 1,060/1,454 (72.90%) | 1,054 | 82 | 590/818 | 590/818 |
| Spread | 1 | Weekly ridge · score and market | 877/1,541 (56.91%) | 854 | 1,211 | 690/1189 | 108/198 |
| Spread | 2 | Weekly ridge · score, archive and market | 875/1,541 (56.78%) | 854 | 1,211 | 690/1189 | 108/198 |
| Spread | 3 | agree with score5 else market · fallback half curve | 875/1,541 (56.78%) | 854 | 1,146 | 693/1189 | 112/198 |
| Spread | 4 | Weekly ridge · archive and market | 875/1,541 (56.78%) | 854 | 82 | 687/1189 | 108/198 |
| Spread | 5 | equal mix calibrated · fallback half curve | 868/1,541 (56.33%) | 854 | 1,148 | 686/1189 | 106/198 |
| Total | 1 | Saved team points with earlier-score fallback | 900/1,605 (56.07%) | 881 | 397 | 680/1206 | 99/189 |
| Total | 2 | PyTorch neural network · total · core all sources · 50.5% market-confidence ceiling · market fallback | 889/1,605 (55.39%) | 881 | 16 | 688/1206 | 100/189 |
| Total | 3 | PyTorch neural network · total · core all sources · 50.5% market-confidence ceiling · curve fallback | 888/1,605 (55.33%) | 881 | 1,380 | 686/1206 | 103/189 |
| Total | 4 | TensorFlow neural network · total · core all sources · 50.5% market-confidence ceiling · curve fallback | 887/1,605 (55.26%) | 881 | 1,380 | 685/1206 | 103/189 |
| Total | 5 | TensorFlow neural network · total · core all sources · 50.5% market-confidence ceiling · market fallback | 887/1,605 (55.26%) | 881 | 17 | 686/1206 | 99/189 |

[Ranked recipes, feature groups, fit history and fallbacks](ncaam/top-five.csv) · [Every held ballot and market control](ncaam/held-ballots.csv.gz) · [Every final and missing market](ncaam/every-final-market.csv.gz) · [Earlier-only weekly election](ncaam/weekly-election-control.csv) · [As-issued numeric forecast errors](ncaam/timely-source-score-errors.csv) · [Independent verification](ncaam/verification.json)

## Women’s Division I

| Market | Rank | Model or policy | Correct / graded | Kalshi | Direct | Exact correct / graded | Certified or verified correct / graded |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| Winner | 1 | Linear regression · margin · core all sources · 60.0% market-confidence ceiling · market fallback | 263/322 (81.68%) | 259 | 9 | 160/196 | 160/196 |
| Winner | 2 | 195 earlier feature 120m stack residual | 263/322 (81.68%) | 259 | 322 | 158/196 | 158/196 |
| Winner | 3 | residual 28d 8 2 | 263/322 (81.68%) | 259 | 237 | 158/196 | 158/196 |
| Winner | 4 | Linear regression · margin · core all sources · 65.0% market-confidence ceiling · curve fallback | 263/322 (81.68%) | 259 | 144 | 160/196 | 160/196 |
| Winner | 5 | Calibrated forecast + isotonic · win · calibrated constituent forecasts · 70.0% market-confidence ceiling · curve fallback | 263/322 (81.68%) | 259 | 144 | 160/196 | 160/196 |
| Spread | 1 | Linear regression · margin · core all sources · 55.0% market-confidence ceiling · market fallback | 285/438 (65.07%) | 282 | 24 | 251/374 | 58/102 |
| Spread | 2 | Calibrated forecast + integer residual · margin · calibrated constituent forecasts · 55.0% market-confidence ceiling · market fallback | 285/438 (65.07%) | 282 | 24 | 251/374 | 58/102 |
| Spread | 3 | equal family | 283/438 (64.61%) | 282 | 305 | 249/374 | 55/102 |
| Spread | 4 | team preset 16 | 283/438 (64.61%) | 282 | 282 | 249/374 | 55/102 |
| Spread | 5 | Random forest · margin · core all sources · 52.5% market-confidence ceiling · market fallback | 283/438 (64.61%) | 282 | 12 | 249/374 | 55/102 |
| Total | 1 | Prior-season election · saved forecast | 332/519 (63.97%) | 326 | 138 | 259/377 | 43/71 |
| Total | 2 | Same-law mean | 331/519 (63.78%) | 326 | 136 | 258/377 | 43/71 |
| Total | 3 | issued else market | 331/519 (63.78%) | 326 | 134 | 259/377 | 43/71 |
| Total | 4 | Extra Trees · total · core all sources · 100.0% market-confidence ceiling · market fallback | 331/519 (63.78%) | 326 | 69 | 259/377 | 42/71 |
| Total | 5 | Random forest · total · core all sources · 60.0% market-confidence ceiling · stack16 fallback | 330/519 (63.58%) | 326 | 313 | 258/377 | 43/71 |

[Ranked recipes, feature groups, fit history and fallbacks](ncaaw/top-five.csv) · [Every held ballot and market control](ncaaw/held-ballots.csv.gz) · [Every final and missing market](ncaaw/every-final-market.csv.gz) · [Earlier-only weekly election](ncaaw/weekly-election-control.csv) · [As-issued numeric forecast errors](ncaaw/timely-source-score-errors.csv) · [Independent verification](ncaaw/verification.json)

## What a forecast uses

The men's weekly score model combines two executable buy prices with a scoring-margin probability. That probability uses earlier released scores, five-game shrinkage toward the NCAA scoring average, offense and defense by opponent, a home-court adjustment when the venue is known, and an earlier residual scale. The ridge correction uses at least 32 earlier settlements and is locked on Pacific Monday. On future games with quotes taken before their game week begins, the registered fallback uses the matched market. Men’s totals use saved team points on eligible provider markets, then earlier scores. Women’s winner and spread leaders test a frozen 204-input linear margin forecast when market confidence falls within the registered ceiling. On women’s totals, the prior-season election selected the signed forecast. It used the control when the saved total was unavailable.

Original calibrated score laws, actual point-based side decisions and market-adjusted decisions retain their separate definitions. The original fit receipts and feature catalogues identify the ordered input columns for all 12 ranked settings with signed raw-feature selections. They also identify the 204 source columns behind the women’s isotonic win forecast. The other entries document their policy inputs or upstream forecasts. The two distinct 204-column rosters cover opponent and schedule history, efficiency, shot quality, availability and score history. The men’s 193-column ablation omits all 11 efficiency-group inputs. A recorded column can be missing in a particular game.

[Ordered source and engineered columns, groups and transformations](feature-dictionary.csv) · [Input bindings and decision rules for all 30 ranked entries](ranked-feature-bindings.csv)

## Cross-sport review through entry 225

Entries 218–220 returned NCAA weekly probability calibrations, earlier-season elections and archive-to-score fallback ideas already tested independently in the two NCAA panels. Entry 223 received NCAA’s conjunction of three verified markets and strict original-score roster, already studied on 47 men’s and 13 women’s games. Entry 224 separated the selected football score head from the issued market policy. We applied that distinction to original college game-level point projections with verified feature and issue clocks and published the numerical errors above.

NFL entry 225 separated the archived evidence from current serving availability and advanced an expanding earlier-only nominal election. Both divisions now publish the earlier-settled Monday election against the season-selected leader on all eligible, exact, and certified rows. We re-executed the six current serving equations against each original NCAA input and paired price. No NCAA held side changed. A separate [preregistered earlier-settled inverse Extra Trees study](../2026-12-08-reviewed-225-transfer/README.md) subsequently tested the inverse mechanism on each NCAA division. It preserved all six leaders. The two women’s ordinary Extra Trees settings with 331/519 reproduced the fourth-ranked ballot on all 519 contracts.

Men had 195 timely paired score forecasts. Mean absolute error was 11.73259 points for margin and 17.82671 for total. The newly issued reviewed board changed 33 earlier priced sides.

Women had 176 timely paired score forecasts. Mean absolute error was 14.38941 points for margin and 11.8074 for total. The newly issued reviewed board changed 11 earlier priced sides.

[Historical feature, calibration and ensemble coverage](../2026-12-08-through-213/historical-methods.md) · [Original college score law and verified three-market study](../2026-12-08-through-213/post213/README.md) · [Weekly dashboard](../../dashboard/README.md)
