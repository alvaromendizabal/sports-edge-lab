# NCAA scorecards through transfer 213

[Subsequent NFL 214 and NBA 215 receiving results, including all three markets on the same verified fixtures](post213/README.md)

[Which historical features, ablations, ensembles, calibrations and cross-sport methods had enough direct NCAA evidence?](historical-methods.md)

The weekly college score correction took first place on the men's winner and spread panels. It added one correct winner and two correct spreads over the previously published leaders on identical contracts. It fitted a price adjustment each Monday using only settlements already witnessed. Model choice across the whole season is retrospective. There are zero independently issued decisions for the new policies.

| Division | Market | Best observed | Same-contract Kalshi | Exact quote, best vs Kalshi | Verified winner or certified full menu, best vs Kalshi |
| --- | --- | ---: | ---: | --- | --- |
| Men | Winner | **1,062/1,454 (73.0%)** | 1,054/1,454 | 592 vs 586 of 818 | 592 vs 586 of 818 |
| Men | Spread | **877/1,541 (56.9%)** | 854/1,541 | 693 vs 671 of 1,189 | 113 vs 100 of 198 |
| Men | Total | 900/1,605 (56.1%) | 881/1,605 | 688 vs 680 of 1,206 | 108 vs 99 of 189 |
| Women | Winner | 263/322 (81.7%) | 259/322 | 160 vs 156 of 196 | 160 vs 156 of 196 |
| Women | Spread | 285/438 (65.1%) | 282/438 | 251 vs 248 of 374 | 62 vs 55 of 102 |
| Women | Total | 332/519 (64.0%) | 326/519 | 259 vs 254 of 377 | 47 vs 40 of 71 |

The independent exact and certified columns each rank all registered candidates on their own subset. No exact or certified leader was displaced. On the broad panel, the men's total leader uses saved points followed by the chronological score reconstruction. The women's linear margin model and market fallback lead winners and spreads, with respective market-implied confidence ceilings of 60% and 55%. The earlier-season residual election leads women's totals. The two new men's winners tie at 1,062. The simpler weekly score correction supplies the displayed ballot. None of the four spread and total leaders reached 70%.

| Division | All games including each missing market | Leaders, intervals and previous scores | New challenger cards, directions and clocks |
| --- | --- | --- | --- |
| Men | [6,042 slots, 4,600 graded](ncaam/unified-season-games.csv.gz) | [Three leaders with underlying controls](ncaam/unified-season-leaders.csv) | [81 cards](ncaam/transfer213-cards.csv) · [41,400 directions](ncaam/transfer213-votes.csv.gz) · [Weekly fits](ncaam/transfer213-locks.csv) |
| Women | [5,901 slots, 1,279 graded](ncaaw/unified-season-games.csv.gz) | [Three leaders with underlying controls](ncaaw/unified-season-leaders.csv) | [81 cards](ncaaw/transfer213-cards.csv) · [11,511 directions](ncaaw/transfer213-votes.csv.gz) · [Weekly fits](ncaaw/transfer213-locks.csv) |

## How the men's leaders changed

At T−120, the NCAA shrink-five scoring forecast and earlier observed forecast-error scale supplied the numerical probability of winning or covering the selected line. A weekly ridge-penalized logistic correction added that signal to the two-sided market probability. It required 32 earlier settled contracts at a Pacific Monday lock. The initial weeks used the 2025–26 price intercept. No base forecast was refitted. On the winners it reversed 23 previous misses but lost 22 previous correct picks. On spreads it reversed 157 misses and lost 155 previous correct picks. Against Kalshi the corresponding disagreements were 20–12 and 178–155. The 95% Wilson accuracy intervals were 70.7–75.3% and 54.4–59.4%. The weekly block paired advantage intervals were −0.21 to +1.27 and −1.23 to +4.22 percentage points. Comparative superiority remains unproven.

## Which transfers ran

| Register entries | NCAA observations |
| --- | --- |
| 201–202, 205, 209 | NFL and FBS received NCAA's archived point-component fallback. The prior college study graded all 2,014 men's and 1,967 women's outright results plus each priced market. The college trade-only instrument audit is separate from two-sided price controls. [All-fixture committee and fallback study](../2026-12-08-archive-committees-200/README.md) |
| 203–204, 206–207, 211 | The signed earlier NCAA three-family election used 365 prior prices over two competitions and 35,178 held votes. FBS 211 applies the same prior-nominee election to football-specific members. [NCAA earlier-nominee study](../2026-12-08-archive-committees-200/post200/README.md) |
| 208, 210 and 213 | Both competitions ran their own weekly numerical score, signed archive-family and joint corrections. The signed prior-season table carries numerical market prices and directions. It lacks the matching NCAA shrink-five residual-scale/score probability needed for a prior-year continuous regression. Historical phases contain other sport models, including four-game tournament scores. The 365 witnessed prior price records support the price-intercept ablation. The football score/rest coefficients and NBA Huber distributions remain specific to the donor sport. |
| 212–213 | Repriced the 2,497 men's and 990 women's frozen archived objects and allowed canonical-track members committed in time for the receiving forecast. An unambiguous parent rule reunites raw and calibrated archive variants. The complete two-family median required linear plus Extra Trees. The next variants also required PyTorch and histogram gradient boosting. Women's joint support was 62 winners, 85 spreads and 93 totals for two families, and zero for the three- and four-family variants. All 162 aggregate cards retain full denominators with explicit direct and fallback results. The archive labels the previously examined feature objects as unqualified reconstructions. |

Both owners repriced previously saved forecasts before new acquisition, at 20:23:18Z for men and 20:23:10Z for women on December 8. All 5,879 selected two-sided prices, settlement controls, quote clocks, snapshot clocks and identifiers were independently joined back to the original signed rows. There were 6,064 missing game/markets. The verifier recounted the 52,911 held directions and 126 weekly fit records. Flipping the last held week's outcomes changed zero votes in either competition. The issue column identifies any actual earlier college score forecast. The separate receiving-policy issue column is blank for every newly reconstructed comparison. [Frozen receiving registration](registration.md) · [Independent verifier](verify.py) · [Verification results](verification.json)

[Follow-up on all 34 historical subscriber start or schedule-witness discrepancies](historical-clock-audit.md) · [Global NCAA receiving results 216–217](https://github.com/alvaromendizabal/sports-edge-lab/commit/5a961ad4ea082e0e02ef7f0994c4896e4186b2e7)
