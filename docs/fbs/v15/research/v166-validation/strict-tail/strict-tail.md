# Separate-team total tails on FBS contracts

The NBA adaptation of NCAA men’s scoring tails shrinks each team’s last eight game totals toward the league rate at the selected threshold, then averages the two probabilities. The FBS test reset team and league histories each season and followed the donor’s 48-hour maturity assumption. A game entered history after both its official scheduled kickoff plus 48 hours and its latest score-verified native settlement. The primary rule used five prior league games per team. The two- and ten-game alternatives were registered before scoring.

| Exact T−15 total cohort | With 2 prior games | Primary, 5 | With 10 | Fixed FBS | Matched Kalshi | Direct calls, primary | Primary / Kalshi on direct calls |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025 certified, 215 contracts | 94 | 97 | 103 | 111 | 120 | 208 | 92 / 115 |
| 2025 best observed, 356 | 175 | 183 | 183 | 186 | 199 | 341 | 173 / 189 |
| 2026 certified, 606 | 279 | 287 | 281 | 284 | 300 | 511 | 244 / 257 |
| 2026 best observed, 892 | 427 | 434 | 431 | 422 | 444 | 741 | 356 / 366 |

The primary method finished 2026 at 47.36% on certified totals and 48.65% on observed totals. It beat the fixed FBS total by three and 12 calls respectively. Kalshi led the primary method by 13 and ten. Applying the common Kalshi fallback on 95 certified and 151 observed rows preserved the full denominator. On certified totals, the primary method alone was correct 114 times and Kalshi alone was correct 127 times.

All 6,207 forced decisions were checked by rebuilding the time-eligible team histories and calculating the weighted probability using integer fractions. The study performed zero base fits and has zero originally issued forward grades. Retain it as a completed receiving test. The primary method and both sensitivities trailed Kalshi in all four annual cohorts.

[Exact FBS registration](FBS_STRICT_TAIL_REGISTRATION.json) · [Donor registration](NBA_REGISTRATION.json) · [Twelve annual scorecards and four source hashes](strict-tail-results.json)
