# Men’s observed Kalshi prices from The Odds API

6,087 announced fixtures and 2,003 finals. 2,081 historical responses covered 498 distinct requested T−15 timestamps. 1,283 matched fixtures had an event-level response that requested alternate lines. Each target retained the latest eligible provider snapshot, both opposing labels and its original update time. The two gross payouts reflect displayed provider prices.

| Market | Targets | Saved forecast correct / graded | Model vs shorter payout on matched rows | Full resolved leader |
|---|---:|---:|---:|---|
| winner | 1052 | 94/139 | 94 vs 99 / 137 | earlier_date_score_shrink2 · 733/1052 |
| spread | 931 | 74/132 | 74 vs 67 / 130 | score5_plus_market_close · 482/931 |
| total | 1131 | 64/143 | 62 vs 78 / 141 | reverse_score5_total_else_market · 570/1131 |

Each market uses its own denominator. Full resolved leaders were selected on the current season. The [registered policy scorecard](provider-validation.csv) includes direct and fallback support, disagreement counts, 95% Wilson intervals and the number of additional correct picks needed for 70%.

[Selected provider targets and clocks](provider-targets.csv) · [Matched rows](provider-validation-rows.csv.gz) · [All missing fixtures and inputs](provider-gaps.csv.gz) · [Source receipt hashes](provider-receipts.csv.gz) · [Three-market common rows](provider-scorecard.json)
