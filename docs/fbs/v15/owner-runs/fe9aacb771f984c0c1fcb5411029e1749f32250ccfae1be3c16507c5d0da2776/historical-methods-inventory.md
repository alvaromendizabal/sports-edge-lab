# FBS historical validation coverage

The registered comparisons below rejoin saved decisions to their signed game and contract. A changed target keeps the original comparison in the archive. The held 2026 ranks are retrospective.

| Receiving study | Saved decisions | On current contracts | Earlier target | Recounted scorecards |
|---|---:|---:|---:|---:|
| nfl-archive | 15,332 | 15,332 | 0 | 20 |
| ncaa-nfl-replay | 15,993 | 15,993 | 0 | 21 |
| receiving | 103,700 | 103,700 | 0 | 160 |
| postseason-addendum | 134,810 | 134,810 | 0 | 208 |
| registered-117 | 290,360 | 290,360 | 0 | 448 |
| weather | 62,220 | 62,220 | 0 | 96 |
| paired-postseason | 93,330 | 93,330 | 0 | 288 |
| calibrated 2025 feature and vote transfers | 2,353,990 | 2,353,990 | 0 | 3,632 |
| late NFL rolling error and probability policies | 112,658 | 112,658 | 0 | 143 |
| NFL team effects, paired score errors and confidence policies | 110,492 | 110,492 | 0 | 154 |

The V172 registration reviewed 131 ledger entries. Its frozen feature selection, calibration and donor vote study produced 3,632 scorecards across 16 panels. Eligibility depends on an archived decision, transferable implementation or dated football input.

[Registered materials](v172-frozen-registration.json) · [All registered FBS and donor scorecards](v172-frozen-scorecards.csv) · [NFL held validation](v171-late-scorecards.csv) · [All-901 portfolio bounds](v172-portfolio-bound-summary.json) · [Provider-only comparison](subscription-only.md)

## Earlier project inventory

# FBS historical methods evaluated against 2026

The December 7 audit uses the 901 completed FBS-involved games in the verified V165 production return. A comparison counts as direct when the saved forecast has a qualifying pregame source and can be applied to the verified football target. Other comparisons report a fixed fallback or keep the missing observation visible. Scorecard counts include repeated evaluations by season, target and source rules.

| Question | Work on held games | Results |
|---|---|---|
| Which football features contributed? | 76 paired removals across 2025 and 2026 covered the fixed score, eight-game points and team strength, opponent adjustment, adjacent strikes, overround, native price curvature and score-disagreement interactions. | Per-removal grades, full-model reference and folds (unavailable public artifact; original target: `held-week-ablations.json`) |
| Did calibration, blending or market-aware rules help? | Weekly calibrated classifiers, football gates transferred from NFL and basketball, nearby native line comparisons and rules for switching forecasts used earlier-settled data. | Classifier grades (unavailable public artifact; original target: `held-week-logit-scorecards.json`) · Gates (unavailable public artifact; original target: `v161-transfer-scorecards.json`) · Nearby lines (unavailable public artifact; original target: `v161-neighbor-scorecards.json`) · Weekly switches (unavailable public artifact; original target: `weekly-switch-scorecards.json`) |
| Were the saved historical models reused? | Seven score-distribution releases contributed 2,700 archived artifacts. The historical panel regrade contains 39,232 registered spread and total scorecards. Each target uses the completed game's native cutoff and signed line. | Source and timing inventory (unavailable public artifact; original target: `legacy-distributions-source-audit.json`) · [Matched historical regrade](historical-regrade-summary.json) |
| Which archive policies, ensembles and postseason methods transferred? | 110 score-distribution comparisons, 1,485 archived spread policies, six ensemble methods, 60 weekly portfolios, 75 bowl and playoff comparisons, and 45 direct voting comparisons. | Distributions (unavailable public artifact; original target: `score-transport-results.json`) · Ensembles (unavailable public artifact; original target: `archive-pool-scorecards.json`) · Portfolios (unavailable public artifact; original target: `archived-portfolio-validation.json`) · Postseason (unavailable public artifact; original target: `postseason-results.json`) · [Direct votes](direct-vote-results.json) |
| Did selecting families on earlier disagreements help? | 58 saved policies across 13 families, two choice rules, two historical clocks, five target populations, and paired removals of each family. A separately registered choice uses only 2025 results available before the first held 2026 week. | Registration (unavailable public artifact; original target: `family-routing-registration.json`) · [Annual scorecards and paired wins](family-routing-results.json) · Prior-season choices (unavailable public artifact; original target: `prior-season-selection.json`) |
| How do the winner models compare on the same games as Kalshi? | Both the original winner benchmark and an expanded benchmark are available. The expanded benchmark recovers two cutoff-valid quotes on a single opposing-team contract with verified settlement terms. | Per-game sources (unavailable public artifact; original target: `winner-companion-rows.csv.gz`) · Per-policy comparisons (unavailable public artifact; original target: `winner-companion-cards.csv.gz`) |

The search establishes the best accuracy observed among the recoverable comparisons. It cannot establish a global optimum across methods with missing saved feature states, unverified issue times, or no football equivalent. Full-season leadership reflects selection using 2026 outcomes. The prior-season selection and independently issued forward forecasts have separate scorecards.

[Per-method transfer audit](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/fbs/v15/research/v166-validation/README.md) · [Exact-cutoff evidence gaps](coverage-gaps.csv.gz) · [Season leaders and distance to 70%](season-leaders.json)
