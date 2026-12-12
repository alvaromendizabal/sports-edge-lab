# NFL validation design

[Review the expanded comparison](held-comparison.md) · [All 65 policies](held-comparison.csv) · [2026 replay by estimator](sklearn-models.csv)

The two earlier seasons determine the historical comparison. The current-season leaderboard ranks a separate, retrospective search. The fixed control in the earlier study uses prior-season scoring. The current-season control uses the shorter payout on the identical market.

## Which games counted

Each season had 285 games, including the playoffs. The common comparison required pregame inputs. All 13 postseason games lacked a documented weekly history snapshot, and the weekly information cutoff fell at or after kickoff for 18 regular-season games. This left 254 games in each season. One 2025 tie left 253 binary winners. The spread excluded four pushes in 2024 and three in 2025. The total excluded six pushes in 2024 and none in 2025. These exclusions apply only to this historical comparison.

The study used 2020 scores to establish team history. Missing 2020 input timestamps prevented direct use of those games as weekly training examples. Training began in 2021 and ended before each forecast season. Calibration used earlier held-out forecasts. The fits excluded 2026 outcomes. Earlier published aggregate results were already known, so this is retrospective research.

## What expanded

Four workers completed 156 score-model fits, including delayed-input checks, and 189 side-classifier fits. The restart reused all 345. The added estimators cover single trees, random forests, extremely randomized trees, boosting, bagging, voting, stacking, regularized models, naive Bayes and neighbors. The meta-models use earlier predictions for fitting. The additions also include two blends. The published results use the qualified runtime throughout. The earlier 60-policy prototype differed from its qualified counterpart on 38 of 360 annual correct counts, with the same aggregate leaders. The five additional classifiers ran only in the qualified environment. All 144 earlier classifier prediction files and all earlier matched votes remained unchanged when adding the 45 new fits.

The review also covered scoring form, opponent strength, market effects, feature removal, calibration and blends. Delaying weekly inputs by a day dropped 18 eligible winners in 2024 and 19 in 2025. On games still available, the delay cost four correct calls in 2024 and gained eight in 2025. Current-season work recovered gamebook pace and efficiency forecasts, projected-quarterback and team comparisons, and prior score distributions.

## Remaining evidence

A new possession model still needs timestamped drive observations. Offensive-line continuity, snap-weighted availability, pressure, coverage, explosive plays, game situation, travel, injury updates and wind still need verified publication histories. The next checks should compare those inputs with delayed releases on identical games. The original weekly elections and Circa remain separate. No replay in this study earns independent forward credit.

## Matched forest extension

The [additional study](forest-study.md) compares eight further Extra Trees and Random Forest variants on these exact held fixtures. Four processes fitted 48 models using earlier seasons, with preprocessing fitted within each training block. The [combined 73-policy file](held-73.csv) includes all five year weightings and the [paired sensitivity file](forest-pairs.csv) includes uncertainty by resampled week. The 2026 rankings and earlier-only choices are unaffected.
