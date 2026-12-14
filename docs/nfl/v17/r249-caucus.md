# R249 · NFL family election

On the original 194 Kalshi finals, the published model leaders earned **124/194 spreads at one hour** and **128/194 totals at five minutes**. The table compares those same questions and lines. The election is retrospective and earned zero signed forward grades. Weekly selections and Circa remain separate.

| Market and cutoff | Published leader | Market control | Validation leader | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | 124/194 | 106/194 | 108/194 | 97/194 | 96/194 | 96/194 |
| Total · 5 minutes | 128/194 | 96/194 | 82/194 | 87/194 | 87/194 | 86/194 |

The validation leader is the highest-ranked single representative on the historical validation seasons. The published leader is the original model assigned to each archived panel. We retain its original prediction and settlement question.


## Expanded replay through 207 finals

This broader Kalshi replay includes all 207 games at the reference cutoffs. It includes pregame observations or calculations recovered after the deadline. The stricter by-deadline results appear separately below. “Direct” counts an actual majority. Ties and empty votes use the fixed market control for the full replay. We show its contribution separately. This is a retrospective comparison with zero signed grades.

| Market | Tally | Full replay | Direct only | Control fallback | Ties | Empty | Low turnout |
|---|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | Popular vote | 103/207 · 49.76% | 93/189 | 10/18 | 3 | 15 | 28 |
| Spread · 1 hour | Equal families | 102/207 · 49.28% | 90/186 | 12/21 | 4 | 17 | 28 |
| Spread · 1 hour | Validation points | 102/207 · 49.28% | 93/190 | 9/17 | 0 | 17 | 28 |
| Total · 5 minutes | Popular vote | 94/207 · 45.41% | 87/192 | 7/15 | 0 | 15 | 28 |
| Total · 5 minutes | Equal families | 94/207 · 45.41% | 86/191 | 8/16 | 1 | 15 | 28 |
| Total · 5 minutes | Validation points | 93/207 · 44.93% | 86/192 | 7/15 | 0 | 15 | 28 |

The [weekly breakdown](r249-turnout.csv) gives the published and market records on those same direct calls and separates lower and higher participation. Low turnout means fewer than 10% of occupied seats voted or fewer than five families produced a majority with at least 10% of their own seats voting. This warning leaves all votes and grades intact. A missing or tied vote on an upcoming game remains a no-call.

Only the eight primary score-model families earned seats in this election. The 102 supplemental methods, blends, stacks and negative controls were separate comparisons. Treating each variant as a new family would give some methods extra voting power. Read the [full voting rules](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v17/nfl/caucus.md).


## When the caucus disagreed with the published leader

These are direct votes on the broader 207-game replay. A tie or an empty vote goes in the fallback column. The comparison excludes fallback picks from both accuracy columns. The last two columns show who was right when they picked opposite sides.

| Market | Rule | Direct votes | Fallback | Caucus correct | Leader correct | Opposite sides | Caucus right | Leader right |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Spread | Popular | 189 | 18 | 93 | 121 | 84 | 28 | 56 |
| Spread | Equal families | 186 | 21 | 90 | 118 | 84 | 28 | 56 |
| Spread | Validation points | 190 | 17 | 93 | 121 | 86 | 29 | 57 |
| Total | Popular | 192 | 15 | 87 | 128 | 129 | 44 | 85 |
| Total | Equal families | 191 | 16 | 86 | 128 | 126 | 42 | 84 |
| Total | Validation points | 192 | 15 | 86 | 128 | 126 | 42 | 84 |

The published leader is a fixed pick on the archived line. The vote aggregates models elected on their 2024 and 2025 records. Several families can make the same error together. A majority can therefore disagree with a stronger individual model. The [disagreement table](r249-disagreements.csv) breaks these results down by deadline eligibility and turnout.

## Why seats go unused

Spread models needed complete weekly market inputs in **798/800 seats**. Those inputs were missing on 28 of 207 games. This explains at least 22,344 of 22,374 missing ballots. Another 0 arrived after the quote.

Total models needed complete weekly market inputs in **799/800 seats**. Those inputs were missing on 28 of 207 games. This explains at least 22,372 of 22,387 missing ballots. Another 0 arrived after the quote.

The [family breakdown](r249-input-availability.csv) and [input gaps](r249-input-gaps.csv) distinguish a missing model input from a missing price. Finding an archived game price cannot create the earlier feature values required by a model.

