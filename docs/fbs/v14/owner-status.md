# FBS owner run status

**V158 recovered the exact cache member that stopped V157.** The cold and resumed tests ran on the existing FBS owner Space with isolated qualification pointers. After 152.212 seconds the cold run intentionally stopped at its durable grading checkpoint. The warm run completed in 154.304 seconds and verified 70 logical files reconstructed from one 23,005,025-byte return part. All 2,681 auxiliary task slots were restored with zero missing journal bodies. The production owner pointer still references its previous V156 return. The owner controls the main launch.

The current GitHub board reproduces all 11 published files from the final qualification, with each SHA-256 checked against its return receipt. Its 4:22 p.m. Pacific Army–Navy issue and the independent GitHub preview agree on Navy to win, Navy +1.5 and Over 38.5. [Qualification and public-file checksums](research/v158-qualification.json) · [Most recent owner invocation](execution-latest.md)

The December 6 owner invocation started at 4:00:13 p.m. Pacific. V157 passed its launcher, runtime and package hash checks. By 4:01:17 p.m. it had verified or restored 17,111 native source observations, including 11,737 reused observations. While restoring the auxiliary tasks, it tried to read a missing cached JSON member and exited during stage 2. It produced zero new graded picks or completed season reports. The most recent published three-market board at the time of failure used the verified December 6 1:29 p.m. Pacific qualification.

A bounded December 6 recovery finished at 4:13 p.m. Pacific. It resolved four previously ungraded total contracts using additional native quotes, then repriced the saved score forecasts and regraded the same registered recipes. The following figures include that recovery. The 901 final scores and the primary spread population are unchanged.

| Market | Correct / graded | Matched Kalshi control | Missing target evidence |
|---|---:|---:|---|
| Winner, settled native contract | 678/901 | Paired control available on 776 | 0 settlements missing |
| Winner, paired quotes at any price | 562/776 | 587/776 | 125 unresolved |
| Winner, both payouts ≥1.86× | 23/34 | 18/34 | 370 unresolved, 497 proved no pair |
| V14 spread, retained trained model | 287/544 | 272/544 | 279 unresolved, 78 proved no pair |
| Total, both payouts ≥1.86× | 181/365 | 183/365 | 504 unresolved, 32 proved no pair |

The $1 winning settlement includes the returned stake. The spread requires both payouts to reach 1.86× exactly 15 minutes before scheduled kickoff. A denominator of 544 means 544 of the 901 completed games had verifiable selected spread contracts. Among the 279 unresolved spreads, 204 had a qualifying pair whose ranking could still change with missing rival quotes. At least 748 and at most 823 completed fixtures had an eligible spread. In 125 games a single unresolved ticker could change or establish the selected contract.

[Season leaderboard and per-game standings](current/README.md) · [Every completed fixture](current/season.csv) · [Unresolved contracts by fixture](research/quote-recovery-queue.csv) · [Coverage audit](research/coverage-audit.json) · [Army–Navy early and cutoff picks](forward/401862844/README.md)

An additional comparison on these same cutoffs used only earlier settlements to select a recipe each week. It recorded 582/776 all-price winners, 277/544 spreads and 189/365 totals. Choosing the best recipe after seeing all 2026 outcomes gave 588/776, 296/544 and 191/365. The spread result needed 85 more correct picks to reach 70%. [Paired results, uncertainty and per-game picks](research/settlement-weekly-2026-12-06/README.md)

[Latest recorded owner execution](execution-latest.md) · [Complete bounded four-total regrade receipt](research/settlement-weekly-2026-12-06/qualification.json)
