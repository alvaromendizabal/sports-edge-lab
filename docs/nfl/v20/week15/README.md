# Week 15 · NFL season desk

[Open the next game](https://nfl.janusforecast.com/) · [Black and amber-gold](https://nfl.janusforecast.com/?theme=gold) · [Week 15 picks](Picks.csv) · [All venue and deadline records](Leaders.csv) · [Changes](Changes.csv) · [Weekly records](Weekly.csv) · [Thursday grades](Thursday.csv)

The highest replay records are **149/209 (71.29%) for spreads** and **149/209 (71.29%) for totals**. Each selection uses all 209 completed games, including the game it grades. There are **zero independently verified forward results**. These records describe which methods best matched known outcomes.

| Market | Best venue and cutoff | Both tracks considered | Best from training through 2025 | Wins short of 75% |
| --- | --- | --- | --- | ---: |
| Spread | Polymarket US T−10m | 149/209 (71.29%) | Kalshi T−2d, Polymarket US T−10m · 147/209 (70.33%) | 8 |
| Total | Polymarket US T−5m | 149/209 (71.29%) | Polymarket US T−5m · 149/209 (71.29%) | 8 |

Track A trains on the 2020–24 NFL seasons and selects on 2025. Track B trains on 2020–25, including the playoffs that ended in 2026, and uses the current 2026 season for validation and selection. The desk compares eligible individuals and fixed voting groups on the same venue, offer and deadline. One method applies to the whole slate at each setting. A push contributes zero wins and stays in the denominator. On 209 games, 140 correct reaches 66.9%, 147 reaches 70% and 157 reaches 75%.

## What improved

Each market has 36 settings across four venues and nine deadlines. Regrouping the prior models after the Thursday final raised two spread and two total records before new training. The table separates those gains from the two new studies. A setting can improve twice.

| Market | Improved over [the previous edition](https://github.com/alvaromendizabal/sports-edge-lab/tree/db42b19f1e32fe15ade3915b44153caa6e6bd5ff/docs/nfl/v20/week15) | Improved over regrouped models | First study | Second study |
| --- | ---: | ---: | ---: | ---: |
| Spread | 21/36 | 19/36 | 6/36 | 13/36 |
| Total | 26/36 | 24/36 | 9/36 | 17/36 |

**Spread** gains from new models include Polymarket US T−2d from 138 to 144, FanDuel T−30m from 139 to 144, Kalshi T−45m from 140 to 144.
**Total** gains from new models include Polymarket US T−5m from 139 to 149, Polymarket US T−2h from 136 to 145, FanDuel T−1d from 134 to 141.

| Venue | Best spread | Best total |
| --- | --- | --- |
| Kalshi | 147/209 (70.33%) · T−2d | 142/209 (67.94%) · T−45m |
| Polymarket US | 149/209 (71.29%) · T−10m | 149/209 (71.29%) · T−5m |
| DraftKings | 141/209 (67.46%) · T−1h | 147/209 (70.33%) · T−1h |
| FanDuel | 144/209 (68.90%) · T−30m | 141/209 (67.46%) · T−1d, T−1h |

## What happened when we used only earlier weeks

We repeated the selection before each of Weeks 7–14 using the latest study's single-book candidates. Each week, we chose the individual with the most correct calls in preceding weeks and kept it for that entire week. We scored the same 115 games across 36 overlapping settings per market. The price rule uses the same contract. The hindsight column instead selects an individual after seeing all 208 results through Week 14.

| Market | Price rule | A using earlier weeks | B using earlier weeks | B with hindsight |
| --- | ---: | ---: | ---: | ---: |
| Spread | 52.29% | 48.19% | 50.39% | 61.84% |
| Total | 50.10% | 51.79% | 51.09% | 61.88% |

These checks share games, and model development took place with the season visible. They give a better indication of sensitivity to selection than the highest replay score alone. The current desk also lets fixed votes compete, so its leader can differ from the single-book comparison.

The two studies together added 620,712 fits across both windows. The recovered registry now contains 667,244 paired designs. Each study compared 33 algorithm families. In the second study, adding all 11 feature groups together changed Track B's average count per 208 by -0.88 spreads and -0.56 totals. Of 160 matched contrasts across both tracks, 0 cleared the 5% threshold after adjusting for multiple comparisons with whole weeks kept together. [Family counts](Coverage.csv) show the latest study by track and the two-study totals.

## Thursday's original selection

San Francisco beat the Los Angeles Chargers 31–21, for 52 points in the [official gamebook](https://static.www.nfl.com/image/upload/v1797568233/gamecenter/ac413e34-4feb-11f1-abca-2c54536568a9.pdf). Earlier and current decisions appear side by side in [Thursday grades](Thursday.csv). The earlier DraftKings one-hour total was Under 50.5, a loss. A later replay chose Over 50.5. That replay earns no credit as an advance pick. The [original grade comparison](Supplement.csv) and [previous FanDuel review](Through-Thursday.csv) preserve the earlier versions.

## How to use the desk

Select the week to see Weeks 1–18 and all four playoff rounds. Team names open a history showing earlier games and signed selections. Choose Winner, Spread or Total and set the time once for the matchup and the game list. Select either side to inspect the actual quote and calculation clocks. Exchange prices use cents and sportsbook offers use decimal returns. A price on one side can move independently of the other. A calculated replay made after the deadline stays retrospective.

The latest exchange check was at 11:17 p.m. Pacific on December 17. All 90 open exchange offers were refreshed. The two sportsbook feeds retain their 7:30 p.m. observations. The 132 elapsed offers kept their recorded terms. Refreshing the earlier selections changed six spreads and three totals across Week 15 before reranking.

Choose **Black and amber-gold** on the desk. [Slate](https://nfl.janusforecast.com/?theme=slate56) pairs charcoal with cool blue. [Scorecard](https://nfl.janusforecast.com/?theme=paper56) uses warm ivory and ink. Reset restores Porcelain. The [jersey guide](Jersey-Colors.csv) identifies official and estimated colors.

[Original Polymarket US two-hour spread comparison](https://nfl.janusforecast.com/#tab=desk&source=polymarket_us&cutoff=T2H&hrank=0&lineup=pm-five&game=2026_15_SF_LAC&market=spread&week=REG-15&basis=causal) · [Methods](../../../../protocols/v20/nfl/owner.md)
