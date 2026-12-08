# Men’s observed Kalshi prices from The Odds API

6,087 announced fixtures and 2,003 finals. 2,081 historical responses covered 498 distinct requested T−15 timestamps. 1,345 matched fixtures had an event-level response that requested alternate lines. Each target retained the latest eligible provider snapshot, both opposing labels and its original update time. The two gross payouts reflect displayed provider prices.

| Market | Targets | Saved forecast correct / graded | Model vs shorter payout on matched rows | Full resolved leader |
|---|---:|---:|---:|---|
| winner | 1108 | 104/154 | 104 vs 108 / 152 | earlier_date_score_shrink2 · 767/1108 |
| spread | 981 | 84/146 | 84 vs 74 / 144 | score5_plus_market_close · 506/981 |
| total | 1193 | 69/158 | 67 vs 87 / 156 | reverse_score5_total_else_market · 599/1193 |

Each market uses its own denominator. Full resolved leaders were selected on the current season. The [registered policy scorecard](provider-validation.csv) includes direct and fallback support, disagreement counts, 95% Wilson intervals and the number of additional correct picks needed for 70%.

[Selected provider targets and clocks](provider-targets.csv) · [Matched rows](provider-validation-rows.csv.gz) · [All missing fixtures and inputs](provider-gaps.csv.gz) · [Source receipt hashes](provider-receipts.csv.gz) · [Three-market common rows](provider-scorecard.json)
