# How close were the Kalshi prices to T−15?

The FBS season register contains 949 fixtures. It includes 901 completed games, 41 scheduled games with named teams and seven open postseason slots. Every completed game has a selected spread and total with a recorded quote within five minutes of the requested cutoff. The largest lead over the cutoff was 4 minutes 42 seconds for spreads and 4 minutes 44 seconds for totals. Eleven games lack two-sided winner evidence.

| Age of selected quote at T−15 | Winner | Spread | Total |
|---|---:|---:|---:|
| At the cutoff | 816 | 897 | 892 |
| More than 0, through 1 minute earlier | 13 | 1 | 7 |
| Over 1 through 5 minutes earlier | 47 | 3 | 2 |
| Over 5 through 15 minutes earlier | 2 | 0 | 0 |
| Over 15 through 60 minutes earlier | 3 | 0 | 0 |
| More than 1 hour earlier | 9 | 0 | 0 |
| Missing two-sided winner price | 11 | 0 | 0 |
| **All completed fixtures** | **901** | **901** | **901** |

Quote age equals the scheduled kickoff minus 900 seconds minus the recorded observation time of the selected pair. Each nonempty age is nonnegative. Each game contributes once to each market column. The longest winner quote age was 63 hours 45 minutes. The per-game CSV preserves every missing winner and records the age in seconds for each available pair. [Every completed game and its quote ages](quote-ages-by-game.csv) · [Source ledger at the audited revision](https://github.com/alvaromendizabal/sports-edge-lab/blob/d93c1e4b14e673c424ccd0c2219c084ca6164471/docs/fbs/v15/current/season-active.csv)

## Accuracy and market-wide proof

| Market | Latest observation at or before cutoff · best observed | Matched Kalshi | Fixed model | Market-wide exact panel · best observed | Matched Kalshi | Fixed model |
|---|---:|---:|---:|---:|---:|---:|
| Winner | 695/890 (78.09%) | 692/890 | 659/890 | 623/816 (76.35%) | 620/816 | 587/816 |
| Spread | 488/901 (54.16%) | 460/901 | 448/901 | 359/658 (54.56%) | 331/658 | 330/658 |
| Total | 480/901 (53.27%) | 447/901 | 427/901 | 336/606 (55.45%) | 300/606 | 284/606 |

Each market column grades identical games, contracts and settlements for the model and control. For spreads and totals, a quote recorded at T−15 establishes a timed observation on that line. Market-wide certification also requires a verified maximum-lower-payout selection over competing lines. That stronger proof covers 658 spread and 606 total menus. For winners the exact panel requires two-sided evidence for the team direction. An all-901 winner sensitivity using positive-volume last trades scored 704/901 for both unconditional model leaders and 703/901 for Kalshi. Eleven of those games lack opposing executable winner quotes.

Twelve winner settings tied at 695/890. The spread leader was the V173 confidence-gated joint-margin rule. The total leader was the V173 team residual rule. Both line leaders gained correct calls over their matched Kalshi controls, 28 for spread and 33 for total. Their paired week-bootstrap 95% intervals for the accuracy difference include zero. Selection used 2026 outcomes and no independent prospective grade establishes a proven best. [Registered model identities](../2026-12-08-observed-before-cutoff/registered-bounds/canonical-leaders.csv) · [Week-bootstrap intervals](../2026-12-08-complete-season-v178/matched-uncertainty.csv) · [Exact contract census](../2026-12-08-native-menu-recount/README.md) · [Full historical model and transfer audit](../2026-12-08-complete-season-v178/README.md)

[Same 890 observed and 471 strictly certified fixtures across all three markets](../2026-12-08-three-market-matched/README.md) · [Completed provider sweep for all 11 missing winner pairs · 50,099 observations](winner-source-audit.md) · [Current pregame picks, prices and issue times](../../forward/week.md) · [FBS dashboard](../../dashboard.html)
