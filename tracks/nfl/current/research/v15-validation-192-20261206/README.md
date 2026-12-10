# NFL validation through 192 finals

[Later verified owner return, validation and upcoming picks](../v15-forecast-validation-20261206-2210/README.md)

**December 6, 2026, Pacific.** The verified owner return at 9:00 p.m. covered 191 finals. The 9:35 p.m. NFL schedule and three native Kalshi settlements add Pittsburgh’s 13–10 win over Houston. Each comparison below uses the same games, contract and cutoff as its Kalshi control. All figures are held-out validation. Selecting the highest count after reviewing 2026 results makes these retrospective leaders.

| Market and evidence | Finals | Two-sided or verified | Menu best proven | Proof gaps | Correct / wrong / graded | Accuracy (95% Wilson) | Matched Kalshi | More correct for 70% |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| Winner · verified | 192 | 192 | 192 | 0 | 132 / 59 / 191 | 69.11% (62.2%–75.2%) | 129/191 | 2 |
| Spread · observed | 192 | 192 | 178 | 14 | 106 / 86 / 192 | 55.21% (48.1%–62.1%) | 99/192 | 29 |
| Spread · certified | 192 | 192 | 178 | 14 | 97 / 81 / 178 | 54.49% (47.2%–61.6%) | 91/178 | 28 |
| Total · observed | 192 | 192 | 175 | 17 | 107 / 85 / 192 | 55.73% (48.7%–62.6%) | 101/192 | 28 |
| Total · certified | 192 | 192 | 175 | 17 | 96 / 79 / 175 | 54.86% (47.5%–62.0%) | 89/175 | 27 |

A team-winner tie accounts for the 191 winner grades across 192 finals. Every final has a verified spread pair and total pair. In 14 spreads and 17 totals, a competing line could still beat the observed selection. The certified rows are subsets of the observed rows. Each market selects the contract with the highest smaller gross payout at exactly T−15, breaking ties by the larger payout and then ticker, with no floor or cap. The control takes the shorter gross payout, choosing native NO on equality.

Direct and fallback counts, paired disagreements and uncertainty (unavailable public artifact; original target: `matched-leaders.csv`) · All 272 fixtures (unavailable public artifact; original target: `season-fixtures.csv`) · Every missing game or market proof (unavailable public artifact; original target: `missing-games.csv`) · All weekly picks (unavailable public artifact; original target: `weekly-picks.md`)

## Which policies led

Two policies tied at 132/191 winners, the team correction with penalty 36 and the half-market version of the NFL team score-history model. For spreads, the team correction gained 26 decisions that Kalshi missed and lost 19 that Kalshi got right. For totals, the smaller registered sport-plus-market portfolio gained 33 and lost 27. On Houston–Pittsburgh it took Under 35.5, while the sport-only portfolio fell back to the market and took Over. The reported totals leader is the highest count among tested policies. The weekly preview board uses the saved score distribution.

Week-level resampling gives a 95% interval for the spread leader’s advantage over Kalshi of **−1.1 to +9.1 percentage points**. For the totals leader it is **−5.9 to +11.3 points**. We sampled 13 NFL weeks with replacement 20,000 times, preserving paired decisions and within-week clustering. These are unadjusted intervals for the observed policies. They and the Wilson intervals omit the effects of choosing a leader across many trials. Neither leader has established independent prospective superiority.

The saved original score-distribution evaluation with the registered market fallback scored 129/191 winner, 99/192 spread, 100/192 total. It had twelve direct graded forecasts per market. The three settings in the earlier small portfolio, the 36 settings per market in the expanded search, and all issued-forecast checks keep their original identities. The original cutoffs and feature-clock exceptions remain in the dated predecessor reports. The two new native-curve and two new FBS-transfer policies are additional registered comparisons.

Team correction (unavailable public artifact; original target: `team-validation.csv`) · Compact portfolio (unavailable public artifact; original target: `compact-validation.csv`) · Earlier-week score histories (unavailable public artifact; original target: `transfer-validation.csv`) · Original forecasts and controls (unavailable public artifact; original target: `season-dynamic-validation.csv`) · Football score and rest forecasts (unavailable public artifact; original target: `season-score-validation.csv`) · Prior-season efficiency (unavailable public artifact; original target: `epa-validation.csv`)

