# Did inactive lists help on 2025 NFL playoff games?

[Interactive study](https://nfl.janusforecast.com/r257.html) · [Standalone HTML](r257.html) · [All ten deadlines](deadlines.csv) · [Matched comparisons](playoff-comparisons.csv) · [Original top five](../r255-results/leaders.csv)

**At 15 minutes, adding availability signals cost one correct spread and gained one correct total.** One game changes either rate by 7.69 percentage points. The sample is too small to establish a consistent advantage. The comparison used the same Kalshi questions and games for each model. The current picks, weekly locks and Circa entries remain unchanged.

| Direct forecast | Score model | With availability | Market | Gained | Lost | Change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Spread | 7/13 | 6/13 | 8/13 | 1 | 2 | −7.69 pp |
| Total | 5/13 | 6/13 | 7/13 | 1 | 0 | +7.69 pp |
| Winner | 4/9 | 3/9 | 6/9 | 2 | 3 | −11.11 pp |

## How to read the comparison

The baseline uses earlier team strength, offense, defense, rest and scoring. The expanded model considers absences by position, clusters in the same unit, changes in inactive lists and the opposing unit’s historical profile. The study estimates team-level effects. Healthy scratches also appear on inactive lists, and a name disappearing from a list does not establish a return to play. We lack the shared snaps and verified role assignments needed to estimate individual production consistently.

The first four deadlines had no eligible paired lists. From one hour to five minutes, multiple readings can describe the same game. Do not add the denominators across deadlines. The expanded sample includes 12 playoff games with club sources for both teams and one with mixed sources. The club-only view omits the mixed case. The archive lacked verified paired lists for the 272 regular-season games. A winner also requires a verified contract condition.

The model used 47 earlier playoff games with paired lists. We trained within 2020–24, forecast 2022, 2023 and 2024 using earlier seasons and froze the final training fit before checking 2025. The nine specifications and four forecast origins produced 36 separate fits. The other 180 evaluations reused fits with identical inputs and eligible games. The listed results come from a separate qualification study, independent of the larger R257 search.

Historical training payout pairs were unavailable. Direct forecasts convert team scores to the exact line or winner condition. The market comparison uses both quoted payouts. The optional price view combines the model and the market at that deadline. Availability had to be public by the earlier of the quote and the deadline. All grades are retrospective. The [207-game 2026 replay](../r256/replay.json) and [separate game 208](../r256/game-208.csv) play no role in this study.

## Reading the files

- **Deadlines** includes zero-coverage rows and holds. “Expanded” allows all supported lists and “club” requires club sources for both teams.
- **Matched comparisons** contains 360 rows. Each compares the model with all availability signals to the baseline, position counts alone, or a version omitting changes in lists, unit clusters or opponent fit. Positive changes in percentage points favor all signals. A negative Brier change means smaller probability errors. The two-sided paired test uses only disagreements. These are exploratory comparisons without a multiple-testing correction.

## Where the larger search stands

The separate NFL score matrix contains 192 candidate inputs, up from 117. The 75 additions cover shared and distinct opponents, performance against schedule strength, earlier forecast errors and matchups involving passing, rushing and pressure. Some play profiles come from the 2020 and 2021 seasons and may be stale. We corrected six 2020 postseason indicators in the working copy. We excluded weather because forecast issue times were unavailable for training.

The earlier [R255 results](../r255-results/) cover 8,290 graded questions from 8,550 Kalshi validation slots. The archive contained 85 late-only quotes. Other holds involved schedule revisions, unverified winner conditions and ties. No other venue filled a gap. The five selections and models displayed beneath the study retain their original release labels.

Team summaries use [nflverse](https://github.com/nflverse/nflverse-data) play-by-play under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The study groups and transforms those records for football analysis.
