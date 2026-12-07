# NFL V15 validation on the sealed 191-final snapshot

The observed pairs cover all 191 finals through December 6, 2026 at 4:50 p.m. Pacific. A unique market-wide best pair is proven for 177 spreads and 174 totals. One game ended in a tie and is ungraded for team winner accuracy.

The table scores held weeks 5–13. We selected a single original-direction NFL policy for each market and week, before consulting that week’s labels, using only earlier-week native settlements available before its first T−15. This tests the FBS earlier-settled-week blend-selection idea on NFL outcomes. Previously examined 2026 results informed the method and challenger families. These are retrospective chronological validations. Independently locked 2024/2025 ranking and prospective on-time 2026 accuracy are unavailable for this snapshot.

| Market and target | Correct / graded | Accuracy | 95% Wilson | Shorter-payout control | Model-only / control-only | Direct / fallback | More correct for 70% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Winner, verified winner | 84/126 | 66.67% | 58.1–74.3% | 88/126 | 3/7 | 93/33 | 5 |
| Spread, best observed | 59/127 | 46.46% | 38.0–55.1% | 64/127 | 15/20 | 91/36 | 30 |
| Spread, proven market-wide best | 57/120 | 47.50% | 38.8–56.4% | 62/120 | 15/20 | 91/29 | 27 |
| Total, best observed | 73/127 | 57.48% | 48.8–65.7% | 69/127 | 31/27 | 116/11 | 16 |
| Total, proven market-wide best | 64/117 | 54.70% | 45.7–63.4% | 61/117 | 29/26 | 107/10 | 18 |

## Season-to-date coverage of the chronological policy

The first four weeks have no completed four-week warmup. The registered fallback issues the shorter-payout market side on those games. The remaining weeks use the pre-week selection above. The all-final audit keeps both the warmup and every subsequent grade.

| Market and target | Correct / graded | Accuracy | 95% Wilson | Shorter-payout control | Model-only / control-only | Direct / fallback | More correct for 70% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Winner, verified winner | 125/190 | 65.79% | 58.8–72.2% | 129/190 | 3/7 | 93/97 | 8 |
| Spread, best observed | 94/191 | 49.21% | 42.2–56.2% | 99/191 | 15/20 | 91/100 | 40 |
| Spread, proven market-wide best | 86/177 | 48.59% | 41.3–55.9% | 91/177 | 15/20 | 91/86 | 38 |
| Total, best observed | 105/191 | 54.97% | 47.9–61.9% | 101/191 | 31/27 | 116/75 | 29 |
| Total, proven market-wide best | 92/174 | 52.87% | 45.5–60.1% | 89/174 | 29/26 | 107/67 | 30 |

## NFL totals direction challenger

This separately registered diagnostic chooses among the 160 inverted total settings by the same earlier-week rule. Native Over remains YES, and native Under remains NO. Reversal acts on the model probability before blending.

| Market and target | Correct / graded | Accuracy | 95% Wilson | Shorter-payout control | Challenger-only / control-only | Direct / fallback | More correct for 70% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Total, best observed | 74/127 | 58.27% | 49.6–66.5% | 69/127 | 32/27 | 116/11 | 15 |
| Total, proven market-wide best | 67/117 | 57.26% | 48.2–65.9% | 61/117 | 31/25 | 107/10 | 15 |

## Selection and reproducibility

The original-direction pools contain 320 winner, 400 spread and 160 total settings. These are 16 winner, 20 spread and eight total source laws with four mixture weights and five thresholds each. All forecast weights and transforms used here come from work through 2025. Selection ties use lower Brier rounded to twelve decimals, then stable policy identifier. Winner forecasts condition on a non-tie. Benchmarks infer YES when the native YES purchase ask is higher, and choose NO on equality. Selection uses all earlier observed contracts; the certified subset restricts the held-week scores. Every competitor and control is matched on fixture, contract and settlement.

The complete scorecard includes original sport-only, hybrid and unrestricted weekly selectors plus the fixed native market. No eligible dedicated sport-plus-market source pipeline was identified in this capsule. Hybrid blends have explicit market input. The 11 December 6 extensions use native-market fallback for the saved-head campaign. Training-set scores are excluded. Each Wilson interval summarizes a fixed reported count and does not adjust for correlation across games or prior design exposure.

The portable replay authenticates the saved capsule and can reproduce these dated counts. The capsule includes the immutable target, grading, model and transform digests. The row ledger keeps every observed-game selection, native settlement, tied game and certification flag. Future dates and newly acquired evidence require a new fingerprint.

[Exact validation metrics](validation-metrics.csv) · [Week-by-week choices and timing](validation-weekly.csv) · [Evidence hashes](validation-fingerprint.json)
