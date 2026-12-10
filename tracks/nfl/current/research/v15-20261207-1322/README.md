# NFL research chapter · December 7, 2026

The owner run finished at 1:20 p.m. Pacific with **18 newly graded historical contracts**. It raised 2025 coverage to 117 of 855 game-markets across 66 of 285 fixtures. For the 192 completed 2026 games, the registered weekly rule still scored **125/191 winners, 94/192 spreads and 105/192 totals**. The fixed Kalshi control scored 129, 99 and 101 on those exact contracts. None of these three records reaches 70%.

December 7–14 picks and prices (unavailable public artifact; original target: `../v15-20261207-1341/latest-pregame.md`) · Frozen validation leaders on the same contracts (unavailable public artifact; original target: `../v15-20261207-1341/frozen-leader-pregame.md`) · All 272 regular-season fixtures (unavailable public artifact; original target: `../v15-validation/season-fixtures.csv`) · Missing and pending markets (unavailable public artifact; original target: `../v15-validation/missing-games.csv`) · Following Monday–Sunday calendar (unavailable public artifact; original target: `following-week.md`)

The post-production historical addendum recovered six additional playoff contracts, bringing the reviewed 2025 sample to **123/855**. [Two kickoff corrections and updated scores](#post-production-recovery-of-six-2025-playoff-grades)

## 2026 held-week validation

Before each held week’s first cutoff, the registered rule used only previously settled results to choose among 320 winner, 400 spread or 160 total candidates. Its first four weeks used the market fallback. All 39 market-week decisions were checked against the first scheduled cutoff, and the 36 with an eligible prior settlement had a minimum 44-hour, 19-minute separation. These decisions are retrospective reconstructions. The research design had already seen 2026 results. Weekly freezes and settlement clocks (unavailable public artifact; original target: `../v15-20261207-midday/weekly-freezes.csv`)

| Market and coverage | Weekly rule | Accuracy (95% Wilson) | Kalshi | Weekly rule only / Kalshi only correct | More correct for 70% |
|---|---:|---|---:|---:|---:|
| Winner, matched | 125/191 | 65.4% (58.5–71.8%) | 129/191 | 3 / 7 | 9 |
| Spread, observed | 94/192 | 49.0% (42.0–56.0%) | 99/192 | 15 / 20 | 41 |
| Spread, certified | 86/178 | 48.3% (41.1–55.6%) | 91/178 | 15 / 20 | 39 |
| Total, observed | 105/192 | 54.7% (47.6–61.6%) | 101/192 | 31 / 27 | 30 |
| Total, certified | 92/175 | 52.6% (45.2–59.8%) | 89/175 | 29 / 26 | 31 |

The registered rule gained four correct observed totals over Kalshi and lost five observed spreads and four winners. It made 91 direct spread decisions with 101 fallbacks and 116 direct total decisions with 76 fallbacks. On fallback games the two sides agree by construction. The largest observed gain among the tested policies was seven spreads and six totals over Kalshi. Even those retrospectively selected leaders need 29 and 28 additional correct decisions respectively to reach 70% on the same 192 games.

| Highest count after review | Correct / graded | Accuracy (95% Wilson) | Kalshi | Model only / Kalshi only correct | More correct for 70% |
|---|---:|---|---:|---:|---:|
| Team correction, winners | 132/191 | 69.1% (62.2–75.2%) | 129/191 | 4 / 1 | 2 |
| Team correction, observed spreads | 106/192 | 55.2% (48.1–62.1%) | 99/192 | 26 / 19 | 29 |
| Team correction, certified spreads | 97/178 | 54.5% (47.2–61.6%) | 91/178 | 25 / 19 | 28 |
| Compact portfolio, observed totals | 107/192 | 55.7% (48.7–62.6%) | 101/192 | 33 / 27 | 28 |
| Compact portfolio, certified totals | 96/175 | 54.9% (47.5–62.0%) | 89/175 | 32 / 25 | 27 |

The week-block 95% intervals for the selected leaders’ advantage over Kalshi span −1.1 to +9.1 percentage points on observed spreads and −5.9 to +11.3 on observed totals. These intervals do not account for comparing multiple policies. The 15-game independent forward panel has zero settled games. No policy has established prospective superiority. Matched scorecards, direct picks and fallbacks (unavailable public artifact; original target: `validation-scorecard.csv`) · Independent cohort and commitments (unavailable public artifact; original target: `frozen-leader-receipt.json`)

## What qualifies a result

For each completed game, T−15 means scheduled kickoff minus 900 seconds. On spreads and totals separately, the selector maximizes the smaller reciprocal native buy ask, then the larger payout, then uses the ascending ticker. There is no payout floor or cap. The fixed control takes the shorter-payout side of the very same contract, with native NO on an exact tie.

Of 272 scheduled 2026 regular-season fixtures, 192 are complete and 80 are upcoming. The Giants–Commanders tie leaves 191 binary outright grades. Every final has an observed spread and total. Evidence proves the selected contract ranked first across the available menu on 178 spreads and 175 totals. Fourteen spread menus and seventeen total menus still have a potentially better rival. Those 31 gaps span 26 distinct games. A follow-up rechecked all 31 events against both one-minute and hourly native candles. All 62 responses passed integrity checks. None established a previously missing cutoff pair that could certify a new selection. All 62 source observations (unavailable public artifact; original target: `2026-competing-event-candle-checks.csv`) The 13 postseason slots enter the fixture ledger when teams and games are identified. Schedule witnesses (unavailable public artifact; original target: `../v15-20261207-midday/schedule-witnesses.csv`) · Outstanding native rivals (unavailable public artifact; original target: `../v15-20261207-midday/rival-evidence.csv`) · [Postseason calendar](../t15-20261206/POSTSEASON_CALENDAR_AUDIT.md)

The twelve original December 6 score forecasts existed before cutoff. Eleven contract decisions were reconstructed after settlement. The Houston–Pittsburgh side issue came 78.824 seconds after cutoff and before kickoff. The verified on-time side count in the registered full-season replay is zero. The issued forecast, cutoff, contract-specific side and settlement each keep their own clocks. Completed-game issue ledger (unavailable public artifact; original target: `../v15-20261207-midday/completed-issue-clocks.csv`)

## 2025 historical validation

The frozen 2024-only NFL model covered 117 of 855 possible 2025 game-market grades. The 18 new grades added 17 winners and one total. The winner model and Kalshi each got nine of those 17 new winners correct. The new total went to Kalshi. Spread evidence and results stayed at their prior counts.

| Market and coverage | Model | Accuracy (95% Wilson) | Kalshi | More correct for 70% |
|---|---:|---|---:|---:|
| Winner, observed and certified | 34/56 | 60.7% (47.6–72.4%) | 34/56 | 6 |
| Spread, observed | 17/38 | 44.7% (30.1–60.3%) | 18/38 | 10 |
| Spread, certified | 16/33 | 48.5% (32.5–64.8%) | 16/33 | 8 |
| Total, observed | 12/23 | 52.2% (33.0–70.8%) | 15/23 | 5 |
| Total, certified | 12/22 | 54.5% (34.7–73.1%) | 14/22 | 4 |

The remaining 738 rows include 626 awaiting native source evidence, 100 deferred by the shared source limit, six missing a prior kickoff witness and six with unresolved historical evidence. The three inspected 2024 native series yielded zero matched games across 285 fixtures. That leaves the canonical 2024–25 two-season ranking unavailable. 2025 matched counts and paired differences (unavailable public artifact; original target: `historical-2025-scorecard.csv`) · All 855 game-markets and their status (unavailable public artifact; original target: `historical-2025-coverage.csv`)

## Post-production recovery of six 2025 playoff grades

Pregame publications from Pittsburgh and New England established the scheduled kickoff times for Houston–Pittsburgh and Los Angeles Chargers–New England. At each corrected T−15 the native record established the winner and the market-wide first-ranked spread and total. Six previously unresolved rows could then be graded on their genuine settlements. The follow-up preserved all 117 production grades and reproduced the same six additions in a second offline pass. The source recovery retained 76 native GET receipts. It brings the expanded historical sample to **123/855 game-markets across 68/285 fixtures**. The production receipt above remains the 117-grade edition.

| Market and coverage | Model | Accuracy | Matched Kalshi | More correct for 70% |
|---|---:|---:|---:|---:|
| Winner, observed and certified | 35/58 | 60.3% | 36/58 | 6 |
| Spread, observed | 18/40 | 45.0% | 20/40 | 10 |
| Spread, certified | 17/35 | 48.6% | 18/35 | 8 |
| Total, observed | 12/25 | 48.0% | 16/25 | 6 |
| Total, certified | 12/24 | 50.0% | 15/24 | 5 |

The six additions gave the model two correct calls and Kalshi five. One new winner and one new spread went to the model. Two winners, both spreads and one total went to Kalshi. Six unresolved historical evidence rows and 726 source-pending rows remain. Further recovery can change these estimates because most 2025 game-markets still lack a matched grade.

Post-production coverage of all 855 rows (unavailable public artifact; original target: `post-production-2025-coverage.csv`) · Matched scorecards and 95% intervals (unavailable public artifact; original target: `post-production-2025-scorecard.csv`) · Six recovered contracts and evidence hashes (unavailable public artifact; original target: `six-recovered-historical-markets.csv`)

[Steelers pregame schedule](https://www.steelers.com/news/steelers-vs-texans-how-to-watch-listen-to-the-game-x9085) · [Patriots pregame schedule](https://www.patriots.com/news/inactives-analysis-kayshon-boutte-harold-landry-iii-and-robert-spillane-all-active-for-the-patriots-wild-card-playoff-matchup-vs-chargers)

## Did earlier disagreements justify switching sides?

The challenger examined only games with an original, time-stamped pregame score distribution. A disagreement qualified when the score model chose the opposite side and its probability differed from the normalized native price by at least ten percentage points. Before each held week the rule counted earlier settled disagreements. It would switch away from the shorter-payout control only if the one-sided 90% Wilson lower bound for the model’s win rate on those disagreements exceeded 50%.

Across all 39 market-week freezes, the rule stayed with the shorter-payout side. It matched the control exactly at **129/191 winners, 99/192 observed spreads, 91/178 certified spreads, 101/192 observed totals and 89/175 certified totals**. The rule added zero correct calls and has zero independent graded games. The tested evidence supports retaining the existing policies. Five matched results (unavailable public artifact; original target: `challenger-results.csv`) · Prior settlements and decisions for every held week (unavailable public artifact; original target: `challenger-folds.csv`)

## Upcoming picks and production work

The 1:40:56 p.m. Pacific December 7 snapshots supported 46 of 48 markets across 16 upcoming games. The 1:41:11 p.m. issues include 45 saved-model picks and Jacksonville to win using the registered shorter-payout fallback. The exchange spread and total catalogs contained no Pittsburgh–Jacksonville event. The saved board changed four named selections since 1:22 p.m. and five since the owner return. Denver–New York and Indianapolis–Philadelphia moved on the total, while Houston–Washington and Indianapolis–Philadelphia moved on the spread. The 15-game frozen leader panel differs from the saved score model on seven spreads and six totals at these quotes.

For Dallas at Seattle, the saved score model gives Seattle 71.2%, Seattle −6.5 at 50.7%, and Under 51.5 at 73.0%. The frozen validation leaders give Seattle 72.4%, Dallas +6.5 at 54.1%, and Over 51.5 at 74.5%. Both sets refer to the same native contracts. Each is an early pregame issue. Current saved-model board (unavailable public artifact; original target: `../v15-20261207-1341/latest-pregame.md`) · Current frozen leader board (unavailable public artifact; original target: `../v15-20261207-1341/frozen-leader-pregame.md`) · 1:22 p.m. saved board (unavailable public artifact; original target: `latest-pregame.md`) · 1:22 p.m. frozen board (unavailable public artifact; original target: `frozen-leader-pregame.md`) · [Prior midday publication](../v15-20261207-midday/README.md)

Production completed all 1,990 scientific tasks, with nine newly processed and 1,981 reused. Across the entire invocation it completed 2,494 of 3,263 tasks, with 30 new and 2,464 reused. Zero tasks failed. Evidence blocked 43 and the source window deferred 726. The owner retained the partial result and exited before the next game. Production return and verified source hashes (unavailable public artifact; original target: `../v15-validation/sync-receipt.json`)

Circa Week 13 closed December 5. Week 14 contest lines are scheduled for Thursday, December 10 around 10 a.m. Pacific. Its five-game card remains pending those official lines. [Contest and grading](https://www.circasports.com/circa-million) · [Official deadlines](https://www.circasports.com/support)

## Qualified owner release

The owner Space passed cold and warm qualification with the same 4,841,444-byte executable. The cold check processed 382 archived selections and the warm check reused all 382. Both exit codes were zero. The guarded main launch belongs to the owner. Release verification (unavailable public artifact; original target: `qualified-release.json`) · Terminal output, CLI options and counter definitions (unavailable public artifact; original target: `owner-progress.md`)
