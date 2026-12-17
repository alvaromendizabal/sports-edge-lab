# NFL · The panel and 68 ensemble methods on 208 finals

December 17, 2026 · Historical replay through [Week 14](https://www.nfl.com/schedules/2026/by-week/week-14) · Zero independent forward grades

The new study used a smaller set of candidates. To measure what changed, we matched all 208 game IDs, the offers, controls, settlement rules and deadlines to the preceding study. Each procedure selected one of three All-Pro rules and one of 68 ensemble methods per panel on 2025 grades. Both exchanges used Kalshi for validation. Each venue used its own 2026 prices. The two sportsbook studies used their own prices in both periods.

## Which group did better?

Counts in the middle columns give the number of deadlines at which the panel beat, tied or trailed the selected ensemble in replay. The average difference is measured in correct calls per deadline across the same 208 games. The final column shows the number of times the panel beat the price control.

| Venue | Market | Ahead | Tied | Behind | Average difference | Beat price control |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Spread | 7 | 0 | 2 | +6.78 | 7 of 9 |
| Kalshi | Total | 4 | 0 | 5 | -0.56 | 3 of 9 |
| Polymarket US | Spread | 7 | 0 | 2 | +3.33 | 5 of 9 |
| Polymarket US | Total | 4 | 0 | 5 | -0.67 | 1 of 9 |
| DraftKings | Spread | 7 | 0 | 2 | +4.56 | 7 of 9 |
| DraftKings | Total | 7 | 0 | 2 | +0.89 | 2 of 9 |
| FanDuel | Spread | 5 | 0 | 4 | +2.89 | 8 of 9 |
| FanDuel | Total | 7 | 0 | 2 | +2.89 | 4 of 9 |

## What changed against the preceding study?

Each entry gives **better / tied / worse** across nine cutoffs for the corresponding 2025-selected role. Different training pools can change the elected rule and its inputs. Keep earlier historical leaders under their own identities. A change in the selected individual need not change the best compatible weekly projection.

| Venue | Market | All-Pro | Ensemble | First individual |
| --- | --- | ---: | ---: | ---: |
| Kalshi | Spread | 7/0/2 | 4/1/4 | 5/0/4 |
| Kalshi | Total | 0/0/9 | 3/1/5 | 5/0/4 |
| Polymarket US | Spread | 7/0/2 | 3/0/6 | 2/1/6 |
| Polymarket US | Total | 2/1/6 | 3/0/6 | 3/1/5 |
| DraftKings | Spread | 3/0/6 | 3/0/6 | 5/0/4 |
| DraftKings | Total | 2/0/7 | 4/1/4 | 6/0/3 |
| FanDuel | Spread | 4/0/5 | 5/0/4 | 7/0/2 |
| FanDuel | Total | 2/1/6 | 1/0/8 | 3/0/6 |

## Strength of evidence

Across 72 spread and total comparisons, **0** showed a difference between the selected groups at a 5% threshold after correction. We tested wins among disagreements using a two-sided exact McNemar test and applied Holm correction across all 72 tests. This diagnostic assumes independent games within each deadline. Weeks and teams overlap. The nine observations of a game are not nine separate games. The repeated use of known outcomes further limits what the results establish about future forecasts.

The audit regraded 1,594,944 decisions across 108 panels. A push keeps its place in the official 208 and is omitted from the decisive count. Declared fallback decisions count toward group scores and are listed separately. Hindsight picks the highest score after viewing the entire replay. The lagged diagnostic chooses within each group using games through two weeks earlier, with 2025 validation order for ties and empty histories. These alternatives cannot change signed calls.

[Selected methods and grades](Current-groups.csv) · [Cutoff comparisons](Current-results.csv) · [Paired diagnostics](Current-paired.csv) · [Prior and current scores](Previous-comparison.csv) · [Changes by market](Previous-summary.csv)
