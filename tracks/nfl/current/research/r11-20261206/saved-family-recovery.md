# Additional saved-model recovery

December 6, 2026. The Sunday score snapshot ends at 4:16 p.m. Pacific. Each supplementary replay uses the same sealed contract as the other Sunday policies in its market. They measure a retrospective line selection from a forecast that was already stored before kickoff. The original archive contains no as-issued picks from these two policies on these exact game lines.

| Frozen sport-only model | Direct / fallback / missing on 9 selected lines | Correct / wrong / pending | Graded accuracy (95% Wilson interval) | Market correct / graded | Model only / market only correct | More correct needed for 70% on this graded set |
|---|---:|---:|---:|---:|---:|---:|
| Extra Trees | 9 / 0 / 0 | 1 / 7 / 1 | 12.5% (2.2–47.1%) | 2 / 8 | 1 / 2 | 5 |
| LightGBM | 9 / 0 / 0 | 1 / 7 / 1 | 12.5% (2.2–47.1%) | 2 / 8 | 1 / 2 | 5 |

Eleven games had reached cutoff. Nine had selected lines, one complete menu had no qualifying pair and one selection was unresolved. The table includes every selected line with a confirmed NFL final and matching native settlement. On the seven morning finals, Extra Trees alone got Cincinnati–Cleveland right, LightGBM alone got Green Bay–New Orleans right, and both missed the other four eligible lines. All 18 side decisions and their target hashes appear in [additional-saved-spread-replays.csv](additional-saved-spread-replays.csv).

## What the archive proves

The two N232 margin laws and their 92 future forecasts appear in a verified manifest committed on December 5 at 4:57:24 p.m. Pacific. Its file hash matches the later R11 copy. The original payload was frozen five seconds before that commit. Its weekly inputs were frozen November 25, with a retained source revision November 29. Neither policy incorporated late-week injury or weather updates.

I rebuilt the frozen payload byte-for-byte from the retained registry, two original fitted estimators and original implementation. Each used 188 selected features. Feature selection, scaling and fitting used seasons through 2025. The original per-feature means and scales match each recorded fit identity. Each model's margin distribution used 1,139 out-of-fold residuals from 2022–25. The line replay sums probability over the signed integer margins satisfying native YES and selects native NO when the YES probability is at most one-half. All predictions were sealed before this replay joined them to settlement. The Sunday outcomes were previously visible, so these exploratory results belong outside a locked historical evaluation. No model was refit. The SHA-256 of the retained forecast file begins `f48d7c86577928d7`.

## Additional total fits recovered from the NFL owner

The original Extra Trees and LightGBM total fit payloads were present on the Space. Both matched their original artifact and scaler hashes, with 190 selected features each. Their 2026 points and the original total distribution recipe were committed by hash before Sunday kickoff. Both used prior-season training and 1,139 earlier out-of-fold residuals. The recovered fits permitted a new, explicitly selection-exposed test using an OVER/UNDER side rule registered after Sunday results became available. The spread challenger registry had specified only spreads. These total sides are retrospective.

| Model | Direct / fallback / missing on 8 selected lines | Correct / wrong / pending | Graded accuracy (95% Wilson interval) | Market correct / graded | Model only / market only correct | More correct needed for 70% on this graded set |
|---|---:|---:|---:|---:|---:|---:|
| Extra Trees | 8 / 0 / 0 | 2 / 5 / 1 | 28.6% (8.2–64.1%) | 5 / 7 | 1 / 4 | 3 |
| LightGBM | 8 / 0 / 0 | 1 / 6 / 1 | 14.3% (2.6–51.3%) | 5 / 7 | 0 / 4 | 4 |

Of the eleven past-cutoff games, eight had a selected total, two complete menus had no qualifying pair and one selection was unresolved. The two model picks agreed on the five eligible morning finals. See [additional-saved-total-replays.csv](additional-saved-total-replays.csv).

## Remaining historical candidates

| Evidence checked | Finding | Dependency for historical regrading |
|---|---|---|
| All 60 N232 margin and 60 N232 total candidates | Selected 2026 features include a market input or market-derived parent in 58 of 60 margin fits and 58 of 60 total fits. | Verify source publication clocks per fixture, refresh changed market features at T−15 and use the identical fitted pipeline. |
| Remaining two sport-only margin and two total candidates | Removing market inputs leaves game, availability, venue, scheme or weather dependencies. The historical registry contains weekly context and lacks witnessed pregame publication for the archived observations. | Verify per-game source clocks for old games. A later archive commit establishes availability only for games after that commit. |
| R11 N232 recovery | 8,100 margin candidate–game rows lacked clock receipts on the 135 selected historical spreads. The totals dependency register contained 360 stages across 60 candidates with zero executed. | Two sport-only totals fits have now been authenticated. The remaining totals models still require original fit bytes and transforms, plus market and per-game clock evidence. Target and fitted version must match. |
| Boosted and neural distribution families | Four saved margin location heads already have clock-qualified empirical distributions for 129 games. Six of the original 135 rows had changed clinical-age inputs. | Conditional-scale and key-number probabilities need separate evidence. The saved 64-feature scale heads contain 64, 62, 63 and 63 features outside their corresponding location heads for XGBoost, CatBoost, PyTorch and TensorFlow respectively. The existing location receipts do not establish the clocks for those added features. |

The 34 direct Sunday predictions extend the saved-model study. They do not change the season-to-date primary, market-control, or exploratory leaderboards. A 70% full-season claim requires additional correct, graded predictions under the same target.
