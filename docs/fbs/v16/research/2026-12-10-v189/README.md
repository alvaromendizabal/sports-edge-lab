# FBS V189: coverage and matched validation proof

## Official season and new evidence

**949 official fixtures: 901 finals, 41 named upcoming fixtures and 7 pending CFP slots.** FBS–FCS fixtures, conference finals, bowls and CFP games remain in scope. Conditional provider listings attach to official slots and do not create additional games. [1]

The new bounded recovery made **2,459 historical HTTP requests** through The Odds API with `bookmakers=kalshi`, reused 18 cached responses and used 24,080 provider credits. It retained 2,459 new authenticated response bodies. There were 0 recorded rate-limit responses. All new winner, spread and total quotes, including alternate-line requests, used that subscribed source. Native settlement evidence was reused from authenticated cached records. Provider archive exhaustion is not claimed. [1]

The new edition adds **182 paired fixture/market/view cells**. It changes 846 target identities, including 182 changed contract identities, 182 changed payout pairs and 182 closer observations; these categories overlap. Target selection was sealed without predictions or outcomes. Native spread and total pairs maximize the lower gross payout across their two sides, with no floor or cap. [1, 3]

## Eight cutoffs: reviewed model versus matched Kalshi

Every value compares **model correct/graded against Kalshi correct/graded on the same games and selected contracts**. These are best-observed current-season validation results after retrospective selection. They do not establish a proven-best model or independent post-selection superiority. Each cutoff retains its own cohort and denominator. [2]

| Cutoff | Winner: model vs Kalshi | Spread: model vs Kalshi | Total: model vs Kalshi | Missing W / S / T |
|---|---:|---:|---:|---:|
| T−5 days | No eligible native pair | 301/549 (54.83%) vs 286/549 (52.09%) | 352/647 (54.40%) vs 313/647 (48.38%) | 901 / 352 / 254 |
| T−1 day | 639/830 (76.99%) vs 631/830 (76.02%) | 499/890 (56.07%) vs 481/890 (54.04%) | 491/890 (55.17%) vs 462/890 (51.91%) | 71 / 11 / 11 |
| At/before T−1 hour | 649/841 (77.17%) vs 644/841 (76.58%) | 524/899 (58.29%) vs 514/899 (57.17%) | 491/899 (54.62%) vs 469/899 (52.17%) | 60 / 2 / 2 |
| At/before T−45 minutes | 649/841 (77.17%) vs 644/841 (76.58%) | 516/899 (57.40%) vs 498/899 (55.39%) | 485/899 (53.95%) vs 458/899 (50.95%) | 60 / 2 / 2 |
| At/before T−30 minutes | 649/841 (77.17%) vs 646/841 (76.81%) | 515/899 (57.29%) vs 503/899 (55.95%) | 487/899 (54.17%) vs 458/899 (50.95%) | 60 / 2 / 2 |
| Strictly before T−15 minutes | 649/841 (77.17%) vs 646/841 (76.81%) | 524/900 (58.22%) vs 506/900 (56.22%) | 485/900 (53.89%) vs 453/900 (50.33%) | 60 / 1 / 1 |
| Verified exact T−15 minutes | 623/816 (76.35%) vs 620/816 (75.98%) | 498/897 (55.52%) vs 458/897 (51.06%) | 485/892 (54.37%) vs 444/892 (49.78%) | 85 / 4 / 9 |
| At/before T−5 minutes | 657/852 (77.11%) vs 654/852 (76.76%) | 497/901 (55.16%) vs 461/901 (51.17%) | 475/901 (52.72%) vs 448/901 (49.72%) | 49 / 0 / 0 |

### Separate 70% objectives

| Market | Highest observed primary-cutoff rate | Cutoff | Reaches 70% on that cohort? |
|---|---:|---|---|
| Winner | 649/841 (77.17%) | At/before T−1 hour | Yes |
| Spread | 524/899 (58.29%) | At/before T−1 hour | No |
| Total | 491/890 (55.17%) | T−1 day | No |

