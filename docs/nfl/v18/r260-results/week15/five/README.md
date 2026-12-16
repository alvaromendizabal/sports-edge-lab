# Week 15 · Five early previews

**December 15, 2026 at 5:41 p.m. Pacific.** All 16 games have early score projections. These experimental picks are unsigned. The season champions, weekly locks, Circa and verified forward records remain separate.

[Model picks and holds](picks.csv) · [2025 validation results](validation.csv) · [Checks and timestamps](checks.json)

## Reading the picks

One snapshot supplies 48 questions apiece from Kalshi, DraftKings and FanDuel. Across 1,296 still-open slots the five selected models supply 6,480 directions. A repeated snapshot is one observation. Later prices may move. We left 192 elapsed slots empty and held 432 open Polymarket US slots without verified US settlement terms. FanDuel provides the Polymarket US selection only.

Each percentage estimates the chance of the chosen side among decisive outcomes. The table reports tie or push frequency separately. We compared both quoted sides on the actual signed spread, total or winner predicate. On Kalshi, “No” refers to the named team’s contract. The market percentage normalizes both payouts. These projections carry no verified trading depth.

## What won on 2025 validation

The following Kalshi examples all use the one-day deadline. Each market comparison covers exactly the same graded games.

| Market | First preview model | Correct | Kalshi | Held out of 285 |
|---|---|---:|---:|---:|
| Winner | Huber | 182/280 | 184/280 | 5 |
| Spread | Random forest | 157/284 | 171/284 | 1 |
| Total | Ridge | 141/284 | 132/284 | 1 |

Across 90 selections the first model beat the market 25 times, tied 16 and trailed 49. None reached 75%. The training-fold blend made 49 top fives and never ranked first. The same games recur across deadlines. Selection results can overstate future accuracy.

## How we built the previews

Eight models estimated team points from home field, rest, recent scoring and defense. Some also used scoring swings and opponent strength. Prices enter the comparison after point prediction. Injuries, weather and play-by-play adjustments are outside this small study.

Training used 1,408 games from 2020–24. Expanding folds predicted 2022, 2023 and 2024. We added 854 paired score errors to each forecast to estimate both teams’ scores together. The ninth model combined the eight forecasts, starting with equal weights and then learning weights from prior folds only. The ten deadlines produced two distinct training input sets. Both fitted pipelines reproduced their predictions after storage and reload.

We checked both archived gap reports and price ledgers before training and again before selection. Earlier scores use a 24-hour delay after kickoff because exact historical publication times were unavailable. Historical comparisons are reconstructions. Only 2025 results ranked models at each venue, market and cutoff, by correct count, lower Brier score and then model ID. After freezing all choices, the 208 verified 2026 finals through Pittsburgh at Jacksonville supplied recent team form. No model was refitted.
