# NFL · R245 input coverage

The published Kalshi replays remain 124/194 spreads at one hour and 130/198 totals at five minutes. The table below counts games with eligible inputs in the frozen weekly model archive. It includes future regular-season fixtures, so these counts describe availability only. A valid forecast still needs an eligible quote, matching terms, a calculation by its deadline and a verified issue.

The latest spread and total validation leaders both need the weekly market data. Of the 272 regular-season games in the 2026 matrix, both leaders have their required inputs for 179 by kickoff. An additional 54 support all nine nonmarket groups. Another 15 have only the prior and lag groups available. The remaining 24 lack a usable scheduled kickoff in the frozen source. Those counts describe this snapshot. Later schedule revisions retain their own history.

## Required groups available by deadline · 2026

| Cutoff | All groups | All nine nonmarket groups | Prior and lag only |
| --- | ---: | ---: | ---: |
| T−5d | 15 | 69 | 248 |
| T−2d | 174 | 228 | 248 |
| T−1d | 178 | 232 | 248 |
| T−2h | 179 | 233 | 248 |
| T−1h | 179 | 233 | 248 |
| T−45m | 179 | 233 | 248 |
| T−30m | 179 | 233 | 248 |
| T−15m | 179 | 233 | 248 |
| T−10m | 179 | 233 | 248 |
| T−5m | 179 | 233 | 248 |

Fourteen of 15 Week 14 fixtures, including Pittsburgh at Jacksonville, have all nine nonmarket groups but lack the weekly market inputs. The Kansas City at Cincinnati schedule revision leaves only prior and lag inputs. The Pittsburgh at Jacksonville snapshot has a November 25 clock, but the availability flags are unset and both weekly levels are missing. A new quote can reprice a compatible score forecast. It cannot recover those missing model inputs. Any model using a different set of groups needs its own validation and separate identity.

## Validation coverage

Both the 2024 and 2025 archives contain 285 games. Each has 254 with full weekly inputs. The 31 excluded in each season comprise 18 regular-season games and 13 postseason games with only prior and lag inputs. Among the 254, pushes excluded four spreads and six totals in 2024, then three spreads and no totals in 2025. The resulting weekly validation counts were 250 and 251 spreads, plus 248 and 254 totals. These rates describe the eligible weekly games and do not establish postseason performance.

The five-day deadline is particularly sparse. Only one of the 254 weekly rows had all required inputs at five days in 2024 and none in 2025. The full-season weekly rates cannot be used as five-day accuracy.

[All three seasons and ten cutoffs](r245-input-clocks.csv). The `all_rows` view uses each season’s complete source population. The `design` view uses the frozen annual comparison population before push exclusions. The spread and total columns count the corresponding validation leaders’ required inputs. The other columns measure separate sets of requirements. These counts overlap and must not be added.
