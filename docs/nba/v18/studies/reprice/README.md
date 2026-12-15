# NBA V18 R1 · What changed when both prices entered the pick?

[All displayed models and variants](same-model.csv) · [Paired comparisons](paired-effects.csv)

Adding both payouts changed 69 spread picks and 56 total picks for the five-minute Kalshi validation leaders. On those disagreements the paired-price policy won 37–32 on spreads and 34–22 on totals. The gains were small relative to their uncertainty. The original choices remain frozen.

| Five minutes before tipoff | Spread | Total |
|---|---:|---:|
| 2025–26 graded / finals | 1,230/1,322 | 1,241/1,322 |
| Same forecast with posted line only | 648 correct | 665 correct |
| Both payouts included | 653 correct | 677 correct |
| Change in accuracy, percentage points | +0.41 | +0.97 |
| Paired 95% interval, percentage points | −1.00 to +1.73 | −0.24 to +2.17 |
| Same contract available at an earlier observation | 1,103 | 1,080 |
| Earlier implied price differed | 460 | 466 |
| Both payouts plus movement where available | 653 correct | 672 correct |
| Market control | 620 correct | 659 correct |
| Brier loss, line only | 0.28595 | 0.26706 |
| Brier loss, paired | 0.25781 | 0.25213 |
| Brier loss, market control | 0.24975 | 0.24898 |

Movement flipped six spread calls, gaining three and losing three. It flipped five total calls and lost all five. Paired prices improved the forecast probabilities on average as measured by Brier loss. The market still had lower loss in both panels. The paired spread leader chose home 517 times against 626 home covers. The paired total leader chose Over 602 times against 614 Overs.

## When reversing the total looked better

Five first-place validation policies used a reversed total. The two-day Kalshi result rose from 1 to 6 correct on only 7 games. At DraftKings two hours before tipoff, reversing the same forecast improved 265/594 to 329/594. The reversed forecast chose Over 445 times and the actual count was 298. Its Brier loss of 0.27728 exceeded the control's 0.24953.

The other three wins were copies of the same pattern. At 60, 45 and 30 minutes before tipoff, the same DraftKings model made identical decisions on the same 964 games and lines. The normal rule went 443/964 and the reversed rule went 521/964 at each cutoff. The deadlines differ, so these repeated decisions provide one comparison. None of these reversals establishes an independent gain. On the five-minute Kalshi total leader, reversing a line-only decision would have cut correct calls from 665 to 576.

## Reproduction and interpretation

The audit read 117 sealed score forecasts, matched every ordered market question to its archived terms, and reproduced every displayed side and Brier score across 415 slots. Those slots cover 43 validation panels and 40 historical replay panels in two separately exposed cohorts. Unsupported questions remain outside these comparisons. No new fits, selections, refits or forward grades enter the tables.

Each displayed forecast was held fixed and priced under every applicable rule, producing 1,405 records. A slot can share its forecast with another slot. **law** applies the observed signed line or exact winner predicate without payouts. **pair** adds both payouts. **move** also uses the prior observed price for the same contract when available. **reverse** takes the opposite total probability from the line-only forecast and honors the registered tie rule. R1 used prices at prediction time. This comparison cannot estimate the value of training on paired prices.

The 990 matched comparisons preserve the venue, market, line, settlement, deadline and games. Positive accuracy differences and negative Brier changes favor the first rule. Pacific slate dates form blocks for 1,999 bootstrap draws and two-sided sign tests. Tests use Holm adjustment within each cohort, including all 510 validation contrasts. No comparison survived the 5% threshold. These post hoc checks retain selection bias from the original search. A single slate has no interval. The 370 original and 11 later exposed finals count only as historical replay.
