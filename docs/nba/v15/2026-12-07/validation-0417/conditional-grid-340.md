# What unresolved Kalshi prices can change across the 340 finals

The native archive establishes the highest lower payout across the entire available menu on **259 spreads** and **126 totals**. Kalshi’s shorter-payout side was correct on 148/259 certified spreads and 72/126 certified totals. For the remaining fixtures, the registered conditional-price test gives the range of possible correct counts on the true market-wide selections.

| Kalshi control population | Spread, archived price bounds | Spread, one-cent sensitivity | Total, archived price bounds | Total, one-cent sensitivity |
|---|---:|---:|---:|---:|
| 337 games in the earlier study | 150–224 | 155–216 | 73–283 | 98–263 |
| 338 games with an exact observed incumbent | 150–225 | 155–217 | 73–284 | 98–264 |
| All 340 finals, allowing either outcome on each unpriced game | 150–227 | 155–219 | 73–286 | 98–266 |

All **1,685 prior target rows** retain their original fingerprint, selected ticker, cutoff, final score, control outcome and settlement outcome in the [1,700-row current ledger](exact-target-outcomes.csv.gz). Charlotte at Toronto added one observed incumbent per market. Its original exact source had 21/35 two-sided spread prices and 38/291 two-sided total prices. The 14 unresolved spread rivals and 253 unresolved total rivals all have dated contract terms and lifecycle metadata. None has archived price bounds. The frozen missing-price rule therefore permits either control grade on each Charlotte market. Brooklyn at Chicago and Golden State at New Orleans still lack an exact observed spread or total incumbent. Each contributes one unknown per market only in the 340-game sensitivity.

Of 12,479 unresolved rival observations across the priced games, 12,169 had authenticated price bounds and 310 lacked them. The one-cent sensitivity assumes a nonlocking one-cent grid where the original study has bounded prices. This run added zero market-wide line certificates. These ranges describe the possible accuracy of the market control. Model accuracy and original pregame issue grades are reported in the [matched validation scorecard](README.md).

[Current proof receipt](conditional-grid-340.json) · [Original receiving rules and 337-game result](../validation-0246/post-freeze-register-101-107.md)
