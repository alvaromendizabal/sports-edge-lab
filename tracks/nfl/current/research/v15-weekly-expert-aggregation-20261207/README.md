# NFL owner validation • December 7, 2026 Pacific

[Upcoming game cards and scores](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [Time-stamped pick ledger](../../upcoming-game-cards/picks.csv) · [Full comparison data](all-matched-comparisons.csv.gz) · [Every missing game and market](missing-games.csv)

Seattle beat Dallas 36–10. The saved forecast correctly picked Seattle, Seattle −5.5 and Under 50.5. The alternative frozen leader correctly picked Seattle and missed both line directions. The shorter-payout control got the winner and spread right. These are the first independent outcomes, **six policy calls on three distinct contracts in one game**. None of those contracts has exact-cutoff certification. [Original quote, issue and settlement clocks for all six calls](settled-forward.csv)

| 2026 matched validation | Frozen weekly model | Same-contract Kalshi | Best observed | More correct for 70% |
|---|---:|---:|---:|---:|
| Winner · observed | 126/192 | 130/192 | 134/192 (69.8%) | 1 |
| Winner · certified | 125/191 | 129/191 | 133/191 (69.6%) | 1 |
| Spread · observed | 95/193 | 100/193 | 114/193 (59.1%) | 22 |
| Spread · certified | 86/178 | 91/178 | 103/178 (57.9%) | 22 |
| Total · observed | 105/193 | 101/193 | **112/193 (58.0%)** | 24 |
| Total · certified | 92/175 | 89/175 | **101/175 (57.7%)** | 22 |

The observed board covers all 193 completed 2026 games. Washington–New York Giants tied, leaving 192 decisive winner contracts. The market used for every comparison is the shorter-payout side on the identical contract. All weekly learning uses earlier settled games. Best observed includes retrospective comparison across settings. The independent record covers one game and establishes no proven-best policy. [Validated scorecards by season and population](validation.csv) · [All 7,006 matched comparison rows](all-matched-comparisons.csv.gz) · [782 family and individual-rule summaries](strict-family-leaders.csv.gz)

[Qualified owner executable and command](../v15-release-a10a311fed60/README.md) · [Portable audit and execution code](../v15-release-a10a311fed60/nfl_v15.py)

## What changed in the forecasts

The prespecified market-offset model blends the two purchase prices with the archived model votes and alternate-line probabilities. Its primary penalty of 16 scored **112/193 totals**, up from the previous eligible leader's 109/193 on the same contracts. It was correct on 49 totals Kalshi missed and missed 38 Kalshi got right. Its 95% Wilson interval for totals accuracy is 51.0%–64.8%. Its paired, week-resampled difference versus the control ranged from −3.6 to +15.3 percentage points. On certified totals it scored 101/175 versus 89/175, with 46 model-only and 34 control-only wins. The same primary model scored 131/192 winners and 99/193 spreads. Independent perturbation of all held Week 13 outcomes preserved every decision and weekly fit. [Calibration registration](calibration-registration.md) · [24 scorecards](weekly-stack-scores.csv) · [Weekly coefficients](weekly-stack-freezes.csv) · [Every prediction](weekly-stack-held.csv.gz)

The separate weekly vote-weighting study replayed 320 winner, 400 spread and 160 total settings, giving each source-model family equal starting weight. Its best eligible settings scored 130/192, 97/193 and 100/193. The earlier-settled selector and all sensitivities are included. We also repriced all 880 unmodified originals and 160 inverted totals diagnostics. The strongest inverted diagnostic returned 122/193 totals. Its inversion was selected after inspecting 2026 outcomes and the register retains it as a negative control. [Registration](registration.md) · [54 weighted-vote scorecards](weekly-expert-scores.csv) · [2,080 unchanged and diagnostic setting scores](original-setting-scores.csv.gz) · [Independent recount and perturbation tests](verification.json)

The NFL implementation of the FBS three-estimator score transport used newly recovered 2016–19 games to produce the earlier season-held model forecasts. The NBA paired-score residual study, FBS playoff-history rules, separate-team totals, cross-market implied margins, original model families, market-timing rules, opponent-adjusted scores and alternate-price policies were reevaluated on the same completed-season contracts. [FBS to NFL study](../v15-three-season-held-scores-20261207/) · [Shared cross-sport register](../../../../../protocols/v15/transfer-ledger.jsonl)

The later NCAA five-minute quote comparison scored 102/193 spreads against 100/193. Its winner and total picks matched control accuracy at 130/192 and 101/193. The supplement adds 18 scorecards. Two new FBS register entries arrived after the NFL intake froze, including an issue-timed airport weather operator. Their NFL validation remains open. [Supplemental scorecards and source](../v15-three-season-held-scores-20261207/ncaa-receiving-results.md)

## Historical prices and coverage

The observed window uses the latest verified two-sided snapshot at or before scheduled kickoff minus 15 minutes. The selected spread and total maximize the lower gross payout across their two sides, with no floor or cap. The exact native and market-wide certified populations retain separate counts. The Dallas winner’s native source proves the time of observation and supplies no separate exchange price-update clock. Across **763 finals and 2,289 fixture-markets**, there are **993 observed grades**. These include **792 exact native**, **200 earlier subscription** and **one earlier native** observation. There are **754 market-wide certified grades**. The census includes every ungraded fixture and the reason. [All fixture-markets](fixture-census.csv.gz) · [Weekly locks](registered-weekly-freezes.csv.gz) · [Checkpoint proof](checkpoint.json)

Dallas's two-sided native winner record was observed at 1:40:56 p.m. Pacific and its saved side was issued at 1:41:11 p.m. All 42 later or bracketing subscription snapshots had no eligible two-sided winner. Its retained native pair gave Dallas a 31¢ YES ask and a 70¢ NO ask on the same ticker. Dallas finished with a native NO settlement. The two line markets used the 4:55:36 p.m. subscription snapshot, four minutes and 24 seconds before the reference. [Native pair and retrieval evidence](retained-winner.json) · [Forward coverage including all ungraded commitments](independent-forward.csv.gz)
