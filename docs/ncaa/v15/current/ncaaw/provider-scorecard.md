# Women’s observed Kalshi prices from The Odds API

5,786 announced fixtures and 1,958 finals. 826 historical responses covered 500 distinct requested T−15 timestamps. 247 matched fixtures had an event-level response that requested alternate lines. Each target retained the latest eligible provider snapshot, both opposing labels and its original update time. The two gross payouts reflect displayed provider prices.

| Market | Targets | Saved forecast correct / graded | Model vs shorter payout on matched rows | Full resolved leader |
|---|---:|---:|---:|---|
| winner | 133 | 19/24 | 19 vs 19 / 24 | T15_shorter_native · 114/133 |
| spread | 122 | 10/24 | 10 vs 12 / 24 | score5_plus_market_close · 69/122 |
| total | 191 | 20/30 | 20 vs 16 / 30 | earlier_date_score_shrink5 · 112/191 |

Each market uses its own denominator. Full resolved leaders were selected on the current season. The [registered policy scorecard](provider-validation.csv) includes direct and fallback support, disagreement counts, 95% Wilson intervals and the number of additional correct picks needed for 70%.

[Selected provider targets and clocks](provider-targets.csv) · [Matched rows](provider-validation-rows.csv.gz) · [All missing fixtures and inputs](provider-gaps.csv.gz) · [Source receipt hashes](provider-receipts.csv.gz) · [Three-market common rows](provider-scorecard.json)