These are separate within-market, within-cutoff observations. The table does not pool contracts, merge opposing-YES winners, or prove that the retrospectively selected leader will remain best. Independent post-selection graded counts are zero. [2]

### Separate all-game outright winner validation

For the unconditional football-winner question across all 901 finals, the retrospectively selected leader scores **701/901 (77.80%)** at every cutoff from T−1 hour onward, including the preferred view. The T−5-day leader scores 614/826 (74.33%) with 75 unavailable games; T−1 day scores 670/892 (75.11%) with 9 unavailable games. These forecasts respect their schedule and feature deadlines. This is a separate retrospective, unmatched cohort: it has no same-contract Kalshi control, does not alter any matched scorecard above, and has zero independent post-selection grades. [5]

### Preferred T−15 summary

The separate preferred view uses verified exact-T−15 evidence first, otherwise the closest eligible earlier target. Each game contributes once to this view; its denominator remains separate from each standalone cutoff scorecard. [2, 3]

| Market | Reviewed model | Matched Kalshi | Exact / earlier targets | Missing finals |
|---|---:|---:|---:|---:|
| Winner | 657/852 (77.11%) | 654/852 (76.76%) | 816 / 36 | 49 |
| Spread | 498/901 (55.27%) | 460/901 (51.05%) | 897 / 4 | 0 |
| Total | 486/901 (53.94%) | 447/901 (49.61%) | 892 / 9 | 0 |

### Separate opposing-YES winner contracts

This contract construction has its own scored cohort. Its available games can be shown as a coverage union with native binary winners, but that union has no pooled accuracy. [2, 4]

| Cutoff | Model correct/graded | Kalshi correct/graded | Missing finals |
|---|---:|---:|---:|
| T−5 days | 510/674 (75.67%) | 508/674 (75.37%) | 227 |
| T−1 day | 571/749 (76.23%) | 561/749 (74.90%) | 152 |
| At/before T−1 hour | 579/759 (76.28%) | 574/759 (75.63%) | 142 |
| At/before T−45 minutes | 579/759 (76.28%) | 574/759 (75.63%) | 142 |
| At/before T−30 minutes | 578/759 (76.15%) | 575/759 (75.76%) | 142 |
| Strictly before T−15 minutes | 580/761 (76.22%) | 577/761 (75.82%) | 140 |
| Verified exact T−15 minutes | No eligible pair | — | 901 |
| At/before T−5 minutes | 580/761 (76.22%) | 576/761 (75.69%) | 140 |

**Winner price coverage reaches 890/901 finals in both the preferred-T−15 and T−5-minute views:** 852 native binary pairs plus 38 additional games available only as opposing-YES pairs. The remaining **11 finals have neither pair form**. Coverage is 877/901 at T−1 day and 674/901 at T−5 days. These are unions of available games only; model and Kalshi accuracy retain the separate denominators shown above. For this coverage-only preferred view, the secondary cohort is the separately scored strictly-before-T−15 opposing-YES cohort. [Download all cutoff coverage counts](kalshi-coverage-by-cutoff.csv). [4]

## Complete coverage and clock distinctions

The ledger contains 31,535 fixture/market/view cells: 21,624 across eight primary views, 2,703 preferred-T−15 cells and 7,208 separate opposing-YES winner cells. **27,499 have paired prices and verified native grading; 4,036 remain explicitly unavailable.** Repeated views are not additional games. Native grading has no missing settlements and no disagreement with the official-score contract predicate. [1, 2, 3]

| Missing-cell reason | Cells |
|---|---:|
| exact_native_state_unverified | 999 |
| schedule_not_known_by_deadline | 336 |
| single_binary_absent_opposing_yes_available | 948 |
| source_pair_not_recovered | 1,753 |

Every missing fixture/market/view remains in the published gap ledger. Observed-before-cutoff price, verified exact-time state, complete-menu proof and positive-size proof remain separate fields. The T−5-minute panels do not inherit exact-T−5 proof from an earlier exact-T−15 snapshot. The actual quote age remains visible. Final current-provider and conditional-scope checks are bound separately to the fresh board and the qualified release. [1, 2]

