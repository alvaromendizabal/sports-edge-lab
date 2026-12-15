# NFL R255 · 2025 Kalshi validation

**Neither market reached 75%.** The best spread result was 183/283 two days before kickoff. Totals tied at 167/285 at 15 and five minutes. The matched R254 leader beat the R255 leader at every spread and total deadline. R255 beat the same-question market control at all 30 deadlines across the three markets. These historical reconstructions provide no independent forward grades.

| Market and deadline | R255 | R254 | Market | R255 gains and losses against R254 | Additional correct for 75% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Spread · 2 days | 183/283 · 64.66% | 184/283 | 163/283 | 27 gained, 28 lost | 30 |
| Total · 15 minutes | 167/285 · 58.60% | 175/285 | 153/285 | 61 gained, 69 lost | 47 |
| Total · 5 minutes | 167/285 · 58.60% | 178/285 | 152/285 | 31 gained, 42 lost | 47 |

With every game graded, spreads peaked at 182/285 at 45 and five minutes. Giving all ten deadlines equal weight, the separate R255 spread leaders averaged 63.61% against 65.69% for R254 and 59.01% for the market. The corresponding total averages were 57.96%, 61.37% and 50.08%. Holding a single R255 policy across all deadlines reduced its best mean to 62.57% for spreads and 57.25% for totals.

## Coverage and interpretation

The season includes 285 games, 13 in the postseason. The 8,550 Kalshi questions produced 6,567 exact and 1,723 earlier eligible direct calls. Exclusions were 85 late-only observations, 12 schedule holds, 153 unverified winner conditions and 10 tie grades. No other venue supplied a replacement. The frozen 2025 ledger has no paired validation rows for the other three venues. The 2026 archive keeps the 207 exposed finals separate from pending games. No test result informed this ranking.

Training used 2020–2024, with expanding predictions for 2022, 2023 and 2024. Historical paired training prices were unavailable. Score models trained without prices. Repricing used the actual supported line or native winner condition, both payouts where applicable and eligible price changes. Each comparison keeps the same game, venue, question and deadline. These are selection results from a large search. The descriptive Wilson intervals do not correct for selection or correlated games and deadlines.

## Search and votes

The run completed 540,009 of 540,144 new configurations across 28 scikit-learn algorithms and five external families. There were zero reused successes and zero pending. Of 2,160,576 training origin attempts, 2,160,414 succeeded. The 162 failed attempts affected 133 Theil–Sen configurations and two ARD configurations. Repricing generated 2,160,036 policies per panel. Output counts do not increase the number of fits.

Each panel seated 3,300 delegates from 33 families. None of the 90 popular, equal-family or validation-weighted votes outperformed its R255 leader. Ten tied vote decisions across the three rules used the market control. Direct vote counts are reported separately. Vote shares are not calibrated probabilities.

## Files

- [Panel results](panels.csv) and [summary](summary.json) give all 30 leader comparisons, denominators, gap reasons, model aliases and short input summaries.
- [Distinct top five](leaders.csv) lists 150 selections. Position counts distinct ballots. Rank retains the position before identical ballots were skipped. [Across deadlines](across.csv) compares one fixed policy per row.
- [Votes](votes.csv), [turnout](turnout.csv), [family points](points.csv) and [vote disagreements](disagreements.csv) show matched comparisons and participation.
- [Algorithm counts](algorithms.csv) and [exclusions](failures.csv) distinguish procedures from origin attempts. The 2025 origin means the final through-2024 training fit. The [verified aggregate leaderboard](leaderboard.json) preserves the archived public summaries. It contains the top selections. The complete candidate registry remains private.
- [Venue coverage](coverage.csv), [cohorts](cohorts.csv), [2025 source gaps](2025-gap-report.csv) and [2026 source gaps](2026-gap-report.csv) reproduce the frozen source review. Source rows overlap. Use only consolidated coverage for unique questions.

The encrypted return was recorded on December 15, 2026 at 05:19 UTC. All 30 panel file hashes matched the selection manifest. The validation question ledger, market controls and R254 counts were reconstructed and checked. Leader counts and Brier scores come from the sealed R255 aggregate. No model was refitted for this report.
