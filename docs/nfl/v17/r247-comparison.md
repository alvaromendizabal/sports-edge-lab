# NFL · R247 paired comparison

Through 207 finals the published 2026 Kalshi replays retained **124/194 spreads at one hour** and **130/198 totals at five minutes**. On the original 194 finals they were 124/194 and 128/194. Those published ranks are season-selected. The new methods use earlier-season selection and retrospective 2026 scoring. There were no new signed grades. Weekly locks and Circa remain fixed.

## Weekly validation

The two earlier seasons receive equal weight. Prior means the R246 leader in each market. Each R247 family competed on the same 2024 and 2025 weekly lines with 2026 outcomes masked. Change is in percentage points. Neither spread nor total beat its previous validation high. The best spread remains 60.48% from R244, with 149/250 and 154/251. The best total remains 61.74% from R246, with 151/248 and 159/254.

| Market | Selection | Family | 2024 | 2025 | Mean | Change |
|---|---|---|---:|---:|---:|---:|
| Spread | Prior | RandomForest | 152/250 | 149/251 | 60.0813% | +0.0000 |
| Spread | Ranked | TensorFlow | 154/250 | 141/251 | 58.8876% | -1.1936 |
| Spread | No weekly market | TensorFlow | 154/250 | 141/251 | 58.8876% | -1.1936 |
| Total | Prior | XGBoost | 151/248 | 159/254 | 61.7428% | +0.0000 |
| Total | Ranked | PyTorch | 153/248 | 154/254 | 61.1617% | -0.5810 |
| Total | No weekly market | TensorFlow | 142/248 | 152/254 | 58.5503% | -3.1925 |
| Winner | Prior | PyTorch | 182/254 | 182/253 | 71.7952% | +0.0000 |
| Winner | Ranked | LightGBM | 189/254 | 175/253 | 71.7897% | -0.0054 |
| Winner | No weekly market | ExtraTrees | 182/254 | 173/253 | 70.0165% | -1.7787 |

R247 estimated historical spread and total relationships inside earlier training folds. It combined these estimates with rank summaries, differences between feature groups and scaled score targets. These calculated features are distinct from observed prices. Each batch used five annual forecast origins with training on earlier seasons only. The eight families covered 130,944 ordinary configurations and 256 shuffled controls. Each ordinary configuration used one of 1,023 feature subsets, four estimator settings, two targets and two recency choices. Direct, reverse, logistic, isotonic, global error, recency-weighted error, conditional error and median rules give 1,047,552 candidate policies per market. Calibration used predictions on earlier seasons withheld from their respective fits. The same two seasons determined the rankings, so these scores can overstate future accuracy.

The **ranked** view uses the highest weekly validation accuracy from each family. Mean Brier loss and stable identity break ties. The five displayed selections have distinct validation ballots. In the **no weekly market** view we reselect within the 511 subsets that exclude the weekly market group. We also remove the market-residual target, leaving 4,088 configurations per family. A quote is still necessary to set the strike. The separate **reserve** test keeps each ranked call when available and substitutes that family’s no-weekly-market decision only for unavailable inputs. A missing model in either standalone view, or two missing models under the reserve rule, uses the predeclared market control. A split or empty aggregate also uses that control.

[Family validation and recency sensitivities](r247-validation.csv) · [Reliability bins for direct ranked forecasts](r247-calibration.csv.gz)

The [paired weekly results](r247-validation-pairs.csv) show where decisions changed relative to R246. In the 2026 replay none of the 12,000 core comparisons beat the published first rank. Weekly validation, selected 2026 replay results and independent future grades answer different questions. The 2026 results do not enter weekly model selection.

## Supplemental validation

All 9,364 supplemental groups finished with 423,856 fit requests across 102 methods, zero failed groups and zero reused groups. The audit reconstructed the saved digest from the 9,364 individual hashes. One request can fit several models. Twenty classifiers and 22 score regressors covered every one of the 1,023 feature subsets. Another 60 methods used 770 combinations compatible with their required inputs, for 43,736 total method and subset combinations.

