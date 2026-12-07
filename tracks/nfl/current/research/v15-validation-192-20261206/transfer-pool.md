# NFL test of the FBS probability pool

The FBS V160 study suggested comparing two ways to weight forecasts using past results. On 192 completed NFL games, both registered versions picked the same sides. Kalshi had two more correct winner picks, eight more correct spreads and sixteen more correct totals. Neither version advances as a challenger for the weekly picks.

| Market | Coverage | Correct / graded | 95% Wilson | Kalshi correct | Model alone / Kalshi alone correct | More correct for 70% |
|---|---|---:|---|---:|---:|---:|
| Winner | verified winner | 127/191 | 59.5%–72.8% | 129 | 4 / 6 | 7 |
| Spread | best observed | 91/192 | 40.5%–54.4% | 99 | 37 / 45 | 44 |
| Spread | proven market-wide best | 87/178 | 41.6%–56.2% | 91 | 37 / 41 | 38 |
| Total | best observed | 85/192 | 37.4%–51.3% | 101 | 37 / 53 | 50 |
| Total | proven market-wide best | 79/175 | 38.0%–52.5% | 89 | 36 / 46 | 44 |

We repriced authenticated, previously issued NFL score distributions first. These supplied twelve direct predictions per market. The other inputs were the NFL empirical scoring tail, the prior-season NFL scoring-and-rest model and normalized native purchase asks. Each team-winner, spread and total forecast refers to the same ticker and cutoff used to grade Kalshi. A missing expert takes the native probability on that target.

Before the first kickoff cutoff of each held week, each NFL expert received a weight inversely proportional to its earlier settled mean Brier score, after adding eight observations at Brier 0.25. The primary recipe used the expanding history. The second recipe used the latest 42 days. The registered set contained two recipes. The earlier FBS work supplied the method, while the probabilities and weights came from NFL sources. The new policy was designed after earlier 2026 results had been seen. Its weekly picks are retrospective chronological replays.

On the 46 earlier 2025 fixture-market grades, the primary challenger scored 11/16 winners, 8/15 observed spreads and 8/15 observed totals against Kalshi’s 11, 8 and 9. The 2024 archive contained no independently verified exact targets. A two-season historical winner remains undetermined.

[Registration](transfer-pool-registration.json) · [Matched validation, paired intervals and fallbacks](transfer-pool-validation.csv) · [Input and decision hashes](transfer-pool-receipt.json) · [FBS donor results](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/fbs/v15/research/v160/README.md)
