# Saved football models, bookmaker lines and preseason conference alignment

On 901 completed 2026 games, a three-model comparison tested whether a historical football score error transfers better from games played under similar conditions. The bookmaker input was a dated DraftKings home spread. Each game was graded on its signed Kalshi contract at exact T−15. The prior-season experiment selected one recipe per market from its 2025 results.

| 2026 market | Fixed correct | Selected on 2025 | Matched selected model / Kalshi | Highest observed among 57 recipes | Direct calls / games |
|---|---:|---:|---:|---:|---:|
| Winner | 670/901 | 693/901 | 579 / 591 on 780 | 704/901 | 866/901 |
| Certified spread | 330/658 | 333/658 | 333 / 331 on 658 | 351/658 | 626/658 |
| Certified total | 284/606 | 288/606 | 288 / 300 on 606 | 309/606 | 577/606 |
| Observed spread | 446/897 | 450/897 | 450 / 458 on 897 | 475/897 | 863/897 |
| Observed total | 422/892 | 428/892 | 428 / 444 on 892 | 453/892 | 857/892 |

The highest observed winner used the ridge model trained on football since 2020 and moved its projected home margin halfway toward the dated DraftKings spread. It tied the previously reported high of 704/901. On the original paired winner benchmark it scored 590 to Kalshi’s 591 on 780. On the expanded winner benchmark it scored 621 to 620 on 816. Selecting after viewing 2026 results exposes that maximum to 57 comparisons. The 2025-selected winner used the primary recipe and a fully football-derived center.

## Paired feature removals

The primary recipe used the 2020 ridge, 192 earlier games, projected margin and total, absolute favorite size, signed model–DraftKings disagreement, and conference matchup type. Each removal kept the original model, historical eligibility, neighborhood size, forced fallback and held contracts fixed. A changed feature can change which earlier football games supply score residuals.

| 2026 population | Primary | Remove conference type | Remove both bookmaker features |
|---|---:|---:|---:|
| Winner (901) | 693 | 696 | 665 |
| Certified spread (658) | 327 | 341 | 319 |
| Certified total (606) | 280 | 290 | 290 |

Adding the sportsbook features improved this primary winner by 28 calls and the certified spread by eight. It cost ten certified totals on the same contracts. Adding the conference term cost three winners, 14 spreads and ten totals. This comparison measures an isolated change to this score distribution. It supplies evidence for how to construct a model and which features to carry forward.

## Source clocks and reproduction

Five preseason membership tables were recovered at immutable revisions dated before the held seasons. The 2026 source was dated July 14 and covered all 138 listed FBS programs. Explicit name aliases link the historical roster to the game schedule. Rows with only one identified FBS member are labeled accordingly. Those records preserve the roster coverage uncertainty for the other school. The private source inventory pins the archived football scores, fitted model identities, pregame DraftKings margin and publication time for each roster.

Every 2025 prediction draws on model errors from 2023–24. The 2026 predictions use 2024–25 residuals and admit earlier results only after a seven-day completion allowance. Missing current model or bookmaker data invokes the same fixed football fallback on the already known target. A second implementation rebuilt 312,303 direct decisions and 15,960 fallbacks from the source editions, then rejoined authenticated settlements and controls. All 328,263 decisions and 570 annual scorecards agreed. The 2024 native population required for the full two-season canonical selection is still absent.

[Registration](registration.json) · [Annual model and Kalshi scorecards](all-annual-scorecards.csv) · [Paired feature-removal counts](paired-ablations.csv) · [Conference subgroups](conference-subgroups.csv) · [Each 2026 decision](held-2026-decisions.csv.gz) · [Independent verification](independent-verification.json) · [Selection, folds and dated sources](validation-summary.json)

The [first prospective issue](prospective-issue.json) records pregame picks for Navy at Army using the 2025-selected recipes. Its three outcomes await settlement. Earlier native-neighbor work used the source registration ID `FBS_V15_NFL_NATIVE_NEIGHBORS_KEY_NUMBERS_R1`.
