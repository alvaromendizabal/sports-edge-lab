# Prior NFL playoff scores on frozen NFL contracts

The [later 990-contract replay](../v15-transfer-validation-990-20261207/README.md) added two 2025 contracts and reproduced every 2026 score on the enlarged historical ledger.

Thirteen policies adapted the FBS earlier-season bowl study to NFL playoff scores. Among policies that changed at least one decision, the 2026 high was **127/191 winners, 97/192 spreads and 100/192 totals**. Kalshi’s fixed shorter-payout side recorded 129/191, 99/192 and 101/192 on those same contracts. The best certified totals result came from the four most recent games of any type, at **92/175 against 89/175**. These held-week comparisons supplied zero independent forward grades.

| 2026 comparison | Model | Matched Kalshi | Direct model calls |
|---|---:|---:|---:|
| Winners, prior four playoff offensive scores | 127/191 | 129/191 | 44 |
| Spreads, four-playoff distribution averaged with the market | 97/192 | 99/192 | 44 |
| Certified spreads, same policy | 89/178 | 91/178 | 42 |
| Totals, playoff and all-game distributions agree | 100/192 | 101/192 | 30 |
| Certified totals, four prior games of any type | 92/175 | 89/175 | 175 |

The 2025-only selector did not reach its minimum of 20 direct training decisions. The postseason-only rule had zero 2026 postseason fixtures. Both retained the control on every 2026 game. The weekly policy selected from earlier settled games and scored 116/191 winners, 88/192 spreads and 95/192 totals. All 13 policies were evaluated on each complete eligible population, with the registered control used for missing histories or disagreement. The 2025 assessment covered 138 winners, 145 spreads and 130 totals. Its best totals result was 68/130 against 67. Across 285 completed 2024 fixtures there were zero matched contracts.

## Earlier-season score evidence

All 32 NFL teams were eligible. Each score law mixed a team’s previous points scored with its opponent’s previous points allowed. Each team needed two or four earlier-season playoff scores, depending on the recipe. Four-game all-fixture comparisons, offense and defense removals, a point forecast, blends and two earlier-only selectors used the same signed contracts. Two scoreboard witnesses were available, published December 24, 2025 and September 9, 2026. A held week could use only a witnessed source published before its freeze. This test added zero fits and used the previously audited cutoff quotes. [FBS donor registration](../../../../../docs/fbs/v15/research/v165-validation/postseason/postseason-registration.json) · NFL preregistration (unavailable public artifact; original target: `registration.json`) · Census of all historical targets and missing games (unavailable public artifact; original target: `../v15-settled-contract-validation-20261207/README.md`)

The direct target count was 988 unique game-market pairs across 2025 and 2026. Separately counting overlapping certified populations gives 1,413 rows. A second calculation reconstructed 195 scorecards and checked 170 weekly market-population freezes. Flipping all 39 final-week matched outcomes left 18,369 held sides and every weekly selection unchanged. The public decision ledger includes the original quote and settlement clocks. Its 13 positions match the order of the 11 fixed recipes followed by the two selectors in the registration. A 1 in the direct mask means that a rule made a direct call. A 1 in the decision mask means YES. These recipes were evaluated retrospectively with no original pick issue time.

195 scorecards (unavailable public artifact; original target: `scorecards.csv`) · Signed contracts, clocks and held decisions (unavailable public artifact; original target: `held-contracts.csv`) · Weekly policy and source clocks (unavailable public artifact; original target: `weekly-freezes.csv`) · Paired weekly uncertainty (unavailable public artifact; original target: `paired-week-intervals.csv`) · Independent verification (unavailable public artifact; original target: `verification.json`)

## Remaining donor evidence

- The NCAA men's and women's prior-tournament-four rules (`V15_NCAAM_PRIOR_TOURNAMENT_FOUR_R1`, `V15_NCAAW_PRIOR_TOURNAMENT_FOUR_R1`) need four earlier games by each team **in the same tournament**. No NFL team can play four playoff games before its fifth in a four-round bracket. The 2026 NFL postseason had no completed games at this freeze. The two projects registered the same formula, each on a distinct college semifinal and team history. [Original NCAA game receipts](../../../../../docs/ncaa/v15/current/historical_validation.json)
- The FBS three-model transport (`FBS_V163_HELD_WEEK_SCORE_TRANSPORT_R1`) needs three whole-season-held paired team forecasts per game from two separate ridge models trained from 2016 and 2020 and an Extra Trees model trained from 2020. The donor uses disagreement between the three forecasts to find neighbors and learn weights from a disjoint earlier fold. The NFL checkpoint has a single prior-season ridge score law, team and QB corrections, and a 2020-start historical score capsule. No verified tape of those three jointly held forecasts from the named starts was identified. The [NBA receiving test](../v15-nba-score-residuals-20261207/README.md) measured a one-forecast attack/defense adaptation using paired errors. [Original FBS methods and three required models](../../../../../docs/fbs/v15/research/score-transport-20261207/README.md)

The present FBS receiving study used the NFL matched control when a direct input was missing. The donor’s FBS-specific ridge fallback, ridge blend and three-expert Brier pool require a matching held ridge forecast on all NFL contracts. The checklist preserves these dependencies for later work.
