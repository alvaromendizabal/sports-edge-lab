# NBA V18 · First exchange return

**The local uncertainty model lost 13 correct calls against the pooled alternative.** No change to production or to the earlier locked selections. This review covers two incoming studies from the [five-project review](../EXCHANGE.md). Three matched comparisons describe a single experiment and share the same 1,154 games. The fourth event records a blocked study.

## Five minutes before tipoff · X18-NBA-01

The scoring model estimated whether the final score, including overtime, would exceed the available Kalshi total. We compared errors in similar earlier games with all earlier errors and a control that shuffled those errors within earlier slates. Predictions for 2022–24 came from expanding earlier seasons. The residual comparison used 2023 and 2024 predictions calibrated only on earlier folds. No 2025 or 2026 outcomes went into fitting.

For 2025–26, 1,154 of 1,322 games had matched direct decisions across 201 slates. The other 168 games remained outside that comparison. All matched lines were exact or earlier reconstructions from native bid and ask observations. All four methods used zero fallbacks.

| Method | Correct | Accuracy | Brier loss |
|---|---:|---:|---:|
| Market | 611/1,154 | 52.95% | 0.2491 |
| Pooled errors | 604/1,154 | 52.34% | 0.2807 |
| Shuffled control | 596/1,154 | 51.65% | 0.2810 |
| Similar earlier games | 591/1,154 | 51.21% | 0.2861 |

The candidate alone got 24 games right and the pooled model alone got 37 right. The resulting difference was −1.13 percentage points, with a 95% slate interval from −2.45 to +0.24 and a Holm-adjusted p-value of 0.619 across five comparisons. The shuffled control also beat the candidate. No complete matched archived incumbent was available. A stored registration digest and prediction seal support this retrospective review. A separately verified registration timestamp was unavailable. The study earns zero forward grades.

## One hour before tipoff · X18-NBA-02

The proposed equal blend needs a direct Over classifier and a score-based probability on the same native contract. No corresponding one-hour Kalshi total was supported among the 6,454 training games. This study remains blocked. Reconsider it only after historical native lines and both payouts can be verified.

[Transfer events](events.csv) · [Matched results](totals.csv) · [Paired disagreements and uncertainty](paired.csv) · [Calibration](calibration.csv) · [Project exchange index](../index.csv)
