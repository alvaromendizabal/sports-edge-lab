# NBA V18 · Theil–Sen solver check

**None of the recovered configurations beat the original leader on the same 2025–26 Kalshi questions.** Five comparisons tied the two-day spread leader on just four games. The other 562 comparisons scored lower. Existing picks, model ranks and grades remain unchanged.

The original search excluded 12 Theil–Sen configurations after 16 fits failed to converge. A separate check raised the spatial median iteration limit from 3,000 to 30,000. Of 48 fits, 45 converged. Nine configurations completed all three expanding training folds and the final fit. Three remained excluded. The higher limit changes the experiment, so the original exclusions stand.

| Five minutes before tipoff | Best retry | Original leader | Market | Ungraded out of 1,322 |
|---|---:|---:|---:|---:|
| Spread | 629/1,230 (51.14%) | 653/1,230 | 620/1,230 | 92 |
| Total | 642/1,241 (51.73%) | 677/1,241 | 659/1,241 | 81 |

## How to read the results

The check used seasons starting in 2020 through 2024 for training. Only 2025–26 validation outcomes entered grading. Each comparison reused the original game IDs, signed lines, payout pairs, settlement rules and tie decisions. The market control takes the side with the shorter quoted return, using the registered tie rule for equal payouts.

Each of the nine recovered configurations faced nine priced cutoffs per market. No five-day spread or total was eligible. The 567 comparisons include three decision rules on spreads and four on totals. The score distribution alone is labeled `law`. The equal blend with normalized two-sided market prices is `pair`. The blend incorporating earlier comparable price movement is `move`. The opposite of the score-based probability is `reverse` and applies only to totals.

The best retry in each row is the highest correct count after reviewing all the retry results for that market and cutoff. It describes the search on these games. Repeated cutoffs and rules share games, so the comparisons cannot be counted as independent trials. Wilson intervals describe single proportions without correcting for selection. This check adds zero independently issued grades.

- [All 12 solver outcomes](procedures.csv) lists the remaining failed origin for each excluded configuration.
- [All 20 cutoff panels](panels.csv) shows coverage and the best retry beside the original leader and market.
- [All 567 matched comparisons](matched-results.csv) gives correct and graded counts, Wilson bounds, Brier score, log loss and head-to-head outcomes. Accuracy and interval bounds are fractions. Differences are counts of correct calls.