| Best supplemental record | 2024 | 2025 | Mean | Mean Brier loss |
|---|---:|---:|---:|---:|
| Spread | 149/250 | 140/251 | 57.69% | 0.2545 |
| Total | 152/248 | 147/254 | 59.58% | 0.2457 |
| Winner | 185/254 | 176/253 | 71.20% | 0.2116 |

Neither supplemental spread nor total validation exceeded the earlier high. This table uses historical weekly targets only. These methods are outside the eight-family core ranking and caucus. The saved summary does not establish venue-specific replay scores for them. In particular, a binary classification at one strike cannot answer a different strike. The mandatory weekly inputs must also be available at the quote. No supplemental method received a signed grade.

[Feature group effects](r247-effect.md) · [How unanimity performed](r247-support.md) · [Direct and fallback errors](r247-diagnosis.md)

## Same 2026 questions

The following rows use the same archived Kalshi questions and lines at each stated cutoff. These are retrospective answers to earlier questions. Counts are correct calls, except for the graded, direct and fallback columns. The reserve rule uses the full-grid leader’s family. The no-weekly-market leader can come from a different family.

| Question | Method | Graded | Published | Control | Prior | New | Direct | Fallback |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Spread at one hour | Ranked | 194 | 124 | 106 | 102 | 91 | 180 | 14 |
| Spread at one hour | No weekly market | 194 | 124 | 106 | 102 | 91 | 180 | 14 |
| Spread at one hour | Reserve | 194 | 124 | 106 | 102 | 91 | 180 | 14 |
| Total at five minutes | Ranked | 198 | 130 | 98 | 83 | 93 | 179 | 19 |
| Total at five minutes | No weekly market | 198 | 130 | 98 | 83 | 92 | 184 | 14 |
| Total at five minutes | Reserve | 198 | 130 | 98 | 83 | 93 | 184 | 14 |
| Winner at five minutes | Ranked | 197 | 140 | 134 | 128 | 135 | 178 | 19 |
| Winner at five minutes | No weekly market | 197 | 140 | 134 | 128 | 125 | 183 | 14 |
| Winner at five minutes | Reserve | 197 | 140 | 134 | 128 | 135 | 183 | 14 |

Here is how often each choice beat or matched the prior validation leader across 30 on-time comparisons per market. The last column counts improvements against the published first rank. Many panels reuse the same games.

| Market | Method | Higher | Tied | Lower | Above published |
|---|---|---:|---:|---:|---:|
| Spread | Ranked | 4 | 1 | 25 | 0 |
| Spread | No weekly market | 4 | 1 | 25 | 0 |
| Spread | Reserve | 4 | 1 | 25 | 0 |
| Total | Ranked | 28 | 0 | 2 | 0 |
| Total | No weekly market | 26 | 1 | 3 | 0 |
| Total | Reserve | 27 | 1 | 2 | 0 |
| Winner | Ranked | 27 | 3 | 0 | 0 |
| Winner | No weekly market | 0 | 3 | 27 | 0 |
| Winner | Reserve | 27 | 3 | 0 | 0 |

[Ranked comparisons](r247-paired.csv.gz) · [No weekly market](r247-direct-paired.csv.gz) · [Reserve policy](r247-reserve-paired.csv.gz)

## Pittsburgh at Jacksonville

Rows show direct calls among the first five families. Source times vary by venue. The dates in the preview ledger identify which quotes were refreshed. These are pregame observations, with no guarantee of execution. A fallback count of five means there were no direct calls from those five models. The latest input among these direct calls is 2026-11-25T02:39:13Z. The weekly market flags and levels were still missing. Repricing uses the historical forecast and the selected contract line. None of these unsigned previews can be credited as an earlier deadline forecast.

