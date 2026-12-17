# NFL Week 15 · Picks by kickoff time

[Open the game desk](https://nfl.janusforecast.com/) · [See the 143/208 vote](https://nfl.janusforecast.com/#tab=week15&source=polymarket_us&cutoff=T2H&hrank=0&lineup=pm-five) · [Try black and amber-gold](https://nfl.janusforecast.com/?theme=gold#tab=week15&source=kalshi&cutoff=T2H&hrank=0&lineup=joint)

Pick a venue and a time before kickoff. Each game shows the winner, spread and total from the highest-ranked eligible individual for that question. Both training sources compete on Kalshi and Polymarket US. The sportsbook boards retain their own training source. Model details, validation and previous selections are available separately. Porcelain is the default.

[All 1,728 picks](Picks.csv) cover the 16 games, four venues, nine cutoffs and three markets. The observation clock identifies the quote used. An early preview can change. A reconstruction uses an archived quote from the deadline or earlier, with its later calculation time disclosed. All timestamps in the picks file use Pacific time. The [540 model slots](Leaders.csv) show each of the five individuals and their majority for that venue and cutoff. These rankings use the known 208 results. This edition has zero independently graded issues.

## The same five models at two hours

The 143/208 result is the majority of five Polymarket US spread picks selected on the 2026 replay. The leading individual was a DraftKings-trained Elastic Net at 139/208. The other four were two FanDuel-trained discriminant models, one DraftKings-trained Ridge and one DraftKings-trained discriminant model. We kept all five fixed and repriced each game at its own venue’s line and payouts.

| Evidence | Correct / finals | Correct / graded | Market on same grades |
| --- | ---: | ---: | ---: |
| Kalshi 2025 validation | 167/285 | 167/285 | 170/285 |
| Polymarket US 2026 | 143/208 | 143/208 | 119/208 |
| Kalshi 2026 | 122/208 | 122/208 | 107/208 |
| DraftKings 2026 | 126/208 | 126/202 | 108/202 |
| FanDuel 2026 | 120/208 | 120/204 | 100/204 |

The five changed sides on 57 games when moving from Polymarket US to Kalshi. The winning side changed on 10 games. On seven, both switched. Across all 208, the vote won 37 games on Polymarket US that it lost on Kalshi and won 16 in the other direction. The original 2025 validation identifies how this fixed combination would have scored. We identified this lineup after seeing the replay.

[The five individual scores](Two-hour-spreads.csv) · [The 16 matchups on four venues](Two-hour-picks.csv) · [All 108 lineups on four sets of quotes](NFL-Cross-Venue-Replay.csv) · [All-Pro Panel and ensemble results](Current.md)

The cross-venue file holds each source lineup fixed. Pick1 through Pick5 are the correct counts in their original order. The control and graded counts use the destination venue. These transfers are diagnostics. They do not change the validation selection or enter a different sportsbook’s published lineup.

## Reading the scores

The 140-correct minimum represents 67.31% of 208. Reaching 70% requires 146 correct for each of spreads and totals. A vote chosen using the same games on which it was graded can overstate future accuracy. Price, line and coverage can all change by venue. The historical counts above describe these exact questions.

## What changed on December 17

The update used quotes observed around 2:21–2:22 p.m. Pacific. The final ranking was calculated at 3:14:38 p.m. Pacific. The grid includes 1,692 previews calculated before their deadlines and 36 reconstructions. Six reconstructed offers were exact and 30 came from earlier observations. Opening an older preview preserves its original time. This site does not claim an execution at that price.

A new TensorFlow model took fourth for DraftKings totals at 15 minutes. The majority changed for Cleveland at New York Giants, New York Jets at Arizona and Seattle at Philadelphia. No individual leader changed. The strongest replay votes on Polymarket US scored 143/208 on spreads at two hours and 133/208 on totals at 15 minutes. The strongest local Kalshi votes scored 140/208 and 132/208. A separate transfer of the Polymarket US one-day spread lineup scored 141/208 on Kalshi. It was a different lineup from the two-hour vote.

The research update added 2,556 candidates. Of those, 1,152 had supported weekly inputs. Another 1,404 required additional timed features. A weather-sensitive CatBoost totals model reached 129/208 at one day on Kalshi, with 152/285 in validation. It remains a research result because the complete input history needed for the upcoming slate was unavailable.
