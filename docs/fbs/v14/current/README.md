# FBS football · 2026 season

Updated Dec 06, 2026 04:22 PM PST. The season includes FBS–FCS games and postseason games as played.

[Upcoming picks and T−15 deadlines](upcoming.md) · [All completed games](season.csv) · [Market picks and settlements](markets.csv) · [Policy leaderboard](leaderboard.csv) · [Postseason schedule](postseason.csv)

| Measure | Correct / graded | Accuracy | 95% Wilson interval | Shorter-payout control on matched games |
|---|---:|---:|---:|---:|
| Straight-up winner · official finals | 678/901 | 75.2% | 72.3%–78.0% | — |
| Winner · native settlement, contract open at cutoff | 678/901 | 75.2% | 72.3%–78.0% | — |
| Winner · exact paired asks, all prices | 562/776 | 72.4% | 69.2%–75.5% | 587/776 |
| Winner · exact paired asks, both ≥1.86 | 23/34 | 67.6% | 50.8%–80.9% | 18/34 |
| Spread · exact V14 target | 287/544 | 52.8% | 48.6%–56.9% | 272/544 |
| Total · exact paired asks, both ≥1.86 | 181/365 | 49.6% | 44.5%–54.7% | 183/365 |

The table shows the best observed retained model in each market alongside its matched exchange control. The leaderboard identifies the policies and shows direct, fallback, missing and paired results. These historical picks are retrospective replays. The subset with verified paired purchase quotes can have a different difficulty from the full schedule.

| Coverage across completed games | Fixtures | Selected | Settled | Unresolved | Proved no pair |
|---|---:|---:|---:|---:|---:|
| Straight-up winner · official finals | 901 | 901 | 901 | 0 | 0 |
| Spread · exact V14 target | 901 | 544 | 544 | 279 | 78 |
| Total · exact paired asks, both ≥1.86 | 901 | 365 | 365 | 504 | 32 |
| Winner · exact paired asks, both ≥1.86 | 901 | 34 | 34 | 370 | 497 |
| Winner · native settlement, contract open at cutoff | 901 | 901 | 901 | 0 | 0 |
| Winner · exact paired asks, all prices | 901 | 776 | 776 | 125 | 0 |

## Spread selection and 70%

The sealed spread target is `V14_T15_MIN186_UNCAPPED_R1`. At scheduled kickoff minus 900 seconds, both unrounded reciprocal purchase asks must reach 1.86. There is no upper cap. Among qualifying contracts, minimize the larger absolute payout distance from 2.00, then their combined distance, then the native ticker. The shorter gross payout is the control, with ties assigned to native NO.

Spread validation had 0 graded games in 2024 and 94 in 2025. Two-season selection and sensitivity require grades from both seasons.

The selection-exposed search across 1,485 global recipes reached 293/544 (53.9%). It needed 88 additional correct picks on the same targets to reach 70%. Freezing a global recipe using earlier weeks gave 223/432 against 213/432 for the exchange control.

Choosing a separate recipe for teams with at least two observed games yielded 440/544 (80.9%) on the games used to choose it. Choosing each team's recipe with earlier weeks only yielded 214/432 (49.5%).

[Per-game target status, quotes and settlement](target-status.csv)

## Verified spread example

Dec 04, 2026 04:45 PM PST · Utah -1.5 at 0.5000 dollars (2× gross) and Texas Tech +1.5 at 0.5100 dollars (100/51× gross). The selected contract was `KXNCAAFSPREAD-26DEC04UTAHTTU-UTAH2` and ranked `2/51 2/51 KXNCAAFSPREAD-26DEC04UTAHTTU-UTAH2`. Utah 34, Texas Tech 33. Kalshi settled NO at Dec 04, 2026 09:18 PM PST.

## Weekly policy replay

25 registered recipes per market. Each weekly selection uses games with Kalshi settlement before the start of that week.

| Market | Earlier settled weeks | Selected using 2026 outcomes | Gross ask control |
|---|---:|---:|---:|
| spread | 277/544 (50.9%) | 296/544 (54.4%) | 272/544 (50.0%) |
| total | 189/365 (51.8%) | 191/365 (52.3%) | 183/365 (50.1%) |
| winner | 18/34 (52.9%) | 23/34 (67.6%) | 18/34 (52.9%) |
| winner_unrestricted | 582/776 (75.0%) | 588/776 (75.8%) | 587/776 (75.6%) |

[Coverage audit](coverage-audit.json) · [Missing quote queue](quote-recovery-queue.csv)

