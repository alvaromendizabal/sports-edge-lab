# Additional saved-model recovery

December 6, 2026. The Sunday score snapshot ends at 3:57 p.m. Pacific. These supplementary results use the same sealed Kalshi spread contract as every other Sunday policy. They measure a retrospective line selection from a forecast that was already stored before kickoff. The original archive contains no as-issued picks from these two policies on these exact game lines.

| Frozen sport-only model | Direct / fallback / missing on 9 selected lines | Correct / wrong / pending | Graded accuracy (95% Wilson interval) | Market correct / graded | Model only / market only correct | More correct needed for 70% on same six |
|---|---:|---:|---:|---:|---:|---:|
| Extra Trees | 9 / 0 / 0 | 1 / 5 / 3 | 16.7% (3.0–56.4%) | 1 / 6 | 1 / 1 | 4 |
| LightGBM | 9 / 0 / 0 | 1 / 5 / 3 | 16.7% (3.0–56.4%) | 1 / 6 | 1 / 1 | 4 |

Eleven games had reached cutoff. Nine had selected lines, one complete menu had no qualifying pair and one selection was unresolved. Of the seven final games, six had selected lines. Extra Trees alone got Cincinnati–Cleveland right and LightGBM alone got Green Bay–New Orleans right. Both missed the other four. All 18 side decisions and their target hashes appear in [additional-saved-spread-replays.csv](additional-saved-spread-replays.csv).

## What the archive proves

The two N232 margin laws and their 92 future forecasts appear in a verified manifest committed on December 5 at 4:57:24 p.m. Pacific. Its file hash matches the later R11 copy. The original payload was frozen five seconds before that commit. Its weekly inputs were frozen November 25, with a retained source revision November 29. Neither policy incorporated late-week injury or weather updates.

I rebuilt the frozen payload byte-for-byte from the retained registry, two original fitted estimators and original implementation. Both used 188 selected features each. Feature selection, scaling and fitting used seasons through 2025. The original per-feature means and scales match each signed fit identity. Each model's margin distribution used 1,139 out-of-fold residuals from 2022–25. The line replay sums probability over the signed integer margins satisfying native YES and selects native NO when the YES probability is at most one-half. All predictions were sealed before this replay joined them to settlement. The Sunday outcomes were previously visible, so these exploratory results belong outside a locked historical evaluation. No model was refit. The SHA-256 of the retained forecast file begins `f48d7c86577928d7`.

## Remaining historical candidates

| Evidence checked | Finding | Dependency for historical regrading |
|---|---|---|
| All 60 N232 margin and 60 N232 total candidates | Selected 2026 features include a market input or market-derived parent in 58 of 60 margin fits and 58 of 60 total fits. | Verify source publication clocks per fixture, refresh changed market features at T−15 and use the identical fitted pipeline. |
| Remaining two sport-only margin and two total candidates | Removing market inputs leaves game, availability, venue, scheme or weather dependencies. The historical registry contains weekly context and lacks witnessed pregame publication for the archived observations. | Verify per-game source clocks for old games. A later archive commit establishes availability only for games after that commit. |
| R11 N232 recovery | 8,100 margin candidate–game rows lacked clock receipts on the 135 selected historical spreads. The totals dependency register contained 360 stages across 60 candidates with zero executed. | Authenticate fitted payloads and transforms for totals, register a native total probability and side rule and close source dependencies. Target and fitted version must match. |
| Boosted and neural distribution families | Four saved margin location heads already have clock-qualified empirical distributions for 129 games. Six of the original 135 rows had changed clinical-age inputs. | Conditional-scale and key-number probabilities need separate evidence. The saved 64-feature scale heads contain 64, 62, 63 and 63 features outside their corresponding location heads for XGBoost, CatBoost, PyTorch and TensorFlow respectively. The existing location receipts do not establish the clocks for those added features. |

The 18 direct Sunday predictions extend the saved-model study. They do not change the season-to-date primary, market-control, or exploratory leaderboards. A 70% full-season claim requires additional correct, graded predictions under the same target.
