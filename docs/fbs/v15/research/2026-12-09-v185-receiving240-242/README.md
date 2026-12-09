# FBS: three new cross-sport receiving tests

This finite study reuses the verified V184 FBS source and tests transfer records **240, 241 and 242** on the current 2026 season. It evaluates same-contract price movement, earlier-settled family ensembles, and covariance-aware Brier calibration. Every selected target stays fixed before a policy chooses its side. No base sports model was refit and no new provider request was made.

The registered grid contains **54 fixed settings and four earlier-week elections**. It produces **1,062 validation scorecards**, **519,495 signed decisions**, and **432 family-removal contrasts** across 18 market/timing populations. All 901 completed fixtures remain in the census. The matched comparison includes only the authentic contracts available in each population; each missing fixture is listed separately.

## Matched results

| Timing | Market | Best among the new fixed settings | Current reviewed policy | Kalshi | Gains / losses versus reviewed policy |
|---|---|---:|---:|---:|---:|
| T−5 days | Winner | 509/672 (75.74%) | 510/672 | 508/672 | 7 / 8 |
| T−5 days | Spread | 293/549 (53.37%) | 298/549 | 284/549 | 96 / 101 |
| T−5 days | Total | 332/647 (51.31%) | 343/647 | 314/647 | 102 / 113 |
| T−1 day | Winner | 565/749 (75.43%) | 573/749 | 561/749 | 4 / 12 |
| T−1 day | Spread | 313/616 (50.81%) | 323/616 | 298/616 | 120 / 130 |
| T−1 day | Total | 395/749 (52.74%) | 398/749 | 378/749 | 132 / 135 |
| T−1 hour | Winner | 574/759 (75.63%) | 579/759 | 571/759 | 13 / 18 |
| T−1 hour | Spread | 330/625 (52.80%) | 339/625 | 319/625 | 120 / 129 |
| T−1 hour | Total | 403/759 (53.10%) | 411/759 | 392/759 | 97 / 105 |
| Just before T−15 | Winner | 680/878 (77.45%) | 683/878 | 680/878 | 10 / 13 |
| Just before T−15 | Spread | 470/901 (52.16%) | 498/901 | 460/901 | 143 / 171 |
| Just before T−15 | Total | 470/901 (52.16%) | 480/901 | 447/901 | 162 / 172 |
| Exact T−15 observed pair | Winner | 620/816 (75.98%) | 623/816 | 620/816 | 10 / 13 |
| Exact T−15 observed pair | Spread | 468/897 (52.17%) | 498/897 | 458/897 | 141 / 171 |
| Exact T−15 observed pair | Total | 467/892 (52.35%) | 475/892 | 444/892 | 162 / 170 |
| Exact T−15 certified menu | Winner | 620/816 (75.98%) | 623/816 | 620/816 | 10 / 13 |
| Exact T−15 certified menu | Spread | 351/658 (53.34%) | 369/658 | 331/658 | 112 / 130 |
| Exact T−15 certified menu | Total | 307/606 (50.66%) | 336/606 | 300/606 | 63 / 92 |

These are the highest records among the new fixed settings after examining their 2026 results. The separate weekly election uses only earlier settled outcomes to choose a setting. Both remain retrospective because earlier 2026 research informed the experiment design. Newly independently settled prospective grades: **0**.

## Top-five comparisons updated

All 58 new non-baseline settings are included in the complete signed ballot registry for each of the nine early cutoff/market panels: **212 → 270 registrations per panel**. Matching signed choice sequences are deduplicated before ranking. The nine season panels and 126 weekly panels were reranked; **four season and 24 weekly top-five lists changed**. The saved fixture choices, source clocks, coverage gaps and every season-serving leader remain identical.

| Panel | Revised top-five correct counts | Graded in each row |
|---|---|---:|
| T−5 days winner | 510, 509, 509, 508, 508 | 672 |
| T−1 day total | 398, 398, 395, 393, 392 | 749 |
| T−1 hour spread | 339, 330, 330, 330, 329 | 625 |
| T−1 hour total | 411, 403, 403, 403, 403 | 759 |

