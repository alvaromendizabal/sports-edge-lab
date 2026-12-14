## Earlier-week family vote

[Download the 60 comparisons](adaptive-panels.csv)

We tested whether updating the influence of each model family could improve the published forecasts. **The existing leader stayed ahead in all 60 comparisons** on the same lines and games. The new vote improved on the frozen weighted vote in 50 comparisons, tied it in six and trailed it in four. The comparisons reuse the same games across venues and deadlines. They do not represent independent trials.

We excluded models that required a missing, incomplete or late weekly market input. This changed the available ballots on 138 on-time rows across spreads and totals. We applied the same rule to every voting method before comparing them. Archived picks remain unchanged.

Each week we reset the weights using eligible earlier weeks. The starting weights came from the 2024 and 2025 validation records. A ridge regression adjusted them using the direction of each family's majority vote. Families with similar predictions competed for influence. An unreliable family could receive a negative coefficient. Tied or absent family votes contributed zero. The model used an intercept of zero and a penalty of 64 on squared departures from the starting weights.

We froze the coefficients at five days before the week's earliest recorded kickoff. An earlier week entered the fit only after seven days had elapsed since its last kickoff. The original publication time of each final was unavailable, so this delay approximates when results would have been known. The entire study is exploratory. The 2026 results were already available when we designed it, and the fixed leader was chosen in a season replay. There are no new independent grades.

| Market | Comparisons | Matched games per comparison | Matched rows | Rows after a weight update | Late rows excluded | Rows without a family decision |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Spread | 30 | 15–183 | 4,849 | 3,602 | 321 | 898 |
| Total | 30 | 182–197 | 5,840 | 4,402 | 321 | 0 |

Each comparison covers one source, market and deadline. We included Kalshi, DraftKings and FanDuel at ten cutoffs. The Polymarket history was unavailable. Each game counted at most once in a comparison. Across the 206 finals, 112 spread rows and 19 total rows lacked a gradable target at the specified source and cutoff. All three five-day spread comparisons used the starting weights throughout because no eligible earlier votes cleared the delay.

### Reading the download

- `matched`, `correct`, `leader` and `control` refer to the same eligible rows with a family forecast, the frozen first-ranked model and the market control. `model_only` and `leader_only` count the games each got right when the other was wrong.
- The `common_` fields further require popular, equal-family and validation-weighted votes. Fields such as `weighted_adaptive` and `weighted_correct` compare the new and frozen votes, respectively, on `weighted_n` games.
- The other checks clipped negative weights, used an equal prior, delayed results by 14 days, shuffled only earlier labels, or reversed every decision. Missing and tied calls never count as correct.
- `week_p` measures how often a weekly sign reversal produced a difference at least as large in either direction as the observed difference from the leader. `holm_p` adjusts for testing 60 comparisons. These are descriptive checks because weeks share training history.
- A second numerical solver reproduced decisions for 840 weekly weight sets across 60 comparisons. Tests changed same-week, future and delayed results and verified that none changed that week's fitted weights. Weekly locks, contest selections and posted ranks were preserved.
