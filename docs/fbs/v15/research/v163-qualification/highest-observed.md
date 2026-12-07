# Highest observed on comparable V163 validation rows

These are the highest counts observed across the V163 qualification scorecards on the fixed full population for each market and proof level. Each entry had to match the verified grade count, count of paired exchange asks, and exchange-control correct count. Every highest-scoring policy was also independently regraded row by row against the fixture ID, native ticker, target digest, authenticated result, and control orientation. Different winner policies can tie on all 901 finals and score differently on the 780 with paired asks. Selection uses 2026 outcomes and the results have zero independently settled issues for these policies.

| Market | Proof | Highest correct / graded | Accuracy | Matched model / Kalshi | Picks short of 70% | Highest observed policies |
|---|---|---:|---:|---|---:|---|
| winner | established | 704/901 | 78.1% | 592, 593 / 591 (780 games) | 0 | `dk_bias_saved_cdf`, `dk_graph_saved_cdf`, `native_calibration` |
| spread | certified | 337/621 | 54.3% | 337 / 315 (621 games) | 98 | `joint_margin_a57b871ec2a9` |
| total | certified | 293/559 | 52.4% | 293 / 271 (559 games) | 99 | `sport_calibration` |
| spread | observed | 482/897 | 53.7% | 482 / 458 (897 games) | 146 | `joint_margin_21be93b59987` |
| total | observed | 462/892 | 51.8% | 462 / 444 (892 games) | 163 | `opposite_score_edge` |

[Per-policy contract-set fingerprints](leader-contract-audit.json) · [Comparable V163 qualification policies and source scorecards](comparable-2026-scorecards.csv) · [Fixed model and matched Kalshi outcomes](coverage.csv)