| Venue | Market | Ranked calls | Fallbacks | Calls without weekly market data | Fallbacks | Market control |
|---|---|---|---:|---|---:|---|
| Kalshi | Spread | 1 × JAX -6.5 | 4 | 3 × JAX -6.5 · 2 × PIT +6.5 | 0 | PIT +6.5 |
| DraftKings | Spread | 1 × JAX -6 | 4 | 4 × JAX -6 · 1 × PIT +6 | 0 | JAX -6 |
| FanDuel | Spread | 1 × JAX -5.5 | 4 | 4 × JAX -5.5 · 1 × PIT +5.5 | 0 | JAX -5.5 |
| Kalshi | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| DraftKings | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| FanDuel | Total | None | 5 | 5 × Over 37.5 | 0 | Under 37.5 |
| Kalshi | Winner | None | 5 | 5 × JAX | 0 | JAX |
| DraftKings | Winner | None | 5 | 5 × JAX | 0 | JAX |
| FanDuel | Winner | None | 5 | 5 × JAX | 0 | JAX |

[Every preview with input, observed price, calculation and deadline](r247-preview.csv) · [Ranked histories](r247-team-history.csv.gz) · [No weekly market histories](r247-direct-team-history.csv.gz)

The first 194 finals use the most recent observation by each deadline or, separately, the nearest pregame observation with earlier preferred on a tie. The strict expansion adds only games whose archived first-rank calculation and price both arrived by the deadline. The inclusive expansion permits later pregame evidence in that comparison. The extended questions retain the original signed lines. The Kalshi winner comparison keeps separate native and opposing-team YES panels. Neither Pittsburgh nor Jacksonville played among the 13 added finals.

## Coverage and uncertainty

The [original archive census](r247-coverage.csv) retains all 285 game slots and ten cutoff labels. Its 260 panels contain 74,100 opportunities per view, 44,826 eligible quotes and 37,942 grades as of that earlier snapshot. Missing targets, future slots, later observations, exclusions and ungraded rows are separate. Polymarket US has no verified historical settlement panel. The three supported venues are Kalshi, DraftKings and FanDuel.

The [overlap ledger](r247-overlap.csv.gz) reports common games across the three markets, intersections by venue pair, three-way and all-four overlaps. An equal binary score threshold only establishes that the same final score would have produced the same side among the graded games compared. Quote timing, agreement on ties, push rules and settlement evidence still matter. The ledger cannot establish cross-venue superiority. No four-way settlement comparison qualified.

Each method has 400 panels, eight family representatives and two aggregates. Equal voting counts one eligible representative per family. The validation-weighted rule gives points based on each representative’s weaker prior year with 100 neutral observations and a 2,000-point cap. These two aggregates use one representative per family. The larger caucus has its own roster and results. A direct aggregate means it had a decisive eligible vote. Substitutions count individual representatives only.

| Method | Repeated calls | Direct | Fallback | Substitutions | Above published | Adjusted gains |
|---|---:|---:|---:|---:|---:|---:|
| Ranked | 767,080 | 620,224 | 146,856 | 0 | 0 | 0 |
| No weekly market | 767,080 | 636,643 | 130,437 | 0 | 0 | 0 |
| Reserve | 767,080 | 635,503 | 131,577 | 12,738 | 0 | 0 |

Every first-rank comparison uses the same sorted question seals and settlement rules. The audit includes two-sided exact paired tests, Wilson intervals, 2,000 week-block resamples and 2,000 within-week permutations. We applied a single Holm correction to all 12,000 tests against first rank. Comparisons with prior models are descriptive. The recheck reproduced R246’s 2,301,240 repeated calls and all original archived input availability counts. A separate implementation reconstructed all 28,128 representative model calls on 1,758 game and strike combinations. All sides matched. The largest probability difference was under 0.000000000000004. The reserve and restricted views use voting decisions from the registered lines. Only the ranked individual forecasts have probability losses in this audit. Repeated cases across cutoffs, venues and policy variants are dependent. No selected maximum establishes forward performance.


