# Women’s observed Kalshi prices from The Odds API

5,786 announced fixtures and 1,958 finals. 826 historical responses covered 500 distinct requested T−15 timestamps. 269 matched fixtures had an event-level response that requested alternate lines. Each target retained the latest eligible provider snapshot, both opposing labels and its original update time. The two gross payouts reflect displayed provider prices.

| Market | Targets | Saved forecast correct / graded | Model vs shorter payout on matched rows | Full resolved leader |
|---|---:|---:|---:|---|
| winner | 149 | 21/26 | 21 vs 21 / 26 | T15_shorter_native · 128/149 |
| spread | 130 | 11/25 | 11 vs 12 / 25 | score5_plus_market_close · 75/130 |
| total | 213 | 22/32 | 22 vs 17 / 32 | earlier_date_score_shrink5 · 123/213 |

Each market uses its own denominator. Full resolved leaders were selected on the current season. The [registered policy scorecard](provider-validation.csv) includes direct and fallback support, disagreement counts, 95% Wilson intervals and the number of additional correct picks needed for 70%.

[Selected provider targets and clocks](provider-targets.csv) · [Matched rows](provider-validation-rows.csv.gz) · [All missing fixtures and inputs](provider-gaps.csv.gz) · [Source receipt hashes](provider-receipts.csv.gz) · [Three-market common rows](provider-scorecard.json)
