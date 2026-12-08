# NBA games and Kalshi contracts · December 8, 2026

## December 8, 11:58 a.m. Pacific

**[Open the full-season results](../season-results.md)** · **[Download all 1,231 games with their picks and grades in one CSV](../all-games-and-results.csv)** · [Latest eight-day board](../upcoming.md)

The new weekly family election and continuous archive studies added 22,440 matched validation decisions. A vote among ten historically nominated families scored 199/340 totals against 195/340 for Kalshi. The new eight-family spread model scored 190/340 against 185/340. The current board has six fresh contract picks from 103 two-sided provider quotes and gives a specific missing input wherever a quote is unavailable. [Weekly results by game and family](../weekly-family-election/README.md)

All **1,231** official 2026–27 fixture IDs appear below. Open a month and click a final score for that game’s three contracts, the model pick, the historically nominated pick, Kalshi’s side and the settlement. All **340 finals have three graded selections**. The other 891 fixtures are scheduled, including one NBA Cup slot with both participants unassigned. Playoff matchups will enter the official ledger as announced. [One row per fixture, with all three markets](all-fixtures.csv) · [December 8–15 pregame board](../upcoming.md)

| Month | Official fixtures | Final results | With archived individual Kalshi listings |
|---|---:|---:|---:|
| [October 2026](2026-10.md) | 88 | 88 | 88 |
| [November 2026](2026-11.md) | 215 | 215 | 215 |
| [December 2026](2026-12.md) | 203 | 37 | 57 |
| [January 2027](2027-01.md) | 236 | 0 | 0 |
| [February 2027](2027-02.md) | 169 | 0 | 0 |
| [March 2027](2027-03.md) | 232 | 0 | 0 |
| [April 2027](2027-04.md) | 88 | 0 | 0 |

## Matched model results

| Market | Best observed correct / wrong | 95% Wilson interval | Prior-season policy | Matched Kalshi | Needed for 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 234 / 106 (68.82%) | 63.71–73.51% | 226/340 | 226/340 (66.47%) | 4 |
| Spread | 196 / 144 (57.65%) | 52.34–62.79% | 162/340 | 185/340 (54.41%) | 42 |
| Total | 204 / 136 (60.00%) | 54.71–65.07% | 195/340 | 195/340 (57.35%) | 34 |

The 340-game rankings use 338 exact-cutoff observed contracts and two earlier pairs per market. Brooklyn–Chicago and Golden State–New Orleans used a snapshot 4 minutes 24 seconds before T−15, updated 4 minutes 33 seconds before T−15. The winner leader was a PyTorch MLP with last-10 inputs removed. The spread leader used the NFL team-tail NBA adaptation. XGBoost with rest-only inputs and two linear market/basketball models tied on totals. A winner policy chosen across two prior seasons scored 227/340. The retrospective ranking establishes no predictive champion. [Full models and paired uncertainty](../closest-matched/README.md) · [Subscription-only head-to-heads](../subscription-positive/README.md)

## What the retained books cover

An independent all-status Kalshi event search returned 1,759 calendar entries. Matching by official teams and game date identified 1,558 current-season series events, covering 340 completed games and 20 upcoming games. The other 201 entries correspond to 67 preseason games. Across the 891 scheduled fixtures, 871 had no listed event in these five series as of the 10:42 a.m. Pacific calendar check.

The archived native listing bodies contain **70,500 individual Kalshi contracts**, mapped by official home team, away team and event date to **360 NBA games**. That includes 69,796 listings across the 340 finals and 704 across 20 scheduled games. These counts include listings created after the cutoff. A listed contract can lack a two-sided quote. Full-game winner, spread, total, win-margin and precise-total series are included. The owner’s native cutoff evidence contains **66,328 contract rows**.

| Market | Exact paired quotes | Rival bounded without an exact pair | Missing exact pair without a bound | Total cutoff rows |
|---|---:|---:|---:|---:|
| Winner | 676 | 0 | 4 | 680 |
| Spread | 6,959 | 4,857 | 14 | 11,830 |
| Total | 8,774 | 44,748 | 296 | 53,818 |

Exact cutoff pairs establish 338/340 observed selections per market. Market-wide proof covers 259 spreads and 126 totals. On those proven lines the best observed models scored 155/259 and 74/126, against Kalshi’s 148/259 and 72/126. A bound can rule out a rival strike without reconstructing its exact price. [Certified and observed results by market](../all-season-scorecard.md) · [The six missing exact-price selections](../closest-matched/closest-price-gaps.csv)

The 780 retained original historical responses from The Odds API contain **55,692 outcome observations** from its Kalshi feed, including featured and alternate markets. A repeated snapshot, a zero-size display and a post-cutoff observation remain identifiable in the private source download. Only the eligible two-sided observations feed the historical grades. The listing inventory and historical prices come from the owner’s verified caches. All new quote requests use The Odds API with the Kalshi bookmaker.

The December 8 production return finished at 10:35 a.m. Pacific. Its 345 returned files bind to manifest SHA-256 `b93d601d0d5831f3cb6f81aef6d375a1c838fbfb40ba80b47815ff09d9694484`.
