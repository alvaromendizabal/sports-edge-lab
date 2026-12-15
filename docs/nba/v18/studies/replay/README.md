# NBA 2026–27 historical replay supplement

**December 15, 2026.** This check uses the original V18 selections frozen on 2025–26 validation. The 370 previously exposed games and the 11 appended finals stay separate. There are **zero verified forward issues**. The supplement leaves the original release, elections and qualification unchanged.

## What changed

An older archive contained more of the Kalshi minute menus and one dated DraftKings snapshot from The Odds API. For each question we kept the latest eligible observation at or before its own deadline. The Kalshi pair had to belong to one contract at one time. The earlier price was retained when two records differed only in their source proof. At equal times the existing rule favors native quotes, then the contract with the higher smaller payout, the higher larger payout and finally the contract ID in ascending order.

- For Kalshi, 3,401 observations moved closer to their deadlines. Another 490 changed contracts at the same observation time.
- The DraftKings snapshot supplies 90 earlier prices on **four games**. Its age at the cutoffs ranges from 16 minutes 33 seconds to 29 hours 11 minutes 33 seconds. Eighty-four prices have eligible 2025–26 selections. Six lack them. A reused quote can appear across multiple cutoffs.
- Historical recovery cannot establish that a prediction was issued on time. Changes in the contract or line can change the question being scored. The tables make no claim of a model improvement.

## Coverage

The 381 finals produce 45,720 questions across four venues, three markets and ten cutoffs. We found 7,254 exact and 1,537 earlier prices, 2,231 late-only records, 34,494 missing records and 204 held for missing schedule evidence. Of 8,791 timely rows, 1,694 have no eligible frozen selection. Each of the five slots covers 7,097 direct questions with no fallback. No push occurred. FanDuel and Polymarket US had no timely support.

The remaining 850 scheduled games have 102,000 questions. At the sealed clock 101,388 deadlines were pending, 585 lacked a price, 24 had schedule holds and three had earlier prices. None were graded. Unassigned future postseason dates remain outside this schedule.

## Frozen first selections on matched questions

Counts pool repeated cutoffs and can include different selected models by cutoff. Percentages would exaggerate the precision of the four-game DraftKings sample. No cutoff or model was chosen using these results. Neither spread nor total accuracy of 75% has been established.

| Cohort | Venue | Market | First selection | Matched market |
| --- | --- | --- | ---: | ---: |
| Original 370 | Kalshi | Winner | 951 / 1,444 | 954 / 1,444 |
| Original 370 | Kalshi | Spread | 1,302 / 2,703 | 1,420 / 2,703 |
| Original 370 | Kalshi | Total | 1,416 / 2,704 | 1,512 / 2,704 |
| Original 370 | DraftKings | Winner | 21 / 28 | 14 / 28 |
| Original 370 | DraftKings | Spread | 19 / 28 | 14 / 28 |
| Original 370 | DraftKings | Total | 17 / 28 | 0 / 28 |
| Appended 11 | Kalshi | Winner | 8 / 8 | 8 / 8 |
| Appended 11 | Kalshi | Spread | 44 / 77 | 35 / 77 |
| Appended 11 | Kalshi | Total | 54 / 77 | 21 / 77 |

## Files and verification

- [by-source.csv](by-source.csv) gives the full 2026–27 scheduled census by venue, market, cutoff and source. Use merged rows for totals. Native and provider rows overlap. The nearest later observation is diagnostic only.
- [coverage.csv](coverage.csv) reconciles each cohort and all 120 combinations per cohort. Direct counts are per slot.
- [top-five.csv](top-five.csv) preserves validation order. Slots skip duplicate decisions, so the original validation ranks may have gaps. Accuracy and Brier scores are fractions. The paired percentage-point intervals use 999 resamples of whole date slates. A single date has no interval. Market decisions use both quoted sides and the frozen tie rule.
- [revisions.csv](revisions.csv) groups first selections by price change. An unchanged question can have different earlier price history.
- [summary.json](summary.json) records the selection, price and policy hashes. We verified all 117 saved forecast vectors and reproduced all 35,065 original decisions across the five slots before reporting the revised scores. The capsule contained the selected model vectors only. This supplement does not recompute delegate votes.

No new training or source credits were used. No prices were moved between venues. Scores reflect historical settlement at the registered winner predicate, signed spread or total. These checks do not establish real-time tradability.
