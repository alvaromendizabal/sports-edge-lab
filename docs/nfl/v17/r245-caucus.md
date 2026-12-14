# R245 · NFL family election

On the original 194 Kalshi finals, the published model leaders earned **124/194 spreads at one hour** and **128/194 totals at five minutes**. The table compares those same questions and lines. The election is retrospective and earned zero signed forward grades. Weekly selections and Circa remain separate.

| Market and cutoff | Published leader | Market control | Validation leader | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | 124/194 | 106/194 | 101/194 | 103/194 | 104/194 | 100/194 |
| Total · 5 minutes | 128/194 | 96/194 | 92/194 | 91/194 | 91/194 | 91/194 |

The validation leader is the highest-ranked single representative on the historical validation seasons. The published leader is the original model assigned to each archived panel. We retain its original prediction and settlement question.

## Pittsburgh at Jacksonville · early preview

Kickoff is scheduled for 8:15 PM Eastern on Monday, December 14. Each row uses a verified source observation and the inputs available by that observation. The numbers in parentheses are the counts for the home side or Over first, then the away side or Under. The vote share measures agreement. It does not estimate the chance of a win.

| Source | Market | Popular vote | Equal families | Validation points | Eligible delegates |
|---|---|---|---|---|---:|
| Kalshi | Spread | JAX -6.5 (25–12) | JAX -6.5 (4–0) | JAX -6.5 (5,178–0) | 37/800 |
| Kalshi | Total | Over 37.5 (33–0) | Over 37.5 (5–0) | Over 37.5 (6,298–0) | 33/800 |
| Kalshi | Winner | JAX (41–0) | JAX (4–0) | JAX (4,929–0) | 41/800 |
| DraftKings | Spread | JAX -6 (28–9) | JAX -6 (5–0) | JAX -6 (6,444–0) | 37/800 |
| DraftKings | Total | Over 37.5 (33–0) | Over 37.5 (5–0) | Over 37.5 (6,298–0) | 33/800 |
| DraftKings | Winner | JAX (41–0) | JAX (4–0) | JAX (4,929–0) | 41/800 |
| FanDuel | Spread | JAX -6.5 (25–12) | JAX -6.5 (4–0) | JAX -6.5 (5,178–0) | 37/800 |
| FanDuel | Total | Over 37.5 (33–0) | Over 37.5 (5–0) | Over 37.5 (6,298–0) | 33/800 |
| FanDuel | Winner | JAX (41–0) | JAX (4–0) | JAX (4,929–0) | 41/800 |

Kalshi, DraftKings and FanDuel observations were at 06:58:23, 06:58:09 and 06:58:30 UTC on December 14, respectively. The Kalshi winner question uses Pittsburgh YES and Pittsburgh NO. A Jacksonville call means Pittsburgh NO on that question. The five-day, two-day and one-day deadlines had passed. Later cutoffs still require fresh observations and a verified issue. Polymarket US lacks the required native evidence in this archive. See [family turnout and abstentions](r245-preview-turnout.csv).

## Original price coverage

The [archive audit](r245-ballot-coverage.csv) covers 74,100 possible price observations across 285 fixture slots, ten cutoffs, contract types and timing tracks. The December 12 snapshot contained usable quotes on 44,826 rows. Of those, 37,942 were graded, 6,618 were pending and 266 were excluded. We used all 44,826 to check availability and vote counts. A quote after deadline enters the closest-price comparison only. For the other 29,274 rows, 12,232 lacked a completed-game quote, 7,682 lacked a scheduled-game quote and 9,360 had no deadline yet. These repeated observations use the original archive date. The expanded replay incorporates additional completed games separately.

## Voters and turnover

The two spectral runs used identical feature groups, shared weekly inputs and chronological folds. A fixed multiscale Fourier map added nonlinear combinations of pregame features. R244 tested four configurations of each subset and R245 tested the other twelve. The combined grid covers all 1,023 nonempty subsets across four estimator settings, two recency choices and two target styles. The eight families each had 16,368 ordinary configurations.

R244 completed 32,736 ordinary batches and 64 shuffled controls. R245 added 98,208 ordinary batches and 192 controls. Together they produced 654,720 ordinary annual fits and 1,280 shuffled fits at five annual origins. All 256 control batches stayed outside the election. Applying eight decision rules to each ordinary batch yielded 1,047,552 candidate policies per market. The records for R244 and R245 remain separate.

