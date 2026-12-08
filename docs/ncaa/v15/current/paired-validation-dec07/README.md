# NCAA matched validation through December 7, 2026

The men’s season ledger contains 2,014 finals and the women’s ledger contains 1,963. Adding 19 historical provider observations brings the combined comparison to **9,054 matched rows** in 16 overlapping populations, with **22,762 named missing game–market–evidence records**. Every complete registered comparison in the table uses identical fixtures, contracts, cutoffs, outcomes and Kalshi sides within its population.

The winner leaders exceed 70% on both matched sets. Women’s best-observed totals come closest among the spread and total leaders at 259/377, five additional correct calls short of 70% on those games. Each leader was identified using 2026–27 validation outcomes. Independent two-prior-season evidence has yet to establish a champion.

| Division | Market | Evidence | Graded targets / finals | Leader correct / matched | Kalshi correct / matched | Accuracy (95% Wilson) | Model only / Kalshi only | More for 70% |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Men | Winner | Verified | 1,548/2,014 | 591/818 | 586/818 | 72.2% (69.1–75.2%) | 8 / 3 | 0 |
| Men | Spread | Certified | 198/2,014 | 113/198 | 100/198 | 57.1% (50.1–63.8%) | 23 / 10 | 26 |
| Men | Spread | Best observed | 1,189/2,014 | 693/1,189 | 671/1,189 | 58.3% (55.5–61.1%) | 68 / 46 | 140 |
| Men | Total | Certified | 189/2,014 | 108/189 | 99/189 | 57.1% (50.0–64.0%) | 50 / 41 | 25 |
| Men | Total | Best observed | 1,206/2,014 | 688/1,206 | 680/1,206 | 57.0% (54.2–59.8%) | 8 / 0 | 157 |
| Women | Winner | Verified | 1,559/1,963 | 160/196 | 156/196 | 81.6% (75.6–86.4%) | 4 / 0 | 0 |
| Women | Spread | Certified | 102/1,963 | 61/102 | 55/102 | 59.8% (50.1–68.8%) | 12 / 6 | 11 |
| Women | Spread | Best observed | 374/1,963 | 251/374 | 248/374 | 67.1% (62.2–71.7%) | 8 / 5 | 11 |
| Women | Total | Certified | 71/1,963 | 44/71 | 40/71 | 62.0% (50.3–72.4%) | 4 / 0 | 6 |
| Women | Total | Best observed | 377/1,963 | 259/377 | 254/377 | 68.7% (63.9–73.2%) | 12 / 7 | 5 |
| Men | Winner | Provider | 1,255/2,014 | 932/1,251 | 924/1,251 | 74.5% (72.0–76.8%) | 10 / 2 | 0 |
| Men | Spread | Provider | 1,137/2,014 | 632/1,128 | 620/1,128 | 56.0% (53.1–58.9%) | 36 / 24 | 158 |
| Men | Total | Provider | 1,385/2,014 | 722/1,359 | 710/1,359 | 53.1% (50.5–55.8%) | 61 / 49 | 230 |
| Women | Winner | Provider | 180/1,963 | 157/180 | 154/180 | 87.2% (81.6–91.3%) | 3 / 0 | 0 |
| Women | Spread | Provider | 158/1,963 | 93/153 | 90/153 | 60.8% (52.9–68.2%) | 5 / 2 | 15 |
| Women | Total | Provider | 292/1,963 | 154/263 | 147/263 | 58.6% (52.5–64.3%) | 11 / 4 | 31 |

Certified selections include proof that the contract maximized the lower executable payout across the eligible market at the scheduled T−15 cutoff. Best-observed rows include the certified subset and other pairs verified at that cutoff. Provider observations use the latest eligible snapshot at or before T−15. Earlier observations retain their original provider clocks. Each comparison uses the shorter-payout Kalshi control on the same contract. Multiple evidence classes can contain the same game.

The comparison inventory includes **15,576 full-population evaluation records**, of which 13,122 are signed forecast archive scorecards. Source families may share predictions. The full tie list retains their separate evaluation identities. Twenty-eight additional native/provider policy records had direct decisions on only part of their matched population and remain available in their respective source studies.

[16 matched populations, model source, direct and fallback counts](leaders.csv) · [10 native scorecards](native-scorecards.csv) · [All empirical ties](../best-observed.json) · [All complete comparisons](complete-comparisons.csv.gz) · [Every matched contract](cohorts.csv.gz) · [Every missing game and input](missing-games.csv.gz)

Run `python verify_scorecards.py` from this directory to verify cohort accounting, matching controls, candidate maxima, policy ties, direct and fallback counts, and the shortfall to 70%. [Verification receipt](comparison-receipt.json)
