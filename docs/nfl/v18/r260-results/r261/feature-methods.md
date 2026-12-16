# R261 NFL feature tests

The 192 weekly fields and 45 deadline-specific fields form the starting point. R261 creates 58 additional football variables for each game and cutoff, then computes up to 16 contract interactions using that question’s eligible line and prices. The count varies by market, pricing design and removal test.

| New football inputs | Count | Examples |
|---|---:|---|
| Recent form and playing style | 16 | How two-game results differ from 16-game form relative to typical variation, and how often passing risk accompanies turnovers |
| Opponents and schedule | 10 | How much evidence comes from common opponents, how shared and unique matchups disagree, and how rest combines with schedule strength |
| Player availability | 10 | How simultaneous line absences combine with pressure and how displaced touches interact with earlier efficiency estimates |
| Game conditions | 12 | Forecast gusts with typical passing depth, precipitation with giveaways, and wind changes between the decision and projected kickoff |
| Earlier forecasting errors | 10 | Whether prior out-of-fold forecasts repeatedly overstate a team’s margin or total, the size of those errors and disagreement with opponent-adjusted estimates |

The [coverage table](feature-coverage.csv) shows the observed values before fold-specific imputation. Missing weather and roster history stay visible. An airport forecast is a proxy for the field. A listed player can be a healthy scratch. A player no longer listed cannot be assumed to have played. The yardage scenarios describe one displaced play. Actual replacement talent, workload and snap counts remain uncertain.

At one hour before kickoff, line absences combined with pressure are available for 38 of 1,408 training games, 13 of 285 validation games and zero of 208 historical replays. Changes involving a prior list and the same player identifiers cover 10 training and five validation games. This evidence alone cannot establish a full-season injury advantage.

## Timing and comparisons

Earlier score errors come from forecasts whose training stopped before each predicted season. For each later game the team’s residual history is shrunk toward the league with a fixed weight of 20 games. The first usable seasons are 2021 residuals for 2022 games. Both 2025 and 2026 use the same frozen history through 2024. Margin errors reverse sign for the away team. Total errors use the same orientation for both teams.

The full design is compared with one block removed at a time, plus a design using only derived football inputs. Removing the new price or strike interactions still retains the underlying contract inputs required by that pricing design. Removing weather or availability also excludes the corresponding original timed fields. Early cutoffs without official lists skip redundant availability tests. Price-free fits use no venue features in training. Every reprice uses its own eligible question.

Checks on the verified input matrix changed 2022, 2023 and 2024 training results one season at a time. The change left that season’s features and earlier features unchanged. Altering the final two cutoff matrices did not change earlier inputs. The original forecast vectors stayed identical under the extended engine in the three tested market controls. These checks establish reproducibility and timing properties. They do not establish predictive improvement.
