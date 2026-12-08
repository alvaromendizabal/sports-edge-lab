# Paired feature selection and ablation on 2026–27 NCAA games

The men’s study matched 1,241 saved feature editions to an eligible all-source baseline. Of the 1,457 comparisons with direct pre-cutoff forecasts from both models, the feature edition scored higher in 469, tied in 416 and scored lower in 572. For women, 656 saved feature editions matched an eligible baseline. None had a settled, Kalshi-controlled game with a direct forecast from both editions. [Frozen registration](registration.json)

| Division | Feature groups | Paired editions | Market and evidence comparisons | Both models had direct support | Distinct games | Paired game appearances |
|---|---:|---:|---:|---:|---:|---:|
| Men | 22 | 1,241 | 4,668 | 1,457 | 90 | 92,790 |
| Women | 20 | 656 | 2,624 | 0 | 0 | 0 |

The 92,790 appearances reuse 563 game, contract and evidence combinations. Each supported comparison uses the same fixture, selected contract, cutoff, settlement and Kalshi side for both models. A certified spread or total carries the owner’s full-menu and exact-T−15 evidence. An observed spread or total retains the owner’s best available qualifying quote. Each edition had to commit strictly before the game cutoff. Every one of the 1,897 paired feature and baseline editions had a different original commitment time. Edition timing and differences in game support limit attribution to any one feature.

## Men’s comparisons

The last two columns illustrate one comparison per population. The example has the largest number of jointly eligible direct games, with ties resolved by feature prediction hash. The counts are feature, baseline and Kalshi correct on that same denominator.

| Market | Evidence | Feature higher | Tied | Baseline higher | Example pair | Correct on matched games |
|---|---|---:|---:|---:|---:|---|
| Winner | Verified native | 105 | 93 | 94 | 110 | 48, 51, 53 of 70 |
| Winner | Provider observed | 84 | 86 | 122 | 110 | 56, 61, 62 of 81 |
| Spread | Certified native | 50 | 40 | 55 | 27 | 32, 33, 32 of 57 |
| Spread | Native observed | 42 | 37 | 66 | 110 | 47, 52, 47 of 83 |
| Spread | Provider observed | 35 | 33 | 77 | 110 | 38, 43, 42 of 78 |
| Total | Certified native | 68 | 53 | 25 | 0 | 11, 11, 17 of 23 |
| Total | Native observed | 48 | 36 | 62 | 57 | 35, 37, 47 of 82 |
| Total | Provider observed | 37 | 38 | 71 | 57 | 37, 37, 50 of 83 |

## Reproduction

The registration fixes the matching fields, nearest original edition time and SHA-256 tie-break. Authentication covered the signed forecast pack, owner return receipt and the two private science members used for each division. Before comparing models, the replay reconciled 5,010 men’s and 2,781 women’s individual direct scorecards to the owner’s signed counts. These are retrospective diagnostics on 2026–27 results that had already been examined. The published live picks retain their original policy.

| Division | Saved editions and clocks | All comparisons and disagreements | Actual game ballots and targets | Source and coverage |
|---|---|---|---|---|
| Men | [Pair registry](ncaam-pair-registry.csv.gz) | [4,668 scorecards](ncaam-scorecards.csv.gz) | [Decisions](ncaam-decisions.csv.gz) · [Contracts, outcomes and controls](ncaam-targets.csv.gz) | [Verified counts](ncaam-summary.json) |
| Women | [Pair registry](ncaaw-pair-registry.csv.gz) | [2,624 scorecards](ncaaw-scorecards.csv.gz) | [Decisions](ncaaw-decisions.csv.gz) · [Contracts, outcomes and controls](ncaaw-targets.csv.gz) | [Verified counts](ncaaw-summary.json) |

Join the decisions to the registry by `pair` and to the contract table by `target_row`. A binary decision of 1 selects the contract table’s displayed positive side. A 0 selects the opposite side. The scorecard records both model disagreement directions and each model’s disagreement with Kalshi. For a zero-support comparison, the individual support columns show which input lacked an eligible direct forecast. Run `python verify_rows.py` beside the downloaded files to reproduce every score and reconsider the issue clocks. The private-input driver reads the original signed Parquet pack or its hash-pinned NumPy conversion. [Public ballot verifier](verify_rows.py) · [Registered replay driver](paired_features.py)
