# Selected spread evidence

[Season scorecard](README.md) · [Men’s full leaderboard](ncaam/saved_leaderboard.csv) · [Women’s full leaderboard](ncaaw/saved_leaderboard.csv)

## Verified contracts

Each comparison uses the same real contract for every model. The native one-minute closing YES ask and YES bid establish the purchase prices at the cutoff. Buying NO costs one dollar minus the YES bid. Gross payouts include stake and exclude fees. The observed timestamp preserves when that historical evidence was actually retrieved.

### Kansas at Missouri

Scheduled 2026-12-06T22:00:00Z. Cutoff 2026-12-06T21:45:00Z. Quote effective 2026-12-06T21:45:00Z, retrieved 2026-12-06T21:45:05.860160Z. Recovered native event menu contained 20 members across listing times. 1 qualified at the cutoff.

| Side | Team and handicap | Purchase ask, USD | Gross payout |
|---|---|---:|---:|
| YES | Kansas -5.5 | 0.5000 | 2 (2.00000×) |
| NO | Missouri +5.5 | 0.5100 | 100/51 (1.96078×) |

Raw native YES ask 0.5000 and YES bid 0.4900. Selected ranking tuple `(2/51, 2/51, KXNCAAMBSPREAD-26DEC06MIZZKU-KU6)`. Final score Kansas 97–64 Missouri. Native YES settled at 2026-12-07T00:13:24.065027Z. [Kalshi market](https://external-api.kalshi.com/trade-api/v2/markets/KXNCAAMBSPREAD-26DEC06MIZZKU-KU6)

### East Texas A&M at California

Scheduled 2026-11-20T03:00:00Z. Cutoff 2026-11-20T02:45:00Z. Quote effective 2026-11-20T02:45:00Z, retrieved 2026-12-05T02:01:41.873792Z. Recovered native event menu contained 14 members across listing times. 1 qualified at the cutoff.

| Side | Team and handicap | Purchase ask, USD | Gross payout |
|---|---|---:|---:|
| YES | California -14.5 | 0.4800 | 25/12 (2.08333×) |
| NO | East Texas A&M +14.5 | 0.5300 | 100/53 (1.88679×) |

Raw native YES ask 0.4800 and YES bid 0.4700. Selected ranking tuple `(6/53, 125/636, KXNCAAMBSPREAD-26NOV19ETAMCAL-CAL15)`. Final score East Texas A&M 54–86 California. Native YES settled at 2026-11-20T04:57:09.099885Z. [Kalshi market](https://external-api.kalshi.com/trade-api/v2/markets/KXNCAAMBSPREAD-26NOV19ETAMCAL-CAL15)

### Washington at BYU

Scheduled 2026-11-23T22:00:00Z. Cutoff 2026-11-23T21:45:00Z. Quote effective 2026-11-23T21:45:00Z, retrieved 2026-12-07T00:40:08.126297Z. Recovered native event menu contained 22 members across listing times. 1 qualified at the cutoff.

| Side | Team and handicap | Purchase ask, USD | Gross payout |
|---|---|---:|---:|
| YES | BYU -10.5 | 0.5100 | 100/51 (1.96078×) |
| NO | Washington +10.5 | 0.5000 | 2 (2.00000×) |

Raw native YES ask 0.5100 and YES bid 0.5000. Selected ranking tuple `(2/51, 2/51, KXNCAAMBSPREAD-26NOV23WASHBYU-BYU11)`. Final score Washington 77–83 BYU. Native NO settled at 2026-11-24T00:31:59.104732Z. [Kalshi market](https://external-api.kalshi.com/trade-api/v2/markets/KXNCAAMBSPREAD-26NOV23WASHBYU-BYU11)

## Current-season search

Models were compared on the entire settled selected population within each league. A missing prediction remains in the denominator for coverage. Stable policy identifiers, all attempted policies, direct/fallback/missing counts and 95% intervals appear in the CSVs.

| Policy family | Men’s current-season best | Women’s current-season best |
|---|---|---|
| Trained | 3/3, 95% interval 43.9–100.0%, 27 tied | Unavailable |
| Sport only | 3/3, 95% interval 43.9–100.0%, 27 tied | Unavailable |
| Sport plus market | Unavailable | Unavailable |
| Pure market | 0/3, 95% interval 0.0–56.1%, 1 tied | Unavailable |
| Hybrid | 2/3, 95% interval 20.8–93.9%, 1 tied | Unavailable |
| Unrestricted | 3/3, 95% interval 43.9–100.0%, 27 tied | Unavailable |

Men’s registered models and controls 1,029. Full coverage 1,025. Women’s zero-denominator comparisons are unavailable. The two independent historical validation seasons cannot support the frozen 50/50 ranking or its weighting sensitivity. A policy selected from the current season remains exploratory.

[Men’s original issues](ncaam/as_issued.json) · [Latest prospective cutoff test](ncaam/forward-vanderbilt-california.json)
