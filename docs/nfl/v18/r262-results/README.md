# NFL R262 · Week 15 and the 208-final record

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Historical leaders](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen choices](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r262-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

## What changed

The search completed 1,024,934 configurations with zero reported failures. It added 52,042 configurations and 208,168 new fits. All 33 families participated. It tested 91 additional football features and up to 18 price interactions. The three best historical individual records matched R261. Independently verified forward grades remain at zero.

All 16 Week 15 games have unsigned previews at the Kalshi one-day setting. The original preview board used nine experimental models and the December 15 price archive. Each preview retains its own clock. The 2026 season election ends with Pittsburgh at Jacksonville. No preview earns advance credit or replaces a weekly lock.

[R262 reserve previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) are listed separately from the score previews. The reserve restored fitted models without retraining. The archive reproduced 57 of 192 weekly columns. They describe the week, playoff status and records through 2024. The remaining weekly columns and 45 timed fields were absent. This leaves out current form, weather and injury information. The model order comes from the original 2025 election among candidates with saved fitted pipelines. The validation counts beside these previews use the reduced inputs. The reserve produced five unsigned directions for each of 1,236 questions and held 684 others at calculation. [Download the reserve picks and holds](nfl-r262-week15-reserve.csv.gz).

## Season leaders

The first comparison uses all 208 finals as the denominator. The matched market and model use the same graded rows. For each market 156 correct would cover 75% of the 208 finals. The historical high is selected after seeing the grades. The original 2025 five stay frozen.

| Market | Venue and cutoff | Historical leader | 2025 rank | Correct out of 208 | Model vs market on graded games | Frozen first choice |
|---|---|---|---:|---:|---|---:|
| Winner | DraftKings, 45 min | AdaBoost | 100 | 152/208 | 152 vs 139 of 207 | 130/208 |
| Spread | Kalshi, 1 day | Huber regression | 82 | 136/208 | 136 vs 120 of 208 | 120/208 |
| Total | Kalshi, 10 min | Orthogonal matching pursuit | 32 | 132/208 | 132 vs 102 of 208 | 111/208 |

All three use the target and both payouts. AdaBoost uses pressure, passing and rushing relationships, rest, coaching, turnover rates and scoring variation. Huber uses previous forecasting errors, common and unique opponents, rest and coaching. The total model uses pressure, passing, rushing, rest, coaching and scoring opportunities.

## Why some totals fell

The first choice changed at 15 minutes on three venues. Accuracy ties on the 2025 selection set are ordered by lower Brier loss and then by stable ID. The displaced models remain in second place with their previous scores.

| Venue | 2025 tie | Previous first choice | R262 first choice | Market | Graded |
|---|---|---|---|---:|---:|
| Kalshi | 175/285 | Logistic regression 105/208 | Ridge 101/208 | 110 | 208/208 |
| FanDuel | 156/251 | Ridge 97/208 | Elastic net 112/208 | 110 | 208/208 |
| Polymarket US | FanDuel 156/251 | Ridge 15/208 | Elastic net 13/208 | 11 | 28/208 |

The retrospective maximum held in 39 of 40 totals panels and increased from 119 to 120 for FanDuel at five minutes. The older 139/208 reversed random forest result for DraftKings at 15 minutes included nine late decisions and scored 134/199 on time. Original games, lines, directions, holds and timing classes match across R261 and R262.

## All-Pro Panel

Each of the 90 validation elections included all 33 families and 2,955 to 3,299 voting delegates. Separate learned teams drew on 80 to 96 members. Three votes agreed on 19,576 of 20,336 graded questions. All 16 methods missed the same 4,234 questions. The totals repeat games across venues and cutoffs.

R262 compared three voting rules and 13 blends. Four new approaches discounted similar forecasts, learned when a minority corrected the majority, estimated market errors and combined earlier out-of-fold predictions in a second stage.

| Example from the 40 venue and cutoff combinations per market | Beat the frozen first choice | Beat the market |
|---|---:|---:|
| Winner · disagreement stack | 37/40 | 26/40 |
| Spread · popular vote | 26/40 | 37/40 |
| Total · second-stage blend | 24/40 | 29/40 |
| Total · ridge stack | 25/40 | 30/40 |

These comparisons describe historical outcomes. Neither a vote nor a learned blend can be chosen from 2026 grades for future deployment.

## Coverage and limits

Training used the 1,408 games in 2020–24, with expanding folds in 2022, 2023 and 2024. Validation covered 285 games in 2025 including 13 postseason games. Only FanDuel selected the Polymarket US roster. Only US contracts count toward its replay. All other venues used their own validation and replay questions.

| Venue | Official questions | Graded | Missing or late | Tie or push |
|---|---:|---:|---:|---:|
| Kalshi | 6,240 | 6,228 | 2 | 10 |
| DraftKings | 6,240 | 6,173 | 0 | 67 |
| FanDuel | 6,240 | 6,202 | 0 | 38 |
| Polymarket US | 6,240 | 1,733 | 4,507 | 0 |

Each question tracks its own game, venue, market and cutoff. An ungraded final receives no win or loss. Only 38 of 120 panels produced 208 grades. At 15 minutes before kickoff the newly derived weather fields covered at most 129 of 208 exposed games. None of those games had a matching inactive list. Earlier training support and missing indicators cannot establish a full-season injury effect.

[All panels](R262-panels.csv) · [Individual and ensemble scores](R262-models-and-combinations.csv) · [12,000 rankings](nfl-r262-top100.csv.gz) · [R261 to R262](R261-R262-comparison.csv) · [Checks](R262-public-checks.json)

[Family contributions](NFL-R262-Families.csv.gz) · [Reserve validation on reduced inputs](R262-reserve-validation.csv) · [Week 15 reserve selections and holds](nfl-r262-week15-reserve.csv.gz)

At one day on Kalshi the first reserve model using the available 57 fields got 153/280 winners against 184 for the control, 166/284 spreads against 171, and 147/284 totals against 132. Those are 2025 diagnostics. Both forecast sets are unsigned. The R262 sportsbook archive lacks New England at Kansas City. That leaves 60 open sportsbook questions held in the reserve view.
