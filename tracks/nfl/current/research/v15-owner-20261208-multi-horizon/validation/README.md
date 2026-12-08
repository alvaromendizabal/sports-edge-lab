# NFL 2026 · Kalshi validation by decision time

Registration fixed the source roster through transfer 230. The signed production checkpoint covers 193 completed regular-season games over 13 weeks. All 49 preseason fixtures remain in the coverage census. The five time windows use the original kickoff and each contract’s actual observation time. Scientific issue clock **2026-12-08T22:35:43Z**.

## Same-contract validation

Each cell gives the season-leading retrospective policy, the fixed shorter-payout control, and the count graded. Both use the same native ticker and settlement.

| Price time | Winner, model / control / graded | Spread, model / control / graded | Total, model / control / graded |
|---|---:|---:|---:|
| Five days | — / — / 0 | 97 / 81 / 181 | 102 / 95 / 181 |
| One day | — / — / 0 | 104 / 97 / 183 | 118 / 89 / 183 |
| One hour | 1 / 1 / 1 | 105 / 98 / 183 | 121 / 105 / 183 |
| Latest observed by 15 minutes | 139 / 130 / 192 | 116 / 100 / 193 | 122 / 101 / 193 |
| Exactly 15 minutes | 138 / 129 / 191 | 115 / 99 / 192 | 122 / 101 / 192 |

Each rank represents a different set of game decisions. The tables report equivalent configurations, available features, direct and fallback decisions, matched discordances and Wilson intervals. Small populations can identify fewer than five distinct decisions. Independent forward graded observations for these newly elected policies total zero.

## Ranking the verified complete native menus

Restricting the entire 36,228-configuration roster to marketwide-certified T−15 pairs gives winner 138/191 against 129, spread 108/178 against 91 and total 111/175 against 89. The best total on this subset combines the inverted Extra Trees call with the fixed Kalshi fallback above 0.515 price confidence. The broader exact-cohort leader scored 110/175 on the same certified subset. [Certified leaders](t15-certified-top-five.csv) · [Individual decisions](t15-certified-game-picks.csv.gz) · [Standalone replay](code/certified_cohort.py)

## Weekly policy frozen before the held games

Each decision uses the most successful eligible policy on at least 32 earlier contracts settled strictly before the weekly freeze. The freeze uses the earliest relevant quote, cutoff, or Monday Pacific. The shorter-payout control handles insufficient history. The original T−15 selector trained on earlier exact rows and was separately scored on both T−15 cohorts.

| Price time | Winners, correct/graded | Spreads, correct/graded | Totals, correct/graded |
|---|---:|---:|---:|
| Five days | 0/0 | 89/181 | 94/181 |
| One day | 0/0 | 85/183 | 111/183 |
| One hour | 1/1 | 93/183 | 110/183 |
| Latest observed by 15 minutes | 137/192 | 104/193 | 107/193 |
| Exactly 15 minutes | 136/191 | 103/192 | 107/192 |

## Two separately purchasable team YES contracts

The subscription usually returned a YES contract on each named team. A separately registered study compares its team choice with the shorter of the two returned YES payouts. Each row retains both native tickers, both prices, the selected team and the void treatment of an official tie.

| Price time | Season leader | Matched market | Earlier-week selector | Primary / fallback |
|---|---:|---:|---:|---:|
| T-5d | 123/181 (68.0%) | 120/181 | 120/181 | 0 / 181 |
| T-1d | 126/181 (69.6%) | 121/181 | 120/181 | 165 / 16 |
| T-1h | 129/181 (71.3%) | 120/181 | 124/181 | 165 / 16 |

At five days, the first-listed configuration used its market-calibration fallback on every graded game. At one day and one hour the highest-scoring team residual uses a 28-day half-life, shrinkage 2 and coefficient 1. These counts belong only to the two-team YES comparison.

## Prices, outcomes and model scope

Each spread and total selects the highest lower payout across both sides among authenticated native pairs, including alternates, without a payout floor or cap. The fixed control selects the shorter gross payout and takes NO on an exact price tie. Every graded early spread or total has a signed ticker outcome corroborated by the official score. The individual fixture rows report quote, update, grading and certification evidence. Marketwide certainty requires separate proof covering the complete native menu.

For the Week 2 Raiders–Chargers game, a retained original signed selection identifies the winning pair among 27 spread and 19 total contracts. The full rival quotes could not be replayed from that projection. Its selection remains observed. The one-hour native winner cohort consists of one Dallas–Seattle contract.

The early models reprice from data available by both the actual quote and the decision deadline. Complete original N202 Huber and Extra Trees laws use pre-2026 training. N205 uses archived no-market XGBoost empirical distributions with its original calibration. The 258 raw and calibrated N205 checks passed on previously authenticated contracts. The three team-scoring laws use earlier final scores, rest and opponent histories with a 72-hour embargo. The alternate-price curve uses simultaneous rival strikes. Team residuals, weekly selection and intercept calibrations train only on earlier same-horizon settlements.

Original N231 forecasts enter after both their saved issue and feature timestamp. The separately reconstructed N231 model matches archived probability and quantile diagnostics on 272 games. Its complete-state acceptance timestamp bounds all feature inputs. Earlier weekly calendar and injury clocks alone leave other inputs in the archived composite unverified. Those cases use the recorded fallback. Old T−15 side tapes and different contracts cannot establish a historical decision at an earlier time.

The T−15 ranking re-evaluates 36,228 saved configurations on each cohort. The source tape covers 579 fixture-markets including a tied winner. Original issue columns describe the underlying signed forecasts. A retrospective challenger has a separate selection history. The runner lists additional settled games outside the sealed vote roster on future invocations.

## Tables and execution

- [Native leaders](cutoffs-top-five.csv)
- [Settings and distinct decisions](cutoffs-ranking-census.csv)
- [Ranked game decisions](cutoffs-game-picks.csv.gz)
- [Every native configuration](cutoffs-scores.csv.gz)
- [Earlier-window census and missing fixtures](cutoffs-coverage.csv.gz)
- [Observed, exact and certified populations](cutoffs-grade-census.csv)
- [Eligibility and clocks by component](cutoffs-source-per-pick.csv.gz)
- [Week locks and last training settlements](cutoffs-weekly-freezes.csv)
- [Two-team YES leaders](team-yes-top-five.csv)
- [Team YES outcomes, prices and sides](team-yes-game-picks.csv.gz)
- [Upcoming native price previews](cutoffs-future.csv)
- [Upcoming team YES previews](team-yes-future.csv)
- [Input identities, issue time and output hashes](cutoffs-verification.json)

Upcoming rows display their actual issue, archived quote, deadline and whether the forecast was first released after the milestone. A late milestone issuance has zero independent cutoff eligibility. The owner live board carries the latest pregame prices.

The five Python modules are the execution source. The private release supplies verified inputs. [Execution source](code/)

~~~bash
python code/multicutoff.py --assets cutoff-assets.json.gz --ranking ranking-input.json.gz --ledger asof-t15-ledger.csv --quotes-dir results --output validated --as-of 2026-12-08T22:35:43Z
~~~

The input directory contains the three horizon CSVs, the alternate menu and the two-team YES ledger. This command reads captured prices and emits progress counters. The owner collection stage supplies fresh quotes.
