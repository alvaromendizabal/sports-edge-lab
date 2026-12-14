# NFL · R247 and 207 completed games

On matched Kalshi questions, published season leaders scored **124 of 194 spreads (63.92%)** at one hour and **130 of 198 totals (65.66%)** at five minutes. The gaps to 75% on those fixed samples are 22 and 19 correct calls. The season results helped identify these leaders. This replay adds zero independently signed forward grades.

## What changed

| Round | Best spread validation to date | Best total validation to date | Main test |
|---|---:|---:|---|
| R243 | 59.48% | 59.58% | Voting across eight families |
| R244 | 60.48% | 59.58% | First four feature combinations per subset |
| R245 | 60.48% | 60.95% | Twelve more combinations and weekly line exclusions |
| R246 | 60.48% | 61.74% | Grouped features and extreme scores |
| R247 | 60.48% | 61.74% | Estimating unavailable weekly lines from earlier inputs |

R247 finished 131,200 training groups covering 656,000 annual fits, including shuffled controls. It finished 9,364 supplemental groups across 102 methods, 423,856 requests and 352 blends. Neither market improved its best equally weighted 2024 and 2025 result. We retained the R244 spread result of 149/250 and 154/251 and the R246 total result of 151/248 and 159/254. The 2026 outcomes were held out of that selection.

[Validation and matched results](r247-comparison.md) · [Changes by method](r247-effect.md) · [Error review](r247-diagnosis.md) · [Input dates](r246-feature-age.md) · [Support](r247-support.md)

## Why the votes differ

The [caucus](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v17/nfl/caucus.md) elects up to 100 distinct representatives per family using earlier weekly validation. Popular voting counts delegates, equal voting counts families, and weighted voting uses validation performance. Many delegates share inputs. A large majority can make the same error. The published season leaders were chosen by a different criterion and on a different sample.

All 800 seats voted on 179 games in each market. Even there, the popular vote got 90 spreads and 77 totals right, against 115 and 121 for the published leaders. Thirteen games had partial participation and 15 had none. In the all-finals replay the popular vote scored 104/207 spreads and 91/207 totals. That includes the market fallback in the absence of a decision. The published leaders won disagreements 54 to 29 and 85 to 41. We kept the votes available for comparison without promoting them.

[Explore all 207 games](r247-207.md) · [Ballots](r247-caucus.md) · [All lines and picks](r247-207.csv) · [Timing exceptions](r247-207-gaps.csv) · [Provider coverage](r247-provider.md)

## Prices and previews

The full replay includes 13 spread questions with late quotes and calculations and nine totals with late calculations. The on-time comparison excludes these. Historical recovery cannot turn a newly calculated pick into a signed pregame decision. Weekly locks and Circa stayed fixed.

For Monday, 414 of 500 original slots have a call. Of those, 287 are early previews and 127 are after their requested cutoff. FanDuel moved Jacksonville from −6.5 to −5.5. The original slate has no call on the changed question. The new model comparisons and [Week 15](r247-week15.md) are unsigned. [Week 15 turnout](r247-week15-votes.md) shows when a unanimous count comes from very few eligible voters. The latest price clock does not refresh a model's underlying football features.

## Recovery checks

We recovered [exchange quotes](r247-native.md) for the 13 new one-hour spreads and 13 five-minute totals. Three spreads would have used a different strike under the selection rule. [Repricing those games](r247-reprice.md) changed individual vote counts but none of the three caucus decisions. The original records stay intact.

In the [weekly input test](r247-conditional.md), historical sportsbook inputs let all 800 delegates vote on 192 games instead of 179. The popular vote reached 106/207 spreads with DraftKings and 105/207 with FanDuel. It reached 93/207 totals with either. Requiring inputs under 24 hours old erased the one net improvement on the original on-time totals. These tests are exploratory.

R248 launched on December 14. It tests estimates from 48 similar earlier observations, alternative feature combinations and removals, and models that can run without current weekly prices. The records here include completed rounds through R247 only.
