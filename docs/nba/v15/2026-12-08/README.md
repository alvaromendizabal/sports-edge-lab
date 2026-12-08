# NBA V15 · December 8, 2026

## December 8, 11:34 a.m. Pacific

**[Open the full-season results](season-results.md)** · **[Download all 1,231 games with their picks and grades in one CSV](all-games-and-results.csv)** · [Latest eight-day board](upcoming.md)

The new weekly family election and continuous archive studies added 22,440 matched validation decisions. A vote among ten historically nominated families scored 199/340 totals against 195/340 for Kalshi. The new eight-family spread model scored 190/340 against 185/340. The current board has six fresh contract picks from 103 two-sided provider quotes and gives a specific missing input wherever a quote is unavailable. [Weekly results by game and family](weekly-family-election/README.md)

**[Browse all 1,231 games and the three picks for each final](games/README.md)** · [Download one row per game](games/all-fixtures.csv) · [Latest pregame picks and missing inputs](upcoming.md)

All 340 completed games have an eligible historical pair and a grade for each market. Within each comparison below the model and Kalshi face the same games, contracts, sides and outcomes. At least 238 correct calls are needed for 70% in each market.

| Market | Best observed model | Correct / wrong | Matched Kalshi | Chosen on the preceding NBA season | Additional correct for 70% |
|---|---|---:|---:|---:|---:|
| Winner | PyTorch MLP, basketball features with last-10 removed | 234 / 106 (68.82%) | 226/340 (66.47%) | 226/340 | 4 |
| Spread | NFL team-score tail blended with the NBA market | 196 / 144 (57.65%) | 185/340 (54.41%) | 162/340 | 42 |
| Total | Rest-only XGBoost and two linear market/basketball models tied | 204 / 136 (60.00%) | 195/340 (57.35%) | 195/340 | 34 |

These leaders were selected with 2026–27 results visible. The model chosen using two earlier seasons for winners scored 227/340. Among genuine, published pregame picks with matched settlements, winners scored 2/4 against 3/4, spreads 2/4 against 4/4 and totals 1/4 against 3/4. Predictive superiority remains unproven. [Model identities and paired uncertainty](closest-matched/README.md) · [Subscription-only models and identical-contract controls](subscription-positive/README.md)

## Historical prices and listings

Each market has 338 observed native selections at exact T−15. Brooklyn at Chicago and Golden State at New Orleans each used an earlier positive-size Kalshi subscription snapshot, 4 minutes 24 seconds before T−15. The exact-only model scores were 233/338, 195/338 and 202/338, against 225, 184 and 193. Market-wide best payout was proven for 259 spreads and 126 totals. On those cohorts the retrospective leaders scored 155/259 and 74/126, against 148/259 and 72/126. [Dated scorecard and named price gaps](all-season-scorecard.md)

The all-status venue census matched 1,558 in-season series events to 360 official games. All 340 finals had a winner, spread and total event. Of the 891 scheduled games, 20 had a winner listing, two had a spread and total listing, and 871 had no listed event in the five series at 10:42 a.m. Pacific. The five historical series supplied 70,500 distinct archived tickers. [Every event and fixture](season-event-census/README.md) · [All 3,693 fixture–market rows](season-event-census/season-game-markets.csv.gz)

## New model validation

The owner repriced 49,082 saved forecasts and verified 11 fields per row. The latest receiving study reviewed the transfer register through entry 194. It added 18 NBA scorecards, 6,120 held decisions, 640 same-game feature ablations and 284 family, feature and calibration summaries. The full FBS adaptation trained on the preceding NBA season scored **229/340 winners, 192/340 spreads and 161/340 totals**. The NCAA weekly election scored 223, 187 and 194. Four source methods still lack their dated NBA inputs. [Results, ablations and transfer dispositions](registered-194/README.md)

## December 8–15 pregame board

The 10:55:13 a.m. Pacific issue used Kalshi subscription quotes updated at 10:54:53. Across the 43 games, six fresh picks, 18 earlier issues and 105 explicit missing inputs account for every market. [All picks and probabilities](upcoming.md) · [Every quote and issue time](upcoming-markets.csv) · [Following week](following-week.md)

[Qualified R9 release](release-6097f741fdbe.md) · [All 30 runtime steps and 12 nested studies](progress-6097f741fdbe.md)
