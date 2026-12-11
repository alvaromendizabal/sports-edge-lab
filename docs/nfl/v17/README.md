# Janus Forecast · NFL 2026

[Weekly picks](https://nfl.janusforecast.com/) · [Download the offline board](https://github.com/alvaromendizabal/sports-edge-lab/raw/refs/heads/main/docs/nfl/v17/Janus-NFL-V17.html) · [Previous edition](https://nfl.janusforecast.com/v16.html)

**V17 R1** covers all 285 schedule slots. The 194 finals include one tie. The other 91 slots include 13 postseason games. The latest source collection ended on December 11, 2026 at 2:21:42 pm Pacific (22:21:42 UTC). The board was generated at 3:08:36 pm Pacific (23:08:36 UTC). Individual quotes, calculations, calls and source revisions keep their own times.

Choose the week, game, source, market and cutoff. Select a model to isolate its vote, compare two or restore all five. A model keeps its own identity across questions. A missing companion call stays blank. The two confidence lists rank games, while the model controls compare five different policies on one game. An upcoming call is a preview until an original issue can be verified.

## What the models got right

These are **season-selected replays** of prices available at the decision. Each row compares the leader with the fixed shorter-payout control on the same games. The figures in parentheses give the direct and fallback counts. Kalshi winner here uses both sides of one contract.

| Cutoff | Winner vs control | Spread vs control | Total vs control |
| --- | --- | --- | --- |
| Five days | 12 vs 10 of 17 (3 + 14) | 104 vs 83 of 182 (182 + 0) | 105 vs 96 of 182 (182 + 0) |
| One hour | 126 vs 120 of 179 (179 + 0) | 121 vs 106 of 194 (18 + 176) | 122 vs 106 of 194 (179 + 15) |
| Fifteen minutes | 136 vs 131 of 193 (193 + 0) | 114 vs 100 of 194 (194 + 0) | 122 vs 101 of 194 (194 + 0) |
| Five minutes | 136 vs 131 of 193 (193 + 0) | 114 vs 109 of 194 (144 + 50) | 126 vs 96 of 194 (192 + 2) |

### The five-minute record

[Compare the two totals leaders](https://nfl.janusforecast.com/#tab=desk&week=REG-10&game=2026_10_LA_ARI&source=kalshi&market=total&cutoff=T5M&basis=causal&design=native). Both scored **126/194 (64.95%)** with different picks. Rank one used 192 direct forecasts and two fallbacks. Rank two used 194 direct forecasts. Their picks and fallback flags match the two archived V16 records on all 194 games. Equivalent policies share one ranking slot, so the displayed identifiers can change. The top reversal changed 125 of the original policy’s calls, lifting its score from 95 to 126. The strongest ordinary total scored 107.

An earlier V17 check rejected every forecast tied to a rescheduled game. Comparing the original inputs restored the unchanged forecasts, including the correct unders for Pittsburgh at Philadelphia (37.5) and Jacksonville at the Giants (44.5). The Las Vegas at San Francisco over (51.5) kept its side. These three calls explain the move from 189 direct picks and 124 correct to 192 direct and 126 correct. The prices, deadlines and graded games stayed fixed. Forecasts with changed inputs remain excluded from direct use.

The five-minute winner reached 70.5% of binary finals. Its 95% Wilson interval spans 63.7% to 76.5%. Spread and total needed 22 and 10 more correct calls to reach 70%. Earlier-only weekly choices scored 130/193, 101/194 and 108/194 on this edition’s five-minute targets.

The strongest spread on all 194 finals was **121/194 at one hour**. Only 18 picks came directly from the model. The other 176 used its fallback rule. The earlier-only weekly spread ballot scored 100/194 against 106/194 for the fixed control. A season-selected record cannot establish an advantage on future games.

### New comparisons

The [65-policy validation](held-comparison.md) uses equal weights for 2024 and 2025. Gaussian naive Bayes led the new direct classifiers on totals at 53.98%. Bayesian ridge reached 55.55% as a score regressor. Neither displaced the 56.17% lagged count model. The historical weekly lines have no verified venue attribution.

The current run trained XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow classifiers alongside 16 scikit-learn classifiers and 12 scikit-learn regressors. Both types of Histogram Gradient Boosting and Random Forest are included. Among the 21 direct classifiers, CatBoost led winner picks at 64.49% and XGBoost led spread picks at 52.29%. The two neural frameworks used the same architecture and starting weights. They returned identical sides and count as a single ballot wherever they agree on every eligible game.

The two five-minute Extra Trees leaders disagreed only twice. In Week 10, the first ballot used a fallback over 32.5 for the Rams at Arizona. The second took the under. The over was correct. In Week 12, the first used a fallback under 41.5 for New England at the Chargers. The second took the over and was correct. Both leaders therefore finished with the same record. At one hour, the spread leader was right on 14 of 18 direct calls and 107 of 176 fallback calls.

[All 260 comparisons](matched.csv) · [Five distinct roles per supported panel](top-five.csv) · [33 estimators across six modeling libraries](sklearn-models.csv) · [Validation design](validation.md) · [Coverage exceptions](exceptions.csv.gz) · [Study results](study-register.jsonl) · [File hashes](manifest.json)

## Coverage and issue history

- Five-day same-contract winners had 177 later-only observations. At one hour, 14 were later only and one was a tie. The five-day point markets each lack 12 timely pairs. The closest historical comparison permits later pregame prices and breaks equal distances toward the earlier one. It grades 193 winners, 194 spreads and 194 totals at each cutoff. At five days 189, 17 and 17 of those respective grades use later observations. The separate opposing-team YES design cannot fill the single-contract winner gaps.
- Reconciliation of three provider event clocks added 240 sportsbook observations without shifting official deadlines. Regular DraftKings and FanDuel each paired all 194 finals at five days and one hour. Book results are score-derived with pushes excluded. The Polymarket US contract and settlement evidence remains incomplete. Its 60 comparisons are unavailable, and no four-venue claim is possible. The archive remains incomplete and executable size and fees are unverified.
- The 648 frozen weekly elections and 6,548 original decision rows remain separate. Of 508 legacy records reviewed, 472 settled references all concerned Minnesota at New England. All 465 with an identified policy reproduced. Seven lacked a selected policy. No independent V17 issue or grade exists. Circa Week 14 has five frozen selections, one win and four pending. A push earns half a point. No contest entry was submitted.

## How to read the files

The two evidence bases share the 34,200 primary source cells. Opposing-team YES supplies one extra winner design. The 260 panels span both bases and all ten cutoffs. In the downloads, causal means available by the cutoff and closest means nearest pregame. Each unavailable row in the exception file retains its reason and any known neighboring clocks. Blank values mean unavailable. The graded cohort hash binds the selected question, observation and rules. The 369,340 evaluations count policies across panels, including repeated policies and equivalent ballots. The first five distinct side vectors on each supported panel appear in rank order. Accuracy breaks first, then Brier when comparable across the whole tie group, then stable order.

The matched file reports the unrestricted leader, strongest ordinary policy and strongest new or restored challenger. The Wilson and paired week-block intervals are descriptive after selection. No current-season contrast cleared the conservative full-search correction. The public version omits raw quotes, private model probabilities and recipes. This is a partial evidence release. The original issue history, selection-exposed replays and historical validation answer separate questions.
