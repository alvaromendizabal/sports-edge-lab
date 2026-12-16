# NFL R263 · 208 finals and the Week 15 preview board

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Historical leaders](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r263-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

R263 completed 1,070,528 configurations with zero recorded fit failures. It preserved 1,024,934 configurations and added 45,594. Its 182,376 new fits covered three expanding folds and one training-only fit each. The 75% target requires 156 correct calls across 208 finals in each market. No full-schedule leader reached it.

## Historical records

Each row shows the strongest historical record retained across R262 and R263. The full-census count uses all 208 finals. The accuracy and market control beside it use the same eligible grades. Choosing a winner after seeing outcomes makes this a historical comparison. Verified independent forward grades remain at zero.

| Market | Venue and cutoff | Model | Correct / finals | Correct / graded | Market / graded | Frozen first choice / finals |
|---|---|---|---:|---:|---:|---:|
| Winner | DraftKings, 45 minutes | R262 AdaBoost | 152/208 | 152/207 | 139/207 | 130/208 |
| Spread | Kalshi, one day | Huber regression | 136/208 | 136/208 | 120/208 | 120/208 |
| Total | Kalshi, 10 minutes | Orthogonal matching pursuit | 132/208 | 132/208 | 102/208 | 111/208 |

The R262 AdaBoost winner ranked 100th on 2025 validation. It fell outside the R263 list. The strongest winner in the new list was PyTorch at 10 minutes on Kalshi and DraftKings with 151/208 and 151/207 graded. The controls scored 140 and 139 respectively.

The spread leader used earlier forecasting errors, shared and unique opponents, rest and coaching. The total leader used pressure, passing, rushing, coaching, rest and scoring opportunities. Both used the offered contract and paired payouts. Their 2025 ranks were 83 and 32. The [full comparison](NFL-R263-Leaders.csv) separates the 2025 first choice from the historical maximum at each deadline.

## Why totals changed

The official games, graded questions, lines, control directions, outcomes, timing categories and holds matched R262 across all 120 panels. Only one panel changed its frozen first choice.

- At DraftKings two days out, Gaussian naive Bayes correctly called 173/282 validation totals against 171/282 for quadratic discriminant analysis. Gaussian naive Bayes took first place and scored **105/208** on replay. The previous leader moved to second and kept its **110/208** record. The market scored 112/208.
- At DraftKings 10 minutes out, the historical maximum changed from 124 to 120 correct because the former 100th-ranked Perceptron fell outside the new 100. Its [earlier record](../r262-results/) is preserved. The frozen first choice still scored 90/208.

The 45-minute historical spread high improved from 122 to 124 on FanDuel with 205 grades. The Polymarket US high at that cutoff improved from 20 to 21 with just 28 grades. Both used FanDuel's validation election. The replay changes leave the selected first choices intact.

## All-Pro Panel

All 33 families participated in all 90 validation elections. Each election had 2,971 to 3,298 delegates, with 78 to 96 models contributing to learned blends. A family could have up to 100 delegates. Repeated feature sets and nearly identical votes left some seats vacant. The 100 individually ranked candidates in each comparison have a separate role.

The three votes agreed on **19,590 of 20,336** graded questions. All 20 methods missed the same 3,769 questions. Many models repeat the same errors. R263 tested four new ways to learn from earlier out-of-fold predictions. They discount repeatedly identical decisions, reward families that corrected particular peers, learn the direction of a correction and vary the mix based on disagreement and market confidence.

| Method | Venue and deadline combinations beating frozen first choice | Combinations beating market |
|---|---:|---:|
| Winner · disagreement stack | 37/40 | 26/40 |
| Spread · validation-weighted vote | 23/40 | 37/40 |
| Total · ridge stack | 28/40 | 30/40 |

These are counts of comparisons. Each comparison reuses many of the same games. At Kalshi one day out, the directional correction called 130/208 spreads correctly. The market and frozen first choice each called 120/208 and the retrospective individual leader called 136/208. A useful blend can beat the selected first choice while trailing a hindsight maximum.

## What the features added

[Paired comparisons on 2025 validation](R263-ablations.csv.gz) change one block while holding the method, source, settings and scored rows fixed. Each entry below measures the difference in correct calls divided by all repeated grades for the paired comparisons on Kalshi, in percentage points. Each model and cutoff can reuse games. Weather and injury removal also drops availability flags and the joint weather and roster interactions, so these are block effects.

| Input comparison on Kalshi | Spread | Total |
|---|---:|---:|
| Full model vs market inputs only | +1.43 | +1.71 |
| Full model vs compact football inputs | −0.94 | −0.97 |
| Contract interactions included vs removed | +1.04 | −0.20 |
| Projected weather included vs removed | −0.15 | +0.51 |
| Injury information included vs removed | −0.49 | −0.24 |

Compact football inputs outperformed the broader combination on these comparisons. The weather and injury results depend on their limited reporting clocks. These diagnostics do not change frozen models or selection rules.

## Coverage and evidence

Training used 1,408 games from 2020–24, with expanding folds for 2022, 2023 and 2024. The search tested 114 new football features, up to 27 contract interactions and a rotating combination of methods and sources for 1,023 feature subsets. The complete cross-product remains open. No authenticated native exchange training rows qualified.

The 2025 selection roster included 272 regular-season and 13 postseason games. Only FanDuel selected the Polymarket US lineup. Only US contracts count toward the Polymarket US replay. Each other venue supplied its own validation and replay questions. The replay retains the original 207 games plus Pittsburgh at Jacksonville.

| Venue | Official questions | Graded | Missing or late | Tie or push |
|---|---:|---:|---:|---:|
| Kalshi | 6,240 | 6,228 | 2 | 10 |
| DraftKings | 6,240 | 6,173 | 0 | 67 |
| FanDuel | 6,240 | 6,202 | 0 | 38 |
| Polymarket US | 6,240 | 1,733 | 4,507 | 0 |

Only 38 of 120 panels had all 208 grades. An unsupported question remains in the census and receives no win or loss. At 15 minutes, projected weather fields covered up to 129/208 exposed games. The injury fields had no matching observations for 2026, and covered at most 38/1,408 training games and 13/285 validation games. These samples cannot establish a season-wide injury benefit.

Week 15 score previews and the separate R262 reduced-input reserve keep their original clocks. They cover all 16 games on Kalshi one day out. Both are unsigned and neither replaces a weekly lock. The publication date and forecast observation date are separate.

[Panel counts](R263-panels.csv) · [Scores and failures](R263-models-and-combinations.csv) · [12,000 rankings](nfl-r263-top100.csv.gz) · [R262 to R263](R262-R263-comparison.csv) · [Family contributions](NFL-R263-Families.csv.gz) · [All-Pro comparisons](NFL-R263-All-Pro.csv) · [Pregame feature coverage](R263-pregame-coverage.csv) · [Audit checks](R263-public-checks.json)

## R263 Week 15 reserve

[Switch to R263](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [R263 previews and holds](nfl-r263-week15-reserve.csv.gz) · [Validation diagnostics](R263-reserve-validation.csv) · [Changes from R262](R262-R263-Week15-comparison.csv)

The R263 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R262 reserve and the score forecasts remain separate choices. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

The comparison was calculated at 8:27 p.m. Pacific on December 15, 2026. It reuses the R262 preview’s archived pairs for a matched comparison. Kalshi observations span 4:35–4:39 p.m. Pacific on December 15. DraftKings and FanDuel observations are from 1:34 p.m. Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers 57 of 192 weekly fields. They describe the week, postseason status and schedule-adjusted history from the 2020–24 training seasons. Each field matched every original value, including missing entries, on 1,901 previous rows. It uses the frozen preprocessing for the other 135 weekly inputs and all 45 timed fields. Current form, injury and weather observations are unavailable. This limits the value of these previews.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R263 full | R263 reduced | R262 reduced | Market |
|---|---:|---:|---:|---:|
| Winner · BernoulliNB | 191/280 | 187/280 | 153/280 | 184/280 |
| Spread · Ridge | 181/284 | 167/284 | 166/284 | 171/284 |
| Total · LogisticRegression | 168/284 | 139/284 | 147/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.
