# FBS 2026 season · V15 validation

Owner bounded qualification on the V158 production snapshot evidence as of 2026-12-07T02:04:48.014883+00:00. The schedule contains **949 fixtures**, including **901 completed**. The season includes postseason games played in January 2027.

| Market / selection proof | Final | Selected | Unresolved | Fixed model correct–wrong | Accuracy (95% Wilson) | Model / Kalshi correct (matched games) | Model only / Kalshi only | Extra correct for 70% |
|---|---:|---:|---:|---|---|---|---:|---:|
| Winner · established | 901 | 901 | 0 | 670–231 | 74.4% (71.4%–77.1%) | 558 / 591 (780) | 36 / 69 | 0 |
| Spread · certified | 901 | 613 | 288 | 309–304 | 50.4% (46.5%–54.4%) | 309 / 309 (613) | 162 / 162 | 121 |
| Total · certified | 901 | 557 | 344 | 257–300 | 46.1% (42.0%–50.3%) | 257 / 270 (557) | 130 / 143 | 133 |
| Spread · observed | 901 | 892 | 9 | 443–449 | 49.7% (46.4%–52.9%) | 443 / 453 (892) | 228 / 238 | 182 |
| Total · observed | 901 | 891 | 10 | 422–469 | 47.4% (44.1%–50.6%) | 422 / 444 (891) | 193 / 215 | 202 |

The fixed football model is the retained ridge score distribution with 160 local residuals. Each replay uses inputs available by the game cutoff. The certified rows require proof that no rival outranks the chosen pair. Observed rows include games where a better rival could still exist. The two populations overlap. Winner settlement follows the native outright contract, with a matched Kalshi control where the home contract has two verified T−15 asks.

Historical policy selection remains provisional wherever 2024 or 2025 validation lacks an authentic graded population. The earlier-settled weekly track chooses using prior settled games. The best-observed policy families use the 2026 validation results to rank candidates and are selection-exposed. Historical replays and forward issues have separate timing fields.

[Every fixture](season.csv) · [Coverage](coverage.csv) · [All validation scorecards](validation-scorecards.csv) · [Validation leaders and matched counts](validation-headlines.csv) · [Every target, pick and result](targets-and-picks.csv.gz)

[Today and the next seven days](upcoming.md) · [Postseason and open slots](postseason-and-upcoming.csv) · [NCAA census](official-ncaa.csv) · [Schedule sources](schedule-sources.json)

[Unresolved games](coverage-gaps.csv.gz) · [Individual rival quotes needed](rival-quote-gaps.csv.gz) · [Texas Tech–Utah native menus and settlement](texas-tech-utah.json) · [Local transfer tests](transfer-results.json)

## Earlier-settled weekly choices and selection-exposed results

| Market / proof | Earlier-settled weekly | Highest observed validation count | Trials in the unrestricted leaderboard |
|---|---:|---:|---:|
| Winner · established | 690 / 901 | 704 / 901 | 49 |
| Spread · certified | 298 / 613 | 331 / 613 | 49 |
| Total · certified | 269 / 557 | 285 / 557 | 18 |
| Spread · observed | 435 / 892 | 480 / 892 | 49 |
| Total · observed | 432 / 891 | 456 / 891 | 18 |

[Historical validation weights](historical-validation-weights.csv) · [Weekly policy choices](weekly-choices.csv) · [FBS and FCS subgroup coverage](fbs-fcs-validation.csv) · [Registered search](validation-registration.json)
