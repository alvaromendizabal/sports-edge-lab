# NBA V15 · December 8, 2026

**[Open NBA Game Center](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/)** · [Weekly games](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#games) · [Top-five model comparison](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#models) · [All 1,231 games](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/2026-12-08/all-games-and-results.csv) · [Download the standalone dashboard](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/nba-game-center.html)

All 340 completed 2026–27 NBA games have matched winner, spread and total grades. The official schedule contains 891 additional slots across a 25-week season. The Game Center displays the reviewed policy, selected side, price time, issue time and any fallback. Historical grades use pregame inputs. The December 8 selection used current-season outcomes and has no settled prospective issues for the newly selected policies at publication.

| Market | Selected for upcoming projections | Correct / graded | Matched Kalshi | Additional correct for 70% |
|---|---|---:|---:|---:|
| Winner | Paired team scores from Kalshi-settled games | **237/340 (69.71%)** | 226/340 (66.47%) | 1 |
| Spread | NFL team-margin tail with a half-market blend | **196/340 (57.65%)** | 185/340 (54.41%) | 42 |
| Total | XGBoost, rest only, half-menu fallback | **204/340 (60.00%)** | 195/340 (57.35%) | 34 |

The winner used its paired score distribution on 152 games, going 99/152 versus Kalshi's 88/152, and followed Kalshi on 188. It scored 237/338 on the exact-price subset. The same rule scored 224/340 when prior scores used official NBA clocks. The spread policy used its own score signal on all 340. The total policy used 110 original rest-only XGBoost forecasts, 227 alternate-menu estimates and three paired-market fallbacks. Two linear policies tied on totals. [Top five, ties, features and controls](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/research/2026-12-08-reviewed-rankings/README.md) · [Every decision](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/research/2026-12-08-reviewed-rankings/reviewed-game-decisions.csv.gz) · [Five distinct sets of picks](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/research/2026-12-08-reviewed-rankings/five-distinct-ballots-and-ties.csv)

All 1,020 historical directions were independently reproduced, including one direct winner forecast at exactly 50%. Each market replay checked its contract, source availability and original eligible inputs. [Model-by-model replay and acquisition clocks](../research/2026-12-08-reviewed-rankings/serving-parity.md)

## Earlier forecast deadlines

Each clock uses the latest eligible quote, the information available for the forecast at that deadline, and the same contract for both the model and Kalshi. Five-day, one-day and one-hour coverage depends on when a contract opened and when The Odds API captured both sides. [Five-day, one-day, one-hour and quarter-hour results](../research/2026-12-08-forecast-cutoffs/README.md) · [Five-day top five](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#models?clock=T5D&market=winner)

## Completed-game pricing and coverage

The latest eligible observation was at exact T−15 for 338 games. Brooklyn–Chicago and Golden State–New Orleans on December 7 used the snapshot 4 minutes 24 seconds earlier. One spread and one total maximize the lower gross payout across their two sides, with no floor or cap. Evidence establishes the market-wide best line on 259 spreads and 126 totals. Within those subsets, the best observed models scored 155/259 versus 148/259 and 74/126 versus 72/126. No model has established a predictive advantage on a prospectively independent season. [Every missing price or market-wide proof](cutoff-evidence-gaps.csv) · [View the coverage ledger](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#coverage)

At 2:50 p.m. Pacific, five venue calendars covering 12 pages returned 1,558 in-season events across 360 games. All 340 finals and 20 scheduled fixtures have venue listings. The other 871 scheduled slots have no listing in that census. [Season listing census](season-event-census/README.md)

## December 8–15 projections

The Odds API subscription supplied 111 opposing pairs including alternates on two games. The latest provider quote was 2:27:32 p.m. Pacific. The owner issued reviewed picks at 2:27:47 p.m. Pacific. Of 129 market slots across 43 fixtures, six have new prices, 18 retain earlier issued picks and 105 name the missing input. The earlier-quote rows also carry separately dated conditional reviewed picks. [Published board with prices and clocks](upcoming.md) · [Every current or retained issue](upcoming-markets.csv)

| Game | Winner | Spread | Total |
|---|---|---|---|
| Boston at Atlanta | Atlanta, 57.2% | Atlanta +5.5, 62.0% | Under 218.5, 53.5% |
| San Antonio at Memphis | San Antonio, 56.3% | Memphis +9.5, 62.3% | Under 218.5, 53.5% |

The two total picks used the reviewed paired-market fallback. There was no dated XGBoost total for either Cup matchup. Across all scheduled games the reviewed spread model supplied 890 numerical margin estimates. Signed XGBoost totals supplied 875 combined-point estimates. Those 875 produce both teams' points together. The other 15 assigned matchups display the reviewed winner model's team scores, with the source labeled. One Cup slot awaits its teams. Of 890 named fixtures the winner model produced 867 conditional sides and 23 exact 50% ties. With a signed two-sided winner contract the policy selects canonical NO at exactly 50%. Without that orientation the matchup remains 50/50. [All scheduled score components, issue clocks and missing inputs](../reviewed/2026-12-08/season-projections.csv.gz) · [Every week](weeks/README.md)

## Research and execution

The 38,852 historical settings were replayed on matched decisions. The model comparison has 19 listed policies including cutoff ties, covering 6,460 game-level grades. The receiving tests for register entries 223–225 added 44 scorecards and 13,586 grades. The three reviewed leaders retained their ranks. The additional registered tests for findings 226–231 produced 54 scorecards and 16,542 decisions. [Five-day, one-day, one-hour and quarter-hour results](../research/2026-12-08-forecast-cutoffs/README.md). Four earlier donor mechanisms still need dated inputs or an NBA equivalent. [Receiving tests and all 225 dispositions](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/nba/v15/research/2026-12-08-reviewed-rankings/receiving-223-225/README.md) · [Earlier through-222 review](../research/2026-12-08-fbs-return/ncaa-221-222/README.md) · [640 feature ablations](registered-194/README.md)

The verified R11 production returned at 1:35:44 p.m. Pacific after 262.784 seconds. It finished five stages and 30 substages, with 767 timestamped journal entries and zero logged failures. Its original board used the older preview recipe. Its immutable issues remain accessible. [Explore the actual journal](https://sports-edge-lab-nba.alv-mendizabal.chatgpt.site/#progress) · [User-launched run](../owner-runs/20261208T213124.813624Z-7bc739/README.md) · [Qualified launcher](../launch.md)


[Earlier December 8 analysis, model families and comparisons](https://github.com/alvaromendizabal/sports-edge-lab/blob/cd58590ae93c6ef9488300d151a5f8ba260cd2bb/docs/nba/v15/2026-12-08/README.md)
