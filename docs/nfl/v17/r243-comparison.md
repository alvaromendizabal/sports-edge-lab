# R243 • NFL validation and matched replay

The original Kalshi first ranks scored **124/194 spreads at one hour** and **128/194 totals at five minutes**. The weekly locks, Circa, official leaderboard and independent grades are unchanged. All current-season comparisons here are replays. The archived first ranks were chosen with 2026 outcomes visible.

## Which earlier choices improved?

The earlier pool includes Q241 and Q242. The union adds R243. Each row represents the best family member across that pool on the common weekly questions. Accuracy is the mean of the two annual rates. The change is measured in percentage points.

| Market | Pool | Family | 2024 | 2025 | Mean | Change |
|---|---|---|---:|---:|---:|---:|
| Spread | Earlier | RandomForest | 154/250 | 139/251 | 58.4892% | — |
| Spread | Union | PyTorch | 150/250 | 148/251 | 59.4821% | +0.9928 |
| Total | Earlier | PyTorch | 140/248 | 157/254 | 59.1313% | — |
| Total | Union | RandomForest | 152/248 | 147/254 | 59.5822% | +0.4509 |
| Winner | Earlier | LightGBM | 187/254 | 171/253 | 70.6055% | — |
| Winner | Union | LightGBM | 183/254 | 178/253 | 71.2015% | +0.5960 |

The union searched 16,368 ordinary configurations per engine with four probability rules. Each setting used the same chronological 2022–2026 origins, with preceding seasons for estimation. Calibration used earlier out-of-fold forecasts. Equal-year accuracy, mean Brier loss and stable identity set the ranking. The first five distinct families in that order form the preview. The same validation years selected the leaders, so these maxima may overstate future performance. No 2026 outcome entered the ranking.

[All 24 family selections, prior records, controls and year-weight sensitivities](r243-validation.csv)

## Same games, same lines

The earlier and union columns show correct calls for the validation leaders. Direct counts apply to the union leader. The fixed market control fills the remaining rows. Earlier selected winner projections were unavailable for repricing, so the archived first rank remains the winner comparison.

| Kalshi | Cohort | Graded | First rank | Control | Earlier | Union | Direct |
|---|---|---:|---:|---:|---:|---:|---:|
| Spread T1H | Original | 194 | 124 | 106 | 98 | 98 | 179 |
| Spread T1H | Expanded strict | 194 | 124 | 106 | 98 | 98 | 179 |
| Spread T1H | Expanded inclusive | 207 | 129 | 111 | 103 | 103 | 179 |
| Total T5M | Original | 194 | 128 | 96 | 92 | 85 | 179 |
| Total T5M | Expanded strict | 198 | 130 | 98 | 94 | 87 | 179 |
| Total T5M | Expanded inclusive | 207 | 135 | 104 | 100 | 93 | 179 |
| Winner T5M | Original | 193 | 137 | 131 | — | 128 | 178 |
| Winner T5M | Expanded strict | 197 | 140 | 134 | — | 131 | 178 |
| Winner T5M | Expanded inclusive | 206 | 146 | 139 | — | 136 | 178 |

Each row in the next table compares validation leaders at three venues and ten cutoffs. The first three counts compare union with earlier. The last counts panels where union surpassed the archived first rank. Each row covers 30 comparisons and reuses many games.

| Market | Track | Higher | Tied | Lower | Above first rank |
|---|---|---:|---:|---:|---:|
| Spread | causal | 24 | 3 | 3 | 0 |
| Spread | strict | 24 | 3 | 3 | 0 |
| Spread | inclusive | 24 | 3 | 3 | 0 |
| Total | causal | 3 | 5 | 22 | 0 |
| Total | strict | 3 | 5 | 22 | 0 |
| Total | inclusive | 3 | 5 | 22 | 0 |

The original 194 finals supply the causal and closest panels. Causal uses the last eligible observation by deadline. Closest takes the nearer pregame observation and prefers an earlier quote on a tie. The strict and inclusive panels extend the causal roster across 207 finals. Strict adds a Week 14 game only if both the archived quote and first-rank calculation met the cutoff. Inclusive also accepts later pregame evidence. These are distinct timing rules. The new methods were calculated after the games. Signed credit remains zero.

[All matched results](r243-paired.csv) · [Direct probability calibration](r243-calibration.csv.gz) · [Full archive coverage](r243-coverage.csv)

## Pittsburgh at Jacksonville

The table counts direct calls among the first five validation families. Each missing or late input forces the fixed control for that family. These are unsigned previews on the latest quoted lines. They did not replace earlier deadlines. The model inputs and observations have separate clocks.

| Market | Venue | Direct calls | Fallbacks | Control |
|---|---|---|---:|---|
| Spread | Kalshi | — | 5 | PIT +6.5 |
| Spread | DraftKings | — | 5 | JAX -6 |
| Spread | FanDuel | — | 5 | PIT +6.5 |
| Total | Kalshi | — | 5 | Over 37.5 |
| Total | DraftKings | — | 5 | Under 37.5 |
| Total | FanDuel | — | 5 | Under 37.5 |
| Winner | Kalshi | — | 5 | JAX |
| Winner | DraftKings | — | 5 | JAX |
| Winner | FanDuel | — | 5 | JAX |

[All ten cutoff labels, model identities, clocks and gaps](r243-preview.csv) · [Pittsburgh and Jacksonville game histories](r243-team-history.csv.gz)

An early preview may still change. A recent observation after a cutoff cannot count as an on-time issue. No verified Polymarket US settlement supported a matched panel. The historical ledger retains both native and opposing-team YES winner panels separately. The preview shows the native Kalshi question. Each team's 12 graded-or-missing past games were checked against the selected identity. Neither club played among the 13 added finals, so the expanded histories match the original by-deadline histories.

## Evidence limits

The 400 panels compare eight family representatives, an equal vote and a validation-weighted vote with fixed first rank and market control on the identical question. The two votes use one selected representative per family. The separate caucus uses larger delegations. Missing representatives abstain. A tied or empty vote uses the market control. Voting share is not a forecast probability.

The audit counted 767,080 calls, including 617,453 direct and 149,627 fallback calls. Games, venues and cutoffs repeat. All first-rank paired tests use exact discordant counts. We report Wilson limits, 2,000 week-block resamples of changes in percentage points and 2,000 within-week label permutations with the selected identities fixed. Holm correction spans all 4,000 tests. The number of positive differences remaining below 0.05 after adjustment was 0. The paired tests against prior models are exploratory. Probability losses and reliability bins include direct individual projections only. The archived results do not establish future accuracy.

Registration SHA-256 is `2e8488c9701ece78c39cacb74154d4ee0fba62d4e72e85d8fdac576a4fb869e1`.
