# NFL R267 · 208 finals at every deadline

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Historical top five](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen top five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r267-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

R267 completed 1,199,196 configurations with zero fit failures. The target is **156 correct out of 208** for each venue, deadline and market. The historical leaders remain below that mark. Verified independent forward grades remain at zero.

## Best replay scores by venue

The historical high is the best score found among 100 individuals after the games. The frozen first choice is the individual selected before replay on the same deadline. The graded count excludes holds. Ties go to the higher matched accuracy and then lower validation rank. See [all deadlines and inputs](NFL-R267-Leaders.csv).

| Venue | Market | Before kickoff | Best historical | Graded | 2025 rank | Frozen first | Control | Historical model |
|---|---|---|---:|---:|---:|---:|---:|---|
| Kalshi | spread | T−1d | 136/208 | 208 | 95 | 120/208 | 120/208 | Huber regression |
| Kalshi | total | T−10m | 132/208 | 208 | 38 | 111/208 | 102/208 | Orthogonal matching pursuit |
| Kalshi | winner | T−10m | 151/208 | 207 | 65 | 135/208 | 140/208 | PyTorch |
| DraftKings | spread | T−2h | 125/208 | 202 | 47 | 107/208 | 102/208 | Histogram gradient boosting |
| DraftKings | total | T−30m | 123/208 | 208 | 23 | 115/208 | 107/208 | BernoulliNB |
| DraftKings | winner | T−10m | 151/208 | 207 | 43 | 142/208 | 139/208 | PyTorch |
| FanDuel | spread | T−1h | 132/208 | 205 | 95 | 103/208 | 103/208 | Histogram gradient boosting |
| FanDuel | total | T−1h | 126/208 | 208 | 21 | 102/208 | 109/208 | CatBoost |
| FanDuel | winner | T−15m | 148/208 | 207 | 81 | 134/208 | 140/208 | ARDRegression |
| Polymarket US | spread | T−15m | 22/208 | 28 | 13 | 10/208 | 9/208 | Perceptron |
| Polymarket US | total | T−1h | 22/208 | 28 | 10 | 14/208 | 11/208 | Logistic regression |
| Polymarket US | winner | T−15m | 97/208 | 128 | 9 | 88/208 | 91/208 | GaussianProcessRegressor |

Only 3 of the 120 panels had a frozen top-five model that matched the historical maximum. Across the 40 panels for each market, the highest frozen first-choice scores were 144/208 for winners, 120/208 for spreads and 115/208 for totals. These are also retrospective comparisons across deadlines. The [R262 winner record](../r262-results/) of 152/208 by DraftKings AdaBoost at 45 minutes remains in the historical record.

## Which selections changed

Every R267 comparison kept all 208 finals, the same lines, control directions, realized labels, timing categories and holds as R266. The 11,504 candidate positions common to both elections kept their scores. The remaining 496 of 12,000 slots changed occupants.

These are all first-choice changes on matched questions. A validation tie goes to the lower Brier score, which measures errors in predicted probabilities, followed by stable identity.

| Venue | Market | Time | R266 → R267 | Correct on validation | Replay gains / losses | Replay correct | Graded |
|---|---|---|---|---:|---:|---:|---:|
| FanDuel | winner | T−15m | Huber regression → PLSRegression | 176 → 178 of 251 | 12 / 11 | 133 → 134/208 | 207 |
| Polymarket US | winner | T−15m | Huber regression → PLSRegression | 176 → 178 of 251 | 8 / 9 | 89 → 88/208 | 128 |
| FanDuel | winner | T−10m | BernoulliNB → Ridge | 178 → 178 of 251 | 13 / 9 | 132 → 136/208 | 207 |
| Polymarket US | winner | T−10m | BernoulliNB → Ridge | 178 → 178 of 251 | 6 / 5 | 91 → 92/208 | 128 |
| DraftKings | spread | T−2d | TensorFlow → BernoulliNB | 166 → 168 of 278 | 52 / 50 | 115 → 117/208 | 204 |
| FanDuel | spread | T−5m | SVR → ExtraTreesRegressor | 154 → 157 of 250 | 50 / 46 | 99 → 103/208 | 206 |
| Polymarket US | spread | T−5m | SVR → ExtraTreesRegressor | 154 → 157 of 250 | 7 / 4 | 14 → 17/208 | 27 |

In [R266](../r266-results/), a logistic regression trained on both books took first place for five-minute totals on each sportsbook. At each venue it improved by two correct calls in validation. In replay it chose under much more frequently. DraftKings over picks fell from 150 to 72 and correct picks from 111 to 89. FanDuel over picks fell from 102 to 73 and correct picks from 100 to 89. All 208 decisions were graded directly. The loss was a change of model on the same games. Polymarket US used the FanDuel election and its own eligible US quotes.

Historical highs that changed after the new election

- FanDuel winner at T−30m moved from 146 to 145/208. Here the previous leader fell outside the 100.
- Polymarket US winner at T−30m moved from 95 to 93/208. Here the previous leader fell outside the 100.
- Polymarket US spread at T−2d moved from 11 to 10/208. Here the previous leader fell outside the 100.
- FanDuel spread at T−2h moved from 120 to 127/208. Here a newly admitted candidate improved the high.
- Kalshi spread at T−30m moved from 126 to 124/208. Here the previous leader fell outside the 100.
- Polymarket US total at T−5d moved from 10 to 9/208. Here the previous leader fell outside the 100.
- FanDuel total at T−2d moved from 121 to 116/208. Here the previous leader fell outside the 100.
- DraftKings total at T−5m moved from 125 to 118/208. Here the previous leader fell outside the 100.

## All-Pro Panel

The 90 validation elections seated all 33 families. Each election had 2,969 to 3,298 voting delegates and 77 to 97 contributors to the learned blends. Family ballots tied 7,031 times. There were 0 absent delegate calls on eligible replay questions and 0 low-turnout alerts.

The three voting methods agreed on 19,576 of 20,336 grades. All 33 collective methods agreed on 6,829 and missed 2,071 together. Adding similar models leaves those common errors unresolved.

Season balance gives extra attention to seasons with weak performance against the market. Family overrides looks for situations where dissenting families corrected more calls than they spoiled. Probability shape tests whether the level and spread of confidence reveal mistakes even during unanimous votes. Comparing these 33 methods to the prior 30 on this election, the three additions raised the highest collective score in 6 of 120 panels. The strongest collective method in hindsight beat the frozen first choice in 108 panels and beat the strongest individual in hindsight in 14.

| Market | Method | Panels beating frozen first | Panels beating control |
|---|---|---:|---:|
| spread | validation points | 25/40 | 36/40 |
| spread | season balance | 20/40 | 34/40 |
| spread | family overrides | 10/40 | 14/40 |
| spread | probability shape | 12/40 | 21/40 |
| total | ridge stack | 27/40 | 27/40 |
| total | season balance | 26/40 | 24/40 |
| total | family overrides | 17/40 | 11/40 |
| total | probability shape | 20/40 | 26/40 |
| winner | disagreement stack | 36/40 | 25/40 |
| winner | season balance | 33/40 | 11/40 |
| winner | family overrides | 34/40 | 8/40 |
| winner | probability shape | 34/40 | 8/40 |


### Taking a method from validation into replay

For each market, venue and deadline, a separate audit takes the combination with the most correct 2025 calls within the indicated group. It breaks ties by method name and uses FanDuel to select for Polymarket US. The table counts how often it beat both the frozen individual and the venue control on identical replay grades. The first number permits registered control fallbacks. The second requires direct calls throughout from both methods. Each market has 40 panels. These comparisons were designed after the games and do not replace any registered election.

| Market | Three votes | Thirty learned combinations | All 33 methods |
|---|---:|---:|---:|
| winner | 14 including fallbacks, 14 direct | 16 including fallbacks, 16 direct | 13 including fallbacks, 13 direct |
| spread | 24 including fallbacks, 14 direct | 22 including fallbacks, 22 direct | 24 including fallbacks, 14 direct |
| total | 5 including fallbacks, 2 direct | 17 including fallbacks, 17 direct | 5 including fallbacks, 2 direct |

The same games recur in these comparisons. Of 4,560 paired weekly sign tests for the frozen five, three votes and 30 blends against the control, 0 passed a 5% Holm correction. These are exploratory diagnostics.

## What the new inputs added

R267 reused 1,159,271 configurations and added 39,925. Each new configuration completed three expanding folds for 2022–24 and a final fit on 2020–24. All 159,700 new fits succeeded. R267 added 120 matchup inputs, a 59-input compact set and seven measures of earlier errors across four contexts including disagreement, movement and quote age. The search rotated all 1,023 subsets across selected algorithms, settings and sources. The complete cross-product remains open.

The following differences are the full model’s accuracy minus accuracy after changing the specified inputs. They are percentage points across matched 2025 Kalshi questions, with games repeated across configurations and cutoffs.

| Inputs changed | Winner | Spread | Total |
|---|---:|---:|---:|
| Full versus market inputs only | -2.11 | +0.74 | +1.13 |
| Full versus compact football inputs | -1.08 | -0.34 | -0.63 |
| Pressure | -0.45 | -0.80 | +0.64 |
| Coaching | -0.16 | -0.34 | -0.29 |
| Opponent comparisons | +1.07 | +1.48 | -0.75 |
| Pace | -0.48 | -0.09 | +0.18 |
| Context-dependent earlier errors | -0.42 | -0.13 | -0.12 |
| Contract interactions | +0.31 | -0.91 | -0.64 |
| Projected weather | -0.10 | -0.16 | +0.09 |
| Injury effects | -0.40 | -0.98 | +0.20 |

Input removals also affect related interactions. At 15 minutes, the new weather group covered up to 129/208 replay games. The injury group covered up to 38/1,408 training games, 13/285 validation games and 0/208 replay games. The coverage is too sparse to estimate a current season-wide injury effect. Weather forecasts use airport proxies. Roof, surface, temperature and player assignments remain unverified.

## Coverage and controls

The 2025 validation roster includes 272 regular-season games and 13 postseason games. Only FanDuel 2025 selected the Polymarket US lineup. The 2026 Polymarket US replay uses its own verified US pairs. Other venues used their own selection and test questions. The replay includes all original 207 games plus Pittsburgh at Jacksonville. Unsupported rows stay in the count without a win or loss.

| Venue | Official questions | Exact | Latest eligible earlier | Missing or late | Tie or push | Graded |
|---|---:|---:|---:|---:|---:|---:|
| Kalshi | 6,240 | 2,876 | 3,352 | 2 | 10 | 6,228 |
| DraftKings | 6,240 | 0 | 6,173 | 0 | 67 | 6,173 |
| FanDuel | 6,240 | 0 | 6,202 | 0 | 38 | 6,202 |
| Polymarket US | 6,240 | 0 | 1,733 | 4,507 | 0 | 1,733 |

All 120 panels show 208 finals and 38 have all 208 usable grades. Week 15 previews have separate observation times and remain outside the verified forward record. Weekly locks and Circa remain independent.

[Panel counts](R267-panels.csv) · [Scores and fallbacks](R267-models-and-combinations.csv) · [12,000 rankings](nfl-r267-top100.csv.gz) · [Leaders and features](NFL-R267-Leaders.csv) · [Changes from R266](R266-R267-comparison.csv) · [Family contributions](NFL-R267-Families.csv.gz) · [All-Pro comparisons](NFL-R267-All-Pro.csv) · [Input removals](R267-ablations.csv.gz) · [Pregame coverage](R267-pregame-coverage.csv) · [Audit checks](R267-public-checks.json)

## R267 Week 15 reserve

[Switch to R267](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r267) · [R264 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r264) · [R263 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R265 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r265) · [R266 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r266) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [Score previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=score)

[One day before kickoff](NFL-Week15-R267-One-Day.csv) · [All R267 previews and holds](nfl-r267-week15-reserve.csv.gz) · [Coverage by market and deadline](R267-Week15-coverage.csv) · [Validation diagnostics](R267-reserve-validation.csv) · [Changes from R266](R266-R267-Week15-comparison.csv)

The R267 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R266 reserve and the score forecasts remain distinct. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

The comparison was calculated at 11:07 PM Pacific on December 15, 2026. It uses the latest compatible pairs in the checked archive as of the calculation. Kalshi observations span 11:03:31–11:03:49 PM Pacific on December 15. DraftKings and FanDuel observations are from 1:34:05–1:34:08 PM Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers **100 of 192 weekly fields**. It keeps the original 57 schedule and training-season fields, adds an Eastern late-kickoff indicator and restores 38 matchup fields using 2021 profiles. These summarize coaching, drive outcomes, passing, pressure, rushing and turnovers. We also verified penalties, rest differences known five days beforehand and bye differences.

Verified interaction products are listed in the weekly input audit. Each recovered field matched every stored value and missing entry on 1,901 prior rows. The newest team profile available for Week 15 was published August 2, 2022 and was 1,596 days old at the calculation. Historical tendencies can be wrong for today's roster. The other 92 weekly inputs and all 45 timed fields use the frozen pipeline's missing-value treatment. No current form, injuries or weather observations are available.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R267 full | R267 with 100 fields | R267 with 57 fields | R266 with 100 fields | Market |
|---|---:|---:|---:|---:|---:|
| Winner · Ridge | 192/280 | 175/280 | 171/280 | 189/280 | 184/280 |
| Spread · Ridge | 177/284 | 157/284 | 157/284 | 172/284 | 171/284 |
| Total · LogisticRegression | 166/284 | 144/284 | 144/284 | 151/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

## Isolating the 43 additional inputs

The same R267 fitted pipeline was evaluated twice, first with the original 57 fields and then with 100. Both calculations keep the same model, rank, historical quotes and questions. Counts combine repeated deadlines and venues. Gains and losses are 2025 questions on which the original and expanded input sets disagreed. A changed Week 15 pick has no known result.

| Lead model | Validation questions | Added correct | Lost correct | Net correct | Week 15 changes |
|---|---:|---:|---:|---:|---:|
| Winner | 7,597 | 198 | 136 | +62 | 15/412 |
| Spread | 7,588 | 291 | 299 | -8 | 40/412 |
| Total | 7,605 | 484 | 432 | +52 | 46/412 |

## What changed since R266

These counts compare the current lead reserve with R266. A changed line or named exchange team changes the contract, so those rows have no comparable side. A newer observation of the same contract may change the price. Only the last column holds the observation constant. Venues and deadlines reuse games.

| Market | Different contract | Same contract, newer quote | Same contract, same quote | Side changed on same contract | Side changed on same quote |
|---|---:|---:|---:|---:|---:|
| Winner | 9 | 135 | 268 | 84/403 | 60/268 |
| Spread | 0 | 144 | 268 | 154/412 | 111/268 |
| Total | 0 | 144 | 268 | 171/412 | 109/268 |

## How much difference do missing football inputs make?

These are 2025 checks of the top reserve model at each active deadline. They compare the same prices and games using the full and reduced inputs. The percentages pool repeated game questions, so they measure workload across deadlines. They do not estimate performance on independent games.

| Venue | Market | Graded questions | R267 full | R267 reduced | Change from masking | R266 reduced | Market |
|---|---|---:|---:|---:|---:|---:|---:|
| Kalshi | Winner | 2,806 | 68.2% | 66.0% | -2.2 points | 65.2% | 65.5% |
| Kalshi | Spread | 2,807 | 62.3% | 58.3% | -4.0 points | 59.0% | 59.1% |
| Kalshi | Total | 2,805 | 59.5% | 53.7% | -5.8 points | 53.0% | 50.2% |
| DraftKings | Winner | 2,540 | 67.9% | 63.3% | -4.6 points | 63.3% | 64.6% |
| DraftKings | Spread | 2,539 | 60.0% | 52.9% | -7.1 points | 52.7% | 51.8% |
| DraftKings | Total | 2,549 | 59.8% | 51.9% | -7.9 points | 52.8% | 51.0% |
| FanDuel | Winner | 2,251 | 70.3% | 67.0% | -3.3 points | 66.1% | 66.4% |
| FanDuel | Spread | 2,242 | 61.1% | 53.9% | -7.2 points | 54.9% | 53.1% |
| FanDuel | Total | 2,251 | 59.9% | 52.6% | -7.3 points | 53.7% | 50.2% |

## Do the five models contribute different views?

These are the deployable reserve models. The All-Pro Panel has a separate selection process. Different algorithms can still make identical calls. Here we count how often all five agree and how often the five split on the same quoted question.

| Market | All five agree | 4–1 | 3–2 | Distinct algorithms per active lineup |
|---|---:|---:|---:|---:|
| Winner | 301 | 61 | 50 | 2–5 |
| Spread | 94 | 148 | 170 | 2–5 |
| Total | 84 | 144 | 184 | 1–4 |

Agreement is a diagnostic only. It does not create a new pick or establish a model’s accuracy. The coverage file lists each venue, market and cutoff separately, with all 16 games accounted for.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.

## Week 15 original selections

[Every original rank and status](Week15-original-five-ledger.csv.gz) · [Supported calls](NFL-Week15-R267-Original-Picks.csv) · [All slots in the reserve CSV format](NFL-Week15-R267-Original-Top-Five.csv.gz)

The five original selections in each 2025 validation panel cover 420 active rank positions across 84 venue, market and deadline combinations. Each position may apply to several games. We recovered 99 of these positions from saved fitted models and verified every probability and decision on the corresponding 2025 validation questions. The order remains exactly as recorded in the original election. We issued no signed forecasts and assigned no grades.

The full ledger preserves all 9,600 rank slots, including elapsed deadlines, unavailable terms and unavailable fitted states. On the 1,236 questions with a valid quote and open deadline, we produced 1,467 original top-five calls. Of these, 357 are also in the R267 reserve and 1,110 come from earlier fitted releases. Do not count overlaps twice. Missing original calls remain empty. No reserve fills or displaces an original rank.

| Fitted release | Verified model roles | Week 15 calls |
|---|---:|---:|
| R262 | 18 | 259 |
| R263 | 10 | 152 |
| R264 | 9 | 121 |
| R265 | 14 | 214 |
| R266 | 24 | 364 |
| R267 | 24 | 357 |

## Availability by market

| Market | Eligible slots | Restored calls | Original first choices | Additional calls beyond reserve |
|---|---:|---:|---:|---:|
| Winner | 2,060 | 345 | 61 | 167 |
| Spread | 2,060 | 547 | 74 | 399 |
| Total | 2,060 | 575 | 120 | 544 |

The archive used 100 of 192 weekly fields and zero of 45 cutoff-specific fields. No current form, injury or weather values were available. The fitted pipelines applied their existing missing-value rules. The reduced-input count uses these same field groups on 2025 validation only. A forecast probability is conditional on a decisive outcome.

Read NFL-Week15-R267-Original-Picks.csv for supported calls only. NFL-Week15-R267-Original-Top-Five.csv.gz includes every slot. The separate R267 reserve uses only this edition's newly fitted pipelines. Venue, cutoff, game, model ID and rank identify each row. Polymarket US uses FanDuel 2025 exclusively for selection, with unverified US terms held.

## Top 100 preview · verified subset

[All Week 15 votes and holds](Week15-top100-votes.csv.gz)

Of 1,920 venue, market and deadline combinations, 1,236 had restored models. The remaining 684 stayed held. On the supported questions only 8–46 of 100 original validation selections were available. They represented 3–12 families. This diagnostic compares three ballots within that subset. It is separate from the full All-Pro Panel, the original five and the reserve.

Each restored model votes once. The family method gives one vote to each family with a majority. The points method retains the registered 2025 family allocations and leaves missing or tied votes unspent. Low turnout was flagged on 437 questions. A tied ballot makes no call. Model counts and points indicate agreement only. All of these previews are unsigned. Quotes were required at or before calculation and before the deadline. Raw payout records remain private.
