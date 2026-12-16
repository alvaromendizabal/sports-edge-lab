# Week 15 · R269 preview disagreements

These are early, unsigned estimates. The three comparisons below have different rosters. The first reserve is the highest eligible reserve in the archived order. The five-reserve majority is descriptive. The All-Pro Panel and the top 100 are separate elections and count only successfully restored positions. No outcome, forecast rank, vote or weekly lock changes in this review.

## How to read conflicting calls

For San Francisco at the Chargers, the Kalshi total at T−5m has 4/5 reserve models on **Under 49.5**, including the first reserve (BernoulliNB, 57.15%). The restored All-Pro Panel has 257 on Under 49.5 and 203 on Over 49.5, drawn from 15 families. The recovered top 100 has 23 on Under 49.5 and 29 on Over 49.5, drawn from 5 families. The latter withheld 8,189 points.

| Before kickoff | First reserve | Model estimate | Algorithm | Five-reserve majority | Top 100 popular | All-Pro popular |
|---|---|---:|---|---|---|---|
| T−1d | Over 49.5 | 59.279% | LogisticRegression | Over 49.5 (5/5) | Over 49.5 | Over 49.5 |
| T−2h | Under 49.5 | 75.878% | NearestCentroid | Under 49.5 (3/5) | Over 49.5 | Over 49.5 |
| T−1h | Over 49.5 | 51.127% | BernoulliNB | Under 49.5 (3/5) | Over 49.5 | Over 49.5 |
| T−45m | Under 49.5 | 51.105% | QuantileRegressor | Under 49.5 (4/5) | Under 49.5 | Under 49.5 |
| T−30m | Over 49.5 | 51.200% | LogisticRegression | Over 49.5 (3/5) | Over 49.5 | Over 49.5 |
| T−15m | Over 49.5 | 99.999% | Ridge | Over 49.5 (5/5) | Over 49.5 | Under 49.5 |
| T−10m | Over 49.5 | 99.999% | Ridge | Over 49.5 (4/5) | Under 49.5 | Under 49.5 |
| T−5m | Under 49.5 | 57.150% | BernoulliNB | Under 49.5 (4/5) | Over 49.5 | Under 49.5 |

The same observation at 2026-12-16T17:15:08.362Z supplies all 8 open deadlines. The first reserve changes sides 5 times. The model ID changes 7 times. This difference cannot establish market movement.

## Is the same snapshot driving more than one decision?

A group below has one game, venue, market, observation time and both displayed sides. A side change compares consecutive supported deadlines inside that group. The underlying quote digest and private payout data are outside these public summaries. Repeated uses of one observation do not supply independent evidence.

| Venue | Market | Open questions | Repeated groups | First side changes | Five-reserve changes | Extreme estimates | Ties excluded from vote comparison | Top 100 vs panel disagree |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| draftkings | spread | 134 | 15 | 44/119 | 30/119 | 0/670 | 6 | 14/128 |
| draftkings | total | 134 | 15 | 47/119 | 36/119 | 3/670 | 7 | 23/127 |
| draftkings | winner | 134 | 15 | 12/119 | 5/119 | 0/670 | 3 | 5/131 |
| fanduel | spread | 134 | 15 | 26/119 | 27/119 | 40/670 | 1 | 35/133 |
| fanduel | total | 134 | 15 | 43/119 | 42/119 | 7/670 | 1 | 30/133 |
| fanduel | winner | 134 | 15 | 17/119 | 9/119 | 10/670 | 1 | 4/133 |
| kalshi | spread | 144 | 16 | 44/128 | 39/128 | 11/720 | 1 | 14/143 |
| kalshi | total | 144 | 16 | 47/128 | 35/128 | 120/720 | 3 | 19/141 |
| kalshi | winner | 144 | 16 | 19/128 | 14/128 | 87/720 | 1 | 0/143 |

## Interpreting extreme estimates

Of 6,180 reserve slots, 278 have model estimates at or above 99.95%, which would round to 100% at one decimal place. 0 questions have estimates this extreme on both sides. A model estimate measures output conditional on decisive settlement. It provides no empirical accuracy evidence for this game.

| Algorithm | Estimates ≥99.95% |
|---|---:|
| Ridge | 139 |
| GaussianNB | 59 |
| BernoulliNB | 49 |
| LinearDiscriminantAnalysis | 29 |
| LogisticRegression | 2 |

A reliable check would apply the identical missing-field pattern to earlier held-out NFL seasons, compare reliability and paired losses against fully available inputs, and freeze any correction before 2025 selection. Keep current Week 15 projections unchanged. The US market has no eligible questions in this export.
