# NFL validation and weekly picks through December 6

Through 192 finals, the highest observed records on chronological 2026 replays are **132/191 winners, 106/192 spreads and 107/192 totals**. The shorter-payout Kalshi side got 129, 99 and 101 right on the same contracts. The 2026 outcomes were available when researchers compared policies. No policy has established prospective superiority. One tied game has no team-winner grade.

| Market | Highest observed correct / graded | Accuracy and 95% Wilson interval | Matched Kalshi | Additional correct for 70% |
|---|---:|---|---:|---:|
| Winner | 132/191 | 69.1% (62.2–75.2%) | 129/191 | 2 |
| Spread, best observed contract | 106/192 | 55.2% (48.1–62.1%) | 99/192 | 29 |
| Spread, market-wide selection proven | 97/178 | 54.5% (47.2–61.6%) | 91/178 | 28 |
| Total, best observed contract | 107/192 | 55.7% (48.7–62.6%) | 101/192 | 28 |
| Total, market-wide selection proven | 96/175 | 54.9% (47.5–62.0%) | 89/175 | 27 |

Every final has a verified two-sided spread and total. Unresolved competing lines affect 14 spreads and 17 totals across 26 different games. The contract selector maximizes the lower unrounded gross payout of the native YES and NO asks at kickoff minus 900 seconds, then the higher payout, then uses ascending ticker. No floor or cap applies. The control picks the shorter payout and native NO on a tie.

All 272 fixtures (unavailable public artifact; original target: `season-fixtures.csv`) · Every missing proof and pending game (unavailable public artifact; original target: `missing-games.csv`) · Matched counts, intervals and fallbacks (unavailable public artifact; original target: `matched-leaders.csv`)

Additional bounded native reads revisited every outstanding spread and total. None of the 52 new responses supplied the missing cutoff observation or improved the price bounds enough to certify another menu. Each affected game retains its observed grade and its unresolved competing ticker.

All 31 unresolved game-markets, competitor tickers and native receipt hashes (unavailable public artifact; original target: `certificate-gap-audit.csv`) · Verification counts (unavailable public artifact; original target: `certificate-gap-audit.json`)

## Repricing the saved NFL forecasts

Before each evaluated week, the registered original-direction selector chose among previously saved forecasts using earlier settlements. The opening four weeks used the market fallback. Every subsequent grade includes any fallback required when a saved model lacked inputs. The table shows retrospective, held-week validation after earlier exposure to 2026. Each market was scored against its own matched control.

| Market | Saved selector correct / graded | Direct / fallback | Matched Kalshi | Model only / Kalshi only correct |
|---|---:|---:|---:|---:|
| Winner | 125/191 | 93 / 98 | 129/191 | 3 / 7 |
| Spread, best observed contract | 94/192 | 91 / 101 | 99/192 | 15 / 20 |
| Spread, market-wide selection proven | 86/178 | 91 / 87 | 91/178 | 15 / 20 |
| Total, best observed contract | 105/192 | 116 / 76 | 101/192 | 31 / 27 |
| Total, market-wide selection proven | 92/175 | 107 / 68 | 89/175 | 29 / 26 |

The original-direction selector considered 320 winner, 400 spread and 160 total choices. The separately registered inverse-direction totals diagnostic scored 106/192. Neither displaced the incumbent on a full observed population. The earlier 36-setting selector remains a separate comparison with 122/191 winners, 91/192 spreads and 95/192 totals.

