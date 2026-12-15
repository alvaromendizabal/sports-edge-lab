# NBA V18 · Which archived prices can train a model?

Only **25 of the 120 venue, market and cutoff combinations** have paired evidence in both the training and validation windows. Each starts in 2024–25. The 2020–21 through 2023–24 archives lack eligible paired prices, so no price learner can complete all three expanding annual folds. The matched comparison is supplementary. Score-only models can still train on the broader historical record.

| Venue and market | Cutoffs with both seasons | Training price rows | Training pushes | Validation price rows | Validation rows with prior same-contract prices |
| --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi home winner | 4 | 330 | 0 | 4,618 | 4,607 |
| DraftKings winner | 7 | 6,339 | 0 | 6,486 | 2,380 |
| DraftKings spread | 7 | 6,339 | 115 | 6,486 | 1,761 |
| DraftKings total | 7 | 6,339 | 54 | 6,486 | 1,499 |

Rows repeat the same game at different cutoffs. The full schedule has 1,321 games in 2024–25 and 1,322 in 2025–26, including each NBA Cup final separately from the standings. See [support by cutoff](support.csv) for exact, earlier and missing-input counts on the matched combinations. The full coverage ledgers retain unsupported combinations.

Kalshi winner uses the native home-team YES and NO prices 30, 15, 10 and 5 minutes before tipoff. There is no supported historical Kalshi spread or total pair for training. DraftKings has the same four cutoffs plus 2 hours, 1 hour and 45 minutes. DraftKings prices cannot stand in for Kalshi. No Polymarket US or FanDuel price pair supports a training comparison here.

The evidence checks reproduced every selected validation question, historical control and grade in the matched R1 panels. The cutoff comparison uses the latest eligible archived observation at or before the deadline. Of 24,076 matched validation price rows, 4,605 were exact and 19,471 were earlier. The paired archive has no proof of order size or full menu coverage at those times. Each selected pair has one observed contract, so alternate strike dispersion cannot be measured here. The first recorded observation need not be the opening quote.

The DraftKings sample changed between years. In 2024–25, 3,140 of 6,339 spread questions and 3,144 of 6,339 total questions used integer lines. All 6,486 questions in each validation market used half-point lines. This difference limits how widely the findings apply. Every matched DraftKings observation predates its deadline.

A result timestamp is assumed to be 24 hours after scheduled start for historical training. One training game and two validation games lacked an actual start clock and retain scheduled-clock status. Team history uses earlier training results only. Optional injury scenarios use only observations and report snapshots no later than the represented quote. They rely on reconstructed roster links. These checks support historical comparisons only. They establish zero independently issued predictions.