## Evidence bindings

These hashes identify the aggregate evidence without exposing private recipes, provider bodies or cloud storage locations.

| Reference | Evidence | SHA-256 |
|---|---|---|
| [1] | New coverage and recovery summary | `7ba8fc583232004854d817d8a4dfc35a40dba8f33739a93f888e3aa38f1b5846` |
| [2] | Matched validation scorecards | `47cab9fefd13f39100905cb3663fe67dd5131a86441cce4bb023aa7975de4396` |
| [2] | Completed scientific summary | `af05e68ec8d3d6f7a217147fbd85a773c724740e933f36efe9960d24789f3558` |
| [3] | Sealed target manifest | `c9dc7581d7eb7783b3bf543945eb1cccd10d3075b1b4cdf9799eddda83b02548` |
| [3] | Authenticated source archive | `f2deae03801f0184eea3268c269f1d00452ea84dde0e40afd8be2d3b3d3e9820` |
| [3] | Native predicate audit | `8b09cf30ff2abff33acecb0f1419bb244d5102cc384a98ce3f9483855d366959` |
| [4] | Coverage-only comparison | `ca494c36ff3cc70b613af06d8bd9983079aa17242f42f7816a77c30da0128297` |
| [5] | Reviewed registry (uncompressed JSON) | `15f898bb90a40c63615d9b1200145fa3795378fb485b778ba26d668b9f8e6b1e` |

## Registered research and serving review

The review evaluates 352 registered prior recipes plus 16 preregistered settings for relative source freshness across 33 nonempty matched panels (368 candidates per panel). The finite new batch contains 439,984 setting-by-target predictions, with 0 positive, 1 tied and 32 negative panel comparisons against the strongest prior registered candidate. Negative outcomes are retained rather than discarded. All same-game predictions are held out of their own fitting; current-season selection remains exposed.

All-policy portability passed 35,172 sampled calls across 33 panels, with a maximum probability difference of 2.13e-08. The independent top-five historical replay covers 495 cases with maximum difference 0. Each supported policy retains its own serving identity and clock-bound issue. The earlier calibration studies and their convergence evidence remain preserved under their original identities. V189's new research is reported separately; no earlier offset fit is counted as a new freshness fit. Incomplete candidates remain visible in their private evidence.

## Fresh board and qualified prepared release

[Open the shareable dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site). The subscribed Kalshi capture was checked at **2026-12-10T08:55:54.661525+00:00** and the reviewed issue was created at **2026-12-10T08:58:06.453828+00:00**. Individual picks retain their actual quote and issue times. The board provides all eight cutoffs, each official week, switchable top-five policies, separate early-pick ranks and explicit unavailable contracts. For completed games, the five frozen complete leaders per matched panel have separate rounded derived calls under opaque public aliases. These are labeled retrospective replays with blank original issue times. The unrestricted candidate forecast grid and active recipes remain private. Final desktop and phone interaction checks passed against the reviewed public edition. The dashboard's saved progress display identifies its publication-time snapshot and actual record time; the normal owner launcher streams live progress while the owner process runs.

The board is bound to Git commit `8faee0579225a4af2411585d5e172752783e1460` and public data SHA-256 `48e79d43a34126c9619bc848ad81ed5a9b4ae9e86238064e2723108457d6af53`. The prepared V189 executable passed **15 native launcher gates** and was uploaded privately. Its owner main has not been launched. The latest verified completed production owner remains **V188**, run `76f9114d56a042209edda7c9bf3acd0c`, completed at 2026-12-10T07:13:47.050137+00:00. Qualification preserved its production markers.

Executable SHA-256: `0ae90a0ab2d4a2d474b5c95c0b7e9e6cf2fc5c7d921d57528a8ff640ec6d29f9`. [Release qualification metadata](qualified-release.json) · [Matched coverage](coverage.csv) · [Kalshi coverage by cutoff](kalshi-coverage-by-cutoff.csv) · [Every missing target](missing-targets.csv.gz) · [Official fixtures](fixtures.csv.gz) · [Receiving-method results](receiving-results.csv).
