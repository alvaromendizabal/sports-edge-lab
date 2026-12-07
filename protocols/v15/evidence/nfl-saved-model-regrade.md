# NFL · 191 completed games on the no-floor target

At the December 6, 4:50 p.m. Pacific schedule snapshot, 191 of 272 regular-season fixtures were final. Both markets had a verified observed pair in all 191 games. Fourteen spread and seventeen total menus had a rival whose quote could still change the ranking. All policies used identical native contracts within each comparison. The winner policy separately stood at 133/190 (70.00%) with one NFL tie.

The bounded regrade used 20 saved spread distributions and eight total distributions, 800 spread settings and 320 total settings, with zero new fits in this grid. It searched original and reversed probability directions separately. All 3,908 overlapping direct probabilities matched their earlier returns to numerical precision. Existing fitted transforms, model clocks and fallback rules were retained. Predictions were sealed before this new grade join. The current season was already selection-exposed.

| Market | Evidence | Retrospective leader | Correct / graded | Kalshi control | Model-only / control-only correct | More for 70% |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Spread | all best observed | Original · Huber Ridge | 106/191 (55.50%) | 99/191 | 41/34 | 28 |
| Spread | all best observed | Reversal diagnostic · Catboost | 113/191 (59.16%) | 99/191 | 42/28 | 21 |
| Spread | market-wide proven | Original · Huber Ridge | 100/177 (56.50%) | 91/177 | 40/31 | 24 |
| Spread | market-wide proven | Reversal diagnostic · Catboost | 105/177 (59.32%) | 91/177 | 42/28 | 19 |
| Total | all best observed | Original · Hist Gradient | 107/191 (56.02%) | 101/191 | 47/41 | 27 |
| Total | all best observed | Reversal diagnostic · Extra Trees | 122/191 (63.87%) | 101/191 | 57/36 | 12 |
| Total | market-wide proven | Original · Hist Gradient | 95/174 (54.60%) | 89/174 | 43/37 | 27 |
| Total | market-wide proven | Reversal diagnostic · Extra Trees | 110/174 (63.22%) | 89/174 | 53/32 | 12 |

Four opening weeks supplied the initial history for a separate weekly selection test. Choosing a policy using only earlier weeks' available settlements scored **59/127 spreads (46.46%)** against a 64/127 market control and **73/127 totals (57.48%)** against 69/127. All 127 subsequent games in each market were scored. This research design and base model set had prior 2026 exposure. The retrospective leaderboard ranks settings by accuracy, then lower Brier score, then stable ID. Its intervals do not account for selecting the winner of many comparisons.

[Direct/fallback counts, intervals and matched errors](nfl-leaders.csv) · [Same-season training vs time-ordered prediction](nfl-training-fit.md) · [Earlier season ledger](../../../tracks/nfl/current/research/t15-no-floor-20261206/README.md)

The private registration, model grids, decisions, comparison receipts and future challenger identifiers accompany the owner's handoff. The forward challenger freeze has SHA-256 `acbf8a594816068c4ca4b83bfd02a180fdcc6c796a1d686b0d5790f1aa8da2bf`. Only issues recorded after the freeze was durably published can accrue forward grades.
