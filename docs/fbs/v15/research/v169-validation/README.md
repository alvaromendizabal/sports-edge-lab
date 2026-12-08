# FBS held-game validation with dated play and roster features

The season census includes 901 finals, 41 named future fixtures and seven postseason slots awaiting opponents. The new feature study covers 252 scorecards and 196,700 decisions. It uses 314,901 prior-season scrimmage plays and dated rosters. The earlier archive evaluated 53,016 scorecards on two observed-price populations. Both studies reused the original fitted football forecasts.

[December 7–14 Pacific picks and original issue times](../../forward/week.md) · [All 949 season slots and every market](../v168-provider-validation/coverage-by-fixture.csv) · [All 30 missing matched game-markets](../v168-provider-validation/missing-matched-games.csv) · [Earlier archive](../v168-provider-validation/README.md)

## Three markets on the same games and contracts

Each cell gives correct/graded. Winner includes 27 verified game outcomes without a matched pair of prices. In the combined table, the fixed winner model went 644/874 against the market on the matched games. The leading models were identified retrospectively using 2026 outcomes. The earlier archive's leaders retain the highest observed scores after the new tests.

| Population | Fixed football | Highest observed model | Leader on matched games | Kalshi on those games |
|---|---:|---:|---:|---:|
| Winner, all finals | 670/901 | 704/901 (78.1%) | 678/874 | 677/874 |
| Spread, latest available observed | 447/899 | 483/899 (53.7%) | 483/899 | 460/899 |
| Total, latest available observed | 426/900 | 478/900 (53.1%) | 478/900 | 446/900 |
| Spread, market-wide best proven at exact T−15 | 330/658 | 354/658 (53.8%) | 354/658 | 331/658 |
| Total, market-wide best proven at exact T−15 | 284/606 | 336/606 (55.4%) | 336/606 | 300/606 |
| Winner, subscription observations | 559/765 | 582/765 | 582/765 | 578/765 |
| Spread, subscription observations | 312/630 | 339/630 | 339/630 | 330/630 |
| Total, subscription observations | 364/765 | 412/765 | 412/765 | 383/765 |

The observed population combines saved native evidence and Kalshi observations from The Odds API. Every new quote lookup uses the subscription's Kalshi bookmaker. Spread and total ranking uses the smaller of the two opposing gross payouts on a single signed native contract, then the larger payout and the canonical ticker. There is no payout floor or cap. A provider snapshot 24–264 seconds before T−15 remains an observed price. The native exact series requires full-menu proof at T−15. [Price selection and settlement receipts](../v168-provider-validation/provider-source-audit.json)

## What the dated football features added

The pace input measures recorded scrimmage plays per team-game on offense and defense. The explosive-play input uses rushes and passes gaining at least 20 yards. Team rosters identify returning athletes, returning listed quarterbacks and incoming players previously observed on a different team. These features measure roster membership. They do not measure the starter, snap share or injury status. The 2026 source contained 29,312 athlete entries and reached every named team. Seven early games took place before the roster edition was available. The prior-season play features reached all 901 completed games.

The new corrections used frozen football probabilities on identical contracts. Transformations, coefficients and recipe choice for 2026 used earlier-settled 2025 data. The development season supplied 606 winners, 391 spreads and 356 totals. The 2025 rolling-week selector chose incoming transfers alone for winners, removed quarterback retention from the full model for spreads, and removed pace from the full model for totals. Here are its 2026 grades.

| Combined observations | Prior-selected feature policy | Fixed football | Prior-selected on matched games | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner | 668/901 | 670/901 | 642/874 | 677/874 |
| Spread | 448/899 | 447/899 | 448/899 | 460/899 |
| Total | 440/900 | 426/900 | 440/900 | 446/900 |

Using all five feature groups yielded 659/901 winners, 458/899 spreads and 441/900 totals. Retention helped totals. On 893 identical, directly covered totals, the full model alone was right 54 times and the model with roster retention removed was right 41 times. For spreads the counts were five versus nine on 892. The strongest retrospective spread feature variant removed roster retention and scored 462/899 against Kalshi’s 460/899. The fixed forecast remains the forward model. Authentic 2024 native contracts for canonical historical selection, dated starter and coaching changes, and full preseason-to-game injury and weather editions remain outstanding.

[All new scorecards and paired uncertainty](football-context-scorecards.csv) · [Per-game decisions](football-context-decisions.csv.gz) · [Paired feature removals](football-context-ablations.csv) · [Probability errors on identical direct rows](football-context-brier.csv) · [2025 recipe selection](football-prior-selection.json) · [Every feature or probability gap](feature-coverage-gaps.csv) · [Dated feature counts and source editions](feature-context169.json)

## Cross-sport selection

A second preregistered test combined the 2025-selected NBA transfer, the fixed FBS forecast and the Kalshi control. A changed vote used disagreement results from contracts with authenticated settlements before the start of each held week. With the fixed-model default and the registered prior strength of eight, the rule scored 693/901 winners (667 model versus 677 Kalshi on 874), 444/899 spreads (460 for Kalshi), and 437/900 totals (446 for Kalshi). This rule raised the fixed model’s winner and total counts and still trailed Kalshi in all three matched comparisons. Independent code reconstructed 117 reference and disagreement cards. All 196,700 published decisions were recounted.

[Registered transfer](disagreement-registration.json) · [Football-feature registration](football-feature-registration.json) · [Verification](football-validation-verification.json) · [Repricing and validation code](play_features169.py) · [Historical method inventory](../v168-provider-validation/historical-methods.md)

## Why three observed line markets and 27 winner comparisons remain missing

The source replay reproduced all 2,703 subscription target selections or gap decisions. Searching previously cached earlier snapshots checked 4,591 spread-event observations across all 271 subscription spread gaps and 2,516 total-event observations across all 136 subscription total gaps. The requested missing lines yielded zero additional pairs. Combined with native evidence, two spreads remain unpriced (Houston Christian–North Texas and Samford–UAB) and one total remains unpriced (North Dakota State–Sacramento State). The 27 unpaired winners retain their result and model grade.

On exact T−15, 243 spread and 295 total contracts remain uncertified. The disputed menus are enumerated. Of 1,796 reviewed rival price-grid and lifecycle records, 115 rivals had already been excluded by authenticated evidence. Applying those exclusions to the outcome calculation established 37 additional policy–game grades across three saved football models. It added zero market-wide certificates. The fixed model can now finish between **403 and 495 correct spreads** and between **356 and 487 correct totals** across all 901 finals under the exact target. Even its upper bounds fall below the 631 correct needed for 70%.

[Full-season bounds](exact-market-audit.json) · [Every exact-market gap](exact-market-gaps.csv.gz) · [Rival contracts and proof](remaining-native-contracts.csv.gz) · [Complete provider ranking audit](provider-ranking-audit.json) · [Earlier checks by missing fixture](earlier-provider-coverage.csv.gz) · [All 27 winner gaps](../v168-provider-validation/extended-winner/README.md)

[All 37 newly determined grades and their source hashes](newly-proven-grades.csv) · [December 7–14 dated pick edition](../../forward/pregame-20261208T020905Z-kalshi/README.md) · [Independent NCAA and ESPN reconciliation of all 48 upcoming slots](../v169-provider-validation/forward-fixture-recheck.json) · [Rebuild the feature table from its six sources](build_football_context.py)
