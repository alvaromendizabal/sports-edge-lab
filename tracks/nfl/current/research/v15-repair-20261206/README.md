# NFL · December 6 research and picks update

**The 6:31 p.m. Pacific board covers all 27 games from December 6 through December 13 with a winner, named spread and named total.** The tables label earlier forecasts, by-cutoff evidence, late pregame issues and retrospective side reconstructions. The December 14 Monday game is included as a supplement.

All picks and T−15 deadlines (unavailable public artifact; original target: `upcoming.md`) · Forecast clocks and contracts (unavailable public artifact; original target: `weekly-picks.csv`) · All 272 fixtures by market (unavailable public artifact; original target: `season-fixtures.csv`) · Missing, pending or tied game-market rows (unavailable public artifact; original target: `missing-games.csv`)

## What the owner invocation completed

The 6:27 p.m. Pacific production invocation rebuilt 382 archived contract selections on 191 finals. Kalshi rate-limited its first source-recovery task. The other 30 inherited that backoff and the original workflow exited before the retry time. It had 53 reprices of previously issued score laws across overlapping target views, zero additional completed games, zero newly resolved target rows and zero new fits. The original return remains independently verifiable. Run and publication receipt (unavailable public artifact; original target: `production-run.md`)

## Held-out validation

The registered earlier-week policy scored **125/190 winners, 94/191 spreads and 105/191 totals** on the best observed pairs. Kalshi's matched shorter-payout choices scored **129/190, 99/191 and 101/191**. The registered team-effects challenger scored **128/190, 104/191 and 94/191** on those same games. Modeling team-specific pricing errors added five correct spread calls against the control and lost seven totals. One game was tied. Model design had previous exposure to 2026, and the policy and each fit only used prior settled weeks for the scores shown here.

A whole-menu best was proven on 177 spreads and 174 totals. Under this stricter standard the earlier-week policy scored 86/177 and 92/174, the team-effects challenger 95/177 and 84/174, and Kalshi 91/177 and 89/174. Each game retains one received target per market and evidence standard. These two evidence groups overlap.

Team-effects validation, uncertainty, gaps and fold evidence (unavailable public artifact; original target: `team-validation.md`) · Full earlier-week validation (unavailable public artifact; original target: `../v15-validation-20261206/validation.md`) · Direct previously issued forecasts (unavailable public artifact; original target: `../v15-validation-20261206/issued-forecast-validation.md`) · Prior-season evidence (unavailable public artifact; original target: `../v15-validation-20261206/historical.md`)

## Newly fitted challengers

A bounded comparison fitted 99 earlier-week models across winners, spreads and totals. For each market, three predeclared settings were trained with fold-specific scaling. Settings for a held week were chosen only on still-earlier validation weeks. In weeks 5–13 the selected challengers scored 83/126 winners versus 88/126 for Kalshi, 65/127 observed spreads versus 64/127, and 68/127 totals versus 69/127. These denominators exclude the four-week warmup. The full registration contains 1,188 fold evaluations on the 191-final basis. Identical training windows reduce these to 918 distinct model fits before considering previously saved checkpoints. New-model validation and uncertainty (unavailable public artifact; original target: `frontier-validation.md`) · All compared settings (unavailable public artifact; original target: `frontier-trials.csv`)

## Independent 2025 validation

The repaired historical source adapter verified two complete three-market fixtures, Dallas at Washington and Detroit at Minnesota, plus the Rams–Carolina wild-card winner. A model fitted only through 2024 scored **3/3 winners, 2/2 spreads and 0/2 totals**. The shorter-payout control scored **2/3, 2/2 and 1/2**. Both spread and total strikes were proven market-wide. The seven grades cover three of 285 fixtures. The official season census contains 272 regular-season and 13 postseason games. The named series supplied no matched games in 2024. Historical matched results, denominators and intervals (unavailable public artifact; original target: `historical-backfill.json`) · Registered prior-season fixture/market queue (unavailable public artifact; original target: `historical-backfill.csv`)
