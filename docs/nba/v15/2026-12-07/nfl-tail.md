# NBA validation of the NFL team-score tail

The registered half-market model won **195/336 observed spreads (58.0%)**, against **182/336 (54.2%)** on the same fixtures for Kalshi. It corrected 82 market misses and lost 69 market wins. On the proven-best spread contracts it won **151/257 (58.8%)** against 146/257, with 57 gains and 52 losses. All 336 and 257 forecasts were direct. This model needs another 41 observed spread wins to reach 70% at the current denominator. The paired Pacific-date 95% interval on the 13-call gain includes zero.

| Season and population | Model | Matched Kalshi | Direct | Model-only / Kalshi-only |
|---|---:|---:|---:|---:|
| 2025–26 observed spread | 571/1,071 | 561/1,071 | 456 | 97 / 87 |
| 2025–26 proven spread | 93/179 | 99/179 | 80 | 12 / 18 |
| 2026–27 observed spread | 195/336 | 182/336 | 336 | 82 / 69 |
| 2026–27 proven spread | 151/257 | 146/257 | 257 | 57 / 52 |

The receiver keeps each team's last eight eligible NBA scores and a five-game shrinkage prior built from up to 272 earlier NBA games. It freezes the history before the first eligible contract of each Pacific week. Current-season earlier results must have a score-confirmed native settlement and be at least 48 hours past scheduled tip. For the earlier validation seasons, only preceding seasons supply scores. One policy uses the estimated score probability alone, and the other gives it equal weight with the normalized two-sided native asks. Shorter gross purchase payout supplies the fallback when a required input is missing.

Across all three seasons, an implementation independent of the receiver reproduced every one of **10,310 held decisions**, including probabilities, direct/fallback labels, native control, final settlement and the inputs to all 50 weekly freezes. There were 5,155 unique contracts and 30 planned scorecards. Neither policy trained new weights. These are retrospective receiving results on a current-development-exposed campaign. The transferred policy has zero independent forward grades. [Preregistration](nfl-tail-registration.json) · [Matched results and uncertainty](nfl-tail-validation.csv) · [All freeze clocks](nfl-tail-freezes.csv) · [Every held decision](nfl-tail-decisions.jsonl.gz) · [Independent parity](nfl-tail-independent-check.json)