Full-window saved-selector scores and Wilson intervals (unavailable public artifact; original target: `saved-weekly-primary.csv`) · Registered policies and matched comparisons (unavailable public artifact; original target: `saved-weekly-comparisons.csv`) · Earlier 36-setting selection rule (unavailable public artifact; original target: `../v15-validation-192-20261206/expanded-validation.csv`) · [NFL quarterback and cross-sport comparisons](../v15-forecast-validation-20261206-2210/README.md#what-the-additional-comparisons-established)

## NFL quarterback calibration

One additional rule replaced the quarterback model’s Gaussian score errors with observed pairs of home and away score errors from earlier weeks. It was registered at 10:44:42 p.m. Pacific before grading this comparison. The 2026 replays improved from 89 to 95 correct spreads and from 84 to 90 correct totals in 192 games. Kalshi got 99 and 101 right. On the expanded 2025 sample the rule scored 14/22 winners, 12/22 spreads and 12/22 totals. The controls scored 14, 11 and 14. The current leaders retain their roles.

Matched results, uncertainty and control comparisons (unavailable public artifact; original target: `qb-error-validation.csv`) · Registration, decision and result hashes (unavailable public artifact; original target: `qb-error-receipt.json`)

## Earlier-season validation

Bounded historical replay recovered three 2025 Carolina–Tampa Bay market grades. The official NFL schedule moved the game to January 3, 2026. Its native market identifiers retained January 4. The documented T−15 cutoff was 1:15 p.m. Pacific on January 3. The winner and total lines were certified across their menus. The chosen spread still has unresolved competing quotes. The frozen forecast picked Tampa Bay to win (correct), Tampa Bay −2.5 (wrong) and Under 41.5 (correct).

The latest production return had 59 grades in the initial 69 game-market panel. A bounded postseason replay added three grades and the Carolina–Tampa Bay recovery added three, bringing that panel to **65/69**. Coverage was then expanded to all 285 official 2025 fixtures across three markets. Repricing the additional 262 fixtures recovered one further grade. The model correctly picked the Chargers over Kansas City, and the shorter-payout side missed.

The **2025 full-season census is 66 graded game-markets out of 855**, with 22 grades in each market. Of the 789 ungraded cases, 779 await native cutoff evidence, six across two wild-card games have a kickoff clock conflict, and four have unresolved contracts or terms. The inspected 2024 series yielded zero matched grades across its 285 fixtures. The two-season historical ranking is unavailable.

| 2025 observed market | Frozen earlier-season model | Weekly quarterback model | NCAA two-point rule | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner | 15/22 | 14/22 | Outside scope | 14/22 |
| Spread | 11/22 | 11/22 | 12/22 | 11/22 |
| Total | 12/22 | 13/22 | 13/22 | 14/22 |

Eleven eligible methods per market were compared on identical fixture, contract and cutoff keys. The frozen model and the earlier-season score-and-rest model tied at 15/22 winners. The team-only football model had the highest observed spread and total counts, **15/22 in each (68.2%, 95% Wilson 47.3–83.6%)**. The team-only blend tied on totals. Each would need one more right for 70% on 22. Coverage is 22/285 per market, and selecting a variant after comparison does not establish the best policy across both historical seasons.

Within the fixed **2025 market-wide certified** tier, the same team-only football policy reached **14/20 spreads (70.0%)** and **15/21 totals (71.4%)**. The shorter-payout side scored 10/20 and 13/21, respectively. The Wilson 95% intervals are 48.1–85.5% and 50.0–86.2%. Only 20 spread and 21 total lines qualified out of 285 official games. The corresponding best-observed records are both 15/22 (68.2%). In the 2026 replays this same team-only policy got 88/192 spreads and 90/192 totals right. On the certified 2025 games, its paired gains/losses versus Kalshi were 6/2 on spreads and 5/3 on totals. Both week-block intervals for the advantage include zero. There is no proven-best policy. 2026 counterpart (unavailable public artifact; original target: `../v15-forecast-validation-20261206-2210/qb-score-validation.csv`)

All 33 observed comparisons (unavailable public artifact; original target: `historical-2025-matched-methods.csv`) · Matched certified comparisons and paired gains/losses (unavailable public artifact; original target: `historical-2025-certified-methods.csv`) · Every historical fixture and missing market (unavailable public artifact; original target: `historical-2024-2025-all-fixtures.csv`) · Complete 2025 registration and source counts (unavailable public artifact; original target: `historical-full-registration.json`) · Scores and intervals by cohort (unavailable public artifact; original target: `historical-2025-full-scores.csv`) · Weekly quarterback comparison (unavailable public artifact; original target: `qb-2025-full-validation.csv`) · NCAA transfer (unavailable public artifact; original target: `close-gate-2025-full-validation.csv`) · Carolina–Tampa Bay flex evidence (unavailable public artifact; original target: `flex-evidence.json`) · Original 23-game registered scorecard (unavailable public artifact; original target: `historical-2025-scorecard.csv`) · Four original source conflicts (unavailable public artifact; original target: `historical-2025-remaining-registered-gaps.csv`)

The FBS expanding-window weighting rule on the December 6 10:15 p.m. production inputs scored 127/191 winners, 90/192 spreads and 85/192 totals. Its earlier 192-game evaluation scored one additional spread. In that edition the NFL score-and-rest forecast for Houston–Pittsburgh was available directly. The production inputs used the rule’s registered market fallback for that component. This changed its side from Pittsburgh +1.5 (correct) to Houston −1.5 (wrong).

A subsequent bounded replay restored Houston’s official final to the score-and-rest inputs using the verified NFL final and native settlement. That returned the FBS rule to **91/192 spreads**. It retained 127/191 winners and 85/192 totals. The standalone score-and-rest model scored 87/192 spreads in that replay.

Repaired FBS comparison (unavailable public artifact; original target: `fbs-transfer-repaired-2026.csv`) · Repaired standalone score-and-rest results (unavailable public artifact; original target: `score-rest-repaired-2026.csv`) · Final and settlement hashes (unavailable public artifact; original target: `score-source-reconciliation.json`) · 10:15 p.m. FBS transfer replay (unavailable public artifact; original target: `fbs-transfer-2026.csv`) · Earlier FBS transfer results (unavailable public artifact; original target: `../v15-validation-192-20261206/transfer-pool-validation.csv`)

## December 6–13 picks

The eight Pacific calendar dates contain 27 fixtures and 81 named winner, spread and total sides. Eleven finished games have retrospective side replays. Houston–Pittsburgh has three late pregame decisions. The other 15 games have 45 early previews. The December 14 game appears separately. The early leader forecasts were frozen at 10:14 p.m. Pacific, and none of their games have settled.

The official NFL schedule was checked at 10:42 p.m. Pacific. Native Kalshi previews were refreshed between 10:43 and 10:44 p.m. Fifteen displayed price pairs changed from the 10:08 p.m. snapshot. The saved forecast now picks Over 45.5 (61.8%) for New Orleans at Carolina and Tampa Bay +2.5 (55.8%) at Baltimore. Dallas at Seattle has the next cutoff, Monday at 5:00 p.m. Pacific.

[Interactive side-by-side dashboard](index.html) · Every weekly pick and deadline (unavailable public artifact; original target: `weekly-picks.md`) · Prices, terms and original clocks (unavailable public artifact; original target: `weekly-picks.csv`) · Frozen leader previews (unavailable public artifact; original target: `../v15-forecast-validation-20261206-2210/leader-previews.md`) · Source and coverage receipt (unavailable public artifact; original target: `board-receipt.json`) · Previous 10:08 p.m. board (unavailable public artifact; original target: `../v15-forecast-validation-20261206-2210/weekly-picks.md`)

## Qualified owner executable

The owner’s SageMaker Space and durable upload produced the same SHA-256 at 10:57 PM Pacific on December 6. Cold qualification completed 352/352 scientific tasks and verified 2,229 returned files. Warm qualification completed 352/352 and verified 2,231 files. Both reproduced the matched scorecard. The owner controls the main launch.

Executable hash, qualification runs and verification (unavailable public artifact; original target: `release-verification.json`)

At 11:08 p.m. Pacific the subsequent owner release passed cold and warm checks in the owner Space. Each completed 352/352 scientific tasks. The reconstructed returns contained 2,232 and 2,234 files, respectively. The four allowable GitHub tables passed the declaration, size, hash and readback checks. The uploaded executable matched the verified bytes in the Space. Latest qualified executable and verification (unavailable public artifact; original target: `../v15-validation/release-verification.json`) · Rolling production publication receipt (unavailable public artifact; original target: `../v15-validation/sync-receipt.json`)
