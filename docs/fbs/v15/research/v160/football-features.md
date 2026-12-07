# Paired football feature tests

Four predeclared comparisons reused immutable signed margins from separately standardized annual ridge fits. All pairs share the training game IDs, years, seed, ridge penalty, availability rule and held-out native contracts. Winner and spread outcomes can be evaluated from a signed margin. Totals require a combined-score forecast.

| Certified spread feature | 2025 baseline / with (227) | 2026 baseline / with (621) | 2026 with only / baseline only | 2026 paired p |
| --- | --- | --- | --- | --- |
| opponent adjusted strength | 111/127 | 305/322 | 115/98 | 0.273 |
| rest and recent form | 127/122 | 322/311 | 41/52 | 0.300 |
| common opponent history | 127/121 | 322/323 | 22/21 | 1.000 |
| direct neutral site indicator | 126/127 | 321/322 | 8/7 | 1.000 |

The paired native market won 118/227 in 2025 and 315/621 in 2026. All four 2026 certified comparisons had 621 direct predictions from both annual fits. Opponent-adjusted strength and recent form/rest come from matched transforms produced by the same implementation. The common-opponent and neutral-indicator extensions used another implementation digest. Their prediction pairs meet the same train-set, estimator and feature-difference checks, but isolated code equivalence remains unverified. The venue comparison adds only the direct neutral indicator. Both arms retain the original venue treatment inside the opponent graph. Separate conference effects were unavailable.

The audit reproduced 18,220 saved feature-arm calls on the production target hashes. Each evaluation joined native settlement after sealing 14,576 paired forecasts. There were no 2024 native grades. The source record preserves the TensorFlow repeated-output warning. Its inherited predictions file contains no TensorFlow score tape with a matching transform for these markets. The retained fits support graph, venue, form and common-opponent decomposition. Play counts for pace, explosive-play rates, returning production, transfers, starting quarterback, coach changes and time-issued weather do not appear as fitted features in these arms.

[All feature scorecards](V160_FEATURE_ABLATIONS.csv) · [Annual identities and inventory](V160_FEATURE_LINEAGE.json) · [Registration](V160_FEATURE_REGISTRATION.json) · [Method](feature_study.py)

[Archived play efficiency and time-issued availability validation](archived-features.md)
