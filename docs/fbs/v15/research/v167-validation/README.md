# FBS 2026 validation using the subscribed odds archive

V166 is the newest completed production owner. Its verified return covers 901 finals, 41 named upcoming fixtures and seven pending postseason slots. [Production receipt](../../execution-latest.md) · [Season census](season.csv) · [V156–V158 recovery](../2026-12-07-owner-audit/owner-recovery.json)

## What the paid feed supplied

We matched all 901 finals to The Odds API, retrieved 355 historical snapshots and checked 387 individual historical alternate-market requests. DraftKings returned paired spreads and totals for all 901 finals and paired moneylines for 811. The provider returned featured Kalshi pairs for 720 winners, 630 spreads and 765 totals. Its snapshots preceded kickoff minus 900 seconds by 24–264 seconds. It returned both earlier prices for 1,314 of the 1,681 disputed rival tickers. No earlier price established an exact native target. Historical V15 ranking continues to maximize the smaller of the two native gross payouts with no floor or cap.

[Source receipts and coverage](provider-source-coverage.md) · [All disputed rival tickers](rival-vendor-proof.csv.gz) · [Native upcoming market inventory](all-upcoming-native-catalog.json)

## Held 2026 accuracy on the same native contracts

| Population | Fixed FBS | Highest observed FBS | Matched comparisons (model / native Kalshi) |
|---|---:|---:|---|
| Winner | 670/901 | 704/901 | Leader range 590–593 / 591 on 780 original pairs; 620–621 / 620 on 816 expanded pairs |
| Certified spread | 330/658 | 354/658 | 354 / 331 on 658 |
| Certified total | 284/606 | 336/606 | 336 / 300 on 606 |
| Observed spread | 446/897 | 482/897 | 482 / 458 on 897 |
| Observed total | 422/892 | 469/892 | 469 / 444 on 892 |

The highest observed rows use 2026 selection. The prior-season-selected conference and sportsbook-feature rules scored 693/901 winners, 333/658 certified spreads and 288/606 certified totals. Pricing the earlier provider Kalshi main-line signal on the actual certified native contract scored 337/658 spreads and 305/606 totals against 331 and 300 for the native control. Missing or tied provider signals use the registered fixed fallback.

[570 annual feature/model cards and paired ablations](book-conference/README.md) · [24 provider and model scorecards](provider-validation.json) · [Native decisions](provider-native-decisions.csv.gz) · [Full sportsbook-line grades and pushes](sportsbook-decisions.csv.gz) · [Independent regrade](provider-replay-check.json)

## Every completed fixture in the denominator

Even without the identity of the best-priced strike, the result of a fixed forecast is known when it has the same grade on every still-possible contract. This keeps all 901 fixtures in the analysis and preserves separate certified strike counts.

| Fixed ridge model | Certified correct | Known correct / wrong among remaining games | Still ambiguous | Full-season correct bounds | Required for 70% |
|---|---:|---:|---:|---:|---:|
| spread | 330/658 | 70 / 75 | 98 | 400–498/901 | 631 |
| total | 284/606 | 71 / 89 | 135 | 355–490/901 | 631 |

[Game-by-game proof](native-outcome-bounds.csv.gz) · [Contracts considered](possible-contracts.csv.gz) · [Model and Kalshi interval scorecards](native-outcome-bounds.json)

## Pregame publication

All 41 named games have winner, signed spread and total forecasts using their saved football score distributions at the available DraftKings main lines. Each row includes both source and issue clocks, model identity, push probability and projected score. The same board shows the seven participant slots. All 123 picks (unavailable public artifact; original target: `/alvaromendizabal/sports-edge-lab/blob/main/docs/fbs/v15/forward/pregame-20261207T235439Z-draftkings/README.md`) · [Native Kalshi week](../../forward/week.md)

[Refreshed 41-game board with exact quote and issue clocks](../../forward/pregame-20261208T000239Z/README.md) · [79-entry transfer audit](final-audit/README.md) · [Native event and settlement reconciliation](final-audit/native-source-reconciliation.md) · [Source-level reproduction guide](book-conference/reproduce/README.md)
