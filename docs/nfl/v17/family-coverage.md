# NFL model coverage through Q241

The 194-final Kalshi replay remains at 124/194 spreads by T−1h and 128/194 totals by T−5m. These are season-selected records. The work below measures training coverage and historical validation. It does not establish a new forward grade.

The [family ledger](family-coverage.csv) lists each method, its valid and scheduled feature subsets, ordinary fits, shuffled-label controls, output heads and repairs. One annual fit unit means one training call under the original runner's counting rule. A paired regression produces two outputs per unit. A classifier has separate training calls at each market's archived strike. A model package can contain multiple methods.

| Scope | Methods | Ordinary configurations | Ordinary annual fit units | Shuffled annual fits |
| --- | ---: | ---: | ---: | ---: |
| R218 spread laws | 2 | 32,736 | 163,680 | 20 |
| R218 total laws | 2 | 32,736 | 163,680 | 20 |
| R221 paired score models | 8 | 130,944 | 654,720 | 160 |
| R221 general classifiers | 20 | 20,460 | 300,762 | 0 |
| R221 general regressors | 22 | 22,506 | 111,507 | 0 |
| R221 lag-restricted methods | 48 | 130 | 1,923 | 0 |
| R221 weekly methods | 6 | 320 | 4,800 | 0 |
| R221 weekly methods with lag backup | 6 | 320 | 4,800 | 0 |
| Q241 nonlinear qualification | 8 | 2,816 | 14,080 | 40 |

## Recovered coverage

R218 completed 65,480 of 65,480 jobs including eight controls. Of those jobs, 50,633 were reused and 14,847 were new in that run. Each of five origins used 1,024 trees per fit. Both targets assigned shuffle controls to the randomized tree. A dedicated CART shuffle test remains open.

R221 used all 1,023 nonempty subsets of ten feature groups, four settings, two age weights and two target styles for each of eight score families. The 16,368 ordinary configurations per family each used five annual origins. The same feature subsets were tested for the 42 unrestricted auxiliary methods. Restricted methods preserve the required lag definitions or mandatory weekly inputs. Calibration and stacking methods needing an earlier validation fold omit 2022.

We reconciled 57,941 original checkpoints and 539 repaired checkpoints against all 58,480 expected identities. This includes 16,372 blocks each for the non-neural families, neural families and second-stage strategies, plus 9,364 auxiliary blocks. The original and repaired auxiliary operations total 423,856, including 64 shared backup fits. The backup applies only to winner screening for 69 eligible rows per pack. The ledger counts configurations in repaired packs by method. Those counts overlap across methods and must not be summed to estimate failed packs.

The second stage tested 55 rules for each of 16,368 ordinary score configurations, yielding 900,240 rule evaluations per market. These include inversions, calibration, voting, weighting, stacking, group combinations and omission tests. Counting auxiliary methods brings the R221 catalog to 1,183,445 inspected rows per market. Related rules can have identical predictions. These totals do not count independent forecasts.

## New qualification and gaps

Q241 completed 2,824 of 2,824 planned checkpoints, all new, across eight engines with no failures. It tested all singleton and leave-one-out feature subsets, all groups together and prior plus lag. That covers 22 of 1,023 valid subsets of the new nonlinear design. Each family has 352 ordinary configurations, one shuffled control and five origins. A full extension would add 16,016 ordinary configurations per family across 1,001 other subsets, or 640,640 annual fits across eight families. The 48 completed ensemble comparisons used common inputs on three subsets. This qualification had no 2026 outcomes or independent grades.

The historical study used earlier years to train each origin. The 2024 and 2025 eligible denominators were 250 and 251 for spreads and 248 and 254 for totals, excluding pushes. Aggregate accuracy gives equal weight to the two annual rates. No historical validation result changes a 2026 record.

The frozen R221 design audit reproduced all five fold digests, 5,115 feature-subset matrices and 160 dispatch probes. Of 272 regular-season rows in that design, 248 had both prior and lag clocks, 233 had a pregame weekly market clock, and 179 had complete market inputs, availability flags and finite levels. The other 54 clocked rows fail the market-input screen. The design marked 24 schedule rows pending. These are historical input checks. Every quote still needs its own evidence that each required input was present by observation time. Classifier probabilities remain tied to their archived strikes. Preserve the separate weekly locks, Circa and forward ledger.

## Repair verification across environments

We rescored the earlier out-of-fold predictions in all 539 repaired packages. The correct counts and denominators agreed in all 49,119 validation rows. All 1,617 package and market selections matched. The complete metric rows were numerically identical in 48,077 cases. The other 1,042 differed by at most 2.23 × 10⁻¹⁶ in a rate or loss. The original metrics remain in the record. This check used stored predictions and did not retrain the base models.
