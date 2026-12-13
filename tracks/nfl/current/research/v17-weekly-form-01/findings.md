# NFL · Six new challengers on the 2024 and 2025 validation games

December 11, 2026 Pacific · [Game Center](https://nfl.janusforecast.com/) · [All 79 methods per market](matched-79.csv) · [Earlier comparison](../../../../../docs/nfl/v17/held-73.csv)

**Keep the weekly choices.** The new spread model got six more picks right in 2024 and six fewer in 2025. Both methods finished at 269/501. Because 2024 had one fewer graded spread, equal weighting puts the new model ahead by 0.0048 percentage points. Its lead disappears under every tested weighting that gives 2025 more influence.

| Market | Best new model | 2024 | 2025 | Pooled count | Equal-year accuracy | Previous leader | Overall rank |
|---|---|---:|---:|---:|---:|---:|---:|
| Winner | Market logistic | 183/254 | 165/253 | 348/507 | 68.63% | 349/507 | 3 |
| Spread | Nonlinear form logistic | 139/250 | 130/251 | 269/501 | 53.70% | 269/501 | 1 |
| Total | Ridge residual | 146/248 | 131/254 | 277/502 | 55.22% | 282/502 | 4 |

The spread model's equally weighted Brier score was 0.2514 versus 0.2691 for the prior leader. Lower scores indicate better probability forecasts. The fixed prior-season scoring control got 298/507 winners, 240/501 spreads and 243/502 totals. Descriptive 95% Wilson intervals for the pooled counts of the three best new models are 64.5–72.5%, 49.3–58.0% and 50.8–59.5%. These intervals do not adjust for selection or dependence between games.

## What was measured

Six challenger specifications, three questions and two held seasons produced 36 fits. Six additional checks shifted the training labels within each prior season. The shifted-label model got 261/507, 250/501 and 241/502 correct. Each evaluation matched the exact game IDs in the previous validation ledger. No 2026 scores entered these fits. Historical aggregate results were already known, so treat this as retrospective research.

The earlier 73 methods were compared using the published season counts and Brier scores. Rank uses the mean of the two annual accuracies, with mean Brier score and then method name breaking ties. The CSV includes four sensitivity checks. Each new fit used only previous seasons to estimate its preprocessing and model parameters. Pregame inputs had to pass the same weekly history and schedule checks. The archived weekly lines have no verified venue attribution. Spread and total pushes and tied winners remain excluded.

## Current season and publication

[The 15-minute winner replay](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=winner&cutoff=T15M&basis=legacy&design=native) remains a distinct V16 season-selected result at **140/193** versus 131/193 on the matched Kalshi control. The native winner model made 192 direct calls and used one fallback. The opposing-team YES design also reached 140/193, all direct.

The last verified NFL production data time was December 11 at 6:39:46 p.m. Pacific (December 12 at 02:39:46 UTC). Its top-five table is byte-identical to the published edition. It had 260 completed replay panels, 200 with five eligible calls, and zero independent V17 forward grades. The published board uses the earlier 5:11:51 p.m. Pacific snapshot (01:11:51 UTC on December 12). The later return changed 134 preview payouts. None of the graded rankings changed.

The six methods above are an independent historical study. They have no active forecast or contest role. Edition 207 remains the published release. The new production launch and deployment of refreshed preview prices are pending. All existing locks, flex versions and the separate Circa ledger stand.
