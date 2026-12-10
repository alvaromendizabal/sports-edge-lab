# NFL historical validation · nearest pregame market snapshot

[Open the current interactive game cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · Read the GitHub game cards (unavailable public artifact; original target: `../../upcoming-game-cards/README.md`)

The primary scorecard covers **all 192 completed games, all 576 game-markets and 575 binary grades**. For each fixture and market, the closest verified snapshot happened to fall exactly 15 minutes before kickoff. The Giants–Commanders tie accounts for the ungraded outright result. Every final has an observed spread and total.

All 576 market observations, reference clocks, selected timestamps, tickers and settlements (unavailable public artifact; original target: `nearest-pregame-census.csv`) · All 272 regular-season fixtures (unavailable public artifact; original target: `../v15-validation/season-fixtures.csv`) · Current pregame game cards (unavailable public artifact; original target: `../../upcoming-game-cards/README.md`)

## Earlier-settled weekly rule

| Market and scope | Weekly rule | Accuracy (95% Wilson interval) | Fixed shorter-payout control | Model only / control only correct | More correct for 70% |
|---|---:|---|---:|---:|---:|
| Winner | 125/191 | 65.4% (58.5–71.8%) | 129/191 | 3 / 7 | 9 |
| Spread, observed | 94/192 | 49.0% (42.0–56.0%) | 99/192 | 15 / 20 | 41 |
| Spread, market-wide certified | 86/178 | 48.3% (41.1–55.6%) | 91/178 | 15 / 20 | 39 |
| Total, observed | 105/192 | 54.7% (47.6–61.6%) | 101/192 | 31 / 27 | 30 |
| Total, market-wide certified | 92/175 | 52.6% (45.2–59.8%) | 89/175 | 29 / 26 | 31 |

The rule was frozen once per market and held week using earlier settlements. Its retrospective reconstruction used 39 market-week freezes. The independent 15-game prospective panel has zero settled games. Fourteen spread menus and seventeen total menus have a potentially better rival whose price remains unresolved. A binary winner tie and an unresolved market-wide ranking have different effects on the denominator.

Freeze dates and latest eligible earlier settlements (unavailable public artifact; original target: `../v15-20261207-midday/weekly-freezes.csv`) · Original forecasts, side decisions and issue clocks (unavailable public artifact; original target: `../v15-20261207-midday/completed-issue-clocks.csv`) · Original independent cohort (unavailable public artifact; original target: `../v15-20261207-1322/frozen-leader-receipt.json`)

## Choosing the historical snapshot

For each eligible source snapshot, measure the absolute difference between its observation time and scheduled kickoff minus 900 seconds. A snapshot must precede kickoff. On equal distances, use the later observation. The 2026 native return already contained a market state at distance zero for every completed game-market, so those source times also win under the nearest rule. A later-arriving receipt alone never makes a retroactively observed snapshot a pregame-issued pick. The exact-cutoff study remains available with its original target IDs.

At the selected observation, rank native spreads and totals separately by the larger **lower gross payout**, then the larger other payout, then ascending canonical ticker. Apply no floor. Both purchase sides must belong to the same native ticker and signed terms. Every policy and the fixed shorter-payout control use that same contract. Native NO resolves an exact control tie. A provider-only comparison must report its actual snapshot times, freshness, visible menu and any unresolved same-ticker side.

[Owner specification and target IDs](../../../../../protocols/v15/nfl/owner.md) · [Dated native exact-cutoff study and 2025 evidence](../v15-20261207-1322/README.md)

## Archived models and the separate 70% search

Thirty of 39 archived forecast streams supplied verifiable issue and publication times on 29 distinct fixtures, producing 2,585 stream–fixture–market joins. Winner directions came from the original issues. For spreads and totals, the archived score center was compared retrospectively with the selected line. When it landed exactly on the line, the registered fallback supplied the shorter-payout control. Nine streams lacked a compatible forecast or an earlier publication witness. Every row identifies the original issue, witness time and evaluation type.

On its 28 direct decisions per market, N048 current rolling scored 21 winners against 23 for the control, 10 spreads against 10, and 16 totals against 15. Full-panel rows include the registered fallback wherever a stream had no eligible archived prediction.

All archived streams and direct coverage (unavailable public artifact; original target: `legacy-source-coverage.csv`) · Original issue and witness clocks (unavailable public artifact; original target: `legacy-original-clocks.csv`) · Matched direct and full-population results (unavailable public artifact; original target: `legacy-scorecard.csv`)

The search examined 1,040 saved settings, including 880 original settings and 160 inverted-total negative controls. It evaluated 1,760 setting scores, 193 ablation rows and 1,560 weekly freezes. After reviewing results, the best fixed original winner setting was XGBoost at **133/191 (69.6%)**, one correct call below 70%. The top fixed original observed spread and total counts were 106/192 and 107/192. Their certified counts were 100/178 and 95/175. These post-review maxima have different eligibility from the registered held-week rule and the frozen forward panel.

The FBS-inspired opponent comparison produced 128/191 winners, 94/192 observed spreads for its best-opponent routing and 97/192 for pooled opponents. Both methods scored 101/192 observed totals. Its matched controls scored 129, 99 and 101 respectively. The 70% goal remains open in all three markets. Matched controls, held-week and fixed original settings, and opponent routing (unavailable public artifact; original target: `matched-archive-review.csv`)

## Combined historical sources and the 2025 return

The two sources support **289 of 855 possible 2025 game-markets across 188 of 285 completed fixtures**. Previously verified native selections supply 192 grades and the additional provider observations supply 97. The frozen 2024-only model scored 74/119 winners against 83/119 for the matched control, 44/90 observed spreads against 45/90, and 44/80 observed totals against 38/80. Native-certified coverage remains 119 winners, 36 spreads and 30 totals. The model and control each scored 18/36 certified spreads, and the model scored 16/30 certified totals against 17/30. The combined odds sources leave 566 of the 855 2025 game-markets unresolved. The 2024 inventory accounts for all 855 game-markets and has zero verified pairs.

| Independent Odds API comparison | Model | Fixed same-contract control | Model only / control only correct | Additional correct for 70% |
|---|---:|---:|---:|---:|
| 2025 winner | 0 graded | 0 graded | — | — |
| 2025 spread | 31/60 (51.7%) | 31/60 | 17 / 17 | 11 |
| 2025 total | 35/62 (56.5%) | 29/62 | 18 / 12 | 9 |
| 2026 winner | 0 graded | 0 graded | — | — |
| 2026 spread | 95/181 (52.5%) | 95/181 | 2 / 2 | 32 |
| 2026 total | 97/181 (53.6%) | 98/181 | 3 / 4 | 30 |

The provider returned paired market menus for 182 completed 2026 games. One Arizona–Los Angeles Chargers snapshot preceded the archived witness for the official kickoff. Its two candidate markets retain their evidence but are ineligible for this comparison. Ten other fixtures yielded no verified pair from the acquired provider snapshots. The resulting **181 games supplied 362 independently sourced market grades**. Eleven per market used a direct forecast and 170 used the fixed shorter-payout fallback. The team YES outcomes supplied by the provider use distinct native tickers, leaving no same-contract matched winner pair. All 192 fixtures remain in the primary combined-source ledger. Together the 2025 and 2026 provider-only comparisons supply 484 grades.

Of the 362 selected 2026 provider observations, 358 followed the 15-minute reference by up to 36 seconds and four preceded it. The earliest preceded that reference by 259,464 seconds (three days, 4 minutes and 24 seconds). Every selected observation preceded the official kickoff. Each clocked census retains the provider observation, bookmaker update, original kickoff witness and settlement. The exact native state remains closest for each 2026 primary market.

[Full provider supplement with the all-season census, source clocks and scores](../v15-odds-api-nearest-pregame-20261207/README.md) · Primary registered selector (unavailable public artifact; original target: `registered-nearest-scores.csv`) · All 39 held-week freezes (unavailable public artifact; original target: `registered-nearest-weekly-freezes.csv`) · [Earlier 182-menu candidate review](https://github.com/alvaromendizabal/sports-edge-lab/blob/1baa3e6a9fa54523b60d38a3bbef600ff298af28/tracks/nfl/current/research/v15-nearest-pregame-20261207/README.md#new-source-comparison-and-2025-return)

[Interactive game cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · GitHub game-card deck (unavailable public artifact; original target: `../../upcoming-game-cards/README.md`) · Qualified owner release (unavailable public artifact; original target: `../v15-release-ef4acc6b1310/README.md`)

## Full policy audit and verified 2025 checkpoint

The weekly policy audit replayed 1,040 saved settings, including 160 inverse-total negative controls. The fixed settings produced 1,760 market and population scores. The earlier-settlement comparisons produced 193 ablation and transfer scores and 1,560 weekly freeze records. Candidate identifiers are consistent across the score and freeze files. Fixed settings (unavailable public artifact; original target: `fixed-settings.csv`) · Weekly ablations and transfers (unavailable public artifact; original target: `weekly-ablations.csv`) · Weekly policy freezes (unavailable public artifact; original target: `weekly-policy-freezes.csv`)

The December 7, 4:04 p.m. Pacific checkpoint from the ongoing owner run contributed 69 additional historical grades beyond the previously verified 123. Replaying the source evidence recovered all 192 grades across 128 games. The 2025 frozen model scored 74/119 winners against 83/119 for Kalshi, 20/42 spreads against 20/42, and 16/31 totals against 18/31. The ledger accounts for all 855 game-markets in the 285-game schedule, including the reason for each ungraded entry. 2025 fixture-by-market coverage (unavailable public artifact; original target: `prior-season-coverage.csv`) · 2025 observed and certified scores (unavailable public artifact; original target: `prior-season-scores.csv`)

The highest individual inverted totals setting after reviewing all outcomes scored 122/192 (63.5%). Its weekly frozen selector scored 106/192 (55.2%) against 101/192. The direction was suggested after inspecting earlier 2026 results and remains a negative control. The original-direction fixed totals high was 107/192. Inverted settings key (unavailable public artifact; original target: `inverted-settings.csv`)
