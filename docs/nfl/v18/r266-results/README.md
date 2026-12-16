# NFL R266 · 208 finals at every deadline

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Historical top five](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen top five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r266-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

R266 completed 1,159,271 configurations with zero fit failures. The target is **156 correct out of 208** for each venue, deadline and market. The historical leaders remain below that mark. Verified independent forward grades remain at zero.

## Best replay scores by venue

The historical high is the best score found among 100 individuals after the games. The frozen first choice is the individual selected before replay on the same deadline. The graded count excludes holds. For ties, the table keeps a deadline with the most eligible grades. See [all deadlines and inputs](NFL-R266-Leaders.csv).

| Venue | Market | Before kickoff | Best historical | Graded | 2025 rank | Frozen first | Control | Historical model |
|---|---|---|---:|---:|---:|---:|---:|---|
| Kalshi | spread | T−1d | 136/208 | 208 | 91 | 120/208 | 120/208 | Huber regression |
| Kalshi | total | T−10m | 132/208 | 208 | 37 | 111/208 | 102/208 | Orthogonal matching pursuit |
| Kalshi | winner | T−10m | 151/208 | 207 | 62 | 135/208 | 140/208 | PyTorch |
| DraftKings | spread | T−2h | 125/208 | 202 | 46 | 107/208 | 102/208 | Histogram gradient boosting |
| DraftKings | total | T−5m | 125/208 | 208 | 97 | 89/208 | 103/208 | ARDRegression |
| DraftKings | winner | T−10m | 151/208 | 207 | 42 | 142/208 | 139/208 | PyTorch |
| FanDuel | spread | T−1h | 132/208 | 205 | 89 | 103/208 | 103/208 | Histogram gradient boosting |
| FanDuel | total | T−1h | 126/208 | 208 | 21 | 102/208 | 109/208 | CatBoost |
| FanDuel | winner | T−15m | 148/208 | 207 | 73 | 133/208 | 140/208 | ARDRegression |
| Polymarket US | spread | T−15m | 22/208 | 28 | 11 | 10/208 | 9/208 | Perceptron |
| Polymarket US | total | T−1h | 22/208 | 28 | 10 | 14/208 | 11/208 | Logistic regression |
| Polymarket US | winner | T−2h | 97/208 | 128 | 54 | 81/208 | 90/208 | RANSACRegressor |

Only 3 of the 120 panels had a frozen top-five model that matched the historical maximum. Across the 40 panels for each market, the highest frozen first-choice scores were 144/208 for winners, 120/208 for spreads and 115/208 for totals. These are also retrospective comparisons across deadlines. The [R262 winner record](../r262-results/) of 152/208 by DraftKings AdaBoost at 45 minutes remains in the historical record.

## Where totals moved

Every R266 comparison kept all 208 finals, the same lines, control directions, realized labels, timing categories and holds as R265. The 11,340 candidate positions common to both elections kept their scores. The remaining 660 of 12,000 slots changed occupants.

These are all first-choice changes on matched questions. A validation tie goes to the lower Brier score, which measures errors in predicted probabilities, followed by stable identity.

| Venue | Market | Time | R265 → R266 | Correct on validation | Replay gains / losses | Replay correct | Graded |
|---|---|---|---|---:|---:|---:|---:|
| DraftKings | winner | T−15m | LightGBM → BernoulliNB | 197 → 198 of 283 | 11 / 16 | 138 → 133/208 | 207 |
| Kalshi | winner | T−10m | MLPRegressor → GaussianNB | 193 → 195 of 281 | 16 / 15 | 134 → 135/208 | 207 |
| FanDuel | spread | T−45m | LightGBM → Elastic Net | 156 → 157 of 249 | 47 / 39 | 105 → 113/208 | 205 |
| Polymarket US | spread | T−45m | LightGBM → Elastic Net | 156 → 157 of 249 | 6 / 9 | 11 → 8/208 | 28 |
| FanDuel | total | T−1d | GaussianNB → Logistic regression | 158 → 159 of 249 | 40 / 37 | 98 → 101/208 | 208 |
| Polymarket US | total | T−1d | GaussianNB → Logistic regression | 158 → 159 of 249 | 5 / 2 | 6 → 9/208 | 17 |
| DraftKings | total | T−5m | Elastic Net → Logistic regression | 174 → 176 of 284 | 47 / 69 | 111 → 89/208 | 208 |
| FanDuel | total | T−5m | Logistic regression → Logistic regression | 156 → 158 of 251 | 35 / 46 | 100 → 89/208 | 208 |
| Polymarket US | total | T−5m | Logistic regression → Logistic regression | 156 → 158 of 251 | 7 / 3 | 10 → 14/208 | 27 |

The earlier [R263 to R264](../r264-results/) drop at FanDuel came from two validation ties. At one hour, Ridge replaced Huber at 155/250. At five minutes, Elastic Net replaced logistic regression at 154/251. The replacements had lower probability errors, but both recorded 102/208 on replay, down from 110/208. At five minutes in [R265](../r265-results/), logistic regression replaced Elastic Net after a gain of two validation calls. The change produced 47 gains and 49 losses on replay, bringing the score to 100/208. Polymarket US used the FanDuel choices with its own quotes.

Historical highs that changed after the new election

- Kalshi spread at T−30m moved from 123 to 126/208. Here a newly admitted candidate improved the high.
- FanDuel spread at T−15m moved from 119 to 120/208. Here a newly admitted candidate improved the high.
- DraftKings spread at T−5m moved from 122 to 121/208. Here the previous leader fell outside the 100.
- Polymarket US total at T−5d moved from 9 to 10/208. Here a newly admitted candidate improved the high.
- FanDuel total at T−30m moved from 123 to 122/208. Here the previous leader fell outside the 100.

## All-Pro Panel

The 90 validation elections seated all 33 families. Each election had 2,969 to 3,298 voting delegates and 76 to 97 contributors to the learned blends. Family ballots tied 6,980 times. There were 0 absent delegate calls on eligible replay questions and 0 low-turnout alerts.

The three voting methods agreed on 19,576 of 20,336 grades. All 30 collective methods agreed on 7,311 and missed 2,305 together. Adding similar models leaves those common errors unresolved.

The three new blends combine family and market odds from earlier seasons, correct shared mistakes and learn from similar games. Comparing all 30 methods to the 27 previously available on this election, the three additions raised the highest collective score in 5 of 120 panels. The strongest collective method in hindsight beat the frozen first choice in 108 panels and beat the strongest individual in hindsight in 8.

| Market | Method | Panels beating frozen first | Panels beating control |
|---|---|---:|---:|
| spread | validation points | 25/40 | 36/40 |
| spread | season odds pool | 17/40 | 30/40 |
| spread | shared error correction | 14/40 | 26/40 |
| spread | similar game stack | 13/40 | 19/40 |
| total | ridge stack | 28/40 | 28/40 |
| total | season odds pool | 21/40 | 24/40 |
| total | shared error correction | 24/40 | 24/40 |
| total | similar game stack | 22/40 | 20/40 |
| winner | disagreement stack | 37/40 | 23/40 |
| winner | season odds pool | 34/40 | 13/40 |
| winner | shared error correction | 35/40 | 9/40 |
| winner | similar game stack | 35/40 | 15/40 |

The same games recur in these comparisons. Of 4,200 paired weekly sign tests for the frozen five, three votes and 27 blends against the control, 0 passed a 5% Holm correction. These are exploratory diagnostics.

## What the new inputs added

R266 reused 1,121,188 configurations and added 38,083. Each new configuration completed three expanding folds for 2022–24 and a final fit on 2020–24. All 152,332 new fits succeeded. R266 added 105 matchup inputs, a 48-input compact set and seven measures of earlier pricing errors by team, source and opponent. The search rotated all 1,023 subsets across selected algorithms, settings and sources. The complete cross-product remains open.

The following differences are the full model’s accuracy minus accuracy after changing the specified inputs. They are percentage points across matched 2025 Kalshi questions, with games repeated across configurations and cutoffs.

| Inputs changed | Winner | Spread | Total |
|---|---:|---:|---:|
| Full versus market inputs only | -3.21 | -0.11 | -0.68 |
| Full versus compact football inputs | -1.95 | -0.31 | -1.04 |
| Pressure | +0.55 | -0.11 | +0.41 |
| Coaching | +0.71 | +0.28 | +0.20 |
| Opponent comparisons | -0.09 | +0.61 | -0.20 |
| Pace | -0.80 | -0.84 | -0.23 |
| Earlier opponent-adjusted errors | -0.28 | -0.08 | -0.32 |
| Contract interactions | -1.03 | -3.50 | -0.82 |
| Projected weather | -0.57 | -0.31 | -0.08 |
| Injury effects | +0.29 | -0.91 | +0.71 |

Input removals also affect related interactions. At 15 minutes, the new weather group covered up to 129/208 replay games. The injury group covered up to 47/1,408 training games, 13/285 validation games and 0/208 replay games. The coverage is too sparse to estimate a current season-wide injury effect. Weather forecasts use airport proxies. Roof, surface, temperature and player assignments remain unverified.

## Coverage and controls

The 2025 validation roster includes 272 regular-season games and 13 postseason games. Only FanDuel 2025 selected the Polymarket US lineup. The 2026 Polymarket US replay uses its own verified US pairs. Other venues used their own selection and test questions. The replay includes all original 207 games plus Pittsburgh at Jacksonville. Unsupported rows stay in the count without a win or loss.

| Venue | Official questions | Exact | Latest eligible earlier | Missing or late | Tie or push | Graded |
|---|---:|---:|---:|---:|---:|---:|
| Kalshi | 6,240 | 2,876 | 3,352 | 2 | 10 | 6,228 |
| DraftKings | 6,240 | 0 | 6,173 | 0 | 67 | 6,173 |
| FanDuel | 6,240 | 0 | 6,202 | 0 | 38 | 6,202 |
| Polymarket US | 6,240 | 0 | 1,733 | 4,507 | 0 | 1,733 |

All 120 panels show 208 finals and 38 have all 208 usable grades. Week 15 previews have separate observation times and remain outside the verified forward record. Weekly locks and Circa remain independent.

[Panel counts](R266-panels.csv) · [Scores and fallbacks](R266-models-and-combinations.csv) · [12,000 rankings](nfl-r266-top100.csv.gz) · [Leaders and features](NFL-R266-Leaders.csv) · [Changes from R265](R265-R266-comparison.csv) · [Family contributions](NFL-R266-Families.csv.gz) · [All-Pro comparisons](NFL-R266-All-Pro.csv) · [Input removals](R266-ablations.csv.gz) · [Pregame coverage](R266-pregame-coverage.csv) · [Audit checks](R266-public-checks.json)

## R266 Week 15 reserve

[Switch to R266](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r266) · [R264 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r264) · [R263 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R265 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r265) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [Score previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=score)

[One day before kickoff](NFL-Week15-R266-One-Day.csv) · [All R266 previews and holds](nfl-r266-week15-reserve.csv.gz) · [Coverage by market and deadline](R266-Week15-coverage.csv) · [Validation diagnostics](R266-reserve-validation.csv) · [Changes from R265](R265-R266-Week15-comparison.csv)

The R266 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R265 reserve and the score forecasts remain distinct. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

The comparison was calculated at 10:23 PM Pacific on December 15, 2026. It uses the latest compatible pairs in the checked archive as of the calculation. Kalshi observations span 10:19:32–10:21:37 PM Pacific on December 15. DraftKings and FanDuel observations are from 1:34:05–1:34:08 PM Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers **100 of 192 weekly fields**. It keeps the original 57 schedule and training-season fields, adds an Eastern late-kickoff indicator and restores 38 matchup fields using 2021 profiles. These summarize coaching, drive outcomes, passing, pressure, rushing and turnovers. We also verified penalties, rest differences known five days beforehand and bye differences.

Each recovered field matched every stored value and missing entry on 1,901 prior rows. The newest team profile available for Week 15 was published August 2, 2022 and was 1,596 days old at the calculation. Historical tendencies can be wrong for today's roster. The other 92 weekly inputs and all 45 timed fields use the frozen pipeline's missing-value treatment. No current form, injuries or weather observations are available.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R266 full | R266 with 100 fields | R266 with 57 fields | R265 with 96 fields | Market |
|---|---:|---:|---:|---:|---:|
| Winner · XGBoost | 191/280 | 189/280 | 181/280 | 182/280 | 184/280 |
| Spread · Ridge | 176/284 | 172/284 | 166/284 | 177/284 | 171/284 |
| Total · Ridge | 170/284 | 151/284 | 142/284 | 151/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

## Isolating the 43 additional inputs

The same R266 fitted pipeline was evaluated twice, first with the original 57 fields and then with 100. Both calculations keep the same model, rank, historical quotes and questions. Counts combine repeated deadlines and venues. Gains and losses are 2025 questions on which the original and expanded input sets disagreed. A changed Week 15 pick has no known result.

| Lead model | Validation questions | Added correct | Lost correct | Net correct | Week 15 changes |
|---|---:|---:|---:|---:|---:|
| Winner | 7,597 | 59 | 38 | +21 | 7/412 |
| Spread | 7,588 | 74 | 69 | +5 | 10/412 |
| Total | 7,605 | 362 | 300 | +62 | 37/412 |

## What changed since R265

These counts compare the current lead reserve with R265. A changed line or named exchange team changes the contract, so those rows have no comparable side. A newer observation of the same contract may change the price. Only the last column holds the observation constant. Venues and deadlines reuse games.

| Market | Different contract | Same contract, newer quote | Same contract, same quote | Side changed on same contract | Side changed on same quote |
|---|---:|---:|---:|---:|---:|
| Winner | 18 | 126 | 268 | 74/394 | 55/268 |
| Spread | 0 | 144 | 268 | 175/412 | 123/268 |
| Total | 0 | 144 | 268 | 181/412 | 120/268 |

## How much difference do missing football inputs make?

These are 2025 checks of the top reserve model at each active deadline. They compare the same prices and games using the full and reduced inputs. The percentages pool repeated game questions, so they measure workload across deadlines. They do not estimate performance on independent games.

| Venue | Market | Graded questions | R266 full | R266 reduced | Change from masking | R265 reduced | Market |
|---|---|---:|---:|---:|---:|---:|---:|
| Kalshi | Winner | 2,806 | 68.4% | 65.2% | -3.2 points | 65.3% | 65.5% |
| Kalshi | Spread | 2,807 | 62.1% | 59.0% | -3.2 points | 60.7% | 59.1% |
| Kalshi | Total | 2,805 | 59.4% | 53.0% | -6.5 points | 52.1% | 50.2% |
| DraftKings | Winner | 2,540 | 68.0% | 63.3% | -4.7 points | 64.1% | 64.6% |
| DraftKings | Spread | 2,539 | 59.6% | 52.7% | -7.0 points | 53.3% | 51.8% |
| DraftKings | Total | 2,549 | 60.5% | 52.8% | -7.8 points | 53.6% | 51.0% |
| FanDuel | Winner | 2,251 | 69.7% | 66.1% | -3.6 points | 66.2% | 66.4% |
| FanDuel | Spread | 2,242 | 60.6% | 54.9% | -5.7 points | 51.6% | 53.1% |
| FanDuel | Total | 2,251 | 61.6% | 53.7% | -7.9 points | 50.2% | 50.2% |

## Do the five models contribute different views?

These are the deployable reserve models. The All-Pro Panel has a separate selection process. Different algorithms can still make identical calls. Here we count how often all five agree and how often the five split on the same quoted question.

| Market | All five agree | 4–1 | 3–2 | Distinct algorithms per active lineup |
|---|---:|---:|---:|---:|
| Winner | 266 | 86 | 60 | 2–5 |
| Spread | 144 | 133 | 135 | 1–5 |
| Total | 104 | 170 | 138 | 1–4 |

Agreement is a diagnostic only. It does not create a new pick or establish a model’s accuracy. The coverage file lists each venue, market and cutoff separately, with all 16 games accounted for.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.

## Week 15 original selections

[Every original rank and status](Week15-original-five-ledger.csv.gz) · [Supported calls](NFL-Week15-R266-Original-Picks.csv) · [All slots in the reserve CSV format](NFL-Week15-R266-Original-Top-Five.csv.gz)

The five original selections in each 2025 validation panel cover 420 active rank positions across 84 venue, market and deadline combinations. Each position may apply to several games. We recovered 79 of these positions from saved fitted models and verified every probability and decision on the corresponding 2025 validation questions. The order remains exactly as recorded in the original election. We issued no signed forecasts and assigned no grades.

The full ledger preserves all 9,600 rank slots, including elapsed deadlines, unavailable terms and unavailable fitted states. On the 1,236 questions with a valid quote and open deadline, we produced 1,171 original top-five calls. Of these, 394 are also in the R266 reserve and 777 come from earlier fitted releases. Do not count overlaps twice. Missing original calls remain empty. No reserve fills or displaces an original rank.

| Fitted release | Verified model roles | Week 15 calls |
|---|---:|---:|
| R262 | 19 | 275 |
| R263 | 10 | 152 |
| R264 | 10 | 136 |
| R265 | 14 | 214 |
| R266 | 26 | 394 |

## Availability by market

| Market | Eligible slots | Restored calls | Original first choices | Additional calls beyond reserve |
|---|---:|---:|---:|---:|
| Winner | 2,060 | 182 | 31 | 45 |
| Spread | 2,060 | 430 | 45 | 309 |
| Total | 2,060 | 559 | 120 | 423 |

The archive used 100 of 192 weekly fields and zero of 45 cutoff-specific fields. No current form, injury or weather values were available. The fitted pipelines applied their existing missing-value rules. The reduced-input count uses these same field groups on 2025 validation only. A forecast probability is conditional on a decisive outcome.

Read NFL-Week15-R266-Original-Picks.csv for supported calls only. NFL-Week15-R266-Original-Top-Five.csv.gz includes every slot. The separate R266 reserve uses only this edition's newly fitted pipelines. Venue, cutoff, game, model ID and rank identify each row. Polymarket US uses FanDuel 2025 exclusively for selection, with unverified US terms held.
