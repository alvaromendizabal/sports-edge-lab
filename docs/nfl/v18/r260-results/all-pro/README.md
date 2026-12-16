# NFL R260 | What the ensembles added

**The team logistic model beat the frozen individual leader on 36 of 40 winner panels.** The validation-weighted vote won 22 spread panels and the ridge stack won 25 total panels. None of the 12,000 individual replay rankings reached 156 correct across 208 finals.

## 2026 historical replay

Each market repeats the same 208 finals at ten cutoffs and four venues. A panel is one venue, market and cutoff. The table compares correct picks on identical graded questions within each panel, then sums across panels. These counts include repeated games and cannot measure independent forward performance.

| Method | Winner / 7,485 | Spread / 6,383 | Total / 6,468 |
|---|---:|---:|---:|
| Venue favorite | 5,077 | 3,208 | 3,317 |
| Frozen individual #1 | 4,824 | 3,366 | 3,291 |
| Popular vote | 5,113 | 3,481 | 3,267 |
| Equal-family vote | 5,098 | 3,479 | 3,279 |
| Validation-weighted vote | 5,103 | **3,482** | 3,273 |
| Family mean | 5,072 | 3,397 | 3,412 |
| Weighted family mean | 5,066 | 3,400 | 3,396 |
| Complementary pair | 5,111 | 3,259 | 3,282 |
| Ridge stack | 5,084 | 3,318 | **3,415** |
| New team mean | 5,102 | 3,412 | 3,352 |
| New team convex blend | 5,107 | 3,422 | 3,380 |
| New team logistic stack | **5,133** | 3,430 | 3,402 |

The leading combinations scored **68.58%** for winners, **54.55%** for spreads and **52.80%** for totals on graded questions. The three totals votes trailed the venue. All methods carried over from R259 had unchanged correct counts on matching panels. Compared with the R259 ridge stack, team logistic gained 49 winner and 112 spread picks but lost 13 totals picks.

### How much independent information did the models add?

All 33 algorithm families participated in every election. The votes drew 2,950–3,299 delegates. The new teams used 82–98 models per election, up to three per family. A second or third member needed a different feature set, at least 5% disagreement and better combined probability error on earlier training folds. The logistic stack learns how much to trust each family when they disagree.

The three votes agreed on 19,583 of 20,336 graded questions (96.3%). The three new teams agreed on 17,506 (86.1%). All ten combinations missed the same 4,290 questions. Reweighting identical votes cannot fix those errors.

On **2025 validation**, removing the Perceptron from the logistic team cost 51 correct winner picks across 30 panels. Removing TensorFlow improved spread picks by 43 and removing Nearest Centroid improved totals by 48. These effects depend on the other members and the market. They cannot be added together.

## Historical standouts among the frozen 100 per panel

| Market | Venue and cutoff | Model and validation rank | Correct / finals | Graded | Venue correct |
|---|---|---|---:|---:|---:|
| Winner | DraftKings, 45 min | AdaBoost #93 | 152/208 | 207 | 139 |
| Spread | Kalshi, 1 day | Huber #68 | 136/208 | 208 | 120 |
| Total | Kalshi, 10 min | Orthogonal Matching Pursuit #24 | 132/208 | 208 | 102 |

These are retrospective maxima by correct count. The winner used passing, pressure, rushing, rest, coaching and turnover variability. The spread model used earlier training errors, opponent comparisons, rest and coaching. The totals model used passing, pressure, rushing, rest, coaching and scoring opportunities. All three incorporated the contract and both payouts. No replay result changed the frozen order or cutoff.

## Coverage and verification

Validation used 285 games across 90 panels, with 24,333 of 25,650 questions graded. Polymarket US used only FanDuel for selection and only its own prices for replay. Other venues used their own prices for both stages.

| 2026 venue | Official slots | Graded | Missing or late | Tie or push |
|---|---:|---:|---:|---:|
| Kalshi | 6,240 | 6,228 | 2 | 10 |
| DraftKings | 6,240 | 6,173 | 0 | 67 |
| FanDuel | 6,240 | 6,202 | 0 | 38 |
| Polymarket US | 6,240 | 1,733 | 4,507 | 0 |
| **All** | **24,960** | **20,336** | **4,509** | **115** |

Every replay panel accounts for 208 finals, including PIT–JAX once. Held questions stay visible and receive no grade. The audit checked archive and file hashes, the election freeze, matched question fingerprints and the recorded choices against archived grades. All 12,000 historical ranks reproduced, covering 2,033,600 graded and 462,400 held model-game entries.

- [Scoreboard](scoreboard.csv) and [panel scores](panel-scores.csv) compare validation and replay separately. Wins, ties and losses count panels. Gains and lost picks count questions. The best-of-five comparator takes the highest individual score in each panel after grading. New team mean, convex and logistic use R259 mean, weighted and ridge as references respectively.
- [Historical five](historical-five.csv) and [historical 100](historical-100.csv) include model IDs, feature explanations, frozen ranks and replay ranks. Ties favor the earlier frozen rank.
- [Coverage](coverage.csv), [family seats](family-seats.csv) and [disagreement](disagreement.csv) show support, training membership and common errors.
- [Validation removals](validation-removals.csv) summarizes 20,790 comparisons. Positive net correct means the full stack scored higher than the version trained without that family.
