# X18-NBA-01 · Earlier games with similar pace and efficiency

**The transfer failed its validation gate.** Five minutes before tip, 1,154 of 1,322 games had eligible native Kalshi full-game totals. The other 168 are outside this native-only comparison. All 1,154 calls were direct. Provider-only offers did not replace missing native questions.

| How errors were estimated | Correct | Accuracy | Brier loss |
| --- | ---: | ---: | ---: |
| Shorter market payout | 611 | 52.95% | 0.2491 |
| All eligible earlier errors | 604 | 52.34% | 0.2807 |
| Similar earlier games | 591 | 51.21% | 0.2861 |
| Earlier errors shuffled within slate | 596 | 51.65% | 0.2810 |

The score forecast used NBA team and opponent strength, shooting, possessions, workload and schedule history. To test a hypothesis from football we changed how earlier forecast errors were assigned to each game. One version pooled 2,640 earlier out-of-fold errors, another used nearby games by pace, efficiency, shooting, possession and turnover history. A third shuffled residuals within earlier slates before the neighbor lookup. All three estimated the probability that combined points would exceed the same half-point threshold. The market comparator used both quoted payouts.

The local estimate won 24 calls that pooling missed and lost 37 calls that pooling got right. That is a change of −1.13 percentage points. The 95% interval across 201 slate blocks was −2.45 to +0.24 points, using 4,999 resamples. The placebo outscored the local estimate. There was no aligned immutable incumbent for a production comparison. No recommendation advances.

See [totals](totals.csv), [calibration by probability band](calibration.csv) and [paired outcomes](paired.csv). The last file reports two-sided exact tests adjusted by Holm across five comparisons. These results cover reconstructed 2025–26 questions only.

The separate X18-NBA-02 test requires earlier native one-hour Kalshi total questions for a direct Over classifier. The training archive had none. This comparison remains blocked. DraftKings offers stay in their own market study.
