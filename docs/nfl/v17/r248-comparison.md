# NFL · R248 paired comparison

Through 207 finals the published 2026 Kalshi replays retained **124/194 spreads at one hour** and **130/198 totals at five minutes**. On the original 194 finals they were 124/194 and 128/194. Those published ranks are season-selected. The new methods use earlier-season selection and retrospective 2026 scoring. There were no new signed grades. Weekly locks and Circa remain fixed.

## Weekly validation

The two earlier seasons receive equal weight. Prior means the R247 leader in each market. Each R248 family competed on the same 2024 and 2025 weekly lines with 2026 outcomes masked. Change is in percentage points. Previous validation highs were 60.48% from R244, with 149/250 and 154/251. The earlier total high was 61.74% from R246, with 151/248 and 159/254.

| Market | Selection | Family | 2024 | 2025 | Mean | Change |
|---|---|---|---:|---:|---:|---:|
| Spread | Prior | TensorFlow | 154/250 | 141/251 | 58.8876% | +0.0000 |
| Spread | Ranked | TensorFlow | 144/250 | 158/251 | 60.2741% | +1.3865 |
| Spread | No weekly market | PyTorch | 141/250 | 147/251 | 57.4829% | -1.4048 |
| Total | Prior | PyTorch | 153/248 | 154/254 | 61.1617% | +0.0000 |
| Total | Ranked | RandomForest | 161/248 | 145/254 | 61.0030% | -0.1588 |
| Total | No weekly market | PyTorch | 140/248 | 146/254 | 56.9660% | -4.1958 |
| Winner | Prior | LightGBM | 189/254 | 175/253 | 71.7897% | +0.0000 |
| Winner | Ranked | PyTorch | 185/254 | 178/253 | 71.5952% | -0.1945 |
| Winner | No weekly market | RandomForest | 187/254 | 170/253 | 70.4079% | -1.3818 |

R248 used the 48 nearest earlier observations to estimate price levels and dispersion. It combined these estimates with differences between groups, clipped extreme values and shrank forecasts toward a historical or market reference. The completed grid includes 126,016 newly completed batches and 5,184 recovered batches. These calculated features are distinct from observed prices. Each batch used five annual forecast origins with training on earlier seasons only. The eight families covered 130,944 ordinary configurations and 256 shuffled controls. Each ordinary configuration used one of 1,023 feature subsets, four estimator settings, two targets and two recency choices. Direct, reverse, logistic, isotonic, global error, recency-weighted error, conditional error and median rules give 1,047,552 candidate policies per market. Calibration used predictions on earlier seasons withheld from their respective fits. The same two seasons determined the rankings, so these scores can overstate future accuracy.

The **ranked** view uses the highest weekly validation accuracy from each family. Mean Brier loss and stable identity break ties. The five displayed selections have distinct validation ballots. In the **no weekly market** view we reselect within the 511 subsets that exclude the weekly market group. We also remove the market-residual target, leaving 4,088 configurations per family. A quote is still necessary to set the strike. The separate **reserve** test keeps each ranked call when available and substitutes that family’s no-weekly-market decision only for unavailable inputs. A missing model in either standalone view, or two missing models under the reserve rule, uses the predeclared market control. A split or empty aggregate also uses that control.

[Family validation and recency sensitivities](r248-validation.csv) · [Reliability bins for direct ranked forecasts](r248-calibration.csv.gz)

The [paired weekly results](r248-validation-pairs.csv) show where decisions changed relative to R247. Across the 12,000 retrospective comparisons, 4 beat the published first rank and 0 improved after multiplicity adjustment. Weekly validation, selected 2026 replay results and independent future grades answer different questions. The 2026 results do not enter weekly model selection.

## Supplemental validation

