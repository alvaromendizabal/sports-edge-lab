# Can team-specific pricing errors improve NFL picks?

This registered challenger corrects the exchange's normalized YES probability using how much the same teams exceeded or fell short of their market probabilities in earlier weeks. A ridge penalty of 12 shrinks sparse team estimates towards zero. For winners and spreads, the two teams contribute opposing effects. For totals, both teams contribute in the same direction. All three predictions use the exact same native contracts as the shorter-payout control.

The bounded comparison evaluated one fixed setting, three markets and nine held weeks. Teams with insufficient history and the first four weeks use the registered market fallback. The 2026 season had been examined during earlier project work, so the result is a retrospective chronological validation. The penalty of 36 remains a registered sensitivity for the owner execution. These results use the 191-final ledger.

| Market | Team-effects policy | Matched Kalshi | Correct decisions gained | More correct for 70% |
| --- | ---: | ---: | ---: | ---: |
| Winner | 128/190 (67.37%) | 129/190 | −1 | 5 |
| Spread · best observed | 104/191 (54.45%) | 99/191 | +5 | 30 |
| Spread · market-wide proven | 95/177 (53.67%) | 91/177 | +4 | 29 |
| Total · best observed | 94/191 (49.21%) | 101/191 | −7 | 40 |
| Total · market-wide proven | 84/174 (48.28%) | 89/174 | −5 | 38 |

Each fold used only native settlements earlier than its held week's first cutoff. Flipping the held and subsequent weeks' outcomes left all nine checked fit fingerprints through the altered week identical. All 27 fitted states were reused on a repeat. The saved score table contains matched disagreement counts, 95% Wilson intervals, Brier scores, direct/fallback and warmup splits.

[Validation score table](team-validation.csv) · [Fold cutoffs, settlement times and fit receipts](team-folds.csv) · [Checks](team-audit.json)
