# NFL · R245 paired comparison

In the 2026 Kalshi replays the published first ranks retained **124/194 spreads at one hour** and **128/194 totals at five minutes** on the first 194 finals. Through 207 finals the on-time comparison covered **124/194 spreads** and **130/198 totals**. Those published ranks are season-selected. The new methods use earlier-season selection and retrospective 2026 scoring. There were no new signed grades. Weekly locks and Circa remain fixed.

## Weekly validation

The two earlier seasons receive equal weight. The prior spread comparison uses R244. The prior totals and winner comparisons use R243. The change column is in percentage points against each prior validation leader.

| Market | Selection | Family | 2024 | 2025 | Mean | Change |
|---|---|---|---:|---:|---:|---:|
| Spread | Prior | XGBoost | 149/250 | 154/251 | 60.4773% | +0.0000 |
| Spread | Ranked | XGBoost | 149/250 | 154/251 | 60.4773% | +0.0000 |
| Spread | No weekly market | TensorFlow | 151/250 | 144/251 | 58.8853% | -1.5920 |
| Total | Prior | RandomForest | 152/248 | 147/254 | 59.5822% | +0.0000 |
| Total | Ranked | RandomForest | 149/248 | 157/254 | 60.9458% | +1.3637 |
| Total | No weekly market | TensorFlow | 150/248 | 146/254 | 58.9821% | -0.6001 |
| Winner | Prior | LightGBM | 183/254 | 178/253 | 71.2015% | +0.0000 |
| Winner | Ranked | PyTorch | 190/254 | 176/253 | 72.1842% | +0.9827 |
| Winner | No weekly market | RandomForest | 178/254 | 176/253 | 69.8220% | -1.3795 |

The complete spectral search combines 32,800 batches from R244 and 98,400 from R245. Each batch used five annual training origins with earlier seasons only. Together the eight families covered 130,944 ordinary configurations and 256 shuffled controls. Each ordinary configuration used one of 1,023 feature subsets, four estimator settings, two targets and two recency choices. Direct, reverse, logistic, isotonic, global error, recency-weighted error, conditional error and median rules give 1,047,552 candidate policies per market. Earlier out-of-fold predictions trained the calibrations. The same seasons selected the maxima, so the apparent gain can overstate future accuracy.

The **ranked** view uses the highest weekly validation accuracy from each family. Mean Brier loss and stable identity break ties. The five displayed selections have distinct validation ballots. In the **no weekly market** view we reselect within the 511 subsets that exclude the weekly market group. We also remove the market-residual target, leaving 4,088 configurations per family. A quote is still necessary to set the strike. The separate **reserve** test keeps each ranked call when available and substitutes that family’s no-weekly-market decision only for unavailable inputs. A missing model in either standalone view, or two missing models under the reserve rule, uses the predeclared market control. A split or empty aggregate also uses that control.

[Family validation, controls and recency sensitivities](r245-validation.csv) · [Reliability bins for direct ranked forecasts](r245-calibration.csv.gz)

## Same 2026 questions

The following rows use the same on-time Kalshi questions and lines at each stated cutoff. Counts are correct calls, except for the graded, direct and fallback columns. The reserve rule uses the full-grid leader’s family. The no-weekly-market leader can come from a different family.

| Question | Method | Graded | Published | Control | Prior | New | Direct | Fallback |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Spread at one hour | Ranked | 194 | 124 | 106 | 101 | 101 | 179 | 15 |
| Spread at one hour | No weekly market | 194 | 124 | 106 | 101 | 101 | 180 | 14 |
| Spread at one hour | Reserve | 194 | 124 | 106 | 101 | 102 | 180 | 14 |
| Total at five minutes | Ranked | 198 | 130 | 98 | 87 | 94 | 179 | 19 |
| Total at five minutes | No weekly market | 198 | 130 | 98 | 87 | 86 | 184 | 14 |
| Total at five minutes | Reserve | 198 | 130 | 98 | 87 | 94 | 184 | 14 |
| Winner at five minutes | Ranked | 197 | 140 | 134 | 131 | 125 | 178 | 19 |
| Winner at five minutes | No weekly market | 197 | 140 | 134 | 131 | 125 | 183 | 14 |
| Winner at five minutes | Reserve | 197 | 140 | 134 | 131 | 123 | 183 | 14 |

Here is how often each choice beat or matched the prior validation leader across 30 on-time comparisons per market. The last column counts improvements against the published first rank. Many panels reuse the same games.

