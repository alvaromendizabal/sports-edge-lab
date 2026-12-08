# NCAA Division I basketball · December 7, 2026

The December 7–14 Pacific board contains 598 fixtures. The 7:07 p.m. Pacific edition includes new quotes for 43 pregame men’s fixtures. All 913 contemporaneous spread and total pairs were checked across bulk and event-level answers. At 7:14:28 p.m. Pacific the two affected totals were reissued. [Original and amended picks](pregame-issue-amendments.json) · [110 checked decisions and their sources](pregame-selected-offer-audit.csv). The women’s feed returned an empty current book at 7:05:56 p.m. Each game lists its picks, original clocks and any missing inputs.

| Division | Announced / final | Eight-day board | Season ledger | Matched validation |
|---|---:|---|---|---|
| Men | 6,087 / 2,011 | [319 games with picks and clocks](ncaam/picks-with-times.md) | [All fixtures](ncaam/fixtures.csv.gz) | [Exact T−15](ncaam/exact-regrade/README.md) · [Provider observations](ncaam/provider-scorecard.md) |
| Women | 5,786 / 1,961 | [279 games with picks and clocks](ncaaw/picks-with-times.md) | [All fixtures](ncaaw/fixtures.csv.gz) | [Exact T−15](ncaaw/exact-regrade/README.md) · [Provider observations](ncaaw/provider-scorecard.md) |

The men’s board issued 38 newly priced winners, 29 spreads and 43 totals. The women’s two current requests returned no games. The published women’s board carries 69 priced winners, three spreads and four totals from their original pregame issues. Unpriced winner forecasts are individually identified. [Pregame quote and issue audit](pregame-verification.json).

[Highest observed policies and matched Kalshi results](best-observed.md) · [Guarded executable and stage guide](launch.md) · [Last user-launched return](recovery.md) · [Delivery verification](verification.json)

## Original forecasts on exact-cutoff evidence

The tables use the 6:47 p.m. production cut of 2,011 men’s and 1,960 women’s finals. Grand Canyon’s 74–58 win later raised the women’s census to 1,961. It had no authenticated paired quote at T−15. The additional game changes no accuracy numerator or matched denominator. [Original picks, grades and gap](later-finals/2026-12-07-grand-canyon/README.md) · [All missing women’s provider inputs at the latest census](ncaaw/provider-gaps-latest.csv.gz). Both opposing asks on a native spread or total must be established at T−15. Certification additionally proves the highest smaller gross payout across the entire eligible menu, with the larger payout and then ticker breaking ties. Best-observed includes the certified subset. Selection has no payout floor or cap. The matched column shows model correct versus Kalshi correct on identical games and contracts.

| Division | Market | Graded target / finals | Original saved forecast correct / graded | Saved vs. Kalshi / matched |
|---|---|---:|---:|---:|
| Men | Verified winner | 1,548/2,011 | 109/156 | 79 vs. 86 / 119 |
| Men | Certified spread | 198/2,011 | 50/90 | 50 vs. 50 / 90 |
| Men | Best-observed spread | 1,189/2,011 | 88/152 | 88 vs. 86 / 152 |
| Men | Certified total | 189/2,011 | 17/40 | 17 vs. 23 / 40 |
| Men | Best-observed total | 1,206/2,011 | 65/153 | 65 vs. 81 / 153 |
| Women | Verified winner | 1,559/1,960 | 115/144 | 63 vs. 64 / 88 |
| Women | Certified spread | 102/1,960 | 24/36 | 24 vs. 19 / 36 |
| Women | Best-observed spread | 374/1,960 | 76/128 | 76 vs. 85 / 128 |
| Women | Certified total | 71/1,960 | 14/23 | 14 vs. 11 / 23 |
| Women | Best-observed total | 377/1,960 | 95/134 | 95 vs. 90 / 134 |

## Latest provider observation by T−15

A separate replay used the latest eligible The Odds API Kalshi snapshot by each completed game’s cutoff. Independent checking reproduced all 1,427 winners and 2,956 spread and total selections, including 306 selections from alternate menus. Across the latest 3,972 finals and three markets per game, 4,383 of 11,916 slots have a selected provider quote and 7,533 have a recorded source gap. All 4,383 selected provider quotes preceded the exact cutoff. The bulk and event-level menus disagreed on the best line 266 times. Rechecking their combined evidence at each cutoff preserved all 4,383 historical selections. [Comparison across every paid response](../research/2026-12-07-late/endpoint-audit/README.md) · [Individual response checks](../research/2026-12-07-late/pair-replay.json).

