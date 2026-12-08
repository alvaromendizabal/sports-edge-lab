# Earlier-settled Extra Trees direction test

The FBS receiver applied the NCAA men’s and women’s direct-or-inverse test to retained football score probabilities on the same FBS games and native contracts. Before each held week, it counted only earlier weeks whose settlements were already available by Monday Pacific. A tie retained the original direction. Each alternative kept the same shorter-payout fallback.

| Price evidence | Market | Original model | Fixed inverse | Earlier-settled nomination | Matched Kalshi |
|---|---|---:|---:|---:|---:|
| Within five minutes before or at T−15 | Winner | 655/878 | 223/878 | 655/878 | 680/878 |
| Within five minutes before or at T−15 | Spread | 449/901 | 452/901 | 435/901 | 460/901 |
| Within five minutes before or at T−15 | Total | 446/901 | 452/901 | 420/901 | 447/901 |
| Market-wide exact T−15 | Winner | 595/816 | 221/816 | 595/816 | 620/816 |
| Market-wide exact T−15 | Spread | 329/658 | 329/658 | 318/658 | 331/658 |
| Market-wide exact T−15 | Total | 302/606 | 304/606 | 266/606 | 300/606 |

The fixed inverse improved the selected tree’s total accuracy by six calls near T−15 and two at the exact cutoff. The earlier-settled orientation rule lost 26 and 36 correct calls relative to the original tree. These results did not displace the strongest existing totals policy. No refits were required. The experiment added no independently settled post-selection predictions.

[Registration](registration.json) · [All 18 paired scorecards](scorecards.csv) · [Live FBS dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site)
