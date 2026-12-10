# NFL local forecast reliability — completed bounded study

The registered local-reliability investigation evaluated 24 fixed variants and one earlier-week election across all 42 existing market/cutoff populations. It produced 1,050 validation scorecards, 546 weekly freezes, and 1,008 ablation comparisons. **No variant improved an existing leader or entered a top five.** The grid was not expanded after evaluating its outcomes.

## Exact-T−15 results

| Market | Best new result | Matched shorter-payout control | Existing archived leader | Gains / losses versus archived leader | Direct / fallback |
|---|---:|---:|---:|---:|---:|
| Winner | 131/191 (68.59%) | 129/191 | 138/191 | 3 / 10 | 159 / 32 |
| Spread | 105/192 (54.69%) | 99/192 | 115/192 | 36 / 46 | 160 / 32 |
| Total | 109/192 (56.77%) | 101/192 | 122/192 | 37 / 50 | 160 / 32 |

The earlier-week accuracy/Brier election scores 130/191 winners, 102/192 spreads, and 104/192 totals. These differ from choosing the best setting after observing the full season. The original strongest recipes remain comparators; the study does not establish that a historical recipe has been reproduced from refreshed current sports features.

Strict five-day best new results are 126/184 winners, 93/181 spreads and 97/181 totals, below the existing 127/184, 101/181 and 112/181. Strict one-day best new results are 125/185, 98/185 and 104/185, below the existing 128/185, 114/185 and 120/185.

## Question and method

The existing covariance study applied a global linear correction to the native market probability. The existing disagreement studies estimated reliability in categorical disagreement cells. This study asks whether local neighborhoods in the continuous space of model opinions and market prices can learn a more useful correction.

For each signed native contract, the features are the normalized reciprocal-payout YES probability and the fraction of YES votes over all 144 joint-score, 192 native-residual and, optionally, 45 line-movement settings. Family fractions are expressed relative to the market probability. Every variant keeps all registered component settings; season-selected top-five models are not predictive inputs.

For each held week, feature means and standard deviations are computed using only eligible earlier settled games. Standard deviations are floored at 0.05. A Gaussian neighborhood weights the earlier native probability residuals. The correction shrinks toward the current market probability through 8 or 32 market pseudo-observations. The 24 variants cross two history-weighting choices, three kernel widths, two prior strengths and two family masks. The held-week election uses prior prequential accuracy, then Brier score, then the fixed registration order. Before 32 eligible settlements, the fixed shorter-payout control supplies the declared fallback.

Earlier NFL score-analogue work already used neighborhoods of raw matchup features and final scores, and native-residual work used implied-score regimes. This study tests a different neighborhood: the full model-family opinion space with training-only scaling. It is an incremental NFL validation investigation, not a claim that kernels are a new statistical invention.

## Clocks, coverage and source age

Registration was frozen at December 9, 2026, 23:47:21.975575 UTC, before evaluating the new candidate outcomes. Registration SHA-256 is `d22940ddd616789c5f3bada1b31aca571dc20af03559b43919f61545296477f0`; method SHA-256 is `bfe44f4eaf245cc13caca65faf01616b77c52868d95d64947d1c39044136bd6b`.

The source is verified owner production `20261209T205615Z-a27dbba309`, manifest `bf0869dcce746ec7cbf934d0f5d9b48d46b97970abf242e3afa7beb9952c45b8`. These inputs are frozen historical ballots. This study does not claim to refresh their sports features or repair an upstream input-age limitation. Each ballot retains the original quote, source hash, component freezes, latest recorded component clock and its age. The latest recorded component clock can be the quote itself; a zero age does not prove that every underlying sports feature was current.

All 193 completed fixtures remain visible. All candidates and controls use the same contract within each eligible panel. Exact and certified T−15 subsets inherit the full at-or-before-T−15 weekly fit and the same individual decisions; they are not refitted on smaller populations. Original issue clocks are unchanged. Full-season rankings remain retrospective and selection-exposed, and independent forward graded coverage is zero.

## Verification and execution

The study checked 57,426 component clocks, 7,989 native-price bindings, 3,043,809 component directions, 468 current/future outcome mutations, 1,119 exact/certified inheritance records and 39,945 incumbent ballots. The 750 feature-scaling fits used only earlier settled training games.

A separate NumPy implementation, importing none of the study's fitting or prediction code, reconstructed all 199,725 decisions/probabilities, all 1,050 scorecards, all 546 weekly freezes and all 750 training transforms. Every decision matched; maximum probability difference was 1.11×10⁻¹⁶.

The first output write encountered a shared-workspace ENOSPC error after all 42 panels computed. It was retained as an incomplete attempt. The same registered code, inputs and grid were replayed into a fresh directory after the parent recovered temporary storage. No candidate results were used to modify the method or grid.

The owner adapter reuses the already authenticated covariance input capsule, adds explicit progress counts and guard calls, and fingerprints code and inputs for cold/warm cache reuse. Registered outputs remain unchanged; current-input runs additionally combine their top five with the preceding covariance top five on the same native ballots, so a later preceding-stage improvement is preserved. No paid requests, base-estimator fits, new live issues, owner main or scheduled waiting were performed by this investigation.

## Public evidence

Matched market leaders (unavailable public artifact; original target: `market-leaders.csv`) · Verification (unavailable public artifact; original target: `verification.json`) · Independent reconstruction (unavailable public artifact; original target: `independent-review.json`)

The owner delivery retains the complete implementation, ballots, frozen training transforms and adapter evidence privately. No new executable qualification is claimed by this study report.