All 9,364 supplemental groups finished with 423,856 fit requests across 102 methods, zero failures and 157 verified groups carried over from R247. Of the total, 412,269 requests were new and 11,587 came from the prior round. The election audit reconstructed the saved digest from the 9,364 individual hashes. One request can fit several models. Twenty classifiers and 22 score regressors covered every one of the 1,023 feature subsets. Another 60 methods used 770 combinations compatible with their required inputs, for 43,736 total method and subset combinations.

| Best supplemental record | 2024 | 2025 | Mean | Mean Brier loss |
|---|---:|---:|---:|---:|
| Spread | 154/250 | 142/251 | 59.09% | 0.2459 |
| Total | 150/248 | 153/254 | 60.36% | 0.2545 |
| Winner | 189/254 | 171/253 | 71.00% | 0.2155 |

This table uses historical weekly targets only. These methods are outside the eight-family core ranking and caucus. The saved summary does not establish venue-specific replay scores for them. In particular, a binary classification at one strike cannot answer a different strike. The mandatory weekly inputs must also be available at the quote. No supplemental method received a signed grade.

[Feature group effects](r248-effect.md) · [How unanimity performed](r248-support.md) · [Direct and fallback errors](r248-diagnosis.md)

## Same 2026 questions

The following rows use the same archived Kalshi questions and lines at each stated cutoff. These are retrospective answers to earlier questions. Counts are correct calls, except for the graded, direct and fallback columns. The reserve rule uses the full-grid leader’s family. The no-weekly-market leader can come from a different family.

| Question | Method | Graded | Published | Control | Prior | New | Direct | Fallback |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Spread at one hour | Ranked | 194 | 124 | 106 | 91 | 89 | 179 | 15 |
| Spread at one hour | No weekly market | 194 | 124 | 106 | 91 | 96 | 180 | 14 |
| Spread at one hour | Reserve | 194 | 124 | 106 | 91 | 90 | 180 | 14 |
| Total at five minutes | Ranked | 198 | 130 | 98 | 93 | 87 | 179 | 19 |
| Total at five minutes | No weekly market | 198 | 130 | 98 | 93 | 88 | 184 | 14 |
| Total at five minutes | Reserve | 198 | 130 | 98 | 93 | 87 | 184 | 14 |
| Winner at five minutes | Ranked | 197 | 140 | 134 | 135 | 134 | 178 | 19 |
| Winner at five minutes | No weekly market | 197 | 140 | 134 | 135 | 123 | 183 | 14 |
| Winner at five minutes | Reserve | 197 | 140 | 134 | 135 | 134 | 183 | 14 |

Here is how often each choice beat or matched the prior validation leader across 30 on-time comparisons per market. The last column counts improvements against the published first rank. Many panels reuse the same games.

| Market | Method | Higher | Tied | Lower | Above published |
|---|---|---:|---:|---:|---:|
| Spread | Ranked | 0 | 0 | 30 | 0 |
| Spread | No weekly market | 9 | 8 | 13 | 0 |
| Spread | Reserve | 0 | 1 | 29 | 0 |
| Total | Ranked | 2 | 2 | 26 | 0 |
| Total | No weekly market | 0 | 1 | 29 | 0 |
| Total | Reserve | 1 | 2 | 27 | 0 |
| Winner | Ranked | 0 | 5 | 25 | 0 |
| Winner | No weekly market | 0 | 1 | 29 | 0 |
| Winner | Reserve | 0 | 5 | 25 | 0 |

[Ranked comparisons](r248-paired.csv.gz) · [No weekly market](r248-direct-paired.csv.gz) · [Reserve policy](r248-reserve-paired.csv.gz)

## Pittsburgh at Jacksonville

Rows show direct calls among the first five families. Source times vary by venue. The dates in the preview ledger identify which quotes were refreshed. These are pregame observations, with no guarantee of execution. A fallback count of five means there were no direct calls from those five models. The latest input among these direct calls is 2026-11-25T02:39:13Z. The weekly market flags and levels were still missing. Repricing uses the historical forecast and the selected contract line. None of these unsigned previews can be credited as an earlier deadline forecast.