| Division | Market | Targets | Saved correct / graded | Saved vs. Kalshi / matched | Kalshi on all resolved controls |
|---|---|---:|---:|---:|---:|
| Men | Winner | 1,248 | 111/161 | 111 vs. 115 / 159 | 918/1,244 |
| Men | Spread | 1,132 | 89/152 | 89 vs. 78 / 150 | 618/1,123 |
| Men | Total | 1,378 | 73/165 | 71 vs. 92 / 163 | 707/1,352 |
| Women | Winner | 179 | 21/26 | 21 vs. 21 / 26 | 153/179 |
| Women | Spread | 157 | 12/26 | 12 vs. 13 / 26 | 89/152 |
| Women | Total | 289 | 24/35 | 24 vs. 20 / 35 | 144/260 |

[Men’s selected contracts](ncaam/provider-targets.csv) · [Men’s missing game–market inputs](ncaam/provider-gaps.csv.gz) · [Women’s selected contracts](ncaaw/provider-targets.csv) · [Women’s missing game–market inputs, including the later final](ncaaw/provider-gaps-latest.csv.gz)

## Historical models and transferred methods

The archive audit reopened 6,485 distinct signed forecast files and tested all 3,487 covering 2026–27 for timely inputs. Across 13,122 model and policy comparisons, 1,027 men’s files and 73 women’s files supplied at least one direct graded call, alongside 18 and one paired team-score recipes. Earlier validation covered feature selection, ablations, calibration, ensembles, blends and cross-sport policies. The new return retained earlier results and scored eight additional receiving policies per league across 128 combinations and 72,240 contract decisions. Their best 2026–27 results use this season for comparison and selection. [Signed archive tests](../research/2026-12-07-evening/results.md) · [Previously tested transfer policies](../research/2026-12-07/receiver-panel/README.md) · [Separate-team total validation](../research/2026-12-07-evening/separate-team-totals/README.md) · [New receiver results](../research/2026-12-07-late/README.md).

The prior-season checks comprise 268 tournament games plus a separate 775-game regular-season study. The regular-season dates supplied 343 provider-priced outcomes. The 2024–25 spread and total contracts were unlisted and these cohorts yielded no support for a two-season canonical champion. [Prior tournament checks](../research/2026-12-07/historical-tournament/README.md) · [Prior regular-season results and gaps](../research/2026-12-07-regular-season/README.md).

## Exact-price and settlement gaps for all finals

| Division | Market | Finals missing a grade | Evidence gap and game count |
|---|---|---:|---|
| Men | Verified winner | 463 | native winner identity missing (451), native and official settlement not jointly verified (11), unknown tip time (1) |
| Men | Certified spread | 1,813 | market-wide choice unresolved (991), as-of schedule witness missing (699), native event/menu mapping unavailable (66), known native event and schedule; paired ask recovery deferred (44), no verified two-sided cutoff quote (12), unknown tip time (1) |
| Men | Best-observed spread | 822 | as-of schedule witness missing (699), native event/menu mapping unavailable (66), known native event and schedule; paired ask recovery deferred (44), no verified two-sided cutoff quote (12), unknown tip time (1) |
| Men | Certified total | 1,822 | market-wide choice unresolved (1,017), as-of schedule witness missing (699), native event/menu mapping unavailable (56), no verified two-sided cutoff quote (49), unknown tip time (1) |
| Men | Best-observed total | 805 | as-of schedule witness missing (699), native event/menu mapping unavailable (56), no verified two-sided cutoff quote (49), unknown tip time (1) |
| Women | Verified winner | 401 | native winner identity missing (392), native and official settlement not jointly verified (9) |
| Women | Certified spread | 1,858 | as-of schedule witness missing (1,504), market-wide choice unresolved (272), native event/menu mapping unavailable (43), no verified two-sided cutoff quote (34), known native event and schedule; paired ask recovery deferred (5) |
| Women | Best-observed spread | 1,586 | as-of schedule witness missing (1,504), native event/menu mapping unavailable (43), no verified two-sided cutoff quote (34), known native event and schedule; paired ask recovery deferred (5) |
| Women | Certified total | 1,889 | as-of schedule witness missing (1,504), market-wide choice unresolved (306), no verified two-sided cutoff quote (54), native event/menu mapping unavailable (25) |
| Women | Best-observed total | 1,583 | as-of schedule witness missing (1,504), no verified two-sided cutoff quote (54), native event/menu mapping unavailable (25) |

Game-level ledgers identify every unresolved game. A missing contemporaneous schedule, a missing opposing ask and an incomplete menu each have a different effect on the target. The API observations and prior issues remain available at their own timestamps. [Men’s fixture-level native evidence](ncaam/exact-regrade/fixtures.csv.gz) · [Women’s fixture-level native evidence](ncaaw/exact-regrade/fixtures.csv.gz).
