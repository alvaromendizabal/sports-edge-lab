# Did the NFL inverse Extra Trees total transfer to NCAA?

The answer on the observed college contracts was no. Men’s inverted forecasts scored 883/1,605 using the saved point direction or 882/1,605 using the receiving probability rule, against 881/1,605 for Kalshi and 900/1,605 for the reviewed college leader. The women’s inverse probability rule had one direct call and scored 325/519, against 326/519 for Kalshi and 332/519 for the incumbent. Nobody changed the served model.

The donor’s 122/192 exact NFL result used a raw football probability. Its input included two prior football seasons, rest and travel. The NCAA Extra Trees objects provided projected points and did not preserve that model or its football probability on a college line. The college sign reversal and separately labeled receiving probability can be calculated from the saved college predictions. For the probability, only residuals from the same object on at least 16 college fixtures settled before the Monday lock could be used. Earlier-snapshot and exact-cutoff rows were evaluated independently. [Receiving registration before grading](registration.md) · NFL donor (unavailable public artifact; original target: `../../../../../tracks/nfl/current/research/v15-owner-20261208-ranking/validation/README.md`)

| Division | Method on college totals | Full observed | Direct correct | Kalshi on direct | Exact, independently best | Certified, independently best |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Ordinary point estimate | 885/1,605 | 42/72 | 38/72 | 683/1,206 | 95/189 |
| Men | Inverse point direction | 883/1,605 | 40/72 | 38/72 | 681/1,206 | 97/189 |
| Men | Inverse probability, 0.45 | 882/1,605 | 4/5 | 3/5 | 0 direct | 0 direct |
| Men | Inverse probability, 0.50 | 882/1,605 | 4/5 | 3/5 | 0 direct | 0 direct |
| Men | Earlier-only weekly nomination | 881/1,605 | 3/5 | 3/5 | 0 direct | 0 direct |
| Women | Ordinary point estimate | 331/519 | 52/69 | 47/69 | 259/377 | 42/71 |
| Women | Inverse point direction | 296/519 | 17/69 | 47/69 | 225/377 | 40/71 |
| Women | Inverse probability, 0.45 | 325/519 | 0/1 | 1/1 | 0 direct | 0 direct |
| Women | Inverse probability, 0.50 | 325/519 | 0/1 | 1/1 | 0 direct | 0 direct |
| Women | Earlier-only weekly nomination | 326/519 | 1/1 | 1/1 | 0 direct | 0 direct |

Each displayed setting used the Extra Trees forecast at least once. On missing or ineligible college inputs it followed the paired market. The complete scorecards also retain all-fallback settings. Every score within a cohort uses identical game IDs, selected lines and outcomes. The 75 men’s and 52 women’s objects included both archive tracks. The final table contains 1,917 validation scorecards. The inverse 0.45 college rule had as few as five directly supported men’s decisions and one women’s decision. Every model’s fit clock, sample count, direct mask and fallback decisions are recorded. Model search is retrospective.

The best ordinary women’s Extra Trees result, 331/519 and 259/377 exact, had the same ballot as the reviewed rank-four model on all 519 decisions. The two saved objects with 331 produced identical ballots. The next-best materially different inverse policy left the served total rankings unchanged.

## Transfer entries checked through 225

- **223.** FBS received the NCAA strict-roster and common-proof studies from NCAA entries 221 and 222. The fixed college leaders were independently rerun on the new five-minute intersection. Men had 1,426 games and scored 1,034 winners, 814 spreads and 790 totals versus Kalshi’s 1,027, 795 and 775. Women had 272 games and scored 220, 170 and 170 versus 217, 170 and 167. Here all three market snapshots had to be no later than cutoff and within five minutes of it. On this dataset that restriction retained the full three-market observed intersection. [Earlier strictly certified and exact common tests](../2026-12-08-through-213/post213/README.md) · [FBS donor](../../../../fbs/v15/research/2026-12-08-v181-ranked-serving/strict-roster/README.md)
- **224.** The FBS point-head and forecast-origin audit uses the V148 football paired scoring means. NCAA archived college point forecasts and fixed-policy point-source errors are checked in the contemporaneous reviewed-policy study. The archived college holdout contains 195 men’s and 176 women’s original point forecasts. The FBS football coefficients are not college score sources.
- **225.** The study above tests the held college Extra Trees directions and earlier-settled weekly nomination. The NFL raw over probabilities, complete restored NFL probability tape, and the exact original 0.45 football estimator have no identical NCAA source. The wider NCAA family nomination and conditional score laws have independent receiver evidence. [Earlier NCAA distribution audit](../2026-12-08-through-213/post213/README.md)

The outcome reversal changed zero forecast or fallback masks after flipping all available totals in the final held week. The verifier reconstructed every reported correct count from the stored directions. No new subscription requests or base-model fits were used.

| Files | Men | Women |
| --- | --- | --- |
| Summary and cohort leaders | [Men](ncaam/summary.json) | [Women](ncaaw/summary.json) |
| All fixed and weekly scorecards | [Men](ncaam/scorecards.csv.gz) | [Women](ncaaw/scorecards.csv.gz) |
| Every held direction and direct mask | [Men](ncaam/votes.csv.gz) | [Women](ncaaw/votes.csv.gz) |
| Exact row order and outcomes | [Men](ncaam/contract-order.csv.gz) | [Women](ncaaw/contract-order.csv.gz) |
| Every common-fixture inclusion or gap | [Men](ncaam/five-minute-fixtures.csv.gz) | [Women](ncaaw/five-minute-fixtures.csv.gz) |
| All residual-calibration eligibility checks | [Men](ncaam/residual-locks.csv.gz) | [Women](ncaaw/residual-locks.csv.gz) |
| Held-week nominations | [Men](ncaam/nominations.csv) | [Women](ncaaw/nominations.csv) |
| Independent recount and outcome-reversal test | [Men](ncaam/verification.json) | [Women](ncaaw/verification.json) |

To reproduce locally, set `NCAA_REVIEWED_WORK` to the frozen owner runtime directory with the two division scorecard inputs, `NCAA_ARCHIVE_INPUTS` to the signed archive index ZIPs and prediction Parquet files, and `NCAA_SIGNED_INPUTS` to the registered signed division return directory. Run `python compare.py` followed by `python verify.py` in the owner environment.