| Venue | Market | Ranked calls | Fallbacks | Calls without weekly market data | Fallbacks | Market control |
|---|---|---|---:|---|---:|---|
| Kalshi | Spread | None | 5 | 5 × JAX -5.5 | 0 | JAX -5.5 |
| DraftKings | Spread | None | 5 | 2 × PIT +6 · 3 × JAX -6 | 0 | JAX -6 |
| FanDuel | Spread | None | 5 | 5 × JAX -5.5 | 0 | JAX -5.5 |
| Kalshi | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| DraftKings | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| FanDuel | Total | None | 5 | 5 × Over 37.5 | 0 | Under 37.5 |
| Kalshi | Winner | None | 5 | 5 × JAX | 0 | JAX |
| DraftKings | Winner | None | 5 | 5 × JAX | 0 | JAX |
| FanDuel | Winner | None | 5 | 5 × JAX | 0 | JAX |

[Every preview with input, observed price, calculation and deadline](r248-preview.csv) · [Ranked histories](r248-team-history.csv.gz) · [No weekly market histories](r248-direct-team-history.csv.gz)

The first 194 finals use the most recent observation by each deadline or, separately, the nearest pregame observation with earlier preferred on a tie. The strict expansion adds only games whose archived first-rank calculation and price both arrived by the deadline. The inclusive expansion permits later pregame evidence in that comparison. The extended questions retain the original signed lines. The Kalshi winner comparison keeps separate native and opposing-team YES panels. Neither Pittsburgh nor Jacksonville played among the 13 added finals.

## Coverage and uncertainty

The [original archive census](r248-coverage.csv) retains all 285 game slots and ten cutoff labels. Its 260 panels contain 74,100 opportunities per view, 44,826 eligible quotes and 37,942 grades as of that earlier snapshot. Missing targets, future slots, later observations, exclusions and ungraded rows are separate. Polymarket US has no verified historical settlement panel. The three supported venues are Kalshi, DraftKings and FanDuel.

The [overlap ledger](r248-overlap.csv.gz) reports common games across the three markets, intersections by venue pair, three-way and all-four overlaps. An equal binary score threshold only establishes that the same final score would have produced the same side among the graded games compared. Quote timing, agreement on ties, push rules and settlement evidence still matter. The ledger cannot establish cross-venue superiority. No four-way settlement comparison qualified.

Each method has 400 panels, eight family representatives and two aggregates. Equal voting counts one eligible representative per family. The validation-weighted rule gives points based on each representative’s weaker prior year with 100 neutral observations and a 2,000-point cap. These two aggregates use one representative per family. The larger caucus has its own roster and results. A direct aggregate means it had a decisive eligible vote. Substitutions count individual representatives only.

| Method | Repeated calls | Direct | Fallback | Substitutions | Above published | Adjusted gains |
|---|---:|---:|---:|---:|---:|---:|
| Ranked | 767,080 | 619,701 | 147,379 | 0 | 0 | 0 |
| No weekly market | 767,080 | 637,200 | 129,880 | 0 | 2 | 0 |
| Reserve | 767,080 | 636,706 | 130,374 | 13,744 | 2 | 0 |

Every first-rank comparison uses the same sorted question seals and settlement rules. The audit includes two-sided exact paired tests, Wilson intervals, 2,000 week-block resamples and 2,000 within-week permutations. We applied a single Holm correction to all 12,000 tests against first rank. Comparisons with prior models are descriptive. The recheck reproduced R247’s 2,301,240 repeated calls and all original archived input availability counts. A separate implementation reconstructed all 28,128 representative model calls on 1,758 game and strike combinations. All sides matched. The largest absolute probability difference was below 1e-10. The reserve and restricted views use voting decisions from the registered lines. Only the ranked individual forecasts have probability losses in this audit. Repeated cases across cutoffs, venues and policy variants are dependent. No selected maximum establishes forward performance.


