# NBA injury and rotation study · 2025–26 validation

**No change to published picks.** The study did not establish an improvement over the same-venue market or qualify either market for 66.9%, 70% or 75%. These are historical reconstructions on previously studied validation data. The study contributed zero independent forward grades and used no 2026–27 outcomes.

## What happened five minutes before tip

We registered the Kalshi five-minute comparison before fitting. Both models use the same team history, strength of schedule, earlier errors, shooting, ball control, rebounding, rotations, rest and travel. The full version also projects how reported absences could change scoring, the players handling the ball, and defensive and rebounding duties. The market control picks the shorter of the two quoted payouts and resolves equal payouts with the archived tie rule.

| Kalshi market | Model coverage | Market correct | Without current reports | With rotation estimates | Gained / lost | Change in percentage points with 95% interval |
|---|---:|---:|---:|---:|---:|---:|
| Spread | 1,129 / 1,322 | 576 | 548 | 556 (49.25%) | 78 / 70 | +0.71 [−1.38, +2.79] |
| Total | 1,136 / 1,322 | 604 | 585 | 584 (51.41%) | 39 / 40 | −0.09 [−1.61, +1.37] |

All three columns use identical games, questions and signed strikes within each row. Reaching 75% would require 847 and 852 correct, respectively, on those restricted panels. Predictions use the last eligible report published by the quote observation time, even when that predates the nominal deadline. The spread sample includes 1,084 native quotes and 45 archived provider quotes for Kalshi. The total sample includes 1,084 and 52. Neither uses another venue.

- **Spread coverage.** Of 1,322 scheduled games, 92 lacked a supported quote. Another 51 lacked timely reports and 50 could not fit the reassigned minutes within workload caps. The market supplied 44 correct on those 101 fallback calls. The combined policy scored 600 / 1,230 against 620 / 1,230 for the market.
- **Total coverage.** There were 81 unpriced games, 54 report gaps and 51 workload gaps. The market supplied 55 correct on those 105 fallback calls. The combined policy scored 639 / 1,241 against 659 / 1,241 for the market.
- **Stability.** Before January 1, 2026 Pacific time, spreads changed by −12 / 449 and totals by +2 / 450. After that boundary they changed by +20 / 680 and −3 / 686. Across supported Kalshi cutoffs, giving each distinct game equal weight, the changes were +0.53 points over 1,138 games and −0.18 over 1,145.
- **Adverse checks.** Moving report time back one hour cost 3 correct spreads on 999 matched games and 9 totals on 1,003. Exchanging opponent context cost 1 and 9 on the full panels. Reassigning efficiency rates within prior roles changed counts by 0 and −2. Explicit joint availability expectations changed counts by −4 and 0. A single apparent improvement among many comparisons is weak evidence. None of the 1,942 paired contrasts passed Holm correction at 5%.

## Where the minutes went

At the nominal five-minute clock, 1,224 of 1,322 games had sufficient evidence for both team scenarios independently of quote availability. That gives 2,448 team observations. A healthy historical reference projected 110.11 points per team. Explicit outs displaced 36.27 regulation minutes and 17.84 points on average. Injury or illness accounted for 16.70 of those points. Reassigned work recovered 15.29 points through other players plus 0.38 through players newly upgraded to available, leaving a projected net loss of 2.17. These are conditional estimates, not measured causal effects.

The model enforces 240 regulation minutes per team, caps each player's workload and checks that every vacated minute is allocated once. It uses earlier appearances, prior role efficiency, shared games, game spacing, time-zone changes, altitude, opposing ball pressure and rebounding. It models workload changes and uses whole-game foul and free-throw rates as proxies. Stint-level matchups, verified starting assignments, individual minutes restrictions and the timing of late fouls remain unknown.

