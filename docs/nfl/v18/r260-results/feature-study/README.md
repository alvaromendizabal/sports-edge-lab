# NFL · Additional feature and ensemble experiments

This separate local comparison passed 19 checks. It improved several baselines but did not displace the R259 first-ranked model in **any of 90 matched validation panels**. No candidate reached 75%. No forecasts were issued, no production selection changed and no test outcomes were accessed.

## What changed

The study added 68 columns to the archived 192 weekly and 45 cutoff-specific inputs, both offered payouts, actual line or winner terms, movement, quote age and an earlier football projection. Twenty-one columns combine scoring speed, opponent quality, pressure, passing, rushing, rest, coaching and matchups. Twenty-two measure odds movement and changes in line relative to common football scores. Fourteen describe errors on similar quotes using only earlier starting seasons. Five weather interactions and six availability interactions test how playing conditions and list changes affect those matchups. Missingness was learned from earlier training rows. An inactive list alone cannot establish injury, player quality or recovered production.

All three venues used the same eligible questions as the R259 individual winner at every deadline. Each regular sportsbook supplied its own training and validation prices. Kalshi used DraftKings training and Kalshi validation. No native exchange training pairs were available. FanDuel is also the assigned validation venue for Polymarket US. These results do not represent performance on Polymarket US.

## Change in mean validation accuracy

Values are percentage points averaged equally over ten cutoffs. Columns show winner, spread and total separately. Each change compares the same predeclared model of point errors with and without the 68 new inputs. These are not changes to the deployed champion.

| Validation source | Winner | Spread | Total |
|---|---:|---:|---:|
| Kalshi | +0.86 | +2.59 | +0.23 |
| DraftKings | −0.07 | 0.00¹ | +0.85 |
| FanDuel | +2.93 | −1.37 | +0.76 |

¹ The unrounded DraftKings spread difference was −0.0016 points.

Kalshi spreads improved at nine deadlines and tied at one. With other groups fixed, removing line and odds interactions reduced Kalshi spread accuracy by 2.26 points on average. The same group reduced average accuracy by 1.09 points at DraftKings and 1.41 points at FanDuel.

The weather block including its added interactions improved mean total accuracy by 0.64, 1.09 and 1.00 points at Kalshi, DraftKings and FanDuel respectively. The availability block changed spreads by −0.07, +0.18 and −0.52 points and totals by +0.04, +0.21 and −0.20 points in that order. Earlier receipts support paired inactive lists on only 47 training and 13 validation games. These results cannot identify individual injury effects.

A constrained blend of training-only forecasts improved average spread accuracy over the expanded point model by 2.33 points on Kalshi, lost 0.83 on DraftKings and gained 0.69 on FanDuel. The disagreement correction lost 4.74, 3.99 and 3.12 points on totals respectively. More complicated combinations do not guarantee better results.

## Study design and output guide

- The inputs, eligible quotes and scoring rules were pinned to the existing R259 archives. Quote ledgers and gaps were verified before fitting and again before scoring. The study reused previously examined 2025 questions. Results describe validation only. Each venue has 285 games, including 13 postseason games. Repeated deadlines and venues are not independent games.
- Training used 2020–24 only. Three expanding origins produced predictions for 2022, 2023 and 2024. Each learned blend used only prior training predictions. The first blend forecast covered 2023. Frozen 2025 predictions were saved before grading. No subsequent refit occurred.
- There were 60 training panels and 90 validation panels because DraftKings training models were repriced independently on Kalshi. There were 3,600 individual fits, five season-ahead football fits and 360 blend fits. Equal averages and output rows do not add to the 3,965 fit count. All predictions were direct on graded rows. Missing pairs, mismatched predicates, unresolved schedule changes, ties and pushes remained ungraded.
- [Validation](validation.csv) contains 1,710 comparisons. The weekly bootstrap interval covers the difference against the incumbent in percentage points. Wilson bounds cover individual accuracy. Brier score and ten-bin calibration error are descriptive. The intervals use 2,000 weekly resamples and do not adjust for searching multiple candidates or cutoffs.
- [Matched ablations](ablations.csv) contains 1,530 changes. Positive means the method won more games than its reference. The drop labels omit only a new block. Remove labels omit original and new inputs together. The ordinary point reference retains the original inputs. The full model adds all 68 new inputs.
- [Panel leaders](panel-leaders.csv), [summary](summary.csv) and [across cutoffs](across.csv) give research rankings, support and stability. The incumbent is always the R259 first-ranked individual from the identical venue, cutoff and question digest.
- [Training folds](fold-scores.csv), [receipt](receipt.json) and [checks](checks.json) distinguish training evidence, fit counts and input rejection tests. All private predictions, weights and source recipes stay separate.

The named methods cover a price-free football score projection, point-error and paired-price linear models, a probability correction, randomized trees, a logistic classifier and a nonlinear probability correction. The blend is an equal average, the convex model learns bounded weights and the correction uses member disagreement. The vote and delegate elections in production are separate.
