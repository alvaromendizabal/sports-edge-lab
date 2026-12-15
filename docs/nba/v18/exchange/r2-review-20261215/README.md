# NBA V18 · What changed in the full search?

**The full search gained 21 spread calls and 17 total calls over the earlier screen at five minutes.** Both comparisons use the same 2025–26 Kalshi questions. These are selected validation results. Neither market reached 75% here.

| Market | Full search | Earlier screen | Market control | Graded / scheduled | Ungraded | More correct for 75% on graded games |
|---|---:|---:|---:|---:|---:|---:|
| Spread | 653/1,230 (53.09%) | 632/1,230 | 620/1,230 | 1,230/1,322 | 92 | 270 |
| Total | 677/1,241 (54.55%) | 660/1,241 | 659/1,241 | 1,241/1,322 | 81 | 254 |

The full search and the original screen used identical validation contract records across all 120 combinations of venue, market and cutoff. Only 43 had eligible games. Both selected leaders made direct decisions at five minutes. Earlier quotes could be stale. The full search skipped its shuffled-label test because the grid exceeded the registered limit. The reported gains remain provisional.

### Where the changes came from

| Market and quote time | Full search | Earlier screen | Full only | Screen only | Gain in percentage points | 95% interval |
|---|---:|---:|---:|---:|---:|---:|
| Spread, exact | 609/1,134 | 593/1,134 | 161 | 145 | +1.41 | −1.88 to +4.78 |
| Spread, earlier | 44/96 | 39/96 | 9 | 4 | +5.21 | 0.00 to +10.26 |
| Total, exact | 619/1,134 | 603/1,134 | 119 | 103 | +1.41 | −1.28 to +3.96 |
| Total, earlier | 58/107 | 57/107 | 9 | 8 | +0.93 | −8.18 to +8.27 |

Each market picked up 16 correct calls on exact quotes. The intervals include zero. The [timing comparison](quote-timing.csv) separates every cutoff, including empty panels. It resamples whole calendar weeks 4,999 times with the same draws across markets and deadlines. Intervals are descriptive after selection. Intervals are blank when fewer than eight weeks are represented.

**Correction to the earlier screen.** The published pick vectors and comparison table agree. The earlier summary misstated the disagreement counts with the market. At five minutes the screen alone was right 261 times and the market alone 249 times on spreads. On totals the counts were 254 and 253. The [recount](r1-matched-check.csv) leaves all correct counts and denominators unchanged.

### A later cutoff can change the question

From 45 to 30 minutes before tipoff, the spread panel grew from 484 to 1,213 games and the total panel grew from 525 to 1,216. Just 64 spreads and 71 totals kept the same contract, source and both payouts. Among those 64 spreads the respective leaders got 32 and 25 right. Among the 71 totals they got 38 and 43 right.

The [108 consecutive cutoff comparisons](adjacent-cutoffs.csv) first separate games entering or leaving support. Common games are then classified by a change in the contract or schedule, a source change, a payout change or no change in those fields, in that order. Only the last group gets a paired rate comparison. Its quote time can differ. Each cutoff has its own selected leader. These differences cannot establish a lineup effect or the value of waiting.

## Which historical prices support a new experiment?

**X18-NBA-R2-PRICE** is a supplementary study on [25 supported panels](price-study.csv). It compares models with team data alone, the actual signed handicap or total where applicable, and both quoted payouts. A winner keeps its named predicate. Payout changes require a same-contract observation. The comparisons also examine interactions and the effect of removing information. Each question stays at its own venue.

