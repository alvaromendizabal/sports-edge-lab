# R243 · NFL family election

On the original 194 Kalshi finals, the published model leaders earned **124/194 spreads at one hour** and **128/194 totals at five minutes**. The table compares those same questions and lines. The election is retrospective and earned zero signed forward grades. Weekly selections and Circa remain separate.

| Market and cutoff | Published leader | Market control | Validation leader | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | 124/194 | 106/194 | 98/194 | 107/194 | 106/194 | 105/194 |
| Total · 5 minutes | 128/194 | 96/194 | 85/194 | 88/194 | 85/194 | 84/194 |

The validation leader is the highest-ranked single representative on the historical validation seasons. The published leader is the original model assigned to each archived panel. We retain its original prediction and settlement question.

## Pittsburgh at Jacksonville · early preview

The game is scheduled for 8:15 PM Eastern on Monday, December 14. Each row uses a verified source observation and the inputs available by that observation. The numbers in parentheses are the counts for the home side or Over first, then the away side or Under. The vote share measures agreement. It does not estimate the chance of a win.

| Source | Market | Popular vote | Equal families | Validation points | Eligible delegates |
|---|---|---|---|---|---:|
| Kalshi | Spread | JAX -6.5 (34–22) | JAX -6.5 (6–1) | JAX -6.5 (7,519–1,259) | 56/800 |
| Kalshi | Total | Over 37.5 (34–0) | Over 37.5 (6–0) | Over 37.5 (7,579–0) | 34/800 |
| Kalshi | Winner | JAX (31–0) | JAX (3–0) | JAX (3,728–0) | 31/800 |
| DraftKings | Spread | JAX -6 (39–17) | JAX -6 (6–0) | JAX -6 (7,519–0) | 56/800 |
| DraftKings | Total | Over 37.5 (34–0) | Over 37.5 (6–0) | Over 37.5 (7,579–0) | 34/800 |
| DraftKings | Winner | JAX (31–0) | JAX (3–0) | JAX (3,728–0) | 31/800 |
| FanDuel | Spread | JAX -6.5 (34–22) | JAX -6.5 (6–1) | JAX -6.5 (7,519–1,259) | 56/800 |
| FanDuel | Total | Over 37.5 (34–0) | Over 37.5 (6–0) | Over 37.5 (7,579–0) | 34/800 |
| FanDuel | Winner | JAX (31–0) | JAX (3–0) | JAX (3,728–0) | 31/800 |

Kalshi, DraftKings and FanDuel observations were at 05:42:14, 05:40:51 and 05:42:18 UTC on December 14, respectively. The Kalshi winner question uses Pittsburgh YES and Pittsburgh NO. A Jacksonville call means Pittsburgh NO on that question. The five-day, two-day and one-day deadlines had passed. Later cutoffs still require fresh observations and a verified issue. Polymarket US lacks the required native evidence in this archive. See [family turnout and abstentions](r243-preview-turnout.csv).

## Voters and turnover

Q241 tested 22 subsets at all 16 settings. Q242 added one direct configuration for each of the other 1,001 subsets. R243 tested the other 15 settings on those subsets. Each of the eight families now has 16,368 ordinary configurations covering all 1,023 feature subsets, four model settings, two recency options and both direct and market-residual targets. The combined election retained all three source ledgers.

R243 completed 120,120 ordinary checkpoints plus 32 shuffled controls. Its 600,760 annual fits comprise five annual origins per checkpoint. The earlier qualification fits remain separately recorded. Together the three runs cover 130,944 ordinary checkpoints, 654,720 ordinary annual fits and 48 control checkpoints. Four decision rules per ordinary checkpoint give 523,776 candidates per market. Each family can earn at most 100 seats.

| Market | Seats | Vacant | Unique validation ballots | Q241 seats | Q242 seats | R243 seats | Exact seats retained from the prior vote |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spread | 800 | 0 | 800 | 16 | 32 | 752 | 48 |
| Total | 800 | 0 | 800 | 16 | 14 | 770 | 30 |
| Winner | 800 | 0 | 800 | 20 | 10 | 770 | First election |

