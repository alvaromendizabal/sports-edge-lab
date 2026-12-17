# NFL Week 15 projections

**December 16, 2026 · Kalshi** · [Open the game desk](https://nfl.janusforecast.com/) · [Season results](../../results/)

Kalshi quotes were observed at 10:51 PM Pacific. The models calculated the replay lineup previews at 10:55 PM Pacific. Lines can change. These previews are unsigned and have **zero verified forward grades**.

**What changed since the [9:46 PM snapshot](https://github.com/alvaromendizabal/sports-edge-lab/pull/1073)**

All 48 picks at the next open deadlines stayed the same. Two later majorities changed. The 30-minute Cincinnati–Carolina spread preview changed from CAR +3.5 to CIN −3.5 (3 of 5). The 10-minute Miami–Green Bay total preview changed from Over 42.5 to Under 42.5 (4 of 5).

## All 16 games

Each cell shows the majority pick and how many of five models agreed. The table uses the next open deadline at the time of the snapshot, two hours before kickoff for San Francisco at the Chargers and two days before kickoff for the other games. LA means the Rams and LAC means the Chargers.

| Game | Spread | Total | Winner |
| --- | --- | --- | --- |
| SF at LAC | LAC +10.5 (4/5) | Over 52.5 (5/5) | SF (5/5) |
| SEA at PHI | PHI +10.5 (4/5) | Over 39.5 (3/5) | SEA (5/5) |
| CHI at BUF | BUF -2.5 (4/5) | Over 55.5 (4/5) | BUF (5/5) |
| ATL at WAS | WAS -5.5 (4/5) | Under 41.5 (3/5) | WAS (5/5) |
| BAL at PIT | BAL +2.5 (5/5) | Over 39.5 (5/5) | PIT (5/5) |
| CIN at CAR | CIN -3.5 (5/5) | Over 54.5 (5/5) | CIN (5/5) |
| CLE at NYG | NYG -2.5 (3/5) | Over 40.5 (3/5) | NYG (5/5) |
| IND at TEN | TEN +1.5 (4/5) | Over 48.5 (4/5) | TEN (5/5) |
| JAX at HOU | HOU -2.5 (5/5) | Over 41.5 (3/5) | HOU (5/5) |
| MIA at GB | GB -13.5 (4/5) | Over 42.5 (3/5) | GB (5/5) |
| NO at TB | TB -6.5 (4/5) | Over 42.5 (4/5) | TB (5/5) |
| NYJ at ARI | NYJ -4.5 (3/5) | Over 43.5 (3/5) | NYJ (5/5) |
| DAL at LA | LA -3.5 (3/5) | Over 51.5 (5/5) | LA (5/5) |
| DEN at LV | LV +6.5 (5/5) | Over 45.5 (4/5) | DEN (5/5) |
| DET at MIN | MIN -4.5 (4/5) | Over 44.5 (4/5) | MIN (5/5) |
| NE at KC | NE +10.5 (3/5) | Under 37.5 (3/5) | KC (5/5) |

## How to read the picks

For each market and deadline, the comparison starts with 100 models selected on 2025 Kalshi results. The table shows the five highest 2026 replay ranks that could use the available weekly inputs. The details retain their original ranks. Some team tendencies come from 2021 and some lagged team inputs extend only through November 24 UTC. Current injury and weather reports were unavailable. Historical ranking uses known outcomes. The files also show the separate majority selected on 2025 alone.

**San Francisco at the Chargers** · The two lineups disagree on the spread. The replay lineup favors **LAC +10.5** (4/5). The validation lineup favors **SF -10.5** (4/5).

All five replay selections favor **Over 52.5**. All five are variants of Gaussian naive Bayes. Their replay ranks are 20 / 28 / 32 / 33 / 40. This lineup got 112 of 208 earlier totals right, compared with 113 for the market. Even on its 170 unanimous calls it got 95 right (55.9%), compared with 92 for the market. These are historical results on games used in ranking. Agreement does not measure the chance of winning.

## Files

- [NFL-Week15-Projections.csv](NFL-Week15-Projections.csv) gives one row per game with the rank and eligibility counts.
- [NFL-Week15-Kalshi-Details.csv](NFL-Week15-Kalshi-Details.csv) covers 426 open game, market and deadline combinations. Each row shows the five individual picks, the model families and the comparison votes. Six elapsed deadlines stay out of this refresh. For winners, “No” means the named team’s contract settles against that team if its opponent wins. Ties split the payout.
- [NFL-Week15-Majority-History.csv](NFL-Week15-Majority-History.csv) compares both five-model majorities with the market on the same 208 finals. It separates late prices and reports the graded denominator. The same games recur across deadlines, so adding the rows would overstate the sample.
- [SHA256SUMS](SHA256SUMS) lists the public file checksums.