## Pittsburgh at Jacksonville · early preview

Kickoff is scheduled for 8:15 PM Eastern on Monday, December 14. Each row uses a verified source observation and the inputs available by that observation. All three voting rules count eligible votes only. The numbers in parentheses are the counts for the home side or Over first, then the away side or Under. The vote share measures agreement. It does not estimate the chance of a win.

| Source | Market | Popular vote | Equal families | Validation points | Eligible delegates |
|---|---|---|---|---|---:|
| Kalshi | Spread | No call (1–1) | No call (0–0) | No call (0–0) | 2/800 |
| Kalshi | Total | Over 37.5 (1–0) | Over 37.5 (1–0) | Over 37.5 (1,185–0) | 1/800 |
| Kalshi | Winner | JAX (540–0) | JAX (6–0) | JAX (7,290–0) | 540/800 |
| DraftKings | Spread | No call (1–1) | No call (0–0) | No call (0–0) | 2/800 |
| DraftKings | Total | Over 37.5 (1–0) | Over 37.5 (1–0) | Over 37.5 (1,185–0) | 1/800 |
| DraftKings | Winner | JAX (540–0) | JAX (6–0) | JAX (7,290–0) | 540/800 |
| FanDuel | Spread | No call (1–1) | No call (0–0) | No call (0–0) | 2/800 |
| FanDuel | Total | Over 37.5 (1–0) | Over 37.5 (1–0) | Over 37.5 (1,185–0) | 1/800 |
| FanDuel | Winner | JAX (540–0) | JAX (6–0) | JAX (7,290–0) | 540/800 |

Kalshi, DraftKings and FanDuel observations were at 20:52:23, 20:51:31 and 20:51:25 UTC on December 14, respectively. The Kalshi winner question uses Pittsburgh YES and Pittsburgh NO. A Jacksonville call means Pittsburgh NO on that question. Each deadline still requires evidence of a timely quote and calculation for that cutoff. These previews are unsigned. Polymarket US lacks the required native evidence in this archive. See [family turnout and abstentions](r249-preview-turnout.csv).

## Original price coverage

The [archive audit](r249-ballot-coverage.csv) covers 74,100 possible price observations across 285 fixture slots, ten cutoffs, contract types and timing tracks. The December 12 snapshot contained usable quotes on 44,826 rows. Of those, 37,942 were graded, 6,618 were pending and 266 were excluded. We used all 44,826 to check availability and vote counts. A quote after deadline enters the closest-price comparison only. For the other 29,274 rows, 12,232 lacked a completed-game quote, 7,682 lacked a scheduled-game quote and 9,360 had no deadline yet. These repeated observations use the original archive date. The expanded replay incorporates additional completed games separately.

## Voters and turnover

R249 used 1,023 nonempty feature subsets. Within each fold, randomized regression trees estimated prior market levels and dispersion. These estimates informed the score models. Only observed prices established a trading question. Each of eight model families ran all 16 combinations of estimator setting, recency weighting and target style.

Across five annual forecasts per configuration, 130,944 ordinary batches and 256 shuffled control batches yielded 654,720 ordinary annual fits and 1,280 shuffled fits. The controls were excluded from selection. Eight policies per ordinary batch produced 1,047,552 candidates in each market. Many use similar inputs and make similar calls.

| Market | Seats | Vacant | Distinct validation ballots | Feature subsets reused from R248 |
|---|---:|---:|---:|---:|
| Spread | 800 | 0 | 800 | 106 |
| Total | 800 | 0 | 800 | 65 |
| Winner | 800 | 0 | 800 | 183 |

The [delegate roster](r249-seats.csv) lists model identity, seat, annual counts, Brier loss, weights and validation rank. A returning subset counts once per family, even when another family used the same features. This election uses a different feature representation and score transformation from [R248](r248-caucus.md). The [turnover audit](r249-vote-coverage.csv) counts candidates rejected as near-duplicates, identical ballots or repeat subsets.

We compared direct and reversed decisions, logistic and isotonic calibration, and four historical error distributions. These use equal weights, recency weights, partially pooled line categories or the median of the three estimates. Calibration used only earlier out-of-fold predictions. Positive sides require a probability strictly above 0.5. The ranking uses the equally weighted 2024 and 2025 hit rates, then mean Brier loss, then stable identity. The two validation years contained 250 and 251 spread questions, 249 and 254 total questions and 254 and 253 winner questions after push and tie exclusions. Each family gets up to 100 seats per market. It can use each feature subset only once. Each delegate must disagree on at least 5% of validation decisions with every delegate already seated in that family.

