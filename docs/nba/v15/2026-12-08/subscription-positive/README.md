# NBA accuracy on 340 two-sided provider observations per market

These validation scorecards use The Odds API's historical Kalshi winner, spread and total quotes for all 340 completed NBA games. Each comparison uses the same game, contract and settlement for the model and Kalshi. The table shows the best observed policy after 2026–27 comparisons. No predictive model reached 70%.

| Market | Model correct / graded | Model accuracy | Kalshi correct / graded | Additional correct for 70% |
|---|---:|---:|---:|---:|
| Winner | 233 / 340 | 68.5% | 226 / 340 | 5 |
| Spread | 196 / 340 | 57.6% | 183 / 340 | 42 |
| Total | 203 / 340 | 59.7% | 194 / 340 | 35 |

There were positive sizes on both winner outcomes for 337 games at the latest provider grid observation at or before T−15. Three games showed a zero-size outcome. Their nearest earlier simultaneous positive-size pairs were observed 864 seconds before cutoff for Dallas at Phoenix, 864 seconds for Phoenix at New Orleans and 563 seconds for Orlando at Detroit. The earlier observations retain their original times. All 340 spread and total pairs were available at the cutoff's earlier provider grid observation. The separate native leaderboard retains only exact T−15 grades.

[Model names, denominators and ties](subscription-positive-leaders.csv) · [Every game, pick, opposing prices and result](subscription-positive-picks.csv) · [Five inspected predecessor responses and the three recovered observations](subscription-winner-recoveries.csv) · [Candidate model scores](subscription-positive-models.csv.gz) · [Scope and grade counts](subscription-positive-summary.json)
