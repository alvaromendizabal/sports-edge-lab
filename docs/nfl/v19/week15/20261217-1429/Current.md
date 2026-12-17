# NFL · How the All-Pro Panel compares with 68 ensemble methods

**December 17, 2026 · Updated through 208 official finals · No verified forward grades**

The All-Pro Panel beat the selected ensemble at **seven of the nine Kalshi deadlines for spreads and seven for totals**. Its strongest selected Kalshi records were 129/208 on one-day spreads and 117/208 on two-hour totals. The total used three fallback calls. Neither result reached 140 correct or the 146 needed for 70%.

For each market and deadline we used 2025 validation to choose a panel rule from three alternatives and an ensemble from 68. Each then answered the same 2026 questions. Polymarket US used Kalshi validation and US replay prices. The other venues used their own prices. The [previous comparison](Previous.md) records the earlier lineup. Use the current table below for the new panel and ensemble counts.

| Exchange | Market | Panel ahead | Tied | Ensemble ahead | Average panel gain over ensemble | Panel ahead of market |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Spread | 7 | 0 | 2 | +4.67 | 4 of 9 |
| Kalshi | Total | 7 | 1 | 1 | +5.56 | 7 of 9 |
| Polymarket US | Spread | 3 | 0 | 6 | −2.33 | 4 of 9 |
| Polymarket US | Total | 6 | 0 | 3 | +3.56 | 4 of 9 |

The gain is the average difference in correct decisions per 208 games, with each deadline weighted equally. On Kalshi the panel also beat the original validation-selected individual at seven spread and seven total deadlines. The price control gives a stricter comparison on spreads. A panel can win against the ensemble while losing to the market.

## How reliable is the lead?

We checked all 108 panels across four venues, nine deadlines and three markets. Across the 72 spread and total comparisons, 53 panel scores and 58 ensemble scores changed from the previous study. The validation-selected individual’s correct count stayed the same in every one. All 1,594,944 combination decisions were regraded with no change to the game, price or settlement inputs. This verifies the arithmetic on an exposed replay.

We compared wins on disagreements between panel and ensemble at each deadline using a two-sided exact McNemar test. The smallest unadjusted probability was 0.0148. No contrast survived Holm adjustment over 72 comparisons at the 5% level. This diagnostic assumes independent game outcomes within a deadline. Shared teams and common weeks limit that assumption. Repeated deadlines do not constitute additional games. Independent prospective evidence is still needed.

An exploratory rule chose the best available member of each group through two weeks earlier and used the validation rank for ties or empty history. The lagged panel lost 2.22 correct predictions per Kalshi deadline in both markets against the fixed choice. The lagged ensemble lost 0.78 on spreads and gained 0.78 on totals. These results give no basis to replace the frozen policy.

[Every deadline and selected method](Current-groups.csv) · [Nine-deadline comparisons](Current-results.csv) · [Paired wins and uncertainty](Current-paired.csv)

The deadline table includes all 208 finals, separate graded counts, fallback counts, and the number correct for each method. The two hindsight columns show the strongest result within each group when the full 2026 season to date is visible. Lagged and hindsight columns are diagnostic. Historical grades and actual issued results remain separate.
