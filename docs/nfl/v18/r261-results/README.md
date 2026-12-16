# NFL Week 15 forecasts and R261 results

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Season leaders](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen choices](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Stories](https://nfl.janusforecast.com/#tab=stories)

## What is available for Week 15

The opening screen now shows all 16 games together. Switch the venue, cutoff or rank to compare winner, spread and total forecasts. Open a pick to compare the five models, see the quote time and check 2025 validation. All forecasts in this view are **unsigned previews**.

The R261 season election contains saved forecasts only through Pittsburgh at Jacksonville. The separate Week 15 preview uses nine experimental score models, trained on 2020–24 and ranked on 2025. Current injuries and weather are outside these previews. Their 144 quote pairs support 1,296 open questions across Kalshi, DraftKings and FanDuel. Five forecasts on each give 6,480 directions. As of December 15 at 5:41 p.m. Pacific, 192 deadlines had passed and 432 additional Polymarket US questions lacked verified US terms. Reusing a snapshot across deadlines adds no independent price evidence.

## Highest counts within the R261 historical top 100

Each of the 120 venue, cutoff and market combinations includes all 208 exposed 2026 finals. Five models selected on 2025 remain fixed. The table shows the largest historical counts after scoring 100 previously selected individual candidates per panel. These ranks are descriptive. A full 75% requires 156 correct. Verified forward grades remain at zero.

| Market | Venue and deadline | Model | 2025 rank | Correct over all finals | On the same graded questions |
| --- | --- | --- | ---: | ---: | --- |
| Winner | DraftKings, 45 min | AdaBoost | 98 | 152/208 | 152 vs 139 of 207 |
| Spread | Kalshi, 1 day | Huber | 78 | 136/208 | 136 vs 120 of 208 |
| Total | Kalshi, 10 min | Orthogonal matching pursuit | 26 | 132/208 | 132 vs 102 of 208 |

All three use the contract and both payouts. AdaBoost uses pressure, passing and rushing relationships, rest, coaching and scoring and turnover variability. Huber uses past training-fold mistakes, common and unique opponents, rest and coaching. The total model uses pressure, passing and rushing relationships, rest, coaching and scoring opportunities.

The 2025 validation season includes 272 regular games and 13 postseason games. The Polymarket US lineup used FanDuel validation alone. It is scored here only on 2026 US contracts. Other venues used their own quotes for both periods.

## Why the totals changed

The highest R261 totals count matched R260 on 38 of 40 panels. Both decreases were on DraftKings. At one hour, the prior ARD regression model ranked 96th on validation and fell outside the new top 100. The leader among the new 100 scored 123/208 versus the previous 126/208. At five days, a neural network previously ranked 100th fell outside the list. The corresponding high count went from 119/208 to 118/208. The published game identities, lines, control sides, settlement sides, timing categories and holds were unchanged. These are different rosters.

The first model elected on 2025 validation held its replay count on 39 of 40 totals panels and improved by one call on DraftKings at one hour. No first-choice total count decreased.

The earlier 139/208 DraftKings total at 15 minutes belongs to a reversed random forest in a separate replay. Nine decisions came late. Its on-time comparison was 134/199. The former record remains in its original study.

## All-Pro Panel

All 33 families had delegates in each election. Each panel seated 2,953 to 3,299 delegates. The learned teams drew from 81 to 97 models. The three votes agreed on 19,586 of 20,336 graded questions. All 12 combinations missed the same 4,268. These figures count repeated games across venues and cutoffs.

The disagreement stack beat the frozen first model on 38 of 40 winner panels. The validation-weighted vote beat it on 23 spread panels, and the ridge stack on 27 total panels. The historical replay winner came from the validation top five in just 3 winner panels, 2 spread panels and 1 totals panel. Finding the best member after seeing results gives it an advantage over a rule frozen in advance.

R261 completed 972,892 configurations, including 85,413 additional configurations and 341,652 new fits. The search added 58 derived football inputs and up to 16 contract interactions. No configuration failures were reported. The best-populated **new** availability field covered zero of 208 replay games at every cutoff. The best-populated new weather field covered 129 to 133 of those games. Missing support limits what this search can establish about those features.

## Coverage and evidence

| Venue | Official questions | Graded | Missing or late | Tie or push |
| --- | ---: | ---: | ---: | ---: |
| Kalshi | 6,240 | 6,228 | 2 | 10 |
| DraftKings | 6,240 | 6,173 | 0 | 67 |
| FanDuel | 6,240 | 6,202 | 0 | 38 |
| Polymarket US | 6,240 | 1,733 | 4,507 | 0 |

The two Kalshi price gaps concern the five-day Chicago–Green Bay spread and total. Only 38 of 120 panels have 208 graded questions. A missing contract or excluded settlement keeps its place in the 208-final census and receives no win or loss.

[All 120 panels](R261-panels.csv) · [Frozen individuals and combinations](R261-models-and-combinations.csv) · [R260 to R261](R260-R261-comparison.csv) · [Public checks](R261-public-checks.json)


[Top 100 for each panel](nfl-r261-top100.csv.gz) · [Standalone results](r261-full.html) · [Game desk](../game-desk/) · [Prior results](../r260-results/)
