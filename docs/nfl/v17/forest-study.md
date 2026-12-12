# NFL forest comparison

Across the same 2024 and 2025 games, the existing leaders kept first place when each season counted equally. We trained eight additional Extra Trees and Random Forest variants using earlier seasons only. We fitted preprocessing separately on each training fold. Spread and Total use historical weekly lines. This is a validation study. It leaves weekly locks, replay selections and forward picks unchanged.

| Market | Best new variant | 2024 | 2025 | Equal weight | Existing leader | Rank of 73 |
|---|---|---:|---:|---:|---:|---:|
| Winner | Extra Trees, weekly, bootstrap | 180/254 | 163/253 | 67.65% | 68.83% | 4 |
| Spread | Extra Trees, weekly, full sample | 133/250 | 126/251 | 51.70% | 53.69% | 9 |
| Total | Extra Trees, weekly, full sample | 117/248 | 151/254 | 53.31% | 56.17% | 14 |

Total illustrates the sensitivity to recency. The new variant ranked first at 80% and 90% weight on 2025, but missed more often than it hit in 2024.

## Does Extra Trees beat Random Forest?

The prespecified comparison held lagged inputs and bootstrap sampling constant. Each 95% interval includes zero. We resampled whole weeks within seasons 25,000 times. These exploratory intervals reflect the fitted models and the two observed seasons. None of the 60 tests survived Holm correction at 5%.

| Market | Extra Trees minus Random Forest | Paired 95% interval |
|---|---:|---:|
| Winner | −0.20 pp | −3.29 to +2.97 pp |
| Spread | −2.00 pp | −6.19 to +1.98 pp |
| Total | −2.22 pp | −6.01 to +1.37 pp |

[All rankings and exclusions](held-73.csv) · [Paired differences in percentage points](forest-pairs.csv)
