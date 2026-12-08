# Additional validation for spreads and totals

The 2025 preseason point-error study used both graded spread and total contracts plus the actual score from 125 prior-season games. For each team it compared actual points with points implied by the paired spread and total. Each 2026 weekly freeze could choose among 36 registered score adjustments per market. All 193 graded spreads and all 193 graded totals remained in each observed denominator.

| Market and population | Prespecified model | Earlier-settled selector | Best reviewed setting | Matched Kalshi |
|---|---:|---:|---:|---:|
| Spread, all observed | 99/193 | 96/193 | 103/193 | 100/193 |
| Spread, market-wide certified | 89/178 | 87/178 | 93/178 | 91/178 |
| Total, all observed | 104/193 | 104/193 | 107/193 | 101/193 |
| Total, market-wide certified | 96/175 | 96/175 | 98/175 | 89/175 |

The best confirmed study scores remain 116/193 for spreads and 112/193 for totals. This additional test yielded 14,282 held decisions, 148 scorecards and 26 weekly freezes. All training final scores were published September 9 before the first 2026 held-week freeze.

[Registration](point-residual-registration.md) · [Scores per setting](point-residual-scores.csv) · [Weekly freezes](point-residual-freezes.csv) · [Training fixtures and output hashes](point-residual-receipt.json) · [Source code](score_error_prior.py)

## Winner differences and exact observation times

The new weekly winner model changed ten of the 192 picks relative to the fixed shorter payout. Nine changes were correct. The matched games, directions, settlements, quotes and freeze times are available for inspection. The exact-price report separately recounts every named model on the native exact, earlier paid, earlier native and market-wide certified populations.

[Ten weekly winner disagreements](weekly-winner-disagreements.csv) · [Exact and earlier clock breakdown](exact-and-earlier.csv) · [Main validation](README.md)
