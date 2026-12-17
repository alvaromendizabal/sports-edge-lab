# Earlier lineup · How often do the replay leaders repeat?

**December 17, 2026 · 208 finals through Week 14 · 0 verified forward grades**

The [NFL Week 14 schedule](https://www.nfl.com/schedules/2026/by-week/week-14) ended with Jacksonville 27, Pittsburgh 9. All 208 scores for Weeks 1–14 agreed with the archived NFL and ESPN scoreboards. No additional game had finished when we checked the [Week 15 schedule](https://www.nfl.com/schedules/2026/by-week/week-15) before Thursday’s kickoff. The audit reconciled 22,464 settlements across four venues, three markets and nine cutoffs. Earlier cutoffs and later previews remain separate.

## Training source and selection

Each exchange has 1,204 matched specifications per sportsbook, market and deadline with compatible weekly inputs. We compared each book's fitted models using Kalshi prices for 2025 validation and the named exchange for the 2026 replay. Every spread and total in this comparison had 208 grades. No fallback supplied any of the weekly individual calls in this table.

| Venue | Market | Deadline | Training of replay leader | 2026 replay | Same fit in 2025 | 2025 leader in 2026 | 2026 price control |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Kalshi | Spread | 1 day | FanDuel | 140/208 | 163/285 | 119/208 | 120/208 |
| Kalshi | Total | 2 days | DraftKings | 127/208 | 150/285 | 103/208 | 116/208 |
| Kalshi | Total | 2 hours | DraftKings | 127/208 | 146/285 | 112/208 | 113/208 |
| Polymarket US | Spread | 2 hours | DraftKings | 139/208 | 166/285 | 118/208 | 119/208 |
| Polymarket US | Total | 2 hours | FanDuel | 129/208 | 153/285 | 114/208 | 115/208 |

The leaders were chosen after seeing results. The one-day Kalshi spread winner reached 140, six short of 146 for 70%. No total reached 140. Across the 36 exchange comparisons, the validation and replay top fives shared **4 of 180 places**. Each market on each exchange had one shared place across nine deadlines. A place means a fitted model in one specific panel. The validation ranking used correct predictions, then lower Brier score and a fixed identity. Replay ranking used correct predictions, then validation rank. This retrospective comparison across books keeps the original 2025 selections unchanged.

## All-Pro versus ensembles

We regraded 3 panel rules and 68 ensemble methods per panel. The 2025 leader in each group competed on the same contracts in 2026. Single-book benchmarks, substitutions and individual grades appear in the [deadline table](Cutoff-comparison.csv). The counts below compare selected panel and ensemble methods, including declared fallbacks. A positive average means more correct decisions per 208 scheduled games.

| Venue | Market | Panel ahead | Tied | Ensemble ahead | Average panel gain | Panel beat price control |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Kalshi | Spread | 5 | 2 | 2 | +3.67 | 5 of 9 |
| Kalshi | Total | 4 | 2 | 3 | +1.67 | 6 of 9 |
| Polymarket US | Spread | 5 | 1 | 3 | +0.78 | 2 of 9 |
| Polymarket US | Total | 5 | 0 | 4 | +0.11 | 6 of 9 |

**There is no reliable overall winner.** A second comparison selected each week’s rule using results through two weeks earlier, breaking ties in the original validation order. It started with the 2025 choice when no earlier results qualified. This lagged ensemble choice gained 2.22 correct Kalshi spreads per deadline and lost 2.33 totals compared with the fixed ensemble. The comparison was designed on exposed history and has no independent forward record.

The [paired comparisons](Panel-comparison.csv) keep the nine deadlines for each game together. They use all 16,384 sign assignments to the 14 weekly differences, assuming independent weeks with sign symmetry under the null. Holm adjustment covers the 40 comparisons across venues, markets and rule pairs. None passed a 5% threshold. The 1,872 exchange decisions per market refer to 208 games.

### Reading the tables

- **Cutoff comparison** gives correct counts. First individual is the original 2025 choice. AllPro and Ensemble are the original leaders within their groups. Only panel and Only ensemble count disagreements won. Fallbacks are included in group scores. Hindsight shows the best score after seeing 2026.
- Exchange-only columns compare the two training sources. Weekly refers to the replay leader among available weekly model profiles. Validation refers to the joint 2025 ranking in this audit. Broader best includes fits with unsupported weekly inputs. Empty fields for the two sportsbooks mean that the exchange transfer comparison does not apply. Each sportsbook retains its own settlement rules.
- **Panel comparison** counts deadlines ahead, tied and behind, with the mean difference in correct calls per deadline and the difference in accuracy on decisive grades. A push remains in the official count and leaves the graded count. No historical result qualifies as a new signed issue.
