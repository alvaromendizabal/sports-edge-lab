# NFL spread and total research · December 13, 2026

[Compare by kickoff time](https://nfl.janusforecast.com/#tab=records&track=research&source=kalshi&market=spread&cutoff=T1H&basis=causal&design=native) · [Model inputs and deadlines](deadline-audit.csv) · [Vote corrections](market-gate.csv)

The model selected on earlier seasons and the adaptive family vote both finished behind the published first-ranked method in every matched comparison. We retained all five original ranks. The current goal is 75% separately on spreads and totals. Across 206 graded games this would require 155 correct calls in each market. Neither full-coverage record reaches that mark.

## What counts

The published records include 206 completed games and the current leaders were chosen in season replays. The best full-coverage entries are 131/206 on Kalshi spreads at 45 minutes before kickoff and 137/206 on DraftKings totals at 15 minutes. The original ranks remain visible, including the spread model in slot two. On the 12 new Sunday finals these two records include 10 and nine late calculations respectively. All 194 older games in each record are historical reconstructions. There are no new independently signed grades.

The separate research comparison uses the original first-ranked model for each selection. It requires the same game, sportsbook or exchange, line, side definition and settlement for both models and the control. It excludes quotes after the deadline and Sunday previews calculated after the cutoff. This tests the timing of the evidence available for a replay. The new models themselves were calculated later.

The 60 panels cover three sources, two markets and ten cutoffs. They reuse games. The 5,747 spread and 5,840 total rows in the historical selection table are separate comparisons across those panels. The 206 finals remain the season denominator. Polymarket US lacks a corresponding historical ladder. It has pregame comparisons only. Ties, pushes, missing prices and missing predictions receive no free wins. The analysis leaves the official weekly locks, Circa decisions, original predictions, settlements and receipts unchanged.

## Model selection

We screened 1,023 nonempty combinations of ten feature groups. The new kernel approximation uses 24 random directions with paired sine and cosine features. We fitted two nonlinear scales, two regularization strengths, uniform or 0.68 annual decay, and direct scores or deviations from the weekly market. Each joint fit predicts home margin and total. The five annual origins from 2022 through 2026 account for 81,840 ordinary fits and 80 shuffled controls. Training rows precede their forecast season. We calculated filling, clipping and scaling parameters from the training fold. Shuffled controls could never win a seat.

A separate team model estimates attack and defense together, shrinking uncertain ratings toward league averages. Twelve versions vary the prior, persistence and treatment of unusually large errors. The 2026 annual version uses 1,693 regular and postseason finals from 2020 through 2025. The common historical weekly price cohort contains regular-season lines only. The other 12 versions update team ratings with earlier weeks under an assumed release delay. We show these as exploratory and exclude them from the frozen election.

For each market the first screen retained leading scores within market availability, configuration and decision direction. We tested the original and reverse direction, a normal score approximation, an empirical joint distribution of integer scores and a half-and-half blend. The empirical distribution recovers football score patterns and possible pushes. Its maximum team score is limited by the earlier sample. We estimated it on earlier out-of-fold forecasts only and conditioned the comparison on a non-push. We also tested the average across market-free feature sets and a mean team-rating forecast. The 840 annual summaries include controls and exploratory policies.

The 2024 and 2025 validation seasons have equal weight. Higher accuracy ranks first, followed by lower mean Brier loss and stable identity. We froze the main model and a separate market-free annual backup before grading current outcomes. The main spread model supplied 4,849 direct comparisons with 898 backups. The main total model supplied 4,849 with 991 backups. The backup applies only where the current inputs were unavailable by the quote. Its validation appears separately. We excluded models requiring missing market features even where stored values contained zeros. The individual finalist file uses direct coverage and omits unavailable calls.

The previous season replay leaders were chosen after observing current-season outcomes. That gives them an in-sample selection advantage over earlier-season choices. The historical selection procedure also screened thousands of variants on its two validation seasons. These records do not establish prospective performance or any individual game's win probability.

## Timing and corrections

We retained the original caucus at [its original counts](caucus-panels.csv) and published a [corrected comparison](corrected-caucus-panels.csv). Weekly market inputs must exist and be timely before a delegate using them can vote. This changes 60 weighted historical spread decisions and 90 total decisions across repeated panels. It also changes the Buffalo–Green Bay spread vote after kickoff. We show that difference as an audit only. The official pregame cards have not changed.

The model input date and price date are independent. Of the 600 night-game spread and total slots, 598 have saved model inputs dated November 25 UTC. Repricing applies the observed pregame line to those forecasts. It does not fill recent injury, weather or lineup gaps. The separate Monday research estimate uses the 206 verified final scores at the December 13, 4:45 PM Pacific snapshot. It averages 12 adjusted team forecasts equally. It is unsigned and does not determine any ranked pick.

## Data and uncertainty

- [Annual screening by configuration](grid-validation.csv.gz) and [finalist validation](research-validation.csv)
- [Sensitivity to validation season weights](sensitivity.csv)
- [Frozen comparison and fallback counts](research-panels.csv) and [25,200 individual comparisons](research-comparisons.csv)
- [Uncertainty and grading diagnostics](research-diagnostics.csv) and [reliability groups](research-reliability.csv)
- [Adaptive votes](adaptive-panels.csv) and [voting method](adaptive-methods.md)
- [Whole-grid retrospective review](grid-methods.md) and [matched results](grid-replay.csv)

For the historical selection, we resampled the 14 weeks together with their full games 10,000 times per panel. The interval describes the paired difference in accuracy in percentage points. The separate diagnostics include Wilson intervals, Brier loss, natural log loss and a two-sided week sign test with Holm adjustment over the 60 panels. The control columns use model correctness followed by control correctness, where 1 means correct. Reliability groups refer to the positive side, home cover or over. Fourteen weeks provide limited independent evidence. No interval fully accounts for repeated use of the season to design these experiments.

The selection digest is `b271408d6b7cc803255b41a5a23d1373540d2ffdf27341fe53044bb3110fb331`. The 68 exported forecast arrays and their clocks matched across the independent computation and the shared training run. The screen export here comes from the local calculation. The compressed full-grid summary and its metadata did not have identical binary hashes across environments. We separately checked the forecasts used for grading.

## Reproducibility and prospective check

We compared both calculations after decompressing the 65,536 validation rows. The CSV files were identical after decompression. The model elections and the selected forecast packages were also identical. The full raw checkpoint hashes differed. All 42,139,648 values agreed at four decimal places and the two runs placed every forecast on the same side of each integer or half-point threshold, including exact ties.

The [Monday record](monday-snapshot.json) fixes the original team projection against the archived Kalshi line as an unsigned pregame study. The [error history](monday-errors.csv) shows 254 archived weekly-line games in each of 2024 and 2025. The margin is home minus away, the total is the sum, and error is final minus forecast. Each weekly replay used earlier weeks only. The Monday projection includes earlier games from the same week. These errors describe the historical sample. They cannot tell us the chance of winning this game.
