# FBS validation and December 8–15 picks

The December 8 production return covers 949 fixtures and postseason slots. That includes 901 finals, 41 named upcoming games and seven playoff slots awaiting participants. It includes FBS–FCS games and ten completed conference finals. The verified return used here was published at 7:45:26 a.m. Pacific. [Production receipt and fixture ledger](../../execution-latest.md) · [Every upcoming pick in this window](picks.md)

| 2026 held games | Highest model correct / graded | Wrong | Accuracy (95% Wilson interval) | Kalshi on same games and contracts | Missing of 901 | More correct for 70% of graded |
|---|---:|---:|---:|---:|---:|---:|
| Winner, exact T−15 | 623/816 | 193 | 76.35% (73.31–79.14%) | 620/816 | 85 | 0 |
| Spread, exact T−15 and strongest pair proven | 359/658 | 299 | 54.56% (50.74–58.33%) | 331/658 | 243 | 102 |
| Total, exact T−15 and strongest pair proven | 336/606 | 270 | 55.45% (51.47–59.36%) | 300/606 | 295 | 89 |
| Winner, observed by cutoff | 680/874 | 194 | 77.80% (74.93–80.43%) | 677/874 | 27 | 0 |
| Spread, observed by cutoff | 488/899 | 411 | 54.28% (51.01–57.51%) | 460/899 | 2 | 142 |
| Total, observed by cutoff | 479/900 | 421 | 53.22% (49.96–56.46%) | 446/900 | 1 | 151 |

The leading outright forecast called 704 of all 901 winners. Ranking forecasts on only the 874 games with an observed market control changes the leader. The price-certified rows above establish the contracts at kickoff minus 900 seconds. The leaders were selected retrospectively on 2026. Individual intervals describe each displayed record and do not account for the search across models. A unique best model awaits independent validation. [Validation and fixed-model comparisons](../v173-validation/README.md)

## What changed in this review

An FBS replay tested whether a college basketball method for weighting the previous regular season and postseason could improve football selections. Equal weighting on 2025 data chose a policy that called 333/658 certified spreads against 331/658 for Kalshi and 306/606 certified totals against 300/606. It tied the exact outright control at 620/816. Its totals result reversed on the broader observed population, where it scored 444/900 against 446/900. The replay evaluated 28,446 held decisions across 36 scorecards, reused the archived component predictions, and fit zero new models. [Study and matched comparisons](phase-study.md) · [Complete results](scorecards.csv)

The NFL weekly rule made 313/606 correct exact total calls against Kalshi’s 300/606 and 470/900 on the broader observed total against 446/900. It tied Kalshi on exact spreads and lost four calls on exact winners. Each of the 45 market-week choices used only earlier native settlements. Together, the two studies evaluated **103,433 held decisions in 128 scorecards**, with no new base fits. [NFL weekly results](weekly-nfl/README.md) · [Which registered methods have an FBS test](weekly-nfl/register-review.csv)

The eight-day board has five issued picks across three games. Four spread or total markets lacked a two-sided subscription price. The issued Navy–Army selections were independently reproduced from the frozen forecast, as were both 53.71% December 15 outright probabilities. [Picks, prices and issue times](picks.md)

## Why complete schedules and complete prices differ

The subscription returned usable paired prices on 765 winners, 630 spreads and 765 totals. The earlier owner search checked 516 missing fixture-markets with 19,637 completed event requests across a six-hour window, including alternate lines, and recovered zero additional eligible pairs. Saved native evidence extends the observed comparisons to 874, 899 and 900. The 85 games without an exact outright control all had identified native markets. At the cutoff, their 170 team contracts had 60 YES-only asks, 30 NO-only asks and 80 with neither ask. [Subscription search and exact-quote proof](../v173-quote-and-contract-proof/README.md)

The published reconciliation links each missing fixture to the missing price or rival contract. The spread and total comparisons select the contract with the highest smaller payout, without a floor or cap. All contenders use that same settlement. A historical provider snapshot at or before kickoff minus 900 seconds can support the observed panel. Exact certification requires evidence of market state at that instant and sufficient proof about competing strikes. [Every missing exact outright](../v173-validation/missing-exact-winners.csv) · [Every missing exact line and rival](../v173-validation/missing-exact-lines.csv) · [Every missing observed comparison](../v173-validation/missing-observed-matches.csv) · [Every final and future slot](../v173-validation/fixtures.csv)

The registered portfolio needs 631 correct per market to reach 70% of all 901 finals. Its exact spread best can reach at most 602, even with all 243 open grades correct. The total portfolio's upper bound is 630 after accounting for a forced loss among unresolved fixtures. New source coverage can settle outstanding grades. A new predictive method would be needed to exceed these bounds on the same fixtures and target. [Portfolio proof](../v173-validation/README.md)