- The [five-season training audit](training-support.csv) counted 19,347 timely paired observations among 774,480 game, venue, cutoff and market combinations. There were 169 pushes, leaving 19,178 binary training grades. Multiple cutoffs can represent one game.
- All qualifying pairs came from 2024–25. Kalshi supplied 330 winner observations at four deadlines and **zero** qualifying spread or total pairs. DraftKings supplied 19,017 observations at 21 panels. FanDuel and Polymarket US supplied none. These are archive gaps. They do not establish that a venue never offered a market.
- Those 25 panels had 24,076 validation observations in 2025–26. The other 18 supported validation panels had no matching training panel. The three required expanding price folds are unavailable, so this one-season comparison cannot enter the production election. The full R1 score search used payouts at prediction time only.

## Decisions from the five projects

| Project | Evidence from training and validation | NBA action |
|---|---|---|
| NBA | Adding availability estimates changed five-minute spreads by −5 correct on 1,085 and totals by +8 on 1,087. Both intervals crossed zero. Of 10,620 unavailable-player observations at 15 minutes, 6,317 fell outside the reference rotation. | Keep **X18-NBA-R2-ROTATION** separate. Isolate rotation changes, foul pressure and their interaction. Recheck timing with delayed reports. Whole-game foul pressure cannot establish the timing of late fouls. |
| NFL | The weekly-line study displaced none of the 20 leaders. Earlier one-hour margin calibration got 133/251 against 150/251 for the market. | Compare learning from prices with applying them only at prediction. Keep the pooled-error baseline. |
| FBS | A prior supplied coverage on 257 cold starts among 1,853 historical fixtures. No improvement survived multiplicity correction. The full season census was unverified. | Keep reserve coverage separate from direct accuracy. Defer a new reserve until its inputs and policy are frozen. |
| Division I men | Across three regular-season dates at 15 minutes, allowing shorter recent histories produced 46 vs 43 on 96 matched spreads and 54 vs 58 on 104 matched totals. Requiring four recent games yielded zero direct decisions. | Show how many games have enough earlier rotation history before evaluating performance. Keep the comparisons on common games. |
| Division I women | Five scoring models each had 5,624 historical validation grades in 2025–26. Their score-only records contained no matched native spread or total grades. | Keep the classifier blend blocked until there is sufficient NBA history for that exact contract. |

[Decisions, sources and falsifiers](decisions.csv) · [Prior comparisons](../r1-review-20261214/README.md) · [Review events](events.csv)

**X18-NBA-01 remains a negative result.** On 1,154 five-minute Kalshi totals, using errors from similar games scored 591, against 604 for pooled errors, 596 for randomized neighbors and 611 for the market. The randomized control beat the candidate. The earlier result is carried forward once, without another fit.

**X18-NBA-02 remains blocked.** The one-hour equal blend needs both a score distribution and an Over classifier trained on eligible native lines and payouts. None of the 6,454 NBA training games supplied a qualified one-hour Kalshi total. The new price comparison cannot substitute another venue.

**Numerical repair stayed local to the NBA.** Twelve full-search Theil–Sen configurations missed convergence in 16 training origins. A separate sensitivity check increased the iteration allowance. Nine configurations then completed all four origins. Three still failed one origin each. The 45 successful origin checks out of 48 do not change the original search counts, leaders or model selection. The earlier small price study recorded its own four Theil–Sen failures and six quadratic discriminant failures.

## Evidence boundary

The [December 15 source revision](https://github.com/alvaromendizabal/sports-edge-lab/tree/7b316713ab2dd85c4d2268b57dbb25e417a8ae2e) supplied 43 checked public files. The 266-row historical ledger and ten proposals were unchanged since the previous review. The NFL and NBA indexes authenticated eight and four prior events respectively. The other three indexes were absent at this revision. Where a recent publication used the test season, the review retained only earlier training or validation evidence. No cross-sport parameters, test outcomes or votes entered the NBA design.

The two new index rows are review decisions. They add no model fits or fresh grades. Results of individual local diagnostics remain with those studies. No private checkpoint or production approval advances from this review.

[Public source hashes](sources.csv) · [Prior event checkpoints](checkpoints.csv) · [Verification summary](checks.json) · [File checksums](SHA256SUMS.txt)