Only complete inputs with valid clocks at or before the observed price and before kickoff can vote. A market-dependent forecast also needs both weekly levels and all three finite market readings with their presence flags. Each eligible delegate has one popular vote. Each family awards its equal vote and points to its strict majority. A tie or absence withholds that family’s votes. We add 50 neutral wins and 50 losses per annual record, use the weaker annual family median and allocate points only for the margin above 50%. A family receives at most 2,000 of 10,000 points. This weighting can favor past performance because the same years elected the delegates.

## Identical historical questions

The [panel results](r249-caucus.csv) contain 400 panels across all ten deadlines, three venues, three markets, four timing definitions and the separate Kalshi two-YES winner comparison. Three voting methods give 1,200 comparisons and 230,124 decisions. Many decisions share the same games.

| Reference | Comparisons | Higher | Tied | Lower | Gains after Holm adjustment |
|---|---:|---:|---:|---:|---:|
| Published leaders | 1,200 | 0 | 0 | 1,200 | 0 |
| Previous election on identical questions | 1,200 | 350 | 213 | 637 | 0 |
| One family omitted versus the full vote | 9,600 | 3,126 | 4,007 | 2,467 | 0 |

The original by-deadline and closest pregame panels remain fixed. Strict expanded panels add only verified Week 14 observations and calculations by the deadline. The inclusive replay also allows later pregame calculations for those additions. The season archive has 207 finals, with fewer graded questions at many cutoffs. A tied or absent vote uses the same archived control for historical scoring. The Pittsburgh preview and card reviews preserve no-calls.

| Strict Kalshi comparison | Graded | Published leader | Market control | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | 194 | 124 | 106 | 97 | 96 | 96 |
| Total · 5 minutes | 198 | 130 | 98 | 89 | 89 | 88 |

We tested paired disagreements using the exact two-sided binomial test. For the comparison to published leaders we also ran 2,000 weekly block resamples and 2,000 within-week outcome permutations. Holm adjustment applies separately across all 1,200 leader comparisons, all 1,200 [matched R248 comparisons](r249-versus-r248.csv), and all 9,600 [family removal tests](r249-removals.csv.gz). The last study drops each family in turn and holds all other weights fixed. It measures sensitivity without changing any published pick.

## Week 14 fixed cards

| Card | Original result | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|
| Janus | 3–2 | 3–2 | 3–2 | 3–2 |
| J-Mac | 2–3 | 1–2 (2 ungraded) | 1–2 (2 ungraded) | 1–2 (2 ungraded) |

The [side-by-side card grades](r249-card-votes.csv) use the [original comparison lines](week14-cards.md). J-Mac picked Cincinnati outright and the comparison line was +2.5. Las Vegas uses −3 because his broadcast did not give a clear number. Inputs could arrive up to five minutes before kickoff. The ten positions represent eight games. Each row reports eligible voters, missing input counts, family ties and missing families.

The Cincinnati comparison had 0 eligible delegates out of 800. A no-call remains ungraded. The cards are retrospective and do not enter the weekly or contest ledgers.

We checked 2,395 historical, card and preview questions using an independent tally and reproduced all 24 selected leader ballot arrays from the transferred scores or empirical probabilities. All validation and current-season ballot matrices passed a lossless transfer check.

## How often the rules agree

All three voting rules, including their fallbacks, gave the same spread pick on 202/207 games. On the 178 games with all 800 delegates present and a majority, the vote backed the home team 103 times. That side won 78 times.

At least 90% agreed on 2 of those games. The vote got 1 right and the market control got 2 right.

All three voting rules, including their fallbacks, gave the same total pick on 204/207 games. On the 179 games with all 800 delegates present and a majority, the vote backed Over 116 times. That side won 94 times.

At least 90% agreed on 104 of those games. The vote got 38 right and the market control got 44 right.

These retrospective Kalshi comparisons cover one-hour spreads and five-minute totals, including later pregame additions. The [agreement table](r249-agreement.csv) also shows the narrower by-deadline comparisons. Each threshold includes all higher levels. The thresholds were examined after reviewing R248 on these games. They cannot establish an independent edge for either following or reversing a vote.
