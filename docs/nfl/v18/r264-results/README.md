# NFL R264 · 208 finals across all 120 comparisons

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Historical top five](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen top five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r264-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

The target is **156 correct out of 208** for each venue, market and cutoff. R264 finished 1,095,855 configurations with zero recorded fit failures. Its strongest historical records remain below 75%. Verified independent forward grades remain at zero.

## What led on Kalshi

| Market and deadline | Best individual in hindsight | Correct / finals | Correct / graded | Market / graded | 2025 rank | Frozen first choice / finals |
|---|---|---:|---:|---:|---:|---:|
| Winner, 10 minutes | PyTorch | 151/208 | 151/207 | 140/207 | 59 | 134/208 |
| Spread, one day | Huber regression | 136/208 | 136/208 | 120/208 | 85 | 120/208 |
| Total, 10 minutes | Orthogonal matching pursuit | 132/208 | 132/208 | 102/208 | 34 | 111/208 |

PyTorch gained 29 correct calls over the market and gave back 18. It used opponent quality, penalties, pressure, passing and rushing matchups, rest, coaching, recent form and scoring variation. Huber gained 34 and lost 18 using earlier forecast errors, shared and unique opponents, rest and coaching. The total leader gained 71 and lost 41 using pressure, passing, rushing, rest, coaching and scoring opportunities. All three used the offered contract and both payouts.

DraftKings tied the current winner high at 151/208 with the same PyTorch model at 10 minutes. Its market control scored 139/207. The [R262 record](../r262-results/) of **152/208** remains the highest winner count. That DraftKings AdaBoost model ranked 100th on validation at 45 minutes and subsequently fell outside the 100.

Of the five choices fixed by 2025 validation at each deadline, the first choices peaked at 144/208 for winners, 120/208 for spreads and 115/208 for totals. A member of the frozen five matched the highest replay score in just 6 of the 120 comparisons. Selecting the strongest record after seeing these finals would overstate prospective performance.

## Why totals changed

All 208 finals, lines, control directions, outcomes, timing categories and holds matched R263. All 11,755 candidate positions retained by model identity across the two editions kept their scores. Five total comparisons changed their first choice. In each, the previous choice moved to second and retained its original record.

| Venue and deadline | Previous → new | 2025 correct on eligible games | Calls gained / lost | Old → new correct / finals | Eligible in replay |
|---|---|---:|---:|---:|---:|
| FanDuel, one hour | Huber → Ridge | 155 → 155 of 250 | 25 / 33 | 110 → 102/208 | 208 |
| Polymarket US, one hour | Huber → Ridge | FanDuel 155 → 155 of 250 | 4 / 6 | 16 → 14/208 | 28 |
| DraftKings, 45 minutes | Orthogonal matching pursuit → Ridge | 171 → 174 of 283 | 29 / 24 | 110 → 115/208 | 208 |
| FanDuel, five minutes | Logistic regression → Elastic Net | 154 → 154 of 251 | 27 / 35 | 110 → 102/208 | 208 |
| Polymarket US, five minutes | Logistic regression → Elastic Net | FanDuel 154 → 154 of 251 | 3 / 7 | 17 → 13/208 | 27 |

FanDuel broke validation ties using the lower Brier score, a measure of probability error. At one hour, it fell from 0.24410 to 0.24112. At five minutes, it fell from 0.24458 to 0.24438. Both changes led to fewer correct calls in the exposed season. Polymarket US inherited the FanDuel choices and used only US quotes on replay.

The historical maximum on Kalshi totals at 15 minutes moved from 120 to 121. Its spread maxima moved from 124 to 123 at five days and from 121 to 119 at 10 minutes after two earlier historical leaders fell outside the new 100. The frozen first choices stayed the same in those three comparisons. The [previous edition](../r263-results/) also explains the earlier DraftKings totals changes at two days and 10 minutes.

## All-Pro Panel

Each of the 90 validation elections seated all 33 model families. The panel had 2,971 to 3,298 delegates per election, with 78 to 96 models contributing to learned blends. Repeated feature sets and nearly identical votes can leave seats vacant. All seated delegates participated on eligible replay questions. Family ballots tied 6,819 times. No question triggered a low-turnout warning.

The three votes agreed on 19,595 of 20,336 graded questions. All 24 collective methods agreed on 7,630 and missed 2,436 together. Similar calls limit the benefit of adding more voters. R264 added four blends that learn from earlier held-out forecasts. They reward successful dissent, identify pairs of families that correct the market together, estimate errors at similar confidence levels and combine predictions from ten blends plus the market.

| Example method | Comparisons beating frozen first choice | Comparisons beating market |
|---|---:|---:|
| Winner · disagreement stack | 37/40 | 26/40 |
| Spread · validation-weighted vote | 25/40 | 37/40 |
| Total · ridge stack | 28/40 | 31/40 |

The strongest collective counts were 147/208 for winners, 128/208 for spreads and 119/208 for totals. Games repeat across comparisons. None of the 3,480 paired comparisons among the frozen five, three votes and 21 blends cleared a 5% Holm-adjusted weekly sign test against the market.

## What the new inputs added

R264 preserved 1,070,528 configurations and added 25,327. Each new configuration completed three expanding folds for 2022–24 and one training-only fit on 2020–24, totaling 101,308 new fits. The search added 92 matchup features, a 29-feature compact set and 15 historical error statistics. All 1,023 feature subsets participated in rotations. The complete combination of every subset, algorithm, setting and data source remains open.

The [matched comparisons](R264-ablations.csv.gz) show full-model accuracy minus accuracy with the indicated inputs removed or replaced. Differences are percentage points across repeated 2025 Kalshi grades. The same games appear across multiple configurations and deadlines.

| Comparison | Winner | Spread | Total |
|---|---:|---:|---:|
| Full versus market inputs only | −3.08 | −0.36 | +1.75 |
| Full versus compact football inputs | −2.17 | −4.01 | +1.05 |
| Opponent comparisons | +1.75 | 0.00 | +1.07 |
| Earlier market error contexts | −0.12 | +0.10 | +0.48 |
| Contract interactions | +0.11 | +0.41 | −0.17 |
| Projected weather | −0.45 | −0.65 | −0.20 |
| Injury information | −1.68 | +0.16 | +0.39 |

Compact inputs helped spreads most. Broader football inputs helped totals. Removing weather or injury blocks also removes their coverage flags and joint interactions. At 15 minutes, the new weather features covered up to 129/208 finals. The new injury features covered up to 47/1,408 training games, 13/285 validation games and 0/208 exposed games. That leaves too little evidence to infer a season-wide injury effect.

## Coverage and controls

The 2025 roster contains 272 regular-season games and 13 postseason games. FanDuel alone selected the Polymarket US lineup. Every other venue supplied its own selection and replay questions. The 2026 roster preserves the original 207 finals plus Pittsburgh at Jacksonville.

| Venue | Official questions | Exact | Latest eligible earlier | Missing or late | Tie or push | Graded |
|---|---:|---:|---:|---:|---:|---:|
| Kalshi | 6,240 | 2,876 | 3,352 | 2 | 10 | 6,228 |
| DraftKings | 6,240 | 0 | 6,173 | 0 | 67 | 6,173 |
| FanDuel | 6,240 | 0 | 6,202 | 0 | 38 | 6,202 |
| Polymarket US | 6,240 | 0 | 1,733 | 4,507 | 0 | 1,733 |

All 120 comparisons show 208 official finals. Only 38 have 208 usable grades. A held question remains in the official count and receives neither a win nor a loss. Week 15 previews carry their own observation times and remain separate from weekly locks and graded records.

[Panel counts](R264-panels.csv) · [Scores and fallbacks](R264-models-and-combinations.csv) · [12,000 rankings](nfl-r264-top100.csv.gz) · [Leaders and features](NFL-R264-Leaders.csv) · [Changes from R263](R263-R264-comparison.csv) · [Family contributions](NFL-R264-Families.csv.gz) · [All-Pro comparisons](NFL-R264-All-Pro.csv) · [Pregame feature coverage](R264-pregame-coverage.csv) · [Audit checks](R264-public-checks.json)

## R264 Week 15 reserve

[Switch to R264](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r264) · [R263 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [Score previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=score)

[One day before kickoff](NFL-Week15-R264-One-Day.csv) · [All R264 previews and holds](nfl-r264-week15-reserve.csv.gz) · [Coverage by market and deadline](R264-Week15-coverage.csv) · [Validation diagnostics](R264-reserve-validation.csv) · [Changes from R263](R263-R264-Week15-comparison.csv)

The R264 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R263 reserve and the score forecasts remain distinct. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

The comparison was calculated at 9:02 PM Pacific on December 15, 2026. It reuses the R263 preview’s archived pairs for a matched comparison. Kalshi observations span 4:35:36–4:39:50 PM Pacific on December 15. DraftKings and FanDuel observations are from 1:34:05–1:34:08 PM Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers 57 of 192 weekly fields. They describe the week, postseason status and schedule-adjusted history from the 2020–24 training seasons. Each field matched every original value, including missing entries, on 1,901 previous rows. It uses the frozen preprocessing for the other 135 weekly inputs and all 45 timed fields. Current form, injury and weather observations are unavailable. This limits the value of these previews.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R264 full | R264 reduced | R263 reduced | Market |
|---|---:|---:|---:|---:|
| Winner · ElasticNet | 189/280 | 182/280 | 187/280 | 184/280 |
| Spread · Ridge | 175/284 | 168/284 | 167/284 | 171/284 |
| Total · ElasticNet | 169/284 | 144/284 | 139/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

## What changed since R263

Each row here compares the lead reserve pick with its R263 counterpart on the identical archived question. The same fixture may appear at multiple venues or deadlines.

| Market | Matched questions | Changed picks | Share changed |
|---|---:|---:|---:|
| Winner | 412 | 74 | 18.0% |
| Spread | 412 | 147 | 35.7% |
| Total | 412 | 188 | 45.6% |

## How much difference do missing football inputs make?

These are 2025 checks of the top reserve model at each active deadline. They compare the same prices and games using the full and reduced inputs. The percentages pool repeated game questions, so they measure workload across deadlines. They do not estimate performance on independent games.

| Venue | Market | Graded questions | R264 full | R264 reduced | Change from masking | R263 reduced | Market |
|---|---|---:|---:|---:|---:|---:|---:|
| Kalshi | Winner | 2,806 | 67.4% | 65.9% | -1.4 points | 65.7% | 65.5% |
| Kalshi | Spread | 2,807 | 61.8% | 58.1% | -3.7 points | 58.1% | 59.1% |
| Kalshi | Total | 2,805 | 59.5% | 53.2% | -6.3 points | 54.0% | 50.2% |
| DraftKings | Winner | 2,540 | 66.9% | 64.8% | -2.0 points | 64.4% | 64.6% |
| DraftKings | Spread | 2,539 | 59.2% | 51.3% | -7.9 points | 53.0% | 51.8% |
| DraftKings | Total | 2,549 | 60.0% | 50.5% | -9.5 points | 50.6% | 51.0% |
| FanDuel | Winner | 2,251 | 68.7% | 66.6% | -2.1 points | 66.4% | 66.4% |
| FanDuel | Spread | 2,242 | 59.5% | 54.1% | -5.4 points | 54.0% | 53.1% |
| FanDuel | Total | 2,251 | 60.5% | 52.8% | -7.7 points | 53.1% | 50.2% |

## Do the five models contribute different views?

These are the deployable reserve models. The All-Pro Panel has a separate selection process. Different algorithms can still make identical calls. Here we count how often all five agree and how often the five split on the same quoted question.

| Market | All five agree | 4–1 | 3–2 | Distinct algorithms per active lineup |
|---|---:|---:|---:|---:|
| Winner | 340 | 44 | 28 | 1–5 |
| Spread | 92 | 150 | 170 | 2–5 |
| Total | 80 | 141 | 191 | 2–5 |

Agreement is a diagnostic only. It does not create a new pick or establish a model’s accuracy. The coverage file lists each venue, market and cutoff separately, with all 16 games accounted for.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.
