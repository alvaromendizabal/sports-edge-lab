# NFL · Full R254 results and R255 research

[Game Center](https://nfl.janusforecast.com/) · [Interactive comparison](https://nfl.janusforecast.com/r254-full.html) · [All published leaders](production-picks.csv) · [All 33 algorithms](full-algorithms.csv) · [Fit counts and failures](fit-counts.csv)

**The 75% goal remains open for both markets.** The historical results cover the 2025 starting season, including all 13 postseason games. A 285-game season requires at least 214 correct. The spread leader falls 26 short, the total leader 36 short. The spread leader tied at 45, 15 and 5 minutes. The one-day spread result of 188/284 covers one fewer game. No test result selected a deadline.

| Deadline | Spread | Total |
| --- | ---: | ---: |
| 5 days | 162/246 | 153/244 |
| 2 days | 184/283 | 172/283 |
| 1 day | 188/284 | 171/284 |
| 2 hours | 187/284 | 174/284 |
| 1 hour | 187/285 | 174/285 |
| 45 minutes | 188/285 | 174/285 |
| 30 minutes | 186/285 | 174/285 |
| 15 minutes | 188/285 | 175/285 |
| 10 minutes | 186/285 | 176/285 |
| 5 minutes | 188/285 | 178/285 |

### What carried over to replay

The Perceptron spread selection at 15 minutes used matchups, shared opponents, recent form and the offered payouts. It scored 188/285 against 166/285 for the normalized two-sided market. The TensorFlow total at five minutes used opponent strength, shared opponents, team ratings, scoring, recent form, score variation and the payouts. It scored 178/285 against 152/285. The market chooses the larger of the two normalized reciprocal payouts on the same contract.

In the 207 already exposed games the same selections scored 109/207 versus 103/207 and 90/207 versus 101/207. Across ten cutoffs the mean advantage was +0.43 percentage points on spreads and −5.27 on totals. Both paired 95% intervals include zero. [Full matched analysis](stability/README.md) includes direct and fallback calls, disagreements and 10,000 week resamples. Weeks recur across deadlines. Selection from a large search can inflate validation accuracy. No independent forward grade or new signed issue is claimed.

### What was actually fitted

- The recovered production search attempted 540,144 configurations over 1,023 nonempty subsets and 33 algorithms. It completed 534,272 with zero pending. The excluded 5,872 include 5,861 MLP convergence failures and 11 ARD iteration limits. The four training origins produced 2,151,743 successful jobs and 8,833 failures. These counts refer to R254. The prior results were reused here.
- Each configuration predicted 2022, 2023 and 2024 using only earlier training seasons, with a final through-2024 fit before validation. Calibration and learned weights use training evidence. Validation used 2025 alone. The replay uses only frozen selections. Each of the 30 panels contained 1,602,816 scored policies. Multiple pricing rules applied to one fit are separate outputs.
- The [new line study](lines/README.md) completed 2,128 fits with all 28 scikit-learn algorithms across both markets, and an additional 49,104 Ridge fold solutions plus 128 final fits. No policy or vote beat the production leader on the same questions in any of the 20 panels. The study reports 40,340 ranked rows, 14,840 matched changes, 1,120 ensemble contribution checks and vote participation.
- The [playoff availability study](injuries/README.md) completed 768 fits. At 15 minutes, tracking list changes moved spreads from 8/13 to 7/13 and totals from 5/13 to 7/13. Both total gains involved Seattle. There is insufficient evidence for a general lost or recovered production estimate. Role assignments, replacements, workload redistribution, unit continuity and forecast weather remain incomplete.
- The next R255 search is qualified and unlaunched. Its 117-column input set includes historical play profiles, opponent interactions and earlier error measurements. Historical play profiles use only the available older seasons. It tests paired payout blends and same-contract movement at prediction time. All 33 algorithms passed 132 training-origin checks on the target host. A warm pass reused all 33 and reproduced the same selection. None of its 540,144 production configurations is counted as completed.

### Coverage before research and before selection

[Validation by source](2025-gap-report.csv) · [Test by source](2026-gap-report.csv) · [Four venues](cohorts.csv) · [Quote timing and contract identity](quality/README.md) · [Additional historical requests](prices/README.md) · [Training windows](prices/training-windows.csv)

Both frozen schedules contain 285 game slots, ten cutoffs, three markets and four venues, for 68,400 questions. Each quote is evaluated at or before its own deadline. The by-source files include competing sources for the same question. The initial archive was frozen Dec 15 at 03:20:12 UTC and checked again at 03:25:48 UTC. The additional acquisition below found no new eligible question for the comparison.

| Kalshi cohort | Exact | Earlier | Late only | Missing when due | Pending | Unscheduled |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2025 validation | 6,573 | 1,892 | 85 | 0 | 0 | 0 |
| 2026 exposed | 2,857 | 3,351 | 2 | 0 | 0 | 0 |
| 2026 remaining slots | 0 | 36 | 0 | 3 | 1,341 | 960 |

Twelve paired validation rows remain on a schedule hold, leaving 8,453 of 8,550 before settlement and predicate checks. The two exposed late observations leave 6,208 of 6,210. R254 historical winners include reconstructed two-team offers. R255 restricts primary winners to matched native contracts. Full menu depth is unverified. No other venue filled a Kalshi gap. No qualified 2025 alternate venue pairs were recovered. In the exposed cohort DraftKings and FanDuel each had 6,210 pairs, Polymarket US had 1,709.

The 154 targeted historical requests cost 2,563 credits and repaired zero of 90 gaps. A further 46 probes cost 1,380 credits and found zero Kalshi listings across the sampled 2020–24 windows. These probes include 22 starting-season weeks in 2024 and six windows per earlier season. They cannot establish historical absence. No authenticated Kalshi training pair was available among 1,408 training finals. A separate transfer experiment used 1,006 weekly line pairs from 2021–24, without payouts. Actual offered lines and both payouts were used for supported predictions. Training with those paired prices remains outstanding.
