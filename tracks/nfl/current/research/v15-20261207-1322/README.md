# NFL research chapter · December 7, 2026

The owner run finished at 1:20 p.m. Pacific with **18 newly graded historical contracts**. It raised 2025 coverage to 117 of 855 game-markets across 66 of 285 fixtures. For the 192 completed 2026 games, the registered weekly rule still scored **125/191 winners, 94/192 spreads and 105/192 totals**. The fixed Kalshi control scored 129, 99 and 101 on those exact contracts. None of these three records reaches 70%.

[December 7–14 picks and prices](latest-pregame.md) · [Frozen validation leaders on the same contracts](frozen-leader-pregame.md) · [All 272 regular-season fixtures](../v15-validation/season-fixtures.csv) · [Missing and pending markets](../v15-validation/missing-games.csv) · [Following Monday–Sunday calendar](../v15-20261207-midday/following-week.md)

## 2026 held-week validation

Before each held week’s first cutoff, the registered rule used only previously settled results to choose among 320 winner, 400 spread or 160 total candidates. Its first four weeks used the market fallback. All 39 market-week decisions were checked against the first scheduled cutoff, and the 36 with an eligible prior settlement had a minimum 44-hour, 19-minute separation. These decisions are retrospective reconstructions. The research design had already seen 2026 results. [Weekly freezes and settlement clocks](../v15-20261207-midday/weekly-freezes.csv)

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

The week-block 95% intervals for the selected leaders’ advantage over Kalshi span −1.1 to +9.1 percentage points on observed spreads and −5.9 to +11.3 on observed totals. These intervals do not account for comparing multiple policies. The 15-game independent forward panel has zero settled games. No policy has established prospective superiority. [Matched scorecards, direct picks and fallbacks](validation-scorecard.csv) · [Independent cohort and commitments](frozen-leader-receipt.json)

## What qualifies a result

For each completed game, T−15 means scheduled kickoff minus 900 seconds. On spreads and totals separately, the selector maximizes the smaller reciprocal native buy ask, then the larger payout, then uses the ascending ticker. There is no payout floor or cap. The fixed control takes the shorter-payout side of the very same contract, with native NO on an exact tie.

Of 272 scheduled 2026 regular-season fixtures, 192 are complete and 80 are upcoming. The Giants–Commanders tie leaves 191 binary outright grades. Every final has an observed spread and total. Evidence proves the selected contract ranked first across the available menu on 178 spreads and 175 totals. Fourteen spread menus and seventeen total menus still have a potentially better rival. Those 31 gaps span 26 distinct games. The 13 postseason slots enter the fixture ledger when teams and games are identified. [Schedule witnesses](../v15-20261207-midday/schedule-witnesses.csv) · [Outstanding native rivals](../v15-20261207-midday/rival-evidence.csv) · [Postseason calendar](../t15-20261206/POSTSEASON_CALENDAR_AUDIT.md)

The twelve original December 6 score forecasts existed before cutoff. Eleven contract decisions were reconstructed after settlement. The Houston–Pittsburgh side issue came 78.824 seconds after cutoff and before kickoff. The verified on-time side count in the registered full-season replay is zero. The issued forecast, cutoff, contract-specific side and settlement each keep their own clocks. [Completed-game issue ledger](../v15-20261207-midday/completed-issue-clocks.csv)

## 2025 historical validation

The frozen 2024-only NFL model covered 117 of 855 possible 2025 game-market grades. The 18 new grades added 17 winners and one total. The winner model and Kalshi each got nine of those 17 new winners correct. The new total went to Kalshi. Spread evidence and results stayed at their prior counts.

| Market and coverage | Model | Accuracy (95% Wilson) | Kalshi | More correct for 70% |
|---|---:|---|---:|---:|
| Winner, observed and certified | 34/56 | 60.7% (47.6–72.4%) | 34/56 | 6 |
| Spread, observed | 17/38 | 44.7% (30.1–60.3%) | 18/38 | 10 |
| Spread, certified | 16/33 | 48.5% (32.5–64.8%) | 16/33 | 8 |
| Total, observed | 12/23 | 52.2% (33.0–70.8%) | 15/23 | 5 |
| Total, certified | 12/22 | 54.5% (34.7–73.1%) | 14/22 | 4 |

The remaining 738 rows include 626 awaiting native source evidence, 100 deferred by the shared source limit, six missing a prior kickoff witness and six with unresolved historical evidence. The three inspected 2024 native series yielded zero matched games across 285 fixtures. That leaves the canonical 2024–25 two-season ranking unavailable. [2025 matched counts and paired differences](historical-2025-scorecard.csv) · [All 855 game-markets and their status](historical-2025-coverage.csv)

## Upcoming picks and production work

The 1:21:42 p.m. Pacific December 7 snapshots supported 46 of 48 markets across 16 upcoming games. The 1:22:41 p.m. issues include 45 saved-model picks and Jacksonville to win using the registered shorter-payout fallback. The exchange spread and total catalogs contained no Pittsburgh–Jacksonville event. One line changed since the owner return, New England +4.5 to +5.5. The 15-game frozen leader panel differs from the saved score model on eight spreads and six totals at these quotes.

For Dallas at Seattle, the saved score model gives Seattle 71.2%, Seattle −6.5 at 50.7%, and Under 51.5 at 73.0%. The frozen validation leaders give Seattle 72.4%, Dallas +6.5 at 54.1%, and Over 51.5 at 76.5%. Both sets refer to the same native contracts. Each is an early pregame issue. [Saved score-model board](latest-pregame.md) · [Frozen leader board](frozen-leader-pregame.md) · [Prior midday publication](../v15-20261207-midday/README.md)

Production completed all 1,990 scientific tasks, with nine newly processed and 1,981 reused. Across the entire invocation it completed 2,494 of 3,263 tasks, with 30 new and 2,464 reused. Zero tasks failed. Evidence blocked 43 and the source window deferred 726. The owner retained the partial result and exited before the next game. [Production return and verified source hashes](../v15-validation/sync-receipt.json)

Circa Week 13 closed December 5. Week 14 contest lines are scheduled for Thursday, December 10 around 10 a.m. Pacific. Its five-game card remains pending those official lines. [Contest and grading](https://www.circasports.com/circa-million) · [Official deadlines](https://www.circasports.com/support)
