# NBA sport-only fallback on all 340 finals

The T−120 basketball-only score with a designated home or under fallback got 205/340 winners (60.3%), 163/340 spreads (47.9%) and 164/340 totals (48.2%). Kalshi got 226, 185 and 195 correct on the same contracts. All 340 fixtures had all three selected quotes, so the no-price population among these completed games was empty. This comparison deliberately excluded price from the decision rule. A spread or total still needs its contract threshold. [Registered design](ncaa201-202-registration.json) · [All 1,020 model decisions](sport-only-decisions.csv)

| Market | Retrospective model | Kalshi | Archive score correct / used | Cold fallback correct / used | Model only / Kalshi only |
|---|---:|---:|---:|---:|---:|
| Winner | 205/340 | 226/340 | 196/319 | 9/21 | 23 / 44 |
| Spread | 163/340 | 185/340 | 156/319 | 7/21 | 71 / 93 |
| Total | 164/340 | 195/340 | 158/319 | 6/21 | 65 / 96 |

NCAA register entries 201 and 202 used an earlier committed component, followed by the saved sport forecast, then a cold-start default. This NBA arm measures the sport-forecast and cold-start stages. The input is the fixed raw NBA basketball-only linear forecast documented by the earlier NBA receiving study, with market-default calls excluded from its direct-source lane. The model used a home-side position at the selected winner or spread contract, or under at the selected total, when the numerical score was absent. Every fixture, ticker, target fingerprint, orientation and settlement matched the existing production ledger. The published decisions are retrospective and have zero original ensemble issues. [Earlier NBA forecast registration](../../2026-12-08/registered-194/registration.json) · [NCAA donor study](../../../../ncaa/v15/research/2026-12-08-archive-committees-200/)
