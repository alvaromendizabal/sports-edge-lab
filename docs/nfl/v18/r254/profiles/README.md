# Archived team profiles in 2025 validation

This separate test used seven groups of football statistics. At 15 minutes, adding the groups to a fixed Ridge reference raised spread accuracy from 138/285 to 146/285 and total accuracy from 144/285 to 153/285. Both finish behind the leading validation methods. These counts describe an exploratory reconstruction. No selection or 2026 results changed.

| 15 minutes before kickoff | Added alone, spread | Added alone, total | Removed from all, spread | Removed from all, total |
| --- | ---: | ---: | ---: | ---: |
| Coaching decisions and formations | +1 | +2 | −1 | −4 |
| First downs, touchdowns and field position | +7 | +6 | −2 | −4 |
| Passing | +2 | −4 | +8 | −1 |
| Penalties | +3 | +1 | −4 | −1 |
| Sacks, hits and runs for a loss | +4 | +5 | −1 | +1 |
| Rushing | +6 | +2 | +1 | −3 |
| Interceptions and fumbles lost | +3 | +5 | +4 | 0 |

Each cell is a change in correct predictions. Positive removal counts indicate that performance improved without the group. For example, removing passing improved the spread count from 146 to 154. The rates describe team tendencies in two old seasons. They cannot establish the strength of a current roster or distinguish staff changes. The pressure and coaching measures are proxies. These 16 arms were fixed after the primary study. They share 285 games. There is no independent replication.

## Method

The [full table](profile-ablation.csv) has all ten cutoffs, separate spread and total grades, counts of gained and lost calls and Brier scores. Only a by-deadline Kalshi pair with a supported schedule version qualified. Earlier unknown schedule revisions, missing pairs and equal outcomes were excluded. The two sides were scored using the actual threshold and a Gaussian approximation to integer scores conditional on a decisive outcome. No payout weight was applied.

The 2020 game rows have missing profiles. The 2021 rows use a 2020 file published May 18, 2021. The 2022–25 rows use a 2021 file published August 2, 2022. Both were available earlier than five days before each game using them. Archived release times establish a conservative reconstruction. The team rate differences and averages add 80 columns to the 148 preexisting inputs. Each specification fit a median imputer, standardization and a two-output Ridge with penalty 250 on earlier seasons. The 2022, 2023 and 2024 predictions estimate residual spread and total dispersion. Training through 2024 generated 2025 forecasts. There were 64 fitted pipelines. This test used no 2026 outcomes.

Derived from the [2020](https://github.com/nflverse/nflverse-pbp/tree/9fb44f6bfea88b346c3ccbc4006e314e2afd0200) and [2021](https://github.com/nflverse/nflverse-pbp/tree/285363e27120ddd4954b0c83fa76567d20d8b3c5) play-by-play archives by nflverse and nflfastR contributors under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Janus grouped the plays by team and derived seasonal rates, comparisons and predictions.
