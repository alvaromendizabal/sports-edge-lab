# Does last week’s NBA evidence identify a better policy?

The weekly selector made **180/336 observed spread calls correctly**, two fewer than Kalshi. It made **189/336 observed total calls correctly**, choosing the identical side to Kalshi on all 336 games. The existing last-ten spread policy still leads the tested models at 186/336. The best total policy that changed any Kalshi calls still scored 180/336.

Every Pacific Monday at midnight, the NBA replay chose among the fixed shorter-payout control, the last-ten point forecast, its two-point market gate and the expanding probability pool. It used only the same season’s NBA contracts with both cutoff and native settlement strictly earlier than that Monday. It used the control until there were 20 such settlements and broke ties in the registered order. The candidates used the same exact T−15 contract. Missing inputs used their registered fallback. The last-ten score inputs retain their 48-hour availability assumption.

| Season | Market and target proof | Weekly correct / graded | Kalshi correct / graded | Weekly only / Kalshi only |
|---|---|---:|---:|---:|
| 2025–26 | Spread, observed | 542/1,071 | 561/1,071 | 104 / 123 |
| 2025–26 | Spread, certified | 96/179 | 99/179 | 0 / 3 |
| 2025–26 | Total, observed | 580/1,066 | 581/1,066 | 15 / 16 |
| 2025–26 | Total, certified | 108/198 | 110/198 | 2 / 4 |
| 2026–27 | Spread, observed | 180/336 | 182/336 | 61 / 63 |
| 2026–27 | Spread, certified | 141/257 | 146/257 | 13 / 18 |
| 2026–27 | Total, observed | 189/336 | 189/336 | 0 / 0 |
| 2026–27 | Total, certified | 133/248 | 138/248 | 5 / 10 |

The NBA adaptation of the December 7 NCAA weekly rule did not earn promotion. The 2024–25 line markets had zero verified grades. Certified and observed targets overlap. Current-season design and prior results were already visible. This study has zero independently issued grades. A bounded owner-input replay checked all 12 season/market/proof tasks. It reproduced all 3,691 held decisions and 153 weekly freezes on warm replay. Withholding a real settlement until the following year preserved all earlier weekly selections and sides.

[Receiving registration](weekly-selector-registration.json) · [Scores, uncertainty and fallback counts](weekly-selector-validation.csv) · [Weekly choices and lookback clocks](weekly-selector-freezes.csv)