| Market | Method | Higher | Tied | Lower | Above published |
|---|---|---:|---:|---:|---:|
| Spread | Ranked | 0 | 30 | 0 | 0 |
| Spread | No weekly market | 8 | 6 | 16 | 0 |
| Spread | Reserve | 17 | 13 | 0 | 0 |
| Total | Ranked | 23 | 5 | 2 | 0 |
| Total | No weekly market | 14 | 1 | 15 | 0 |
| Total | Reserve | 22 | 4 | 4 | 0 |
| Winner | Ranked | 2 | 3 | 25 | 0 |
| Winner | No weekly market | 2 | 3 | 25 | 0 |
| Winner | Reserve | 0 | 3 | 27 | 0 |

[Ranked comparisons](r245-paired.csv.gz) · [No weekly market](r245-direct-paired.csv.gz) · [Reserve policy](r245-reserve-paired.csv.gz)

## Pittsburgh at Jacksonville

Rows show direct calls among the first five families. A fallback count of five means there were no direct calls from those five models. The latest input among these direct calls is 2026-11-25T02:39:13Z. The latest price cannot replace the missing weekly market flags or levels. None of these unsigned previews can be credited as an earlier deadline forecast.

| Venue | Market | Ranked calls | Fallbacks | No weekly market calls | Fallbacks | Market control |
|---|---|---|---:|---|---:|---|
| Kalshi | Spread | None | 5 | 5 × JAX -6.5 | 0 | PIT +6.5 |
| DraftKings | Spread | None | 5 | 5 × JAX -6 | 0 | JAX -6 |
| FanDuel | Spread | None | 5 | 5 × JAX -6.5 | 0 | PIT +6.5 |
| Kalshi | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| DraftKings | Total | None | 5 | 5 × Over 37.5 | 0 | Under 37.5 |
| FanDuel | Total | None | 5 | 5 × Over 37.5 | 0 | Under 37.5 |
| Kalshi | Winner | None | 5 | 5 × JAX | 0 | JAX |
| DraftKings | Winner | None | 5 | 5 × JAX | 0 | JAX |
| FanDuel | Winner | None | 5 | 5 × JAX | 0 | JAX |

[Every preview with input, observed price, calculation and deadline](r245-preview.csv) · [Ranked histories](r245-team-history.csv.gz) · [No weekly market histories](r245-direct-team-history.csv.gz)

The first 194 finals use the most recent observation by each deadline or, separately, the nearest pregame observation with earlier preferred on a tie. The strict expansion adds only games whose archived first-rank calculation and price both arrived by the deadline. The inclusive expansion permits later pregame evidence in that comparison. The extended questions retain the original signed lines. The Kalshi winner comparison keeps separate native and opposing-team YES panels. Neither Pittsburgh nor Jacksonville played among the 13 added finals.

## Coverage and uncertainty

The [original archive census](r245-coverage.csv) retains all 285 game slots and ten cutoff labels. Its 260 panels contain 74,100 opportunities per view, 44,826 eligible quotes and 37,942 grades as of that earlier snapshot. Missing targets, future slots, later observations, exclusions and ungraded rows are separate. Polymarket US has no verified historical settlement panel. The three supported venues are Kalshi, DraftKings and FanDuel.

Each method has 400 panels, eight family representatives and two aggregates. Equal voting counts one eligible representative per family. The validation-weighted rule gives points based on each representative’s weaker prior year with 100 neutral observations and a 2,000-point cap. The separate caucus has up to 100 seats per family. A direct aggregate means it had a decisive eligible vote. Substitutions count individual representatives only.

| Method | Repeated calls | Direct | Fallback | Substitutions | Above published | Adjusted gains |
|---|---:|---:|---:|---:|---:|---:|
| Ranked | 767,080 | 617,367 | 149,713 | 0 | 0 | 0 |
| No weekly market | 767,080 | 635,756 | 131,324 | 0 | 0 | 0 |
| Reserve | 767,080 | 634,447 | 132,633 | 13,744 | 0 | 0 |

Every first-rank comparison uses the same sorted question seals and settlement rules. The audit includes two-sided exact paired tests, Wilson intervals, 2,000 week-block resamples and 2,000 within-week permutations. We applied a single Holm correction to all 12,000 tests against first rank. The comparisons with prior models are descriptive. The reserve and restricted views use voting decisions from the registered lines. Only the ranked individual forecasts have probability losses in this audit. Repeated cases across cutoffs, venues and policy variants are dependent. No selected maximum establishes forward performance.

Registration SHA-256 is `0e0499fe3a620b8f2da21193a588dc34d42fdbafb4f6e94fe946931888f7545b`.
