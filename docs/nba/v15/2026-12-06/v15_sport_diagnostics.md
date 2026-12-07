# NBA pace, lineup and total-probability checks

The frozen 60-minute histogram gradient boosting model supplied the total-score distribution for every selected final. For each native line, the comparison used the same fixture, Over/Under terms, score support, original fitted transform and final settlement. The anchor model last used a fitted label on June 19, 2024. Its later-acquired box-score inputs assume a 48-hour publication delay. Current-season results were already visible when the pace groups were registered.

| Total population | Raw score law | Stored isotonic calibration | Only calibrated correct | Only raw correct | Date-block 95% interval for accuracy change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Observed | 163/333 | 173/333 | 22 | 12 | −1.1 to +7.3 percentage points |
| Certified | 126/245 | 134/245 | 16 | 8 | −0.8 to +7.5 percentage points |

Isotonic calibration produced more correct sides and a worse Brier score on both populations. Observed Brier increased from 0.2633 to 0.2672, and certified Brier increased from 0.2590 to 0.2625. Both date-block intervals include zero. The matched tests supply no promotion decision.

The pace split uses the arithmetic mean of the teams’ two saved five-game possession proxies at the earlier feature cutoff. The threshold was fixed at 100 before looking at subgroup grades. Observed games at or above the threshold went from 99/200 to 104/200 after calibration, and games below it went from 64/133 to 69/133. The intervals for both groups include zero. The CSV contains the analogous certified results and the matched native market controls.

Eight completed fixtures had matching earlier score outlooks with a starter-status field. All eight reported no verified starter confirmation. The remaining 325 had no qualifying earlier outlook in that file. No source verified the publication time of a named confirmed lineup, so a lineup-effect estimate is unavailable. The feature inventory identifies possession, four-factor, rotation, opponent-adjusted and matchup inputs in the saved models. Named features do not establish how much each feature improved predictions.

[Registered comparison](v15_sport_diagnostic_registration.json) · [Matched results](v15_pace_calibration_diagnostics.csv) · [Lineup publication audit](v15_lineup_publication_audit.json) · [Saved feature families](v15_feature_family_scope.csv)
