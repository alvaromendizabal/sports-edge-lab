# Week 15 · Experimental score preview

Calculated December 15, 2026 at 5:22 p.m. Pacific. These are unsigned football projections, separate from frozen season selections, weekly locks and Circa. They have no independent grades.

The ridge model estimates both scores from home field, rest, recent scoring, points allowed, margins and their variability. Its parameters use 1,408 games from seasons starting 2020–24. Earlier-season fits predicted 2022, 2023 and 2024 in turn. The uncertainty estimates use those 854 out-of-fold pairs of score errors. Current team form includes the 208 confirmed 2026 finals through Pittsburgh at Jacksonville. Earlier settled scores supply inputs only. No 2025 or 2026 outcome chose a model, deadline, calibration or weight.

Historical scores are reconstructed from the archived game records, using a 24-hour delay after kickoff. Exact historical publication times were unavailable. Live team form uses the already verified final snapshots. This simple benchmark excludes current injury, projected weather and play-by-play adjustments. The saved quotes are comparison points and may have moved.

## Saved Kalshi comparisons

Each percentage estimates the share of decisive outcomes on the indicated side using historical score errors. A named No side keeps the exact Kalshi predicate. Winner ties and sportsbook pushes do not count as correct. The estimates have no independent calibration guarantee. Use the original observation clock in [the deadline ledger](week15-rolling.csv).

| Matchup | Away points | Home points | Total | Winner | Spread | Total side |
|---|---:|---:|---:|---|---|---|
| SF at LAC | 28.5 | 18.7 | 47.2 | No LAC (78.4%) | LAC +10.5 (54.3%) | Under 49.5 (60.8%) |
| SEA at PHI | 26.4 | 18.2 | 44.6 | No PHI (74.5%) | PHI +10.5 (61.5%) | Over 39.5 (62.8%) |
| CHI at BUF | 23.9 | 26.7 | 50.6 | BUF (63.4%) | BUF -2.5 (52.9%) | Under 55.5 (68.3%) |
| ATL at WAS | 20.6 | 23.3 | 43.9 | No ATL (63.7%) | ATL +5.5 (58.0%) | Over 41.5 (53.2%) |
| BAL at PIT | 20.4 | 23.3 | 43.6 | PIT (64.1%) | PIT -2.5 (53.4%) | Over 38.5 (62.4%) |
| CIN at CAR | 26.0 | 24.8 | 50.8 | No CAR (53.0%) | CAR +3.5 (61.5%) | Under 54.5 (64.8%) |
| CLE at NYG | 22.1 | 22.9 | 45.0 | No CLE (55.6%) | CLE +2.5 (55.0%) | Over 40.5 (61.1%) |
| IND at TEN | 24.3 | 21.2 | 45.4 | IND (59.4%) | IND +1.5 (65.3%) | Under 48.5 (62.8%) |
| JAX at HOU | 24.0 | 22.1 | 46.1 | No HOU (55.4%) | JAX +3.5 (67.4%) | Over 41.5 (61.6%) |
| MIA at GB | 17.0 | 26.3 | 43.3 | GB (81.6%) | MIA +13.5 (62.5%) | Under 42.5 (51.8%) |
| NO at TB | 19.9 | 25.5 | 45.4 | No NO (71.9%) | NO +6.5 (51.8%) | Over 42.5 (54.9%) |
| NYJ at ARI | 21.1 | 21.3 | 42.4 | ARI (53.2%) | ARI +3.5 (66.6%) | Under 43.5 (58.1%) |
| DAL at LA | 23.1 | 27.2 | 50.3 | No DAL (67.6%) | LA -3.5 (54.9%) | Under 51.5 (58.2%) |
| DEN at LV | 26.2 | 20.5 | 46.7 | DEN (68.2%) | LV +6.5 (55.5%) | Over 44.5 (52.5%) |
| DET at MIN | 24.1 | 21.4 | 45.5 | DET (57.7%) | DET +4.5 (72.2%) | Under 44.5 (50.7%) |
| NE at KC | 20.4 | 22.8 | 43.2 | KC (61.9%) | NE +10.5 (73.7%) | Over 38.5 (61.5%) |

Scores and totals are independently rounded. One projection per matchup is reused across deadlines still open at calculation time. Of 1,920 rows, 192 deadlines had passed. Another 432 Polymarket US rows lacked verified native terms. The remaining 1,296 rows use 144 separate comparisons across Kalshi, DraftKings and FanDuel. None is an official issue, and no earlier decision was backdated.

## One-day validation check

The fixed model lagged the benchmark in seven of nine market and venue combinations and beat the market on Kalshi and FanDuel totals. It therefore has no automatic right to displace an elected model. See [all validation comparisons](week15-validation.csv).

| Venue | Winner, model vs market | Spread, model vs market | Total, model vs market |
|---|---|---|---|
| Kalshi | 169/280 vs 184/280 | 145/284 vs 171/284 | 136/284 vs 132/284 |
| DraftKings | 170/281 vs 180/281 | 136/280 vs 148/280 | 139/282 vs 141/282 |
| FanDuel | 154/249 vs 166/249 | 115/248 vs 123/248 | 124/249 vs 120/249 |
