# NBA V18 research audit

This audit concerns 2025–26 retrospective validation. The original release keeps its status. These supplementary comparisons cannot justify a production change or an independent 75% claim. Spread and total results are reported separately on the same games, quotes and deadlines within each comparison. Winner results are retained separately.

## What ran

| Work | Registered | Completed | Excluded or failed |
| --- | ---: | ---: | ---: |
| Score procedures | 152 | 132 | 20 unavailable framework configurations |
| Score training origins | 608 | 528 | 80 blocked before estimator execution |
| Ensemble rules | 4 | 4 | 0 |
| Ensemble contributor removals | 112 | 112 | 0 |
| Matched price specifications | 5,922 | 5,912 | 10 |
| Availability model executions | 492 | 492 | 0 |

All 28 named scikit-learn algorithms completed four settings each for both point heads. Another 20 group tests used Ridge. Earlier training seasons predicted each of 2022–23, 2023–24 and 2024–25. The final point models trained through 2024–25. Every model used the same outcome-free validation and test feature files. The score procedure count treats a joint forecast as one procedure. An origin can require separate head fits. Prediction rows, repeated readings and price comparisons earn no extra algorithm credit.

The full grid contains 540,144 score configurations over 1,023 nonempty input group combinations. This screen covered 152 slots. The 539,992 outside those slots remain untested in this screen. The 20 blocked slots also remain unresolved here. XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow were unavailable in this local runtime. Their host results require independent verification. The screen checkpoint reproduced all 132 completed score procedures and 116 ensemble outputs exactly, without new fits.

The base models see schedules, travel and rest proxies when available, earlier team and opponent performance, possession-adjusted efficiency, shooting, turnover and rotation summaries. Each procedure may use a subset. Last-known performance freezes with the training history. Pregame availability enters a separate study. Report reconstructions cannot establish what a live user actually saw. The score grid learns no market inputs. The separate price study measures the contribution of quoted lines and payouts wherever prior paired data exist.

## Reading the files

- [Fit counts](fit-counts.csv) separates procedure completions, missing dependencies, warm reuse and price failures for each identity. [Audit totals](audit.json) verifies the checkpoints.
- [Price comparisons](prices/README.md) show actual matched line and payout changes, direct calls and failed configurations.
- [Availability comparisons](impact/README.md) report the incremental effect of earlier injury information on each market.
- [Local dispersion](dispersion/README.md) tests the registered cross-project NBA total question on the native five-minute panel.

The score screen used three earlier-only evaluation folds. The additional one-season price transfers and availability diagnostics are excluded from election. All comparisons retain unsupported cells as gaps. No game-level quotes, player histories or exact recipes are included here.
