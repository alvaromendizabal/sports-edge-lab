# NCAA basketball · 2026–27

**[Today and the next seven days](upcoming.md)** · [Selected contracts and policy leaders](targets.md) · [Men’s fixtures and evidence](ncaam/README.md) · [Women’s fixtures and evidence](ncaaw/README.md)

Season to date through 2026-12-07 00:50:15 UTC. The official ledger contains 1,990 men’s and 1,940 women’s completed fixtures. Each denominator below counts games in that particular comparison.

## Saved models against Kalshi

The R04 prediction partitions retain the original winner, margin, total and score models. These grades use saved outputs with zero new fits. Their historical input clocks could not be independently verified. Original pregame issues and their results appear separately below.

| Saved model and native comparison | Men, correct/graded | Women, correct/graded |
|---|---:|---:|
| Winner model, native winner settlement | 939/1,271 (73.9%) | 1,009/1,276 (79.1%) |
| Winner model, paired T−15 prices | 481/683 (70.4%) | 127/159 (79.9%) |
| Margin model, exact V14 spread | 2/3 (66.7%) | Unavailable (0 graded) |
| Total model, listed central total | 628/1,252 (50.2%) | 762/1,267 (60.1%) |
| Total model, both T−15 payouts at least 1.86 | 10/16 (62.5%) | 1/1 (100.0%) |
| Combined home and away scores, listed central total | 637/1,252 (50.9%) | 761/1,267 (60.1%) |

[Men’s model details](ncaam/saved_point_studies.json) · [Women’s model details](ncaaw/saved_point_studies.json) · [Men’s game-level model grades](ncaam/saved_point_grades.csv.gz) · [Women’s game-level model grades](ncaaw/saved_point_grades.csv.gz)

## All-game board policies

| Study | Men, correct/graded | Women, correct/graded |
|---|---:|---:|
| Directly matched native winner settlement | 950/1,346 (70.6%) | 972/1,364 (71.3%) |
| Winner with paired native T−15 prices | 481/721 (66.7%) | 117/167 (70.1%) |
| Selected V14 spread, saved margin or separate score-history fallback | 2/3 (66.7%) | Unavailable (0 graded) |
| Selected V14 spread issued by T−15 | Unavailable (0 graded) | Unavailable (0 graded) |
| Native total, listed central threshold | 638/1,323 (48.2%) | 813/1,355 (60.0%) |
| Native total, two-sided T−15 price selection | 11/18 (61.1%) | 1/1 (100.0%) |

The winner and listed-total rows combine previously recorded score forecasts with a chronological fallback replay. Each native outcome must agree with the official final. The listed central total uses the lower median of distinct native total thresholds open at the comparison time. The separately labeled T−15 total requires complete eligible price evidence. Totals and straight-up winners have their own denominators.

## Saved spread policies

Target `V14_T15_MIN186_UNCAPPED_R1`. The cutoff is scheduled tip minus 900 seconds. Both gross payouts must be at least 1.86 with no upper cap. Native YES and NO asks select one line for every policy. The shorter-payout control buys the side with the higher ask and selects native NO on an equal price. For source details and fixture hashes, use the league evidence links.

| Policy | Men | Women |
|---|---:|---:|
| Saved margin, direct | 2/3 (66.7%) | Unavailable (0 graded) |
| Saved margin with registered market fallback | 2/3 (66.7%) | Unavailable (0 graded) |
| Shorter gross payout | 0/3 (0.0%) | Unavailable (0 graded) |

Men’s spread coverage — 3 selected, 1 proven to have no qualifying pair and 1,986 unresolved among 1,990 completed games. The league scorecard breaks down missing schedule, menu and quote evidence.

Women’s spread coverage — 0 selected, 6 proven to have no qualifying pair and 1,934 unresolved among 1,940 completed games. The league scorecard breaks down missing schedule, menu and quote evidence.

## Original weekly picks

These archived issues use their original native tickers, lines and issue times under the preceding weekly protocol. They can be graded directly against Kalshi settlements.

| Earlier as-issued picks | Men | Women |
|---|---:|---:|
| Winner | 107/154 (69.5%) | 113/143 (79.0%) |
| Spread | 69/88 (78.4%) | 21/37 (56.8%) |
| Total | 40/98 (40.8%) | 42/70 (60.0%) |

The historical two-season V14 ranking is provisional because the native spread product postdates the 2024–25 validation window. Searching the current season can select a perfect tiny sample. Forward performance requires new, timely issued picks on subsequent verified targets.

The CSVs preserve cutoff times, model timing, named sides, point forecasts and source gaps. League accuracy files include matched control counts, discordant picks, uncertainty intervals, model trials and additional correct picks required for 70%.
