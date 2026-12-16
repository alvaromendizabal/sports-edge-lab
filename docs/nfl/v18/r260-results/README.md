# NFL results for R260 and the R261 launch

[Live NFL results](https://nfl.janusforecast.com/#tab=latest) · [Standalone comparison](r260-full.html) · [Top 100](all-pro/historical-100.csv) · [All-Pro Panel](all-pro/README.md) · [Week 15](week15/week15-forecast.md) · [R261 receipts](r261/launch.json)

[Five early Week 15 picks per supported question](week15/five/README.md) · [Picks and holds](week15/five/picks.csv) · [All nine candidates on 2025 validation](week15/five/validation.csv)

At 5:41 p.m. Pacific, 16 games had score previews and 144 distinct price pairs supported 1,296 open slots. The models use a separate training freeze, with five early forecasts per supported slot. These 6,480 previews are unsigned. Earlier deadlines and unsupported Polymarket US contracts remain held.

R260 finished. All 85 Huber configurations excluded in R259 passed after a higher iteration limit. The earlier worker results, registers and weekly locks were retained. R261 passed two checks and started on December 15, 2026 at about 5:30 p.m. Pacific on 47 workers. This release records its launch, with no R261 score claim.

## The 208-final comparison

The [historical five](all-pro/historical-five.csv) come from the 100 candidates already frozen in each of 120 panels. A panel covers one market, venue and cutoff. Each panel counts PIT–JAX once as game 208. Correct calls over all finals show coverage as well as wins. Matched accuracy excludes holds on both sides. All exposed results are historical, with zero verified forward grades. A full 75% of 208 takes 156 correct.

| Highest R260 replay count | Model | Venue and cutoff | Correct / finals | Matched model vs market |
|---|---|---|---:|---:|
| Winner | AdaBoost | DraftKings, 45 min | 152/208 | 152 vs 139 of 207 |
| Spread | Huber | Kalshi, 1 day | 136/208 | 136 vs 120 of 208 |
| Total | Orthogonal Matching Pursuit | Kalshi, 10 min | 132/208 | 132 vs 102 of 208 |

The one-day Kalshi total on the older Game desk used to favor 127/197 because the graded percentage was higher. Sorting by correct count now gives 131/208, with 131/206 graded against Kalshi's 106/206. Denver at the Chargers and the Chargers at Tampa Bay had unsupported questions for that model. PIT–JAX finished at 36 points, so Over 37.5 lost. Earlier leaders have their own [historical records](../r259-results/legacy-cutoff-leaders.csv). A change of model, cutoff or evidence cohort changes the comparison.

The [2025 top five](validation/top.csv) remain frozen. Training used 2020–24 with expanding folds predicting 2022, 2023 and 2024. The 285 validation fixtures include 13 postseason games. FanDuel alone supplies the 2025 election for Polymarket US. Only US contracts enter that venue’s 2026 replay. Each other venue validates and tests on itself. [Routing](validation/routing.csv) preserves the mapping. No held result was used to change a cutoff or policy.

## Results and exclusions

- [Fit ledger](fit.json), [recovered fits](retry-outcome.json), [algorithms](validation/algorithms.csv), [validation leaders](validation/leaders.csv.gz) and [validation scores](validation/scores.csv). The 887,479 configurations include 887,394 verified prior results and 85 recovered configurations, or 340 new origin fits. The completed register has 3,549,916 successful origin fits and no unresolved configuration failures.
- [Frozen reserves](validation/top100.csv.gz), [replay ranks](replay/top100_replay.csv.gz), [replay scores](replay/scores.csv.gz), [turnout](replay/turnout.csv), [validation removals](validation/contributions.csv.gz) and [across cutoffs](validation/deadline_comparison.csv). Repeated views of one game are correlated. Do not count them as independent trials.
- [Resolved coverage, each game and hold](resolved/README.md) includes the later sportsbook and native evidence. Use it for model support.
- [Before fitting](coverage/prefit/coverage.csv) and [before selection](coverage/preselect/coverage.csv) with dated source reports for [validation](coverage/preselect/2025-gap-report.csv) and [testing](coverage/preselect/2026-gap-report.csv). Official slots include missing, late and pending questions. A missing price is never filled from another venue.
- [Week 15 evidence](week15/issue-check.md) and [early forecast rows](week15/week15-rolling.csv). The rolling preview covers 16 games. Saved market prices were usable for 144 comparisons, reused across 1,296 open questions. The 192 elapsed and 432 unsupported open questions stay unissued. The 2025 validation and 2026 replay tables are separate from these previews.
- [Rank stability](rank-stability.md) tracks how often the top five on validation still included the historical replay leader.
- [Matched injury, weather and price effects](feature-comparisons.md) across 1,416,411 controlled comparisons in R260.
- [Independent feature study](feature-study/README.md). A separate experiment completed 3,965 fits and 1,530 validation comparisons. The extra features improved some baselines. No panel exceeded the elected R259 first choice.

## What R261 tests

R261 adds [58 football inputs and up to 16 interactions](r261/feature-methods.md). The [coverage table](r261/feature-coverage.csv) includes holes in availability and projected weather. Only 47 training games and 13 validation games had the checked inactive lists, with none of the 208 exposed games covered. Estimates of lost production remain conditional. No full-season injury advantage has been established.

The new grid schedules 85,413 configurations, or 341,652 fits at four training origins. It includes 41,756 market-error configurations and 45,684 single-block removals. These counts overlap. The price comparison includes DraftKings and FanDuel individually and pooled. No eligible native training pairs were verified for either exchange. DraftKings supplied 41,136 of 42,240 training pairs and FanDuel 27,102. Unsupported variants include 9,900 for native data and 1,104 for insufficient freshness support.

Three votes and nine probability combinations include [two new team methods](r261/ensemble-methods.md). One adjusts the weights according to confidence and disagreement. The other corrects for each family's past overconfidence. R260's three votes agreed on 96.3% of graded questions. That overlap explains why increasing turnout alone may change very few predictions.

[Postgame refresh and correction tests](postgame/README.md) update all 120 panels from an accepted official event. A missing original forecast adds a held game. Authenticated final intake and publication are separate steps.