The [roster](r243-seats.csv) lists each model ID, seat, validation rank, annual record, Brier loss and family points. Model specifications stay in the private audit. A retained seat has the same model, configuration and decision rule as the [previous election](q242-caucus.md). The [family audit](r243-vote-coverage.csv) separately tracks masks that return with a different policy. All controls stay outside the election.

We ranked calls, reversals, logistic calibration and isotonic calibration by equally weighted accuracy in 2024 and 2025, then mean Brier loss and stable identity. Ties and pushes were excluded from the corresponding weekly validation targets. The two annual samples contained 250 and 251 spread questions, 248 and 254 total questions and 254 and 253 winner questions. Calibration only used earlier out-of-fold observations. Each family can use a feature subset once. Every seat must disagree with each earlier seat in its family on at least 5% of validation questions.

Only complete inputs with valid clocks at or before the observed price and before kickoff can vote. A market-dependent forecast also needs both weekly levels and all three finite market readings with their presence flags. Each eligible delegate has one popular vote. Each family awards its equal vote and points to its strict majority. A tie or absence withholds that family’s votes. We add 50 neutral wins and 50 losses per annual record, use the weaker annual family median and allocate points only for the margin above 50%. A family receives at most 2,000 of 10,000 points. This weighting can favor past performance because the same years elected the delegates.

## Identical historical questions

The [full results](r243-caucus.csv) contain 400 panels across all ten deadlines, three venues, three markets, four timing definitions and the separate Kalshi two-YES winner comparison. Three voting methods give 1,200 comparisons and 230,124 decisions. Many decisions share the same games.

| Reference | Comparisons | Higher | Tied | Lower | Gains after Holm adjustment |
|---|---:|---:|---:|---:|---:|
| Published leaders | 1,200 | 0 | 0 | 1,200 | 0 |
| Previous election on identical questions | 360 | 198 | 17 | 145 | 0 |
| One family omitted versus the full vote | 9,600 | 2,352 | 5,152 | 2,096 | 0 |

The original by-deadline and closest pregame panels remain fixed. Strict expanded panels add only verified Week 14 observations and calculations by the deadline. The inclusive replay also allows later pregame calculations for those additions. The season archive has 207 finals, with fewer graded questions at many cutoffs. A tied or absent final vote uses the same archived control for historical scoring. The Pittsburgh preview and card reviews preserve no-calls.

| Strict Kalshi comparison | Graded | Published leader | Market control | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|---:|---:|
| Spread · 1 hour | 194 | 124 | 106 | 107 | 106 | 105 |
| Total · 5 minutes | 198 | 130 | 98 | 90 | 87 | 86 |

We tested paired disagreements using the exact two-sided binomial test. For the comparison to published leaders we also ran 2,000 weekly block resamples and 2,000 within-week outcome permutations. Holm adjustment applies separately across all 1,200 leader comparisons, all 360 [matched Q242 comparisons](r243-versus-q242.csv), and all 9,600 [family removal tests](r243-removals.csv.gz). The last study drops each family in turn and holds all other weights fixed. It measures sensitivity without changing any published pick.

## Week 14 fixed cards

| Card | Original result | Popular vote | Equal families | Validation points |
|---|---:|---:|---:|---:|
| Janus | 3–2 | 4–1 | 3–2 | 3–2 |
| J-Mac | 2–3 | 2–2 (1 ungraded) | 2–2 (1 ungraded) | 2–2 (1 ungraded) |

The [side-by-side card grades](r243-card-votes.csv) use the [original comparison lines](week14-cards.md). J-Mac picked Cincinnati outright and the comparison line was +2.5. Las Vegas uses −3 because his broadcast did not give a clear number. Inputs could arrive up to five minutes before kickoff. The ten positions represent eight games. Each row reports eligible voters, missing input counts, family ties and missing families.

The Cincinnati comparison had 0 eligible delegates out of 800. A no-call remains ungraded. The cards are retrospective and do not enter the weekly or contest ledgers.

We checked 1,987 historical, card and preview questions using an independent tally and reproduced all 24 selected leader ballot arrays from the original forecasts. The native run verified the complete validation history. The compact review excludes the winner validation bit matrices, which remain in the full private archive. All current-season ballots were transferred.
