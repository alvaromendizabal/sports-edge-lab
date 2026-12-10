# NFL at T−15 with no payout floor
**191 completed games, December 6, 2026, 4:50 p.m. Pacific schedule snapshot.** The season ledger covers all 272 regular-season fixtures. The remaining 81 fixtures were ungraded at this snapshot. Postseason matchups will enter when played.

The existing spread policy got **103/191 (53.93%)** and the original-direction total policy got **102/191 (53.40%)** on the best observed native pair in every completed game. The shorter-payout market controls got 99/191 and 101/191 respectively. With enough evidence to prove the winning pair across the entire menu, spreads scored **98/177 (55.37%)** and totals **94/174 (54.02%)**. All 191 games have a verified contract menu. A missing T−15 price on a competing contract can still change the selection for 14 spreads and 17 totals. The all-game table includes those rows under a separate observed-pair target ID.

Winner rules continue to cover every game with a verified winner market. The existing winner policy has **133 correct, 57 wrong and one NFL tie** across 191 completed games. Its graded accuracy is **70.00% (133/190)**. The shorter-payout winner control is **129/190 (67.89%)**.

Houston at Pittsburgh · cutoff picks for Sunday night (unavailable public artifact; original target: `houston-pittsburgh.md`) · All 272 fixtures, three markets and T−15 deadlines (unavailable public artifact; original target: `all-fixtures.csv`) · Scorecard data (unavailable public artifact; original target: `scores.csv`) · Target definition (unavailable public artifact; original target: `target.md`) · [Exact selector](selector.py)

## Side decisions on identical lines

A pair belongs to one strike and ticker. Select the largest smaller payout, then the largest other payout, then the ascending ticker. All computations use exact rational ask values. The market control picks the higher purchase ask, which pays less, and chooses native NO on a tie. Direct and fallback counts describe the side policy on the graded population. The paired disagreement column lists model-only correct and control-only correct. The 95% Wilson intervals describe graded rows and omit extra uncertainty from 2026 policy selection. The 70% column counts how many incorrect calls would have to become correct at the same denominator.

| Market | Population | Policy | Correct / graded | 95% interval | Direct/fallback | Paired disagreement | More for 70% |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Spread | market-wide best proven | R11 spread hybrid | 98/177 (55.37%) | 48.0–62.5% | 167/10 | 46/39 | 26 |
| Spread | market-wide best proven | shorter-payout control | 91/177 (51.41%) | 44.1–58.7% | 177/0 | 0/0 | 33 |
| Spread | best observed, all finals | R11 spread hybrid | 103/191 (53.93%) | 46.8–60.8% | 180/11 | 47/43 | 31 |
| Spread | best observed, all finals | shorter-payout control | 99/191 (51.83%) | 44.8–58.8% | 191/0 | 0/0 | 35 |
| Total | market-wide best proven | R11 original-direction totals hybrid | 94/174 (54.02%) | 46.6–61.3% | 164/10 | 44/39 | 28 |
| Total | market-wide best proven | shorter-payout control | 89/174 (51.15%) | 43.8–58.5% | 174/0 | 0/0 | 33 |
| Total | market-wide best proven | inverted totals diagnostic | 110/174 (63.22%) | 55.8–70.0% | 164/10 | 53/32 | 12 |
| Total | best observed, all finals | R11 original-direction totals hybrid | 102/191 (53.40%) | 46.3–60.3% | 180/11 | 47/46 | 32 |
| Total | best observed, all finals | shorter-payout control | 101/191 (52.88%) | 45.8–59.8% | 191/0 | 0/0 | 33 |
| Total | best observed, all finals | inverted totals diagnostic | 122/191 (63.87%) | 56.9–70.4% | 180/11 | 57/36 | 12 |

The upside-down totals diagnostic evaluates a separately registered reversal of the model's Over probability with its own decision threshold. It correctly called 122 of the 191 observed totals (63.87%). The original direction and diagnostic were already exposed to 2026 outcomes. These are retrospective comparisons. Neither has demonstrated 70% on future totals. Historical policy selection for this target remains provisional until both the 2024 and 2025 validation seasons have verified coverage.

## Detroit at Atlanta

At 9:45 a.m. Pacific on December 6, the verified menu included 19 totals. At 53.5, Over asked $0.54 and paid 50/27 (1.85185×). Under asked $0.47 and paid 100/47 (2.12766×). At 56.5, Over asked $0.45 and paid 20/9 (2.22222×). Under asked $0.56 and paid 25/14 (1.78571×). The 53.5 pair has the higher weaker-side payout. Its native ticker was `KXNFLTOTAL-26DEC06DETATL-54`. Detroit won 20–12. The 32 combined points settled the native contract NO, so Under 53.5 won. The registered shorter-payout fallback picked Over and missed. This game previously had no qualifying total at a 1.86× floor.

For Denver–San Francisco, the best observed spread was San Francisco −2.5 at $0.56 (1.78571×) against Denver +2.5 at $0.45 (2.22222×). The Denver −1.5 rival had an incomplete T−15 quote, so that game belongs to the observed-pair comparison only.

## Evidence and scope

Both official native catalog partitions were exhausted per event, contracts were deduplicated by ticker and the native full-game terms, two named sides, lifecycle and cutoff were checked. Each chosen pair has an authenticated positive, noncrossed book at the cutoff. Other contracts with missing quotes may be ruled out by exchange price bounds only if no feasible pair could beat the selected contract. No hourly range was turned into an executable point price. The archive was reopened for every fixture. A targeted 152-request check of rival candles used event, batch, live and historical endpoints. All graded outcomes agree with official final scores and native contract settlements.

The 2026 comparisons reuse the existing R11 spread and original-direction total policies, with their registered market fallback. The 11 Sunday extensions in the all-game comparison use that fallback. Repricing used the original fitted weights and transforms where needed. No new model was fitted, no grid was searched for this target, and a new total-side reversal was not chosen after seeing these results. The earlier owner campaign compared 800 spread, 320 total and 640 winner policy settings under earlier targets. Full-population coverage of an observed quote and proof of the globally best contract are recorded separately. The prior 1.86 and 1.80 studies (unavailable public artifact; original target: `../r11-20261206/payout-floor-comparison.md`) retain their original definitions.

The official season snapshot, target seal and decision seal have SHA-256 hashes `46c172ff2dd3dff7190bed7807f466a6daf0d5a1ead2bf0ffd146d79a3470982`, `1b2ce61e60f177bc940dc84eef55d72e701a1c786d9ac8274c6dc10b3b2b8c7b` and `b8f8be188e04c3972a88434a9877ac2635bf77c819bba6c5f64c9ae8acbe9638`. Signed sides, exact fractional asks, native settlement and selected-source hashes appear on each completed spread and total row. Official source references are [the NFL schedule](https://www.nfl.com/schedules/2026/by-week/week-13) and [Kalshi's binary order book](https://docs.kalshi.com/getting_started/orderbook_responses).
