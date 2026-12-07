# FBS 2026 season · V15 validation

Owner qualification evidence as of 2026-12-07T22:22:34.997206+00:00. The schedule contains **949 fixtures**, including **901 completed**. The season includes postseason games played in January 2027.

| Market / selection proof | Final | Selected | Unresolved | Fixed model correct–wrong | Accuracy (95% Wilson) | Model / Kalshi correct (matched games) | Model only / Kalshi only | Extra correct for 70% |
|---|---:|---:|---:|---|---|---|---:|---:|
| Winner · established | 901 | 901 | 0 | 670–231 | 74.4% (71.4%–77.1%) | 558 / 591 (780) | 36 / 69 | 0 |
| Spread · certified | 901 | 621 | 280 | 314–307 | 50.6% (46.6%–54.5%) | 314 / 315 (621) | 163 / 164 | 121 |
| Total · certified | 901 | 559 | 342 | 258–301 | 46.2% (42.1%–50.3%) | 258 / 271 (559) | 130 / 143 | 134 |
| Spread · observed | 901 | 897 | 4 | 446–451 | 49.7% (46.5%–53.0%) | 446 / 458 (897) | 229 / 241 | 182 |
| Total · observed | 901 | 892 | 9 | 422–470 | 47.3% (44.1%–50.6%) | 422 / 444 (892) | 193 / 215 | 203 |

The fixed football model is the retained ridge score distribution with 160 local residuals. Each replay uses inputs available by the game cutoff. The certified rows require proof that no rival outranks the chosen pair. Observed rows include games where a better rival could still exist. The two populations overlap. Winner settlement follows the native outright contract, with a matched Kalshi control where the home contract has two verified T−15 asks.

Historical policy selection remains provisional wherever 2024 or 2025 validation lacks an authentic graded population. The earlier-settled weekly track chooses using prior settled games. The best-observed policy families use the 2026 validation results to rank candidates and are selection-exposed. Historical replays and forward issues have separate timing fields.

[Every fixture](season.csv) · [Coverage](coverage.csv) · [All validation scorecards](validation-scorecards.csv) · [Validation leaders and matched counts](validation-headlines.csv) · [Every target, pick and result](targets-and-picks.csv.gz)

[Today and the next seven days](upcoming.md) · [Postseason and open slots](postseason-and-upcoming.csv) · [NCAA census](official-ncaa.csv) · [Schedule sources](schedule-sources.json)

[Unresolved games](coverage-gaps.csv.gz) · [Individual rival quotes needed](rival-quote-gaps.csv.gz) · [Texas Tech–Utah native menus and settlement](texas-tech-utah.json) · [Local transfer tests](transfer-results.json)

## Earlier-settled weekly choices and selection-exposed results

| Market / proof | Earlier-settled weekly | Highest observed validation count | Trials in the unrestricted leaderboard |
|---|---:|---:|---:|
| Winner · established | 690 / 901 | 704 / 901 | 49 |
| Spread · certified | 304 / 621 | 337 / 621 | 49 |
| Total · certified | 270 / 559 | 285 / 559 | 18 |
| Spread · observed | 438 / 897 | 482 / 897 | 49 |
| Total · observed | 432 / 892 | 456 / 892 | 18 |

[Historical validation weights](historical-validation-weights.csv) · [Weekly policy choices](weekly-choices.csv) · [FBS and FCS subgroup coverage](fbs-fcs-validation.csv) · [Registered search](validation-registration.json)

## Additional validation and source evidence

[legacy-distributions-source-audit.json](legacy-distributions-source-audit.json) · [legacy-distributions-validation.csv](legacy-distributions-validation.csv) · [legacy-distributions-by-release.csv](legacy-distributions-by-release.csv) · [shadow-summary.json](shadow-summary.json) · [shadow-fallback-summary.json](shadow-fallback-summary.json) · [archived-panel-validation.json](archived-panel-validation.json) · [archived-portfolio-validation.json](archived-portfolio-validation.json) · [archive-pool-scorecards.json](archive-pool-scorecards.json) · [archive-pool-registration.json](archive-pool-registration.json) · [native-enclosing-proof.json](native-enclosing-proof.json) · [score-transport-results.json](score-transport-results.json) · [score-transport-registration.json](score-transport-registration.json) · [batch-native-source.json](batch-native-source.json) · [latest-pregame-models.json](latest-pregame-models.json) · [weekly-switch-scorecards.json](weekly-switch-scorecards.json) · [held-week-logit-scorecards.json](held-week-logit-scorecards.json) · [held-week-ablations.json](held-week-ablations.json) · [v161-neighbor-scorecards.json](v161-neighbor-scorecards.json) · [v161-transfer-scorecards.json](v161-transfer-scorecards.json) · [v161-transfer-registration.json](v161-transfer-registration.json) · [v160-validation-scorecards.csv](v160-validation-scorecards.csv) · [v160-transfer-results.json](v160-transfer-results.json) · [v160-validation-registration.json](v160-validation-registration.json) · [v160-source-coverage.json](v160-source-coverage.json) · [v160-historical-ranking.csv](v160-historical-ranking.csv) · [v160-target-coverage.json](v160-target-coverage.json) · [v160-validation-picks.csv.gz](v160-validation-picks.csv.gz) · [v160-fold-receipts.json.gz](v160-fold-receipts.json.gz) · [v160-science-tests.json](v160-science-tests.json) · [v160-science-receipt.json](v160-science-receipt.json) · [v160-forward-freeze.json](v160-forward-freeze.json)

[Highest comparable held-game scores](season-leaders.json)

[Work completed in this invocation](invocation-results.json)
