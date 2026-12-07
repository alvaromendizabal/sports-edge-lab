# FBS historical methods on the V15 target

The audit recovered 1,485 fixed spread policies whose recorded results used the previous price floor. It reproduced all 2,970 original annual correct counts across 638 games, then evaluated the identical recipes on the 2025 and 2026 V15 contracts. This produced 3,174,930 spread decisions across the certified and observed markets, including comparison settings that lost to Kalshi. The two populations overlap. Every setting within a population faces the same signed line, native opponent, settlement and denominator. The historical base models required zero new fits. [Original-grid scorecards](original-spread-grid.csv.gz) · [Reproduction and timing checks](reproduction.json)

| 2026 procedure | Market | Correct / graded | Model / Kalshi on matched contracts |
|---|---|---:|---:|
| Highest of 1,485 original spread policies | Certified spread | 333/621 | 333 / 315 on 621 |
| Same grid, highest observed | Observed spread | 480/897 | 480 / 458 on 897 |
| Choose the spread policy from 2025 alone | Certified spread | 306/621 | 306 / 315 on 621 |
| Choose the spread policy from 2025 alone | Observed spread | 463/897 | 463 / 458 on 897 |
| Best of six new archive ensembles | Winner | 690/901 | 578 / 591 on 780 |
| Best of six new archive ensembles | Certified spread | 321/621 | 321 / 315 on 621 |
| Best of six new archive ensembles | Certified total | 263/559 | 263 / 271 on 559 |

The six ensemble methods drew from 58 saved FBS experts in 14 families. Their 33,930 held decisions test an NFL two-model agreement rule, college and pro basketball ideas for pooling earlier probability errors, and earlier-settled family selection. The NFL agreement rule added six certified spread calls over the fixed control and three observed spread calls. The best archive winner and total methods fell behind Kalshi on matched games. Weekly selection used only earlier native settlements. Reversing current and later outcomes preserved all 1,242 forecasts tested through the first held 2026 week. The best-of-many rankings used the evaluated season and have zero independent prospective outcomes. No new method superseded the prior V15 leaders. [Ensemble validation, uncertainty and paired results](archive-ensemble-validation.csv)

An additional NCAA women’s transfer varied how much league history enters the original FBS team-score forecast. All 5,655 five-unit reference calls and probabilities were reproduced. The ten-unit contender scored 626/901 winners, 297/621 certified spreads, and 274/559 certified totals. It gained 11 certified totals against its original five-unit model and three against Kalshi on the 559 matched contracts. This improvement was specific to that family. [Local prior-strength validation](prior-strength-results.json)

The donor inventory traces all 63 ledger records in the inspected revision. Multiple sports sometimes recorded the same underlying idea. Basketball tournament flags and detailed lineup timing still need a football definition or a time-bound FBS input. The early model registry contains 167 historical model IDs with annual aggregates. A registry row alone cannot bind a saved prediction to a 2026 fixture and cutoff. The research window includes authentic 2025 and 2026 markets. Missing 2024 native contracts prevent the two-season canonical ranking. [Donor inventory](donor-inventory.csv) · [Feature coverage](feature-inventory.csv) · [76 feature-removal comparisons](feature-removals-on-current-target.csv) · [Audit counts](audit-summary.json)

[Preregistered families and commitment hashes](registration.json) · [Shared transfer record](transfer-row.jsonl) · [All 949 fixtures and postseason slots](../../current/season.csv) · [Native proof gaps](../../current/coverage-gaps.csv.gz) · [Latest pregame issues](../../forward/week.md)