The near-15 and exact-certified season top fives are unchanged: every new candidate scored below the prior fifth-place score. The new receiving scorecards remain available for all timing populations. The original late-field registration has 10,230 winner, 11,979 spread and 10,432 total settings; its prior full-field uncertainty and missing rows remain disclosed.

[Revised early season and weekly top fives, with features and rules](receiving-merged-top-five.csv) · [Merge receipt](ranking-merge-receipt.json) · [Signed ballot integrity check](ranking-integrity-check.json)

## What transferred

- **Record 240, price movement:** six fixed signed weights compare the current normalized purchase prices with an earlier observation on the same contract. Different strikes never substitute for an earlier price. An unavailable prior pair uses the current shorter-payout control. Two-team outright pairs retain their exact ordered native identities.
- **Record 241, family ensembles:** 24 configurations compare equal weights, inverse earlier Brier loss and an earlier-accuracy expert, across expanding and 28-day histories, with and without a market blend and the third family. Each family receives one weight.
- **Record 242, covariance calibration:** 24 configurations fit a small squared-loss calibration of family probabilities around the native market probability. Mean, scale, intercept and coefficients are fitted inside the earlier-settlement fold. The ridge penalty, history, third-family ablation and confidence gate were fixed before scoring.

At the early deadlines, the three input groups are all eight retained ridge score laws, all six retained Extra Trees score laws, and the three football-only score laws. Each probability is repriced on that deadline’s selected strike from the saved 2024–25 score residuals and the dated forecast center. The third family overlaps the first two; the covariance fit explicitly tests whether it adds information. At the late deadline, the families are the original ridge probability, empirical team-tail probability, and mean of the direct/opponent point-score probabilities. No season-selected top-five ballot is used as an input feature.

## Timing, missingness and scope

Every model and control use the same game, native contract, quote identity, outcome and pregame source clock within a scorecard. Weekly states freeze on Monday at 00:00 Pacific. A prior example may enter learning only if its own selected native contract has a verified settlement strictly before that freeze. Unknown settlement clocks keep a game out of learning while retaining it in the held evaluation. No duration estimate enters a settlement clock.

The late learned states use only earlier exact-observed records. Near-only observations cannot affect their fits or elections. Exact-observed and certified subsets inherit those same late decisions without a new fit. The near-15 panel uses an observed snapshot within five minutes leading up to T−15; two winner quotes were last updated 305 and 306 seconds before the target but were present in snapshots 264 seconds before it. Their original clocks remain visible. Exact-clock validation still requires both quote and snapshot clocks to match T−15.

The current dataset does not establish full exact-target coverage on every final or an independently proven predictive champion. Historical 2024 native target coverage remains absent; the owner’s 2025 target coverage remains partial. The earlier-exposure registry and the future issue ledger continue separately. A model’s source inputs being available before kickoff does not remove the uncertainty introduced by selecting that model after seeing 2026 results.

## Verification

An independent augmented least-squares implementation reproduced the covariance probabilities within **7.94e-15**. Flipping each held week and all future outcomes left every prior/current fit, candidate decision and election unchanged across **180 freezes**. Source preparation checked **2,202 hashed cached provider responses**, rejected explicit nonpositive offers, and bound all held probabilities to the selected native terms. The owner adapter replays the sealed data and compares all seven deterministic output artifacts by SHA-256. Cold and resumed owner qualification is reported separately from this scientific check.

Main preregistration: `79d6e81125d3d8edc110e2e23c9d08f7714ae061dd45a4d5e5f763e60ab10f7b` at `2026-12-09T22:10:15.308178+00:00`. The source supplement and near-panel addendum were frozen before any new scorecard was read. The grid was not expanded after scoring.

[All settings and matched uncertainty](scorecards.csv) · [Best within each new family](market-leaders.csv) · [Family ablations](ablations.csv) · [Weekly freezes](weekly-freezes.csv) · [Every missing fixture](missing-fixtures.csv) · [Verification](verification.json)
