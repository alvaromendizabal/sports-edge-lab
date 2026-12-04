# NCAA basketball: training history, validation and test

**Evidence review: December 1, 2026. NCAA men and women remain separate.**

The retained base-model research uses **nine and ten seasons of expanding training history**. The named 2024–25 and 2025–26 seasons are the validation periods used to compare models; they are not a two-year limit on training. The saved recipe contracts explicitly contain the following training-season lists. [1]

| Validation season | Earlier training seasons in the retained contracts | Number of seasons |
|---|---|---:|
| 2024–25 | 2015–16 through 2023–24 | 9 |
| 2025–26 | 2015–16 through 2024–25 | 10 |

The separate historical-study ledger supplies league-specific physical game counts. These are its retained training and validation cohorts, not an independently established official NCAA census. Mirrored home/away representations do not double the physical game count. [2]

| League | Validation season | Training games | Validation games |
|---|---|---:|---:|
| Men | 2024–25 | 47,647 | 5,758 |
| Men | 2025–26 | 53,405 | 5,749 |
| Women | 2024–25 | 45,668 | 5,280 |
| Women | 2025–26 | 50,948 | 5,621 |

The retained ledger reports 108 historical jobs reused and zero new fits for that report. Repeated artifact references are not additional fits. Per-season membership counts and the direct association between each recipe snapshot and league remain outside this audit; the league counts above come from the separate ledger. [1–2]

## How the seasons are used

Validation uses 2024–25 and 2025–26, with an equal-weight annual score as the primary selection rule. The 40/60, 30/70, 20/80 and 10/90 sensitivity scores reuse the same predictions; they do not reweight training seasons or refit the estimator. Eligible earlier history remains available. [3]

**2026–27 is the test season.** Its outcomes cannot select features, models, hyperparameters, calibrators, blends or thresholds, or update optimizer weights. Causal pregame feature updates from earlier completed games remain distinct from optimization. Earlier test exposure stays disclosed and cannot be made pristine retrospectively. [3]

## Work that remains

- **Final fit:** the current board path uses the final validation-fit estimators, trained through 2024–25 or earlier. A fresh final base-model fit through the completed 2025–26 season is **not implemented** in that path. It needs a finite, preregistered pretest branch that preserves the original validation predictions. [3]
- **Feature continuity:** coverage from **January 1, 2020**, including the early-2020 portion of 2019–20, still needs a complete annual source/feature audit. Retained training seasons do not establish every year's injury, availability, player-box or market coverage. Older source histories require authentic pregame clocks and bindings; missing inputs remain unknown. Valid pre-2020 history is preserved. [4]
- **Execution and forecasts:** the R58 main run failed before its first scientific stage. The repair remains unqualified in the current published status. This documentation adds no fit, forecast, quote, source observation or deployment. The [current board](share-cards.html) retains all 3,990 observed games, 712 week cards and zero qualified current model forecasts. [5]

## Evidence identifiers

These hashes identify the audited retained reports and dated reviews. This page publishes their aggregate findings, not raw source records, model weights or private recipes.

1. Retained recipe-recovery report, SHA-256 `208bafea83aeecb51634823c14cc96d1e0b507e201ba23c04a1a417b086bdbcd`.
2. Retained historical-study ledger, SHA-256 `dd941ca98217a167c45a5f6b0ff7b2bddba81365720a13da64489c0f726087fb`.
3. December 1 training-history and current-code audit, SHA-256 `11eeba5a35e6fe669e894f6b70f6f0c321fa6de7483952a7f2d35563142b6acf`.
4. December 1 historical-continuity audit, SHA-256 `9f11cad3b043341430502d6a358fee314b6ff14e0d51a69d90f5a0ac3918b880`.
5. [Current owner status](owner_status_latest.json) and [unchanged saved game data](share_cards_latest.json), source capture through December 1 at 19:15:30 UTC.