**The main limitation is player identity and roster freshness.** Training-era depth charts freeze before validation. At the five-minute clock, 6,309 of 10,604 out listings on supported team snapshots fell outside that reference. An average 226.14 of 240 modeled minutes came from players without an explicit status in the selected publication. Silence remains unknown. The central scenario removes explicit outs from a historical pool and cannot certify who was active. No validation-season participation entered those projections. Prior role rates supplied a minute-weighted 26.51% of the efficiency estimate. For 37 team observations with unresolved statuses inside the reference, earlier joint participation patterns supported 35 workload-matched estimates and two pooled estimates. The mean spread between plausible net scoring scenarios was 5.89 points. The early clocks retain missing scenarios rather than backfilling later reports.

## How to read the evidence

The registry and input hashes were frozen after a five-project review and the first archive check. The price-free model used expanding training folds predicting 2022–23, 2023–24 and 2024–25. Its final fit used eligible games from 2020–21 through 2024–25. Validation predictions were sealed before the second archive check and the 2025–26 label join. The second check confirmed identical relevant price tables from the same archive. No new upstream quotes were acquired by this study. No model was refit after validation.

There were 1,350 fitted configurations and 2,646 new fitting operations including earlier folds and tuning, with zero failures or pending fits inside this registered study. The 2,014 output panels and 1,579,074 model decisions reuse fitted forecasts. The configurations share one regularized linear approach and do not represent additional distinct algorithms. Each comparison uses direct forecasts on common support. A component removal tests its feature block and explicit interactions while retaining the common workload solver. It cannot isolate the causal value of a player.

**Training price limits.** No eligible Kalshi spread or total payout pairs were available in training. The Kalshi score models therefore used no prices during fitting and were repriced against each actual strike. No paired Kalshi claim is possible. FanDuel and Polymarket US had no usable panels in this archive. DraftKings supplied partial 2024–25 training pairs only. A separate diagnostic used the same 1,157 eligible five-minute training games and 919 direct validation games for each variant. Price-free, signed-line and signed-line-plus-payouts versions scored 443, 431 and 441 spreads and 466, 467 and 465 totals. These one-season price comparisons lack the three expanding price folds and cannot qualify for selection.

| Evidence | What it includes |
|---|---|
| [availability.csv](availability.csv) | All 80 venue, clock and market combinations. Unpriced, earlier, exact, unsupported, direct and fallback rows. |
| [production.csv](production.csv) and [team-support.csv](team-support.csv) | Estimates per supported team at nominal cutoffs, roster exclusions, joint scenario support and workload shifts. Blank measurements have no support. |
| [effects.csv](effects.csv) | Additions, removals and controls with direction measured as arm minus reference. Wilson accuracy intervals, paired Pacific-slate bootstrap intervals, exact discordance tests, Holm adjustments and matched question hashes. |
| [policy.csv](policy.csv) and [timing.csv](timing.csv) | Training sample size, direct and fallback results, calendar splits, native or provider evidence and exact or earlier quotes. |
| [price-comparison.csv](price-comparison.csv) | Secondary descriptive comparisons on identical DraftKings questions. Excluded from the registered inference family. |
| [across-cutoffs.csv](across-cutoffs.csv) | Raw question counts and distinct-game-weighted accuracy with game bootstrap intervals. |
| [reliability.csv](reliability.csv) | Predicted and observed home-cover or over rates by probability bin. The central model uses training-fold score-error scales. The thin price diagnostics have no calibrated probabilities. |
| [verification.json](verification.json), [recheck.json](recheck.json) and [timing-check.json](timing-check.json) | Frozen hashes and clocks, independent replay of every reported call, source releases and later-data perturbation checks. |

The timing check replaced future reports in 182,212 lookup tests, including 104,375 with actual later publications. It also blocked same-game and later player logs for 36 historical team samples. Earlier results stayed unchanged. Source publication time remains a historical reconstruction clock. This study makes no claim of contemporaneous delivery.

Study X18-NBA-R2-ROTATION · December 15, 2026
