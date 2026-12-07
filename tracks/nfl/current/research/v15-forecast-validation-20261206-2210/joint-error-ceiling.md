# Where the incumbent and Kalshi both missed
     
This is a hindsight calculation on fixed, matched 2026 validation contracts. It answers how many correct picks would be possible if someone already knew which side won whenever the incumbent and Kalshi disagreed. That information is unavailable at prediction time.

| Market | Line evidence | Both wrong | Maximum correct by choosing between the two | Correct needed for 70% | Additional shared misses to solve |
|---|---|---:|---:|---:|---:|
| Winner | verified winner | 58 | 133/191 (69.6%) | 134 | 1 |
| Spread | best observed | 67 | 125/192 (65.1%) | 135 | 10 |
| Spread | proven market-wide best | 62 | 116/178 (65.2%) | 125 | 9 |
| Total | best observed | 58 | 134/192 (69.8%) | 135 | 1 |
| Total | proven market-wide best | 54 | 121/175 (69.1%) | 123 | 2 |

The audit matched games and native tickers, checked selection cutoffs against the sealed target and reconciled all paired counts with the published scorecard. A two-way choice between existing picks cannot recover any game both missed. The companion CSV counts how often each preregistered alternate recovered one of those games and how often it missed a game both incumbents called correctly. Those two quantities describe different subsets of fixtures. They do not define a deployable switching rule.

[All pair counts and alternate decisions](joint-error-ceiling.csv)
