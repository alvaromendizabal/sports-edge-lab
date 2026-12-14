# NFL · What was available before kickoff?

**The scores agree for all 207 finals. The weekly model inputs still have gaps.** At one hour before kickoff, 192 games had timestamps for all nine nonmarket groups. Only 179 also passed the weekly market checks. That leaves 15 games with missing or late nonmarket information and another 13 missing the market requirement. A fresh quote lets us evaluate an available forecast at a new price. It cannot supply missing team information.

## Current season through 207 finals

We checked both scores and kickoff times against the spread and total comparison rows, then checked every game at ten deadlines. These counts measure input readiness. The quote archive and each model's voting rules have separate requirements.

| Time before kickoff | Nine nonmarket groups ready | All ten groups ready | Missing at least one group |
| --- | ---: | ---: | ---: |
| 5 days | 28 | 15 | 192 |
| 2 days | 187 | 174 | 33 |
| 1 day | 191 | 178 | 29 |
| 2 hours | 192 | 179 | 28 |
| 1 hour | 192 | 179 | 28 |
| 45 minutes | 192 | 179 | 28 |
| 30 minutes | 192 | 179 | 28 |
| 15 minutes | 192 | 179 | 28 |
| 10 minutes | 192 | 179 | 28 |
| 5 minutes | 192 | 179 | 28 |

The weekly source last updated on November 24, 2026 at 6:39 p.m. Pacific. Of the 44 games that started after that update, 28 involved a team that had played in the interim by the one-hour deadline. A kickoff establishes when a game began. It does not establish when game statistics became available.

We verified one current entry for each of 366 weekly features across 1,965 fixtures, including missing values. All 719,190 cells matched the preserved matrix. The compact Parquet copy also passed the local read and fit speed checks. The original remains available to the training reader.

A separate score summary was installed on December 14, 2026 at 10:06 a.m. Pacific. It covers wins, losses, ties, points scored, points allowed and margin for the season, last five games and last three games for all 32 teams. Of 207 outcomes, 14 had earlier observation timestamps. For the other 193 we used the time of the December 14 check. **None of the 207 games could have used this newly installed summary before kickoff.** We left historical picks, weekly locks and Circa unchanged.

[Audit all 2,070 game deadlines](r248-inputs.csv)

## Did more recent scores help on earlier seasons?

A separate simulation tested a simple model using only each team's scoring and record history. Holding its weights and game lines fixed, we compared standard weekly history with a version that withheld the preceding 14 days from the weekly clock. With all three windows, the standard version trailed by about 1.2 percentage points for both markets. These results give no basis for promoting this model or expecting 75% accuracy.

| Market | Season | Standard | Delayed | Only standard correct | Only delayed correct |
| --- | --- | ---: | ---: | ---: | ---: |
| Spread | 2024 | 128/250 | 130/250 | 22 | 24 |
| Spread | 2025 | 118/251 | 122/251 | 25 | 29 |
| Total | 2024 | 130/248 | 129/248 | 23 | 22 |
| Total | 2025 | 124/254 | 131/254 | 13 | 20 |

Each percentage below gives 2024 and 2025 equal weight. The first row is the primary comparison. The remaining rows show what happened when we removed one or two history windows.

| History windows | Spread standard | Spread delayed | Total standard | Total delayed |
| --- | ---: | ---: | ---: | ---: |
| Season, last five, last three | 49.11% | 50.30% | 50.62% | 51.80% |
| Season and last five | 49.11% | 49.50% | 50.41% | 51.40% |
| Season and last three | 49.11% | 49.50% | 49.21% | 51.80% |
| Last five and last three | 48.10% | 48.90% | 49.02% | 50.99% |
| Season only | 49.90% | 48.91% | 50.60% | 51.20% |
| Last five only | 47.90% | 48.10% | 49.82% | 52.00% |
| Last three only | 48.11% | 48.30% | 49.01% | 52.00% |

We fit ridge regression with a fixed penalty of 100 to predict the home margin and game total. We calculated per-game features for each team and used zeros before a team's first result. Training and standardization used 752 qualifying games from 2021–23 for 2024, then 1,006 from 2021–24 for 2025. Both versions used the same 254 games each year before removing pushes. A prediction exactly on the line counted as home or over.

Earlier scores qualified only when kickoff fell within the archived history limit and at least 48 hours before the weekly clock. This approximates availability because exact historical score publication receipts were missing. No 2026 outcome entered training or testing. These are retrospective results for a single model family. They do not measure the caucus, prove that stale data helps, or change published rankings.

[Annual tests and paired differences for all seven window combinations](r248-form.csv)
