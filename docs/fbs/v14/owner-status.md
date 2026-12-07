# FBS owner run status

The December 6 owner invocation started at 4:00:13 p.m. Pacific. V157 passed its launcher, runtime and package hash checks. By 4:01:17 p.m. it had verified or restored 17,111 native source observations, including 11,737 reused observations. While restoring the auxiliary tasks, it tried to read a missing cached JSON member and exited during stage 2. It produced zero new graded picks or completed season reports. The most recent published three-market board at the time of failure used the verified December 6 1:29 p.m. Pacific qualification.

The coverage and picks below retain their original research and quote clocks.

| Market | Correct / graded | Matched Kalshi control | Missing target evidence |
|---|---:|---:|---|
| Winner, settled native contract | 678/901 | Paired control available on 776 | 0 settlements missing |
| Winner, paired quotes at any price | 562/776 | 587/776 | 125 unresolved |
| Winner, both payouts ≥1.86× | 23/34 | 18/34 | 370 unresolved, 497 proved no pair |
| V14 spread, retained trained model | 287/544 | 272/544 | 279 unresolved, 78 proved no pair |
| Total, both payouts ≥1.86× | 180/361 | 181/361 | 508 unresolved, 32 proved no pair |

The $1 winning settlement includes the returned stake. The spread requires both payouts to reach 1.86× exactly 15 minutes before scheduled kickoff. A denominator of 544 means 544 of the 901 completed games had verifiable selected spread contracts. Among the 279 unresolved spreads, 204 had a qualifying pair whose ranking could still change with missing rival quotes. At least 748 and at most 823 completed fixtures had an eligible spread. In 125 games a single unresolved ticker could change or establish the selected contract.

[Season leaderboard and per-game standings](current/README.md) · [Every completed fixture](current/season.csv) · [Unresolved contracts by fixture](research/quote-recovery-queue.csv) · [Coverage audit](research/coverage-audit.json) · [Army–Navy early and cutoff picks](forward/401862844/README.md)
