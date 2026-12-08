# FBS validation of historical votes and alternate-price calibrations

A saved football spread policy with a curve fallback graded **485/899** on the broad 2026 observed panel. Kalshi graded **460/899** on those same contracts. Its 177 model-only and 152 Kalshi-only correct decisions produced an unadjusted two-sided paired binomial p-value of 0.186. The policy was one of 227 prespecified alternatives. The roster and 2026 data had already been studied in previous releases. This result is an exploratory maximum. It supplies no unique proven-best model or production promotion.

| 2026 held panel | Market | Best of this study | Prior-season selector | Matched Kalshi |
|---|---|---:|---:|---:|
| latest available including cached native | winner | 678/874 | 669/874 | 677/874 |
| latest available including cached native | spread | 485/899 | 442/899 | 460/899 |
| latest available including cached native | total | 467/900 | 449/900 | 446/900 |
| native certified or established | winner | 593/780 | 583/780 | 591/780 |
| native certified or established | spread | 355/658 | 322/658 | 331/658 |
| native certified or established | total | 315/606 | 301/606 | 300/606 |
| native observed | spread | 483/897 | 442/897 | 458/897 |
| native observed | total | 463/892 | 445/892 | 444/892 |
| provider observed | winner | 583/765 | 582/765 | 578/765 |
| provider observed | spread | 330/630 | 308/630 | 330/630 |
| provider observed | total | 399/765 | 397/765 | 383/765 |

The 2025-selected route was frozen separately for each market before the first 2026 week. On the broad panel, it beat the 70 percent winner target and trailed the same-game Kalshi winner control. Spread and total remain below 70 percent. Earlier policies stay eligible in the owner’s full rankings. Overlapping panels cannot be added together. Missing underlying contracts stay outside these matched denominators.

## What was tested

- All 57 original-direction settings from the signed archive were rebound to game, contract, cutoff, quote and target digest. They span 17 families including feature masks, earlier selections, calibrated and point forecasts, ridge/tree models, graph features, joint margin models and pooling/blending policies. The shorter-payout benchmark was included once as control. A reversed-total setting remains an archival diagnostic.
- The replay applied the men’s and women’s NCAA alternative-line method using two or more other half-point strikes. The Odds API rows had to share the event, snapshot and market update. Spread and total required the signed held ticker and strike in that menu. The held strike was removed before fitting. Winner used sibling spreads at zero. Independent historical arms used previously saved native quotes at cutoff. All newly computed curves used the previously archived price observations. The private return retains the response and update times for each eligible row.
- The historical postseason margin and points scales used 310 distinct authenticated earlier game scores before 2025 and 319 before 2026. We tested fixed and robust logistic curves, half-market blends, and three routes per archived opinion including a disagreement fallback. A missing archived vote was never attributed to a new subscription-only contract.
- A separate ridge offset calibration used the normalized two-sided price, saved football score probability, archive-family consensus and the curve. Registered comparisons dropped single signal groups and each of the 17 families, tested single-family calibrations, and varied ridge strength. The 2026 fits used only validated native 2025 prior-season rows. Selection used prequential 2025 results and a strict settlement cutoff. Archived football base-model refits numbered zero.
- The 227 candidates generated 2,353,990 matched decisions on 16 market/season panels and 3,632 scorecards. An independent reader checked every decision, each timestamp and target identity against the frozen base, rebuilt the scorecards, and checked both directions of every paired disagreement. The earlier 112,658 late NFL decisions were independently restored from their published masks and weekly fitting records and reproduced 143 more scorecards.
- The donor ledger was read through entry 131 (blob `7da72ed8c5b4c2216428c8de92d8701f62a8f9e1`). The NBA alternate/earlier-price report at 124 and the NCAA alternate-archive registrations at 126–127 use the original NFL donor. The FBS outcomes here and the prior V171 earlier-price sensitivity document their FBS tests. The four NCAA weekly-expert and market-offset receipts at 128–131 use the two NFL procedures already tested on FBS in V171-late, whose per-game evidence is preserved here. Basketball coefficients, selections and season grades apply to their original competitions. A claim that all unregistered historical ideas have been validated would require a complete additional inventory.

[All 3,632 matched scorecards](scorecards.csv) · [Prior NFL supplement](../v171-late-nfl/README.md) · [Aggregate verification](verification.json) · [Preregistered study](registration.json)
