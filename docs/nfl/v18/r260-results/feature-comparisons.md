# R260 · Did the extra features help?

These are changes in **2025 validation accuracy in percentage points**, comparing otherwise matched runs. For injury and weather, positive values favor keeping the inputs. Each algorithm gets equal weight within a cutoff, each cutoff gets equal weight within a market, and each venue has its own numbers. Models and games recur. Small differences do not demonstrate an independent advantage.

| Validation venue | Spread, injury | Total, injury | Spread, weather | Total, weather |
|---|---:|---:|---:|---:|
| Kalshi | −0.165 | −0.014 | −0.069 | +0.265 |
| DraftKings | −0.175 | +0.049 | +0.017 | +0.229 |
| FanDuel | −0.202 | +0.022 | +0.187 | +0.126 |

The availability inputs slightly reduced matched spread accuracy at all three venues. Totals barely changed. Weather improved the average totals result at all three. Limited timestamped lineup data constrains interpretation. These changes describe the R260 inputs. R261 has a different set of derived variables.

The [comparison file](matched-removals.csv) reduces 1,416,411 paired comparisons to 1,500 rows. For pricing, source and freshness, each effect is the named variant minus its baseline. For removal tests, each effect is the complete model minus the version with the named block removed. Price and venue effects reflect the precise overlap of eligible training runs. Each election uses its assigned validation venue, including the FanDuel transfer to Polymarket US.

No 2026 outcomes enter these comparisons. The panel-matched analysis used the archived report with SHA-256 `9996c3d085598e905269512afbdd4d29ad5de5684d98dfb30d9934c1c19c0d65`.
