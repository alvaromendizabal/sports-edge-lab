# NBA V15 · December 8, 2026

**[Open the NBA season dashboard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/)** · [Browse by week](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#games) · [Compare performance](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#performance) · [Run progress](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#progress)

The December 8 dashboard covers **1,231 fixtures across 25 weeks**. All 340 finals show the model pick, Kalshi pick and settlement for winner, spread and total. The score archive includes 16 original pregame projections and 324 reconstructions from dated inputs. A separate forward pass produced scores for 890 scheduled matchups. The remaining Cup slot awaits its participants. The 12:36:52 p.m. Pacific issue covers all 43 fixtures from December 8–15. [Every week on GitHub](weeks/README.md) · [Updated fixture CSV](all-games-and-results.csv) · [Cross-sport validation](../research/2026-12-08-fbs-return/README.md)

## Current season results · December 8

**Winner leader improved to 235/340 (69.12%)**. Two weekly probability corrections tied, compared with 226/340 for Kalshi. The best spread model scored 196/340 (57.65%) against 185/340. Three total models tied at 204/340 (60.00%) against 195/340. All comparisons are retrospective on the same games and contracts. No model has established predictive superiority.

**[All 1,231 games, three matched grades per final and the latest available picks](all-games-and-results.csv)** · [Model names, proof and evidence gaps](season-results.md) · [Latest eight-day board, issued at 11:58 a.m. Pacific](upcoming.md)

**[Browse all 1,231 games and the three picks for each final](games/README.md)** · [Download one row per game](games/all-fixtures.csv) · [Latest pregame picks and missing inputs](upcoming.md)

All 340 completed games have an eligible historical pair and a grade for each market. Within each comparison below the model and Kalshi face the same games, contracts, sides and outcomes. At least 238 correct calls are needed for 70% in each market.

| Market | Best observed model | Correct / wrong | Matched Kalshi | Chosen on the preceding NBA season | Additional correct for 70% |
|---|---|---:|---:|---:|---:|
| Winner | Weekly archive-family probability correction, tied with the full version | 235 / 105 (69.12%) | 226/340 (66.47%) | 226/340 | 3 |
| Spread | NFL team-score tail blended with the NBA market | 196 / 144 (57.65%) | 185/340 (54.41%) | 162/340 | 42 |
| Total | Rest-only XGBoost and two linear market/basketball models tied | 204 / 136 (60.00%) | 195/340 (57.35%) | 195/340 | 34 |

These leaders were selected with 2026–27 results visible. The model chosen using two earlier seasons for winners scored 227/340. Among genuine, published pregame picks with matched settlements, winners scored 2/4 against 3/4, spreads 2/4 against 4/4 and totals 1/4 against 3/4. Predictive superiority remains unproven. [Current model identities and paired uncertainty](season-results.md) · [Subscription-only models and identical-contract controls](subscription-positive/README.md)

## Historical prices and listings

Each market has 338 observed native selections at exact T−15. Brooklyn at Chicago and Golden State at New Orleans each used an earlier positive-size Kalshi subscription snapshot, 4 minutes 24 seconds before T−15. The exact-only model scores were 234/338, 195/338 and 202/338, against 225, 184 and 193. Market-wide best payout was proven for 259 spreads and 126 totals. On those cohorts the retrospective leaders scored 155/259 and 74/126, against 148/259 and 72/126. [Dated scorecard and named price gaps](all-season-scorecard.md)

The all-status venue census matched 1,558 in-season series events to 360 official games. All 340 finals had a winner, spread and total event. Of the 891 scheduled games, 20 had a winner listing, two had a spread and total listing, and 871 had no listed event in the five series at 11:34 a.m. Pacific. The five historical series supplied 70,500 distinct archived tickers. [Every event and fixture](season-event-census/README.md) · [All 3,693 fixture–market rows](season-event-census/season-game-markets.csv.gz)

## Earlier model validation through register 194

The owner repriced 49,082 saved forecasts and verified 11 fields per row. That receiving study reviewed the transfer register through entry 194. It added 18 NBA scorecards, 6,120 held decisions, 640 same-game feature ablations and 284 family, feature and calibration summaries. The full FBS adaptation trained on the preceding NBA season scored **229/340 winners, 192/340 spreads and 161/340 totals**. The NCAA weekly election scored 223, 187 and 194. Four source methods still lack their dated NBA inputs. [Results, ablations and transfer dispositions](registered-194/README.md)

## December 8–15 pregame board

The 11:58:54 a.m. Pacific issue used 103 two-sided Kalshi subscription quote pairs updated at 11:58:50. Across the 43 games, six fresh picks, 18 earlier issues and 105 explicit missing inputs account for every market. [All picks and probabilities](upcoming.md) · [Every quote and issue time](upcoming-markets.csv) · [Following week](following-week.md)

[Launch R10.1](../launch.md) · [Release verification](release-ee09e90cf965.md) · [All 30 steps and 16 nested studies](progress-ee09e90cf965.md)
