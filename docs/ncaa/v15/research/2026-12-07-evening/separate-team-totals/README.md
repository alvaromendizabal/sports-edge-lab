# NCAA separate-team totals receiver

The primary NFL transfer used a shrinkage strength of 5. On men’s certified totals it recorded three more correct picks than the shorter-payout control. It recorded 16 fewer on men’s best-observed totals, three fewer on women’s certified totals and ten fewer on women’s best-observed totals. None of the twelve comparisons reached 70%. Each division used its own earlier NCAA games.

| Division | Population | Strength | Correct / graded | Control correct | Model-only / control-only wins | Direct / fallback | Brier on direct probabilities | More correct for 70% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Certified | 5 | 102/189 | 99 | 35 / 32 | 137 / 52 | 0.2534 | 31 |
| Men | Certified | 2 | 94/189 | 99 | 32 / 37 | 137 / 52 | 0.2586 | 39 |
| Men | Certified | 10 | 106/189 | 99 | 37 / 30 | 137 / 52 | 0.2528 | 27 |
| Men | Best observed | 5 | 664/1206 | 680 | 151 / 167 | 740 / 466 | 0.2626 | 181 |
| Men | Best observed | 2 | 659/1206 | 680 | 147 / 168 | 740 / 466 | 0.2628 | 186 |
| Men | Best observed | 10 | 666/1206 | 680 | 146 / 160 | 740 / 466 | 0.2651 | 179 |
| Women | Certified | 5 | 37/71 | 40 | 2 / 5 | 17 / 54 | 0.3186 | 13 |
| Women | Certified | 2 | 37/71 | 40 | 2 / 5 | 17 / 54 | 0.3240 | 13 |
| Women | Certified | 10 | 38/71 | 40 | 3 / 5 | 17 / 54 | 0.3196 | 12 |
| Women | Best observed | 5 | 244/377 | 254 | 5 / 15 | 81 / 296 | 0.2644 | 20 |
| Women | Best observed | 2 | 244/377 | 254 | 4 / 14 | 81 / 296 | 0.2638 | 20 |
| Women | Best observed | 10 | 244/377 | 254 | 6 / 16 | 81 / 296 | 0.2661 | 20 |

Every held week froze at Monday midnight Pacific. An earlier result entered the training history only after its verified score receipt, the latest confirmed native settlement for its graded total contract, and 48 hours after the scheduled tip. The history contains 1,206 men’s and 377 women’s scored games with verified dates and signed team identities. A game can first affect a held week after its own maturity timestamp. A shared observed-history pool within each division supports both held populations. Certified games also occur in the best-observed population.

At each selected strike, the rule calculates the fraction of the division’s mature games that finished over the strike. It shrinks each team’s rate over its eight most recent eligible games toward the division rate, then averages the two team probabilities. A probability above one half picks Over. An exact tie picks the native NO side. The rule requires 24 earlier division games and at least one earlier game for each team. All remaining targets use the same contract’s shorter-payout control. Brier scores use the direct probabilities.

These are retrospective evaluations of frozen exact T−15 contracts. Strength 5 was primary, and strengths 2 and 10 were fixed ahead of this replay. The shared owner’s historical selection remains unchanged.

[Registration](../late-receiver-registration.json) · [All scorecards and 95% Wilson intervals](scorecards.csv) · [Every decision, weekly cutoff and probability](decisions.csv.gz) · [Score and settlement clocks](training-clocks.csv.gz) · [Verified input fingerprints](sources.json) · [Replay code](replay.py)
