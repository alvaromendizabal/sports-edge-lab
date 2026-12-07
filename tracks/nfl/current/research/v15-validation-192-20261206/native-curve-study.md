# Can prices on nearby strikes improve a side pick?

The 192 settled NFL fixtures supplied two independent comparisons. The target in each game was the frozen full-game Kalshi spread or total with the highest lower gross payout 15 minutes before kickoff. The market control bought the side with the shorter gross payout and chose native NO on a tie. No payout floor or cap applied.

| Policy | Spread correct | Matched Kalshi | Total correct | Matched Kalshi |
|---|---:|---:|---:|---:|
| Prespecified primary, half weight on neighboring strikes | 96/192 | 99/192 | 101/192 | 101/192 |
| Prespecified secondary, neighboring strikes alone | 86/192 | 99/192 | 105/192 | 101/192 |
| Primary, menu-wide target proven | 88/178 | 91/178 | 89/175 | 89/175 |
| Secondary, menu-wide target proven | 80/178 | 91/178 | 93/175 | 89/175 |

The two neighboring strikes around the frozen handicap or total each provided paired native purchase asks. For every usable contract we normalized the YES ask by the sum of its two asks as a modeling input. Interpolation excluded the chosen strike and all its equivalent representations. Opposite-team handicaps were expressed from the chosen team's perspective. The method used score frequencies from 1,648 prior-season NFL games, giving more weight to transitions over common winning margins and totals. All 192 spreads and 189 totals had two usable neighbors. The other three totals used the registered shorter-payout fallback. Every eligible game received a pick.

On the full observed population, the secondary totals policy gained 18 decisions on Kalshi and lost 14. The difference was +2.1 percentage points, with a 95% interval of −1.5 to +5.8 points when resampling NFL weeks. Its spread picks gained six and lost 19, a −6.8-point difference with interval −11.8 to −2.0. The primary policy lost three net spread decisions and tied Kalshi on totals. The secondary totals signal merits a frozen forward comparison. These results leave the incumbent in place.

The recipe was registered at 9:34 p.m. Pacific December 6, following prior inspection of the season. The two comparisons used one fixed recipe with no 2026 fitting. The prediction file was sealed before the separate settlement join. A validation test reversed every current-season settlement and reproduced every decision exactly. Changing the selected offer left the pure neighboring-strike estimate unchanged. These are retrospective held-out grades. Prospective superiority remains unestablished.

[Both registered policies](native-curve-registration.json) · [Matched performance and uncertainty](native-curve-validation.csv) · [Input, prediction and output hashes](native-curve-receipt.json)
