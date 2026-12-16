# Janus NFL · R259 results and R260 qualification

[Live game desk](https://nfl.janusforecast.com/#tab=desk&week=REG-15&game=2026_15_SF_LAC&source=kalshi&market=total&cutoff=T1D&basis=causal&design=native&record=0) · [Interactive results](https://nfl.janusforecast.com/r259-full.html) · [Standalone results](r259-full.html) · [12,000 ranking rows](nfl-r259-top100.csv.gz) · [Ensemble audit](r259-team-audit.md) · [Ablation report](ablation-review.md)

R259 completed on December 15, 2026 at 4:24 p.m. Pacific. It produced a historical comparison, with no independently signed forward picks. **No full-season 75% result was verified.** Each of the three targets requires 156 correct out of the first 208 finals. All 208 games stay in the census, including Pittsburgh at Jacksonville as a separate addition to the original 207.

## What the two records mean

First compare correct calls across all finals. Then check the graded record and the market on those identical questions. Ties, pushes and unsupported questions are ungraded. The historical display can change with new results. The model election stays frozen.

| Earlier Kalshi replay | Cutoff shown | Correct / finals | Correct / graded | Kalshi / graded | Model |
|---|---|---:|---:|---:|---|
| Winner | 15 minutes | 148/208 | 148/207 | 140/207 | Logistic regression using team strength, rest, form and the weekly market |
| Spread | 1 day | 133/208 | 133/207 | 118/207 | Kernel ridge residual using scoring, schedule, form and matchup changes |
| Total | 30 minutes | 136/208 | 136/208 | 104/208 | Reversed Extra Trees using strength, weekly markets and recent form |

These are descriptive highlights from older replays. They include late calculations and fallbacks. [All historical slots](legacy-all-records.csv) report strict timing separately. [Leading records](legacy-cutoff-leaders.csv) and [ties](legacy-leader-ties.csv) keep the original role IDs.

At one day the total record of 127/197 looked stronger than 131/206 on matched percentage. The first model missed eleven grades. The second lacked eligible lines for Denver at the Chargers and the Chargers at Tampa Bay. It missed Over 37.5 in Pittsburgh at Jacksonville, increasing its graded denominator from 205 to 206. Its new display is 131/208 correct across all finals, 131/206 graded and 106/206 for Kalshi. Only 123/193 were correct under strict timing.

## R259 frozen individual leaders

The following examples use the highest 2025 Kalshi validation accuracy per market. Only 2025 enters the comparison of deadlines. Each chosen model used the contract and both payouts. The FanDuel training alternatives shown here are separate experiments from DraftKings training. No sportsbook validates a Kalshi choice.

| Market | Model and cutoff | 2025 graded | 2025 market | 2026 graded | 2026 market | Example features |
|---|---|---:|---:|---:|---:|---|
| Winner | Theil–Sen, 45 minutes | 197/281 | 183/281 | 132/207 | 139/207 | Pressure, passing, rushing, opponent quality, penalties and recent form |
| Spread | Elastic Net, 5 minutes | 187/285 | 169/285 | 109/208 | 115/208 | Scoring opportunities, rest, coaching, pressure and strength of schedule |
| Total | Gradient boosting, 2 hours | 178/284 | 144/284 | 114/208 | 113/208 | Common and unique opponents, passing and rushing matchups, coaching and rest |

See the [frozen five](validation/top.csv), [all algorithm leaders](validation/leaders.csv.gz), [replay records](replay/scores.csv.gz), [matched contributions](validation/contributions.csv.gz) and [election sources](validation/routing.csv). Accuracy, Wilson intervals, calibrated errors and control disagreements use comparable graded questions. The ten deadlines share games. Comparisons are not independent trials.

The four venues have 120 target panels. FanDuel alone supplies Polymarket US validation, reducing the unique elections to 90. Each book uses its own selection prices. Kalshi uses its own. Each test uses only that venue’s contracts. Global Polymarket is excluded. R259 preserved replay grades for five frozen individuals and seven combined methods per panel. The other 95 listed validation candidates have no individual R259 replay grade. R260 retains up to 100 distinct ballots after freezing, separate from the delegates.

## Training and price coverage

Training used 2020–24 with expanding folds for 2022–24. Final 2020–24 parameters were fitted before 2025 selection. The 2025 schedule includes 272 regular and 13 postseason games. No 2026 results choose configurations, leaders or deadlines. The 2026 cohort is exposed replay.

| Venue | 2025 pairs / 8,550 | 2025 graded | 2026 pairs / 6,240 | 2026 graded |
|---|---:|---:|---:|---:|
| Kalshi | 8,466 | 8,418 | 6,238 | 6,228 |
| DraftKings | 8,487 | 8,462 | 6,240 | 6,173 |
| FanDuel | 7,464 | 7,453 | 6,240 | 6,202 |
| Polymarket US | FanDuel selection | FanDuel selection | 1,733 | 1,733 |

Kalshi validation lacked 84 pairs. Twelve schedule holds, 26 unverified predicates and ten ties removed additional grades. The [source reports](coverage/) preserve both freezes. Native, provider, exact, earlier, late and missing counts use their own denominators. Training had 41,136/42,240 DraftKings and 27,102/42,240 FanDuel pairs. No qualifying native exchange training pairs were recovered. [Unsupported training recipes](source-holds.json) stay distinct from failed fits.

The [33-method grid](validation/algorithms.csv) covered 28 scikit-learn methods plus XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow. The design included 1,023 nonempty feature groups and targeted pricing, source, freshness, interaction, availability and market-error comparisons. The grid did not cross every algorithm with every optional variant. [Fit accounting](fit.json) reports 887,479 configurations, 887,394 completed and [85 Huber exclusions](validation/failures.csv) at 900 iterations. Of 3,549,916 planned origin fits, 3,549,609 succeeded, 85 failed and 222 dependent fits were blocked. Zero were pending. The 1,415,979 matched ablations are comparisons, not new fits.

The [availability and weather table](coverage/weather-availability.csv) records missing histories. Paired inactive lists covered only 47 training games, 13 validation games and zero replay games at late deadlines. A missing list does not mean full health. The evidence cannot establish player-level production lost or recovered across the season.

## Week 15

[All 1,920 questions at the R259 freeze](week15-score-context.csv) · [Earlier deadline inventory](week15-deadlines.csv) · [Saved previews](week15-previews.csv) · [Kalshi observation timing](observation-timing.csv)

The R259 freeze found 8 exact and 158 earlier pairs, two late-only Polymarket US rows and 1,752 pending deadlines. A separate Dec 15 capture recovered 48/48 current Kalshi menus. It verified the Dallas–Rams alias LAR separately. The capture preceded 438 Kalshi deadlines and followed 42. Do not substitute a current quote for a past deadline. The desk shows native prices, independent historical score diagnostics and archived sportsbook previews with their own clocks. It does not fabricate a Kalshi pick from a sportsbook. The 55 archived R215 scoring models use inputs no later than Nov 24 Pacific, with duplicate score pairs counted once. Their median scores are historical context only. A model count is not a calibrated probability.

## Next run

[Host qualification](qualification.json) covers two matching checks with all 33 families, all 120 panels and zero exposed grades. Production was left for the owner. R260 verifies the archived R259 inputs, reuses 887,394 complete configurations, retries the 85 Huber cases with the original tolerance and a higher iteration limit, evaluates new cross-family combinations and retains up to 100 candidates per panel. R260 remains pinned to the exposed 208-game census. It does not issue future picks or independently publish later finals. The accepted grade export triggers a separate [publication procedure](../game-desk/refresh_champions.md). The site checks for a newer accepted edition on page open and return.

The Space remains running. Verification used ml.c7i.12xlarge at $2.57/hour. R259 used 46 workers over 6,518.65 seconds, approximately $4.65 in elapsed compute. Both R260 qualifications combined took 327.03 seconds, approximately $0.23. Neither number includes idle time or storage. The conservative $200 guard counts previous reservations separately. V57 checks held protected work with about 846 GB free, below the 1 TB goal. No unsupported deletion or new paid provider requests were made.
