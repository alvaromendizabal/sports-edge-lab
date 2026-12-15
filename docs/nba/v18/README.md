# Janus Forecast · NBA V18

[Game Center](https://nba.janusforecast.com/) · [Production report](production/) · [Top five](production/top-five.csv.gz) · [Algorithms](production/algorithm-leaders.csv.gz) · [Earlier screen](screen.md) · [Other projects](exchange/) · [Original archive](coverage/refreshed/) · [New coverage audit](coverage/r2-before-fit/) · [Recheck](coverage/r2-recheck/)

## Completed R1 search, December 15, 2026

Neither market has demonstrated 75% accuracy with broad coverage. The table compares 2025–26 validation leaders on identical Kalshi questions with the earlier screen and the shorter quoted payout. Five minutes had the widest coverage. Each row covers one cutoff and the decision selected there. The same game can appear in several rows.

| Market and cutoff | Correct / graded | Prior screen | Market control | Graded / 1,322 | No on-time question |
|---|---:|---:|---:|---:|---:|
| Spread, 5 min | 653/1,230 (53.09%) | 632 | 620 | 93.04% | 92 |
| Total, 5 min | 677/1,241 (54.55%) | 660 | 659 | 93.87% | 81 |
| Spread, 15 min | 663/1,225 (54.12%) | 638 | 631 | 92.66% | 97 |
| Total, 30 min | 678/1,216 (55.76%) | 660 | 652 | 91.98% | 106 |

The five-minute leaders added 21 correct spreads and 17 correct totals over the screen. The paired intervals include zero and the market gave better calibrated probabilities on the squared-error measure. Two-day selections scored 4/4 spreads and 6/7 totals. Those panels left 1,318 and 1,315 games ungraded. [Every cutoff and market](production/panels.csv) · [Uncertainty and paired results](production/paired-comparisons.csv)

The full grid covered 1,023 feature subsets, 28 scikit-learn algorithms and five additional families. It completed 540,132 configurations. Twelve [Theil–Sen configurations](production/exclusions.csv) failed to converge, affecting 16 of 2,160,576 training origins. Four ensemble methods added 136 forecasts. The 78,338,860 scored rule entries are evaluations of those forecasts. The paired-price research is a separate study. R1 used prices at inference and learned its score distributions without payouts.

The [election](production/turnout.csv) used validation alone. The original 370 exposed finals and 11 later historical finals stay separate. A total of 1,688 priced questions in those two replays had no eligible selection. There are **zero verified independent grades**. No live decision was issued or changed by this report.

[Feature evidence](inputs/README.md) · [Owner guide](../../../protocols/v18/nba/owner.md) · [Prior release](../v17/)
