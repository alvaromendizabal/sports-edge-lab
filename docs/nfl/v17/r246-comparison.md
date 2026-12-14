# NFL · R246 paired comparison

In the 2026 Kalshi replays the published first ranks retained **124/194 spreads at one hour** and **128/194 totals at five minutes** on the first 194 finals. Through 207 finals the on-time comparison covered **124/194 spreads** and **130/198 totals**. Those published ranks are season-selected. The new methods use earlier-season selection and retrospective 2026 scoring. There were no new signed grades. Weekly locks and Circa remain fixed.

## Weekly validation

The two earlier seasons receive equal weight. Prior refers to R245. Every R246 family competed on the same two validation seasons, with 2026 outcomes masked. The change column is in percentage points against each prior validation leader. Only the total leader improved in weekly validation. Neither spread nor total beat its published leader on the matched 2026 panels. The two small winner gains were both on late-inclusive panels and neither survived multiplicity correction.

| Market | Selection | Family | 2024 | 2025 | Mean | Change |
|---|---|---|---:|---:|---:|---:|
| Spread | Prior | XGBoost | 149/250 | 154/251 | 60.4773% | +0.0000 |
| Spread | Ranked | RandomForest | 152/250 | 149/251 | 60.0813% | -0.3960 |
| Spread | No weekly market | TensorFlow | 150/250 | 138/251 | 57.4900% | -2.9873 |
| Total | Prior | RandomForest | 149/248 | 157/254 | 60.9458% | +0.0000 |
| Total | Ranked | XGBoost | 151/248 | 159/254 | 61.7428% | +0.7969 |
| Total | No weekly market | Ridge | 152/248 | 141/254 | 58.4011% | -2.5448 |
| Winner | Prior | PyTorch | 190/254 | 176/253 | 72.1842% | +0.0000 |
| Winner | Ranked | PyTorch | 182/254 | 182/253 | 71.7952% | -0.3890 |
| Winner | No weekly market | RandomForest | 186/254 | 174/253 | 71.0015% | -1.1827 |

R246 fit score models using principal components from earlier training records, interactions between groups and a transformed response that limits the influence of large scores. Each batch used five annual forecast origins with training on earlier seasons only. The eight families covered 130,944 ordinary configurations and 256 shuffled controls. Each ordinary configuration used one of 1,023 feature subsets, four estimator settings, two targets and two recency choices. Direct, reverse, logistic, isotonic, global error, recency-weighted error, conditional error and median rules give 1,047,552 candidate policies per market. Calibration used predictions on earlier seasons withheld from their respective fits. The same two seasons determined the rankings, so these scores can overstate future accuracy.

The **ranked** view uses the highest weekly validation accuracy from each family. Mean Brier loss and stable identity break ties. The five displayed selections have distinct validation ballots. In the **no weekly market** view we reselect within the 511 subsets that exclude the weekly market group. We also remove the market-residual target, leaving 4,088 configurations per family. A quote is still necessary to set the strike. The separate **reserve** test keeps each ranked call when available and substitutes that family’s no-weekly-market decision only for unavailable inputs. A missing model in either standalone view, or two missing models under the reserve rule, uses the predeclared market control. A split or empty aggregate also uses that control.

[Family validation and recency sensitivities](r246-validation.csv) · [Reliability bins for direct ranked forecasts](r246-calibration.csv.gz)

The totals leader added two correct decisions in each validation year. Across both years 101 decisions favored the new leader and 97 favored the previous one. The exact paired test of those 198 disagreements gave p = 0.831. This is a descriptive check across selected models, separate from equal-year scoring. It does not establish a reliable improvement. The [validation disagreements](r246-validation-pairs.csv) show each year separately.

[Feature group effects](r246-effect.md) · [How unanimity performed](r246-support.md)

## Same 2026 questions

The following rows use the same archived Kalshi questions and lines at each stated cutoff. These are retrospective answers to earlier questions. Counts are correct calls, except for the graded, direct and fallback columns. The reserve rule uses the full-grid leader’s family. The no-weekly-market leader can come from a different family.

| Question | Method | Graded | Published | Control | Prior | New | Direct | Fallback |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Spread at one hour | Ranked | 194 | 124 | 106 | 101 | 102 | 179 | 15 |
| Spread at one hour | No weekly market | 194 | 124 | 106 | 101 | 98 | 180 | 14 |
| Spread at one hour | Reserve | 194 | 124 | 106 | 101 | 103 | 180 | 14 |
| Total at five minutes | Ranked | 198 | 130 | 98 | 94 | 83 | 179 | 19 |
| Total at five minutes | No weekly market | 198 | 130 | 98 | 94 | 88 | 184 | 14 |
| Total at five minutes | Reserve | 198 | 130 | 98 | 94 | 84 | 184 | 14 |
| Winner at five minutes | Ranked | 197 | 140 | 134 | 125 | 128 | 178 | 19 |
| Winner at five minutes | No weekly market | 197 | 140 | 134 | 125 | 125 | 183 | 14 |
| Winner at five minutes | Reserve | 197 | 140 | 134 | 125 | 129 | 183 | 14 |

Here is how often each choice beat or matched the prior validation leader across 30 on-time comparisons per market. The last column counts improvements against the published first rank. Many panels reuse the same games.