| Market | Seats | Vacant | Distinct validation ballots | From R244 | From R245 | Feature subsets reused from R243 |
|---|---:|---:|---:|---:|---:|---:|
| Spread | 800 | 0 | 800 | 197 | 603 | 95 |
| Total | 800 | 0 | 800 | 203 | 597 | 82 |
| Winner | 800 | 0 | 800 | 252 | 548 | 127 |

The [delegate roster](r245-seats.csv) lists model identity, seat, annual counts, Brier loss, weights and validation rank. A returning subset counts once per family, even when another family used the same features. The spectral map changes every model's inputs relative to [R243](r243-caucus.md). The [turnover audit](r245-vote-coverage.csv) counts candidates rejected as near-duplicates, identical ballots or repeat subsets.

We compared direct and reversed decisions, logistic and isotonic calibration, and four historical error distributions. These use equal weights, recency weights, partially pooled line categories or the median of the three estimates. Calibration used only earlier out-of-fold predictions. Positive sides require a probability strictly above 0.5. The ranking uses the equally weighted 2024 and 2025 hit rates, then mean Brier loss, then stable identity. The two validation years contained 250 and 251 spread questions, 248 and 254 total questions and 254 and 253 winner questions after push and tie exclusions. Each family gets up to 100 seats per market. It can use each feature subset only once. Every delegate must disagree with all earlier delegates in its own family on at least 5% of these validation decisions.

Only complete inputs with valid clocks at or before the observed price and before kickoff can vote. A market-dependent forecast also needs both weekly levels and all three finite market readings with their presence flags. Each eligible delegate has one popular vote. Each family awards its equal vote and points to its strict majority. A tie or absence withholds that family’s votes. We add 50 neutral wins and 50 losses per annual record, use the weaker annual family median and allocate points only for the margin above 50%. A family receives at most 2,000 of 10,000 points. This weighting can favor past performance because the same years elected the delegates.

## Identical historical questions

The [full results](r245-caucus.csv) contain 400 panels across all ten deadlines, three venues, three markets, four timing definitions and the separate Kalshi two-YES winner comparison. Three voting methods give 1,200 comparisons and 230,124 decisions. Many decisions share the same games.

| Reference | Comparisons | Higher | Tied | Lower | Gains after Holm adjustment |
|---|---:|---:|---:|---:|---:|
| Published leaders | 1,200 | 0 | 0 | 1,200 | 0 |
| Previous election on identical questions | 1,200 | 465 | 413 | 322 | 0 |
| One family omitted versus the full vote | 9,600 | 1,760 | 5,679 | 2,161 | 0 |

The original by-deadline and closest pregame panels remain fixed. Strict expanded panels add only verified Week 14 observations and calculations by the deadline. The inclusive replay also allows later pregame calculations for those additions. The season archive has 207 finals, with fewer graded questions at many cutoffs. A tied or absent final vote uses the same archived control for historical scoring. The Pittsburgh preview and card reviews preserve no-calls.

| Strict Kalshi comparison | Graded | Published leader | Market control | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | 194 | 124 | 106 | 103 | 104 | 100 |
| Total · 5 minutes | 198 | 130 | 98 | 92 | 93 | 93 |

We tested paired disagreements using the exact two-sided binomial test. For the comparison to published leaders we also ran 2,000 weekly block resamples and 2,000 within-week outcome permutations. Holm adjustment applies separately across all 1,200 leader comparisons, all 1,200 [matched R243 comparisons](r245-versus-r243.csv), and all 9,600 [family removal tests](r245-removals.csv.gz). The last study drops each family in turn and holds all other weights fixed. It measures sensitivity without changing any published pick.

## Week 14 fixed cards

| Card | Original result | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|
| Janus | 3–2 | 3–2 | 3–2 | 3–2 |
| J-Mac | 2–3 | 1–3 (1 ungraded) | 1–3 (1 ungraded) | 1–3 (1 ungraded) |

The [side-by-side card grades](r245-card-votes.csv) use the [original comparison lines](week14-cards.md). J-Mac picked Cincinnati outright and the comparison line was +2.5. Las Vegas uses −3 because his broadcast did not give a clear number. Inputs could arrive up to five minutes before kickoff. The ten positions represent eight games. Each row reports eligible voters, missing input counts, family ties and missing families.

The Cincinnati comparison had 0 eligible delegates out of 800. A no-call remains ungraded. The cards are retrospective and do not enter the weekly or contest ledgers.

We checked 1,987 historical, card and preview questions using an independent tally and reproduced all 24 selected leader ballot arrays from the transferred scores or empirical probabilities. All validation and current-season ballot matrices passed a lossless transfer check.
