# NFL Monday-frozen spreads and totals

The new fixed spread rule picked 105/192 (54.69%) on verified exact-T−15 contracts. Kalshi picked 99/192 on the identical lines. The model corrected 37 market losses and gave up 31 market wins. Its totals counterpart picked 94/192 (48.96%) against 101/192. The 95% intervals for the model-minus-market advantage include zero in both markets.

| Market and quote cohort | NFL model | Matched Kalshi | Model-only / Kalshi-only | 95% Wilson accuracy interval |
|---|---:|---:|---:|---:|
| Spread, at or before T−15 | 106/193 | 100/193 | 37 / 31 | 47.87–61.78% |
| Spread, exact native | 105/192 | 99/192 | 37 / 31 | 47.62–61.57% |
| Spread, market-wide certified | 99/178 | 91/178 | 36 / 28 | 48.28–62.72% |
| Total, at or before T−15 | 94/193 | 101/193 | 29 / 36 | 41.75–55.71% |
| Total, exact native | 94/192 | 101/192 | 29 / 36 | 41.98–55.98% |
| Total, market-wide certified | 86/175 | 89/175 | 29 / 32 | 41.83–56.49% |

Each Pacific Monday, the rule measured how far earlier NFL settlements deviated from the probabilities implied by the verified paired purchase prices. For spreads, a team covering contributes a positive correction for that side and the opposite correction for its opponent. For totals, an Over updates both teams in the same direction. The single predeclared model used an 84-day half-life, eight prior games for shrinkage, and a correction multiplier of one, taken from the original NFL team-residual registration. Only dated, earlier-week, native same-contract settlements with signed orientations supplied history. All 193 available games in each market contributed to the observed scorecard. The fixed shorter-payout side supplied the registered fallback on three totals with tied prices or unsupported inputs.

The study reviewed 386 contract decisions across 28 market/week locks. Flipping 28 settlement labels in the November 30 held week left every decision and both weekly freezes in that week unchanged. Both lines were registered after other research had already examined 2026 outcomes. No new base models were fitted, and no original forward issues or proven-best promotion arose. On the fixed exact cohort the spread rule needed 30 more correct calls and totals needed 41 to reach 70%.

Use the owner's private validation ZIP in this chat for the matching source projections. After extracting it, run the following with the [replay source](replay_lines.py) in the current directory.

```bash
python3 replay_lines.py --inputs audit-inputs --output checked-lines
```

[Registration](registration.json) · [Six scorecards and paired week-bootstrap intervals](scorecards.csv) · [Weekly locks](freezes.csv) · [Verification and digests](verification.json)
