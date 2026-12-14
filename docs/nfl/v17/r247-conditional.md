# R247 caucus · Week 14 market input test

**More delegates participated. The published leaders still won.** With one vote per model, the two sportsbook input scenarios added one or two correct spreads and two correct totals across 207 completed games. On the original on-time questions, spreads did not improve. The single net gain on totals disappeared when we required prices less than 24 hours old.

## Matched popular votes

Each number counts correct calls on the same Kalshi questions. The two sportsbook columns change only the information supplied to models. The grading line, weekly locks, model roster and family weights stay fixed.

| Market | Games | Original vote | DraftKings input | FanDuel input | Published leader | Market control |
|---|---:|---:|---:|---:|---:|---:|
| Spread at 1 hour, all | 207 | 104 | 106 | 105 | 129 | 111 |
| Spread at 1 hour, on time | 194 | 99 | 99 | 99 | 124 | 106 |
| Total at 5 minutes, all | 207 | 91 | 93 | 93 | 135 | 104 |
| Total at 5 minutes, on time | 198 | 86 | 87 | 87 | 130 | 98 |

Both scenarios raised the games with all 800 delegates voting from 179 to 192 for each market. The original popular vote already made 192 direct calls. The added delegates changed the vote on some games but did not increase that count. The fixed control supplied the other 15 decisions. The spread vote gained two correct decisions with DraftKings and one with FanDuel. The total vote gained four and lost two in each scenario.

## What changed

We tested 13 completed Week 14 games whose nonmarket inputs were available. Each test used one sportsbook's complete moneyline, spread and total observation by the earlier of the original Kalshi quote and the cutoff. We checked team order, event identity, source clocks and kickoff. We kept Kansas City at Cincinnati on its original basis because the revised schedule left weekly inputs unavailable.

The archived sportsbook observations came from later historical retrievals. Twelve games had source quotes less than 30 minutes old at the test boundary. Minnesota at New England used a 54–55 hour old observation under the 72-hour limit. Keeping the original votes for that game removes the net improvement on on-time totals. Late exchange quotes and late calculations still count as late.

The replay reproduced all 1,208,800 registered spread and total calls. All 773 model replays that required a new fit reproduced their original score arrays exactly. We used no 2026 outcomes to choose models, weights or input sources. The provider inputs are a separate retrospective test. They do not establish original eligibility, a new signed forecast, or a case for promotion.

[Detailed results for all three voting rules](r247-conditional.csv) include full and on-time comparisons, the 24-hour limit, the affected games, direct decisions, control accuracy and unadjusted paired tests. The 24-hour rows keep the original call when the input is older. The affected rows include only the 13 changed inputs or their on-time subset. Tests are exploratory.