| Market | Method | Higher | Tied | Lower | Above published |
|---|---|---:|---:|---:|---:|
| Spread | Ranked | 22 | 2 | 6 | 0 |
| Spread | No weekly market | 5 | 0 | 25 | 0 |
| Spread | Reserve | 23 | 4 | 3 | 0 |
| Total | Ranked | 1 | 1 | 28 | 0 |
| Total | No weekly market | 12 | 3 | 15 | 0 |
| Total | Reserve | 1 | 0 | 29 | 0 |
| Winner | Ranked | 25 | 3 | 2 | 0 |
| Winner | No weekly market | 6 | 20 | 4 | 0 |
| Winner | Reserve | 25 | 3 | 2 | 0 |

[Ranked comparisons](r246-paired.csv.gz) · [No weekly market](r246-direct-paired.csv.gz) · [Reserve policy](r246-reserve-paired.csv.gz)

## Pittsburgh at Jacksonville

Rows show direct calls among the first five families. Source times vary by venue. The dates in the preview ledger identify which quotes were refreshed. These are pregame observations, with no guarantee of execution. A fallback count of five means there were no direct calls from those five models. The latest input among these direct calls is 2026-11-25T02:39:13Z. The weekly market flags and levels were still missing. Repricing uses the historical forecast and the selected contract line. None of these unsigned previews can be credited as an earlier deadline forecast.

| Venue | Market | Ranked calls | Fallbacks | Calls without weekly market data | Fallbacks | Market control |
|---|---|---|---:|---|---:|---|
| Kalshi | Spread | None | 5 | 1 × PIT +6.5 · 4 × JAX -6.5 | 0 | PIT +6.5 |
| DraftKings | Spread | None | 5 | 1 × PIT +6 · 4 × JAX -6 | 0 | JAX -6 |
| FanDuel | Spread | None | 5 | 1 × PIT +6.5 · 4 × JAX -6.5 | 0 | PIT +6.5 |
| Kalshi | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| DraftKings | Total | None | 5 | 5 × Over 37.5 | 0 | Over 37.5 |
| FanDuel | Total | None | 5 | 5 × Over 37.5 | 0 | Under 37.5 |
| Kalshi | Winner | 1 × JAX | 4 | 5 × JAX | 0 | JAX |
| DraftKings | Winner | 1 × JAX | 4 | 5 × JAX | 0 | JAX |
| FanDuel | Winner | 1 × JAX | 4 | 5 × JAX | 0 | JAX |

[Every preview with input, observed price, calculation and deadline](r246-preview.csv) · [Ranked histories](r246-team-history.csv.gz) · [No weekly market histories](r246-direct-team-history.csv.gz)

The first 194 finals use the most recent observation by each deadline or, separately, the nearest pregame observation with earlier preferred on a tie. The strict expansion adds only games whose archived first-rank calculation and price both arrived by the deadline. The inclusive expansion permits later pregame evidence in that comparison. The extended questions retain the original signed lines. The Kalshi winner comparison keeps separate native and opposing-team YES panels. Neither Pittsburgh nor Jacksonville played among the 13 added finals.

## Coverage and uncertainty

The [original archive census](r246-coverage.csv) retains all 285 game slots and ten cutoff labels. Its 260 panels contain 74,100 opportunities per view, 44,826 eligible quotes and 37,942 grades as of that earlier snapshot. Missing targets, future slots, later observations, exclusions and ungraded rows are separate. Polymarket US has no verified historical settlement panel. The three supported venues are Kalshi, DraftKings and FanDuel.

The [overlap ledger](r246-overlap.csv.gz) reports common games across the three markets, intersections by venue pair, three-way and all-four overlaps. An equal binary score threshold only establishes that the same final score would have produced the same side among the graded games compared. Quote timing, agreement on ties, push rules and settlement evidence still matter. The ledger cannot establish cross-venue superiority. No four-way settlement comparison qualified.

Each method has 400 panels, eight family representatives and two aggregates. Equal voting counts one eligible representative per family. The validation-weighted rule gives points based on each representative’s weaker prior year with 100 neutral observations and a 2,000-point cap. These two aggregates use one representative per family. The larger caucus has its own roster and results. A direct aggregate means it had a decisive eligible vote. Substitutions count individual representatives only.

| Method | Repeated calls | Direct | Fallback | Substitutions | Above published | Adjusted gains |
|---|---:|---:|---:|---:|---:|---:|
| Ranked | 767,080 | 620,908 | 146,172 | 0 | 0 | 0 |
| No weekly market | 767,080 | 636,468 | 130,612 | 0 | 2 | 0 |
| Reserve | 767,080 | 635,904 | 131,176 | 13,053 | 0 | 0 |

Every first-rank comparison uses the same sorted question seals and settlement rules. The audit includes two-sided exact paired tests, Wilson intervals, 2,000 week-block resamples and 2,000 within-week permutations. We applied a single Holm correction to all 12,000 tests against first rank. Comparisons with prior models are descriptive. The independent recheck reproduced R245’s 2,301,240 repeated calls and all original archived input availability counts before introducing R246. A separate implementation reconstructed all 28,128 representative model calls on 1,758 game and strike combinations. All sides matched. The largest probability difference was under 0.000000000000004. The reserve and restricted views use voting decisions from the registered lines. Only the ranked individual forecasts have probability losses in this audit. Repeated cases across cutoffs, venues and policy variants are dependent. No selected maximum establishes forward performance.

Registration SHA-256 is `88244cb8acd3c40564898daf40ceb01868fcfe5ed0b9b1b0e8bace83a786fcef`.
