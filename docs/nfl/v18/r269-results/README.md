# NFL R269 · 208 finals at every deadline

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r269) · [Historical top five](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen top five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r269-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

R269 completed 1,287,021 configurations with zero fit failures. The target is **156 correct out of 208** for each venue, deadline and market. The historical leaders remain below that mark. Verified independent forward grades remain at zero.

## Best replay scores by venue

The historical high is the best score found among 100 individuals after the games. The frozen first choice is the individual selected before replay on the same deadline. The graded count excludes holds. Ties go to the higher matched accuracy and then lower validation rank. See [all deadlines and inputs](NFL-R269-Leaders.csv).

| Venue | Market | Before kickoff | Best historical | Graded | 2025 rank | Frozen first | Control | Historical model |
|---|---|---|---:|---:|---:|---:|---:|---|
| Kalshi | spread | T−1d | 133/208 | 208 | 47 | 120/208 | 120/208 | TensorFlow |
| Kalshi | total | T−10m | 132/208 | 208 | 41 | 111/208 | 102/208 | Orthogonal matching pursuit |
| Kalshi | winner | T−10m | 151/208 | 207 | 81 | 135/208 | 140/208 | PyTorch |
| DraftKings | spread | T−2h | 125/208 | 202 | 58 | 107/208 | 102/208 | Histogram gradient boosting |
| DraftKings | total | T−30m | 123/208 | 208 | 34 | 115/208 | 107/208 | BernoulliNB |
| DraftKings | winner | T−10m | 151/208 | 207 | 46 | 135/208 | 139/208 | PyTorch |
| FanDuel | spread | T−2h | 127/208 | 205 | 12 | 119/208 | 100/208 | BernoulliNB |
| FanDuel | total | T−5d | 130/208 | 208 | 54 | 104/208 | 104/208 | KNeighborsRegressor |
| FanDuel | winner | T−15m | 147/208 | 207 | 15 | 135/208 | 140/208 | GaussianProcessRegressor |
| Polymarket US | spread | T−15m | 22/208 | 28 | 20 | 16/208 | 9/208 | Perceptron |
| Polymarket US | total | T−1h | 22/208 | 28 | 13 | 14/208 | 11/208 | Logistic regression |
| Polymarket US | winner | T−15m | 97/208 | 128 | 15 | 89/208 | 91/208 | GaussianProcessRegressor |

Only 3 of the 120 panels had a frozen top-five model that matched the historical maximum. Across the 40 panels for each market, the highest frozen first-choice scores were 144/208 for winners, 120/208 for spreads and 115/208 for totals. These are also retrospective comparisons across deadlines. The [R262 winner record](../r262-results/) of 152/208 by DraftKings AdaBoost at 45 minutes remains in the historical record.

### Why totals moved

**The latest decline came two days before kickoff at FanDuel.** Logistic regression displaced LightGBM by two correct 2025 predictions, 154 to 152 on 248 grades. On the same 208 replay games, the replacement chose over 74 times, down from 120. It got 27 fewer overs and 19 more unders right. It corrected 51 picks and spoiled 59, dropping from 102 to 94. Every call was direct. The earlier model remains at rank three. At the same deadline Kalshi improved from 93 to 97. The FanDuel-selected Polymarket US lineup fell from seven to six correct on just 14 US grades.

FanDuel’s 15-minute first choice fell from 112/208 in R267 to 89/208 in R268. Logistic regression tied Elastic Net at 156/251 in validation and won the tie-break with a lower Brier loss. It changed 89 direct picks on the same 208 games, correcting 33 and spoiling 56. Correct unders fell from 59 to 39 and correct overs fell from 53 to 50. R269 scored 89/208 at that deadline, including 39 correct unders and 50 correct overs.

## Which selections changed

Every R269 comparison kept all 208 finals, the same lines, control directions, realized labels, timing categories and holds as R268. The 11,221 candidate positions common to both elections kept their scores. The remaining 779 of 12,000 slots changed occupants.

These are all first-choice changes on matched questions. A validation tie goes to the lower Brier score, which measures errors in predicted probabilities, followed by stable identity.

| Venue | Market | Time | R268 → R269 | Correct on validation | Replay gains / losses | Replay correct | Graded |
|---|---|---|---|---:|---:|---:|---:|
| Kalshi | winner | T−2d | QuadraticDiscriminantAnalysis → Ridge | 194 → 195 of 280 | 18 / 16 | 131 → 133/208 | 207 |
| FanDuel | spread | T−1h | GaussianNB → BernoulliNB | 156 → 157 of 249 | 58 / 32 | 90 → 116/208 | 205 |
| Polymarket US | spread | T−1h | GaussianNB → BernoulliNB | 156 → 157 of 249 | 10 / 5 | 13 → 18/208 | 28 |
| DraftKings | spread | T−45m | LightGBM → QuadraticDiscriminantAnalysis | 173 → 176 of 282 | 40 / 42 | 102 → 100/208 | 202 |
| FanDuel | spread | T−45m | Elastic Net → BernoulliNB | 157 → 159 of 249 | 41 / 39 | 113 → 115/208 | 205 |
| Polymarket US | spread | T−45m | Elastic Net → BernoulliNB | 157 → 159 of 249 | 11 / 2 | 8 → 17/208 | 28 |
| FanDuel | spread | T−30m | Perceptron → NearestCentroid | 154 → 159 of 250 | 49 / 52 | 105 → 102/208 | 205 |
| Polymarket US | spread | T−30m | Perceptron → NearestCentroid | 154 → 159 of 250 | 7 / 7 | 15 → 15/208 | 28 |
| FanDuel | spread | T−15m | ExtraTreesRegressor → BernoulliNB | 153 → 154 of 250 | 38 / 46 | 109 → 101/208 | 205 |
| Polymarket US | spread | T−15m | ExtraTreesRegressor → BernoulliNB | 153 → 154 of 250 | 7 / 1 | 10 → 16/208 | 28 |
| Kalshi | total | T−2d | MLPRegressor → Logistic regression | 172 → 175 of 283 | 40 / 36 | 93 → 97/208 | 208 |
| FanDuel | total | T−2d | LightGBM → Logistic regression | 152 → 154 of 248 | 51 / 59 | 102 → 94/208 | 208 |
| Polymarket US | total | T−2d | LightGBM → Logistic regression | 152 → 154 of 248 | 3 / 4 | 7 → 6/208 | 14 |

In [R266](../r266-results/), a logistic regression trained on both books took first place for five-minute totals on each sportsbook. At each venue it improved by two correct calls in validation. In replay it chose under much more frequently. DraftKings over picks fell from 150 to 72 and correct picks from 111 to 89. FanDuel over picks fell from 102 to 73 and correct picks from 100 to 89. All 208 decisions were graded directly. Both losses followed model changes on the same games. Another logistic model brought DraftKings back to 99 at that deadline in R268. FanDuel remained at 89. Polymarket US used the FanDuel election and its own eligible US quotes.

### Historical highs that changed after the new election

- FanDuel winner at T−2h moved from 145 to 144/208 because the previous leader fell outside the 100.
- FanDuel winner at T−1h moved from 146 to 145/208 because the previous leader fell outside the 100.
- FanDuel winner at T−15m moved from 148 to 147/208 because the previous leader fell outside the 100.
- Polymarket US winner at T−5m moved from 95 to 96/208 when a new candidate improved the high.
- DraftKings spread at T−1d moved from 120 to 118/208 because the previous leader fell outside the 100.
- FanDuel spread at T−15m moved from 120 to 119/208 because the previous leader fell outside the 100.
- FanDuel spread at T−10m moved from 127 to 125/208 because the previous leader fell outside the 100.
- FanDuel total at T−5d moved from 116 to 130/208 when a new candidate improved the high.
- DraftKings total at T−2d moved from 117 to 122/208 when a new candidate improved the high.
- Kalshi total at T−2h moved from 125 to 124/208 because the previous leader fell outside the 100.
- DraftKings total at T−2h moved from 122 to 121/208 because the previous leader fell outside the 100.
- DraftKings total at T−45m moved from 121 to 120/208 because the previous leader fell outside the 100.
- FanDuel total at T−45m moved from 123 to 119/208 because the previous leader fell outside the 100.
- FanDuel total at T−15m moved from 119 to 117/208 because the previous leader fell outside the 100.

## All-Pro Panel

The 90 validation elections seated all 33 families. Each election had 2,974 to 3,298 voting delegates and 78 to 97 contributors to the learned blends. Family ballots tied 7,110 times. There were 0 absent delegate calls on eligible replay questions and 0 low-turnout alerts.

The three voting methods agreed on 19,580 of 20,336 grades. All 39 collective methods agreed on 6,690 and missed 1,996 together. Adding similar models leaves those common errors unresolved.

At T−10m on Kalshi totals, all three votes agreed correctly 104 times, missed together 97 times and disagreed 7 times. Even a selector that knew every result in advance could get only 111/208 by choosing among those three votes. At least 45 unanimous errors would still need correcting to reach 156.

The shared credit blend divides credit for improved probabilities among families that gave similar predictions. The spectral blend discounts redundant differences from the venue price. The nearest-neighbor blend looks for earlier market errors on games with similar pregame forecasts. All three use earlier out-of-fold training predictions. Comparing these 39 methods with the previous 36 on this election, the three additions raised the highest collective score in 4 of 120 panels. The strongest collective method in hindsight beat the frozen first choice in 106 panels and beat the strongest individual in hindsight in 12.

| Market | Method | Panels beating frozen first | Panels beating control |
|---|---|---:|---:|
| spread | validation points | 24/40 | 36/40 |
| spread | shared credit | 11/40 | 19/40 |
| spread | spectral blend | 10/40 | 18/40 |
| spread | similar forecasts | 9/40 | 26/40 |
| total | ridge stack | 29/40 | 30/40 |
| total | shared credit | 15/40 | 13/40 |
| total | spectral blend | 20/40 | 16/40 |
| total | similar forecasts | 21/40 | 19/40 |
| winner | disagreement stack | 38/40 | 25/40 |
| winner | shared credit | 37/40 | 8/40 |
| winner | spectral blend | 37/40 | 8/40 |
| winner | similar forecasts | 37/40 | 18/40 |


### Taking a method from validation into replay

For each market, venue and deadline, a separate audit takes the combination with the most correct 2025 calls within the indicated group. It breaks ties by method name and uses FanDuel to select for Polymarket US. The table counts how often it beat both the frozen individual and the venue control on identical replay grades. The first number permits registered control fallbacks. The second requires direct calls throughout from both methods. Each market has 40 panels. These comparisons were designed after the games and do not replace any registered election.

| Market | Three votes | 36 learned combinations | All 39 methods |
|---|---:|---:|---:|
| winner | 11 including fallbacks, 9 direct | 17 including fallbacks, 17 direct | 12 including fallbacks, 10 direct |
| spread | 22 including fallbacks, 14 direct | 18 including fallbacks, 18 direct | 22 including fallbacks, 14 direct |
| total | 5 including fallbacks, 5 direct | 16 including fallbacks, 16 direct | 5 including fallbacks, 5 direct |

Across all 120 panels, the validation choice among the 36 learned combinations beat the frozen first individual on 78, the control on 73, and both on 51. The same games recur in these comparisons. Of 5,280 paired weekly sign tests for the frozen five, three votes and 36 blends against the control, 0 passed a 5% Holm correction. These are exploratory diagnostics.

## What the new inputs added

R269 reused 1,240,828 configurations and added 46,193. Each new configuration completed three expanding folds for 2022–24 and a final fit on 2020–24. All 184,772 new fits succeeded. R269 added 161 matchup inputs, a 68-input compact set and nine earlier error measures across seven contexts, including forecast disagreement, expected tempo and price movement. The search rotated all 1,023 subsets across selected algorithms, settings and sources. The complete cross-product remains open.

Across 12,000 finalist slots, the training sources were FanDuel (5,209), DraftKings (4,759), Both books (1,997), Both books by game (27), Football only (8). The Polymarket US panels repeat FanDuel validation ranks and use only US contracts for the exposed replay. Native training pairs remain unverified.

The following differences are the full model’s accuracy minus accuracy after changing the specified inputs. They are percentage points across matched 2025 Kalshi questions, with games repeated across configurations and cutoffs.

| Inputs changed | Winner | Spread | Total |
|---|---:|---:|---:|
| Full versus market inputs only | -1.65 | +1.15 | +3.30 |
| Full versus compact football inputs | -0.95 | +0.54 | +0.53 |
| Pressure | +0.27 | -0.17 | +0.18 |
| Coaching | -0.45 | +0.11 | +0.20 |
| Opponent comparisons | +0.69 | -0.17 | +1.09 |
| Pace | +0.44 | -0.23 | -0.01 |
| Context-dependent earlier errors | -0.19 | +0.51 | +0.07 |
| Contract interactions | +1.38 | +1.71 | -0.07 |
| Scoring distribution | -0.01 | +1.38 | -0.03 |
| Paired versus independent scoring errors | -0.11 | -0.04 | +0.07 |
| Projected weather | -0.10 | +0.17 | +0.16 |
| Injury effects | -0.65 | -0.20 | -0.14 |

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

[Panel counts](R269-panels.csv) · [Scores and fallbacks](R269-models-and-combinations.csv) · [12,000 rankings](nfl-r269-top100.csv.gz) · [Leaders and features](NFL-R269-Leaders.csv) · [Changes from R268](R268-R269-comparison.csv) · [Family contributions](NFL-R269-Families.csv.gz) · [All-Pro comparisons](NFL-R269-All-Pro.csv) · [Input removals](R269-ablations.csv.gz) · [Pregame coverage](R269-pregame-coverage.csv) · [Audit checks](R269-public-checks.json)

## R269 Week 15 reserve

[Switch to R269](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r269) · [R264 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r264) · [R263 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R265 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r265) · [R266 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r266) · [R267 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r267) · [R268 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r268) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [Score previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=score)

[One day before kickoff](NFL-Week15-R269-One-Day.csv) · [All R269 previews and holds](nfl-r269-week15-reserve.csv.gz) · [Coverage by market and deadline](R269-Week15-coverage.csv) · [Validation diagnostics](R269-reserve-validation.csv) · [Changes from R268](R268-R269-Week15-comparison.csv)

The R269 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R268 reserve and the score forecasts remain distinct. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

We calculated these previews at 1:04 AM Pacific on December 16, 2026. We used the latest compatible pairs in the checked archive as of the calculation. Kalshi observations span 1:01:54–1:02:12 AM Pacific on December 16. DraftKings and FanDuel observations are from 1:34:05–1:34:08 PM Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It alone establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers **102 of 192 weekly fields**. It keeps the original 57 schedule and training-season fields, adds an Eastern late-kickoff indicator and restores 38 matchup fields using 2021 profiles. These summarize coaching, drive outcomes, passing, pressure, rushing and turnovers. We also verified penalties, rest differences known five days beforehand and bye differences.

We added two verified interactions between passing depth and pressure, and between explosive rushing and rest. Each recovered field matched every stored value and missing entry on 1,901 prior rows. The newest team profile available for Week 15 was published August 2, 2022 and was 1,596 days old at the calculation. Historical tendencies can be wrong for today's roster. The other 90 weekly inputs and all 45 timed fields use the frozen pipeline's missing-value treatment. No current form, injuries or weather observations are available.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R269 full | R269 with 102 fields | R269 with 57 fields | R268 with 100 fields | Market |
|---|---:|---:|---:|---:|---:|
| Winner · KNeighborsRegressor | 192/280 | 189/280 | 186/280 | 191/280 | 184/280 |
| Spread · Ridge | 177/284 | 159/284 | 159/284 | 170/284 | 171/284 |
| Total · LogisticRegression | 174/284 | 154/284 | 165/284 | 129/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

## Isolating the 45 additional inputs

The same R269 fitted pipeline was evaluated twice, first with the original 57 fields and then with 102. Both calculations keep the same model, rank, historical quotes and questions. Counts combine repeated deadlines and venues. Gains and losses are 2025 questions on which the original and expanded input sets disagreed. A changed Week 15 pick has no known result.

| Lead model | Validation questions | Added correct | Lost correct | Net correct | Week 15 changes |
|---|---:|---:|---:|---:|---:|
| Winner | 7,597 | 171 | 163 | +8 | 17/412 |
| Spread | 7,588 | 489 | 398 | +91 | 53/412 |
| Total | 7,605 | 530 | 481 | +49 | 61/412 |

## What changed since R268

These counts compare the current lead reserve with R268. A changed line or named exchange team changes the contract, so those rows have no comparable side. A newer observation of the same contract may change the price. Only the last column holds the observation constant. Venues and deadlines reuse games.

| Market | Different contract | Same contract, newer quote | Same contract, same quote | Side changed on same contract | Side changed on same quote |
|---|---:|---:|---:|---:|---:|
| Winner | 0 | 144 | 268 | 66/412 | 37/268 |
| Spread | 0 | 144 | 268 | 157/412 | 114/268 |
| Total | 0 | 144 | 268 | 182/412 | 127/268 |

## How much difference do missing football inputs make?

These are 2025 checks of the top reserve model at each active deadline. They compare the same prices and games using the full and reduced inputs. The percentages pool repeated game questions, so they measure workload across deadlines. They do not estimate performance on independent games.

| Venue | Market | Graded questions | R269 full | R269 reduced | Change from masking | R268 reduced | Market |
|---|---|---:|---:|---:|---:|---:|---:|
| Kalshi | Winner | 2,806 | 68.2% | 66.0% | -2.3 points | 62.9% | 65.5% |
| Kalshi | Spread | 2,807 | 61.7% | 59.5% | -2.2 points | 60.3% | 59.1% |
| Kalshi | Total | 2,805 | 60.5% | 52.9% | -7.6 points | 52.9% | 50.2% |
| DraftKings | Winner | 2,540 | 67.8% | 64.1% | -3.7 points | 65.3% | 64.6% |
| DraftKings | Spread | 2,539 | 60.2% | 54.1% | -6.1 points | 53.4% | 51.8% |
| DraftKings | Total | 2,549 | 60.3% | 53.2% | -7.1 points | 54.1% | 51.0% |
| FanDuel | Winner | 2,251 | 69.8% | 67.3% | -2.5 points | 67.8% | 66.4% |
| FanDuel | Spread | 2,242 | 62.1% | 56.8% | -5.3 points | 53.7% | 53.1% |
| FanDuel | Total | 2,251 | 61.4% | 52.3% | -9.1 points | 54.0% | 50.2% |

## Do the five models contribute different views?

These are the deployable reserve models. The All-Pro Panel has a separate selection process. Different algorithms can still make identical calls. Here we count how often all five agree and how often the five split on the same quoted question.

| Market | All five agree | 4–1 | 3–2 | Distinct algorithms per active lineup |
|---|---:|---:|---:|---:|
| Winner | 295 | 62 | 55 | 3–5 |
| Spread | 137 | 141 | 134 | 2–4 |
| Total | 121 | 144 | 147 | 1–5 |

Agreement is a diagnostic only. It does not create a new pick or establish a model’s accuracy. The coverage file lists each venue, market and cutoff separately, with all 16 games accounted for.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.

## Week 15 original selections

[Every original rank and status](Week15-original-five-ledger.csv.gz) · [Supported calls](NFL-Week15-R269-Original-Picks.csv) · [All slots in the reserve CSV format](NFL-Week15-R269-Original-Top-Five.csv.gz)

The five original selections in each 2025 validation panel cover 420 active rank positions across 84 venue, market and deadline combinations. Each position may apply to several games. We recovered 154 of these positions from saved fitted models and verified every probability and decision on the corresponding 2025 validation questions. The order remains exactly as recorded in the original election. We issued no signed forecasts and assigned no grades.

The full ledger preserves all 9,600 rank slots, including elapsed deadlines, unavailable terms and unavailable fitted states. On the 1,236 questions with a valid quote and open deadline, we produced 2,302 original top-five calls. Of these, 587 are also in the R269 reserve and 1,715 come from earlier fitted releases. Do not count overlaps twice. Missing original calls remain empty. No reserve fills or displaces an original rank.

| Fitted release | Verified model roles | Week 15 calls |
|---|---:|---:|
| R262 | 12 | 168 |
| R263 | 8 | 122 |
| R264 | 5 | 61 |
| R265 | 10 | 154 |
| R266 | 18 | 274 |
| R267 | 21 | 312 |
| R268 | 41 | 624 |
| R269 | 39 | 587 |

## Availability by market

| Market | Eligible slots | Restored calls | Original first choices | Additional calls beyond reserve |
|---|---:|---:|---:|---:|
| Winner | 2,060 | 544 | 120 | 514 |
| Spread | 2,060 | 866 | 119 | 581 |
| Total | 2,060 | 892 | 179 | 620 |

The archive used 102 of 192 weekly fields and zero of 45 cutoff-specific fields. No current form, injury or weather values were available. The fitted pipelines applied their existing missing-value rules. The reduced-input count uses these same field groups on 2025 validation only. A forecast probability is conditional on a decisive outcome.

Read NFL-Week15-R269-Original-Picks.csv for supported calls only. NFL-Week15-R269-Original-Top-Five.csv.gz includes every slot. The separate R269 reserve uses only this edition's newly fitted pipelines. Venue, cutoff, game, model ID and rank identify each row. Polymarket US uses FanDuel 2025 exclusively for selection, with unverified US terms held.

## Top 100 preview · verified subset

[All Week 15 votes and holds](Week15-top100-votes.csv.gz)

Of 1,920 venue, market and deadline combinations, 1,236 had restored models. The remaining 684 stayed held. On the supported questions only 11–62 of 100 original validation selections were available. They represented 3–14 families. This diagnostic compares three ballots within that subset. It is separate from the full All-Pro Panel, the original five and the reserve.

Each restored model votes once. The family method gives one vote to each family with a majority. The points method retains the registered 2025 family allocations and leaves missing or tied votes unspent. Low turnout was flagged on 183 questions. A tied ballot makes no call. Model counts and points indicate agreement only. All of these previews are unsigned. Quotes were required at or before calculation and before the deadline. Raw payout records remain private.

## All-Pro Panel · recovered delegates

[Week 15 All-Pro Panel ballots and holds](Week15-All-Pro-votes.csv.gz)

We restored 38,072 of 268,847 seats across the supported questions. The panel uses the original 2025 family allocations. On each of the 1,236 supported questions it received votes from 363 to 527 delegates across 11 to 26 families. Low turnout affected 0 questions. The voting rules favored opposing sides in 102 cases. No missing seat was filled or reassigned. The three ballots are unsigned and use the same reduced inputs as the reserves.

## Coverage across venues and restored inputs

[120 panels, missing seats and deadlines](Week15-row-checks.csv) · [Verification failures](Week15-restoration-checks.csv)

The 16-game slate has previews for 1,236 of 1,920 questions. All five reserve choices appear for each supported question. The original 2025 lineup has at least one restored model on 1,018 questions, the first model on 418, and all five on 60. All forecasts are unsigned. They carry zero forward grades.

## Which families supplied the one-day Kalshi votes?

| Market | Restored seats | Families | One active model | Seats from largest five families | Maximum points of 10,000 |
|---|---:|---:|---:|---:|---:|
| Winner | 429/3,016 | 21/33 | 11 | 338/429 | 6,449 |
| Spread | 363/3,226 | 14/33 | 4 | 289/363 | 4,460 |
| Total | 398/3,284 | 11/33 | 1 | 324/398 | 3,745 |

Each family keeps its original validation points. Ties reduce the number of points cast. A large count of delegates can still describe only a few distinct opinions. The detailed checks list the five largest voting families in every supported group.

## What did the two recovered inputs change?

We checked each Kalshi first reserve on the same 2025 prices with 100 and then 102 weekly fields. The added terms link passing depth to pressure and explosive rushing to rest. A gain corrected an earlier miss. A loss spoiled a correct call. No result changed the frozen ranks.

| One day before kickoff | Original full model | 100 fields | 102 fields | Gained | Lost | Venue control | Week 15 picks changed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Winner | 192/280 | 187/280 | 189/280 | 3 | 1 | 184/280 | 0/16 |
| Spread | 177/284 | 159/284 | 159/284 | 0 | 0 | 171/284 | 0/16 |
| Total | 174/284 | 151/284 | 154/284 | 4 | 1 | 132/284 | 0/16 |

These checks use published 2025 validation rows. They cannot establish accuracy on the upcoming games. All 45 cutoff-specific inputs remain unavailable, including weather and injuries. Team profiles use the 2021 season. The four-venue ledger retains all 120 panels, including unverified US questions.

## Which fitted models failed verification?

The All-Pro Panel and the top 100 both withheld the same four positions after checking their saved 2025 probabilities. All four ranks remain unchanged and no substitute voted.

The checks found 35 probability differences, the largest 2.22e-16. All predicted sides matched. The voting rules require exact agreement for every probability.

Three of these positions also appear in the separately selected reserve. Its checks matched the saved fitted state and 2025 correct count. The reserve keeps 47 unsigned diagnostic previews at those ranks. They do not enter either ballot or the original five.

| Venue | Market | Cutoff | Family | Top-100 rank | Reserve rank | Reserve previews | Probabilities differing | Maximum difference | Sides differing |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| DraftKings | Total | T5M | KNeighborsRegressor | 71 | — | 0 | 3 | 2.22e-16 | 0 |
| DraftKings | Winner | T5M | KNeighborsRegressor | 55 | 3 | 15 | 11 | 2.22e-16 | 0 |
| Kalshi | Spread | T1H | KNeighborsRegressor | 27 | 2 | 16 | 10 | 2.22e-16 | 0 |
| Kalshi | Winner | T5M | KNeighborsRegressor | 28 | 1 | 16 | 11 | 1.11e-16 | 0 |