The score-and-rest comparison now counts all 192 completed fixtures, including Houston–Pittsburgh. Its original schedule input listed 191 finals. The later reconciled fixture ledger supplies the 192nd. All five 2026 rows retain their original matched grades and decisions. [Original scorecard](https://github.com/alvaromendizabal/sports-edge-lab/blob/e207bfb4ad3e06e855445408aeab02753009df7a/tracks/nfl/current/research/v15-validation-192-20261206/season-score-validation.csv)

## What changed on the 192nd game

The 5:05 p.m. Pacific cutoff selected Houston −1.5 against Pittsburgh +1.5 (gross payouts 1.96×/2.00×), and Over/Under 35.5 (1.89×/2.08×). The shorter payout took Houston to win, Houston −1.5 and Over 35.5. All three missed. The saved distribution also picked those three sides. Its score forecast existed by 11:54:59 a.m., but its contract-specific decisions were recorded 78.824 seconds after T−15 and before kickoff. They qualify as late pregame side decisions. Replaying the team correction on the same spread gives Pittsburgh +1.5 at approximately 55.7%. Each policy has a separate record.

Final, exact native terms, prices and settlement evidence (unavailable public artifact; original target: `houston-settlements.json`) · Decisions by policy (unavailable public artifact; original target: `houston-policy-replays.csv`) · Original issue clocks (unavailable public artifact; original target: `owner-issue-and-history.json`)

## New held-out comparisons

One test estimated the selected contract’s probability from two neighboring contracts, allowing for key NFL scoring numbers. Its primary 50/50 blend with the selected quote scored 96/192 spreads and 101/192 totals. Using the neighbors alone scored 86/192 spreads and 105/192 totals. The four additional correct totals over the market had a paired week interval spanning zero. A second test adapted FBS’s weighting of prior forecast errors. Both registered windows scored 127/191 winners, 91/192 spreads and 85/192 totals.

Neighboring-contract test and uncertainty (unavailable public artifact; original target: `native-curve-study.md`) · FBS method on NFL outcomes (unavailable public artifact; original target: `transfer-pool.md`)

The 36-setting earlier-week selection rule scored **122/191 winners, 91/192 spreads and 95/192 totals**. Adding the Pittsburgh result only required fresh predictions from 108 existing model pipelines. All 1,296 predictions for previously evaluated games in those pipelines reproduced exactly. Reusing their fitted scalers and weights required no new fits. A historical source-queue issue had also caused 424 retries across fifteen jobs while 22 unfinished jobs had never been attempted. The replacement tracks provider and job-level cooldowns and gives untouched jobs a turn.

Expanded selection rule and matched controls (unavailable public artifact; original target: `expanded-validation.csv`) · Saved pipeline reuse checks (unavailable public artifact; original target: `model-reuse-checks.json`)

## Historical coverage

The 9:00 p.m. production return added 35 historical grades. Its 46 matched 2025 game-market observations cover 17 different games of the 285 completed. In those matched games the best tested trained records were 11/16 winners against Kalshi’s 11, 8/15 spreads against 8, and 8/15 totals against 9. The NFL incumbent alone scored 6/15 totals. The inspected 2024 native catalogs yielded no matched rows. The two-season historical selection and its 50/50 and alternative season-weight rankings remain unavailable. Later bounded recovery has its own receipts and scope.

Historical validation by market and evidence level (unavailable public artifact; original target: `historical-validation-coverage.csv`) · [191-final parent report](../v15-validation-191-20261206/README.md)

## Weekly picks and the 70% target

December 6–13 contains 27 games and 81 named picks. Eleven Sunday games have retrospective side replays and Houston–Pittsburgh has one late pregame set. The other fifteen games have previews. At 9:33 p.m. the native catalog update changed seven displayed early lines and two named directions. Dallas at Seattle is next, with a Monday 5:00 p.m. Pacific cutoff. Its early picks are Seattle to win, Seattle −6.5 and Under 51.5. The fifteen previously frozen future games have no settled forward grades yet.

The observed leaders need 135 correct spreads and 135 correct totals on the current 192-game denominator. There are 80 regular-season fixtures left. Even a perfect finish from those existing records would give **186/272 spreads (68.4%)** or **187/272 totals (68.8%)** over the regular season. This arithmetic applies only to extending these particular records with every remaining game graded. A newly frozen policy has its own forward record, and played postseason games enter the season ledger when available.

Every pick, cutoff and timing class (unavailable public artifact; original target: `weekly-picks.md`) · Per-market preview prices and named sides (unavailable public artifact; original target: `weekly-picks.csv`) · Official schedule and changed previews (unavailable public artifact; original target: `board-receipt.json`) · Earlier forward commitment (unavailable public artifact; original target: `../v15-validation-191-20261206/forward-receipt.json`)

## Verified owner executable

At 9:46 p.m. Pacific the replacement passed cold and warm checks in the existing SageMaker Space. Both completed 341 of 341 scientific tasks with zero new estimator fits. The cold check used saved pipelines to infer new rows and verified the Houston–Pittsburgh targets, settlements and weekly board. The warm check verified reuse and reconstructed its durable return. The executable matched byte-for-byte in the Space and in S3. The most recent production run is still the December 6 9:00 p.m. return. The owner launches the next main run.

Release verification and SHA-256 (unavailable public artifact; original target: `release-receipt.json`)
