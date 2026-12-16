# NFL R268 · 208 finals at every deadline

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r268) · [Historical top five](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen top five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r268-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

R268 completed 1,240,828 configurations with zero fit failures. The target is **156 correct out of 208** for each venue, deadline and market. The historical leaders remain below that mark. Verified independent forward grades remain at zero.

## Best replay scores by venue

The historical high is the best score found among 100 individuals after the games. The frozen first choice is the individual selected before replay on the same deadline. The graded count excludes holds. Ties go to the higher matched accuracy and then lower validation rank. See [all deadlines and inputs](NFL-R268-Leaders.csv).

| Venue | Market | Before kickoff | Best historical | Graded | 2025 rank | Frozen first | Control | Historical model |
|---|---|---|---:|---:|---:|---:|---:|---|
| Kalshi | spread | T−1d | 133/208 | 208 | 46 | 120/208 | 120/208 | TensorFlow |
| Kalshi | total | T−10m | 132/208 | 208 | 40 | 111/208 | 102/208 | Orthogonal matching pursuit |
| Kalshi | winner | T−10m | 151/208 | 207 | 75 | 135/208 | 140/208 | PyTorch |
| DraftKings | spread | T−2h | 125/208 | 202 | 52 | 107/208 | 102/208 | Histogram gradient boosting |
| DraftKings | total | T−30m | 123/208 | 208 | 32 | 115/208 | 107/208 | BernoulliNB |
| DraftKings | winner | T−10m | 151/208 | 207 | 45 | 135/208 | 139/208 | PyTorch |
| FanDuel | spread | T−2h | 127/208 | 205 | 7 | 119/208 | 100/208 | BernoulliNB |
| FanDuel | total | T−1h | 126/208 | 208 | 25 | 102/208 | 109/208 | CatBoost |
| FanDuel | winner | T−15m | 148/208 | 207 | 96 | 135/208 | 140/208 | ARDRegression |
| Polymarket US | spread | T−15m | 22/208 | 28 | 18 | 10/208 | 9/208 | Perceptron |
| Polymarket US | total | T−1h | 22/208 | 28 | 12 | 14/208 | 11/208 | Logistic regression |
| Polymarket US | winner | T−15m | 97/208 | 128 | 12 | 89/208 | 91/208 | GaussianProcessRegressor |

Only 4 of the 120 panels had a frozen top-five model that matched the historical maximum. Across the 40 panels for each market, the highest frozen first-choice scores were 144/208 for winners, 120/208 for spreads and 115/208 for totals. These are also retrospective comparisons across deadlines. The [R262 winner record](../r262-results/) of 152/208 by DraftKings AdaBoost at 45 minutes remains in the historical record.

### Two different reasons a score can fall

**The selected model changed on FanDuel totals at T−15m.** Both candidates got 156 of 251 validation questions right. Logistic regression won the probability tie-break over Elastic Net, with Brier loss of 0.2404 versus 0.2442. On the same 208 replay games the new selection corrected 33 decisions and spoiled 56. Correct over calls fell from 53 to 50 and correct unders fell from 59 to 39. That explains the drop from 112 to 89. Every call was direct. The former selection is still available at rank two.

**The 100 finalists changed on Kalshi spreads at T−1d.** The [R267 Huber result of 136/208](../r267-results/NFL-R267-Leaders.csv) remains in its original edition. Huber tied the new 100th model on validation with 175 correct out of 284. Its Brier loss of 0.232772 was higher than 0.232375, so Huber left the new roster. The archived score still stands. The first preselected model stayed at 120/208.

## Which selections changed

Every R268 comparison kept all 208 finals, the same lines, control directions, realized labels, timing categories and holds as R267. The 10,955 candidate positions common to both elections kept their scores. The remaining 1,045 of 12,000 slots changed occupants.

These are all first-choice changes on matched questions. A validation tie goes to the lower Brier score, which measures errors in predicted probabilities, followed by stable identity.

| Venue | Market | Time | R267 → R268 | Correct on validation | Replay gains / losses | Replay correct | Graded |
|---|---|---|---|---:|---:|---:|---:|
| DraftKings | winner | T−2d | XGBoost → Elastic Net | 194 → 197 of 281 | 18 / 13 | 132 → 137/208 | 207 |
| FanDuel | winner | T−1h | MLPRegressor → Ridge | 175 → 177 of 250 | 34 / 26 | 129 → 137/208 | 207 |
| Polymarket US | winner | T−1h | MLPRegressor → Ridge | 175 → 177 of 250 | 16 / 15 | 86 → 87/208 | 128 |
| FanDuel | winner | T−15m | PLSRegression → Ridge | 178 → 179 of 251 | 9 / 8 | 134 → 135/208 | 207 |
| Polymarket US | winner | T−15m | PLSRegression → Ridge | 178 → 179 of 251 | 5 / 4 | 88 → 89/208 | 128 |
| DraftKings | winner | T−10m | Histogram gradient boosting → Ridge | 194 → 195 of 283 | 14 / 21 | 142 → 135/208 | 207 |
| FanDuel | winner | T−10m | Ridge → Ridge | 178 → 179 of 251 | 16 / 15 | 136 → 137/208 | 207 |
| Polymarket US | winner | T−10m | Ridge → Ridge | 178 → 179 of 251 | 6 / 10 | 92 → 88/208 | 128 |
| FanDuel | spread | T−1h | Histogram gradient boosting → GaussianNB | 155 → 156 of 249 | 38 / 51 | 103 → 90/208 | 205 |
| Polymarket US | spread | T−1h | Histogram gradient boosting → GaussianNB | 155 → 156 of 249 | 6 / 6 | 13 → 13/208 | 28 |
| DraftKings | total | T−5d | BernoulliNB → Logistic regression | 171 → 172 of 280 | 49 / 46 | 99 → 102/208 | 208 |
| FanDuel | total | T−2h | LinearRegression → Logistic regression | 157 → 159 of 250 | 44 / 43 | 106 → 107/208 | 208 |
| Polymarket US | total | T−2h | LinearRegression → Logistic regression | 157 → 159 of 250 | 5 / 6 | 10 → 9/208 | 18 |
| DraftKings | total | T−1h | Ridge → BernoulliNB | 171 → 172 of 283 | 46 / 53 | 104 → 97/208 | 208 |
| FanDuel | total | T−15m | Elastic Net → Logistic regression | 156 → 156 of 251 | 33 / 56 | 112 → 89/208 | 208 |
| Polymarket US | total | T−15m | Elastic Net → Logistic regression | 156 → 156 of 251 | 10 / 5 | 13 → 18/208 | 28 |
| DraftKings | total | T−5m | Logistic regression → Logistic regression | 176 → 176 of 284 | 35 / 25 | 89 → 99/208 | 208 |

In [R266](../r266-results/), a logistic regression trained on both books took first place for five-minute totals on each sportsbook. At each venue it improved by two correct calls in validation. In replay it chose under much more frequently. DraftKings over picks fell from 150 to 72 and correct picks from 111 to 89. FanDuel over picks fell from 102 to 73 and correct picks from 100 to 89. All 208 decisions were graded directly. Both losses followed model changes on the same games. In R268, another logistic model brought DraftKings back to 99/208 at that deadline. FanDuel remained at 89/208. Polymarket US used the FanDuel election and its own eligible US quotes.

### Historical highs that changed after the new election

- FanDuel winner at T−10m moved from 143 to 144/208 when a new candidate improved the high.
- Kalshi spread at T−1d moved from 136 to 133/208 because the previous leader fell outside the 100.
- FanDuel spread at T−1h moved from 132 to 123/208 because the previous leader fell outside the 100.
- Kalshi spread at T−30m moved from 124 to 123/208 because the previous leader fell outside the 100.
- Polymarket US spread at T−30m moved from 20 to 19/208 because the previous leader fell outside the 100.
- Kalshi spread at T−15m moved from 124 to 121/208 because the previous leader fell outside the 100.
- DraftKings spread at T−15m moved from 116 to 114/208 because the previous leader fell outside the 100.
- Polymarket US total at T−5d moved from 9 to 10/208 when a new candidate improved the high.
- Kalshi total at T−2d moved from 114 to 115/208 when a new candidate improved the high.
- Polymarket US total at T−45m moved from 21 to 22/208 when a new candidate improved the high.
- DraftKings total at T−15m moved from 122 to 121/208 because the previous leader fell outside the 100.
- Polymarket US total at T−15m moved from 20 to 21/208 when a new candidate improved the high.
- DraftKings total at T−5m moved from 118 to 117/208 because the previous leader fell outside the 100.
- FanDuel total at T−5m moved from 120 to 119/208 because the previous leader fell outside the 100.
- Polymarket US total at T−5m moved from 19 to 21/208 when a new candidate improved the high.

## All-Pro Panel

The 90 validation elections seated all 33 families. Each election had 2,969 to 3,298 voting delegates and 75 to 97 contributors to the learned blends. Family ballots tied 7,005 times. There were 0 absent delegate calls on eligible replay questions and 0 low-turnout alerts.

The three voting methods agreed on 19,568 of 20,336 grades. All 36 collective methods agreed on 6,721 and missed 2,012 together. Adding similar models leaves those common errors unresolved.

At T−10m on Kalshi totals, all three votes picked the correct side 105 times, missed together 96 times and disagreed seven times. Even a selector that knew every result in advance could get only 112/208 by choosing among those three votes. At least 44 unanimous errors would still need correcting to reach 156.

The directional bias model learns how often a family leans toward one side. The independent evidence model measures information beyond market odds. The local reliability model uses results from similar pregame situations. Each learns from earlier out-of-fold training predictions. Comparing these 36 methods with the prior 33 on this election, the three additions raised the highest collective score in 9 of 120 panels. The strongest collective method in hindsight beat the frozen first choice in 109 panels and beat the strongest individual in hindsight in 16.

| Market | Method | Panels beating frozen first | Panels beating control |
|---|---|---:|---:|
| spread | validation points | 25/40 | 36/40 |
| spread | directional bias | 20/40 | 34/40 |
| spread | independent evidence | 10/40 | 19/40 |
| spread | local reliability | 13/40 | 19/40 |
| total | ridge stack | 30/40 | 30/40 |
| total | directional bias | 24/40 | 22/40 |
| total | independent evidence | 23/40 | 21/40 |
| total | local reliability | 15/40 | 18/40 |
| winner | disagreement stack | 38/40 | 25/40 |
| winner | directional bias | 36/40 | 21/40 |
| winner | independent evidence | 36/40 | 15/40 |
| winner | local reliability | 37/40 | 10/40 |


### Taking a method from validation into replay

For each market, venue and deadline, a separate audit takes the combination with the most correct 2025 calls within the indicated group. It breaks ties by method name and uses FanDuel to select for Polymarket US. The table counts how often it beat both the frozen individual and the venue control on identical replay grades. The first number permits registered control fallbacks. The second requires direct calls throughout from both methods. Each market has 40 panels. These comparisons were designed after the games and do not replace any registered election.

| Market | Three votes | 33 learned combinations | All 36 methods |
|---|---:|---:|---:|
| winner | 13 including fallbacks, 10 direct | 16 including fallbacks, 16 direct | 16 including fallbacks, 14 direct |
| spread | 22 including fallbacks, 14 direct | 16 including fallbacks, 16 direct | 23 including fallbacks, 15 direct |
| total | 7 including fallbacks, 5 direct | 18 including fallbacks, 18 direct | 7 including fallbacks, 5 direct |

The same games recur in these comparisons. Of 4,920 paired weekly sign tests for the frozen five, three votes and 33 blends against the control, 0 passed a 5% Holm correction. These are exploratory diagnostics.

## What the new inputs added

R268 reused 1,199,196 configurations and added 41,632. Each new configuration completed three expanding folds for 2022–24 and a final fit on 2020–24. All 166,528 new fits succeeded. R268 added 150 matchup inputs, a 67-input compact set and nine earlier error measures across five contexts, including handicaps, movement and quote age. The search rotated all 1,023 subsets across selected algorithms, settings and sources. The complete cross-product remains open.

Counting all 12,000 finalist slots across venues, markets and cutoffs, 4,833 used DraftKings training, 5,222 used FanDuel, 1,916 used both books together, 19 used both with common-game weighting and 10 used football alone. No native exchange or supplemented exchange variant reached these top 100 lists. Limited native history constrains that comparison. Polymarket US repeats FanDuel validation ranks and uses its own US test contracts.

The following differences are the full model’s accuracy minus accuracy after changing the specified inputs. They are percentage points across matched 2025 Kalshi questions, with games repeated across configurations and cutoffs.

| Inputs changed | Winner | Spread | Total |
|---|---:|---:|---:|
| Full versus market inputs only | -1.66 | +0.02 | +2.86 |
| Full versus compact football inputs | -0.93 | -0.64 | -0.18 |
| Pressure | -0.06 | +0.16 | -0.17 |
| Coaching | +0.45 | +0.04 | -0.16 |
| Opponent comparisons | -0.05 | -0.23 | +0.88 |
| Pace | +0.22 | -0.31 | -0.05 |
| Context-dependent earlier errors | -0.74 | +0.68 | -0.66 |
| Contract interactions | +0.07 | -0.90 | -0.37 |
| Projected weather | -0.06 | -0.39 | +0.51 |
| Injury effects | -0.85 | -0.04 | -0.16 |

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

[Panel counts](R268-panels.csv) · [Scores and fallbacks](R268-models-and-combinations.csv) · [12,000 rankings](nfl-r268-top100.csv.gz) · [Leaders and features](NFL-R268-Leaders.csv) · [Changes from R267](R267-R268-comparison.csv) · [Family contributions](NFL-R268-Families.csv.gz) · [All-Pro comparisons](NFL-R268-All-Pro.csv) · [Input removals](R268-ablations.csv.gz) · [Pregame coverage](R268-pregame-coverage.csv) · [Audit checks](R268-public-checks.json)

## R268 Week 15 reserve

[Switch to R268](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r268) · [R264 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r264) · [R263 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R265 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r265) · [R266 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r266) · [R267 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r267) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [Score previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=score)

[One day before kickoff](NFL-Week15-R268-One-Day.csv) · [All R268 previews and holds](nfl-r268-week15-reserve.csv.gz) · [Coverage by market and deadline](R268-Week15-coverage.csv) · [Validation diagnostics](R268-reserve-validation.csv) · [Changes from R267](R267-R268-Week15-comparison.csv)

The R268 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R267 reserve and the score forecasts remain distinct. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

The comparison was calculated at 11:58 PM Pacific on December 15, 2026. It uses the latest compatible pairs in the checked archive as of the calculation. Kalshi observations span 11:56:31–11:56:49 PM Pacific on December 15. DraftKings and FanDuel observations are from 1:34:05–1:34:08 PM Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers **100 of 192 weekly fields**. It keeps the original 57 schedule and training-season fields, adds an Eastern late-kickoff indicator and restores 38 matchup fields using 2021 profiles. These summarize coaching, drive outcomes, passing, pressure, rushing and turnovers. We also verified penalties, rest differences known five days beforehand and bye differences.

Verified interaction products are listed in the weekly input audit. Each recovered field matched every stored value and missing entry on 1,901 prior rows. The newest team profile available for Week 15 was published August 2, 2022 and was 1,596 days old at the calculation. Historical tendencies can be wrong for today's roster. The other 92 weekly inputs and all 45 timed fields use the frozen pipeline's missing-value treatment. No current form, injuries or weather observations are available.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R268 full | R268 with 100 fields | R268 with 57 fields | R267 with 100 fields | Market |
|---|---:|---:|---:|---:|---:|
| Winner · PLSRegression | 191/280 | 191/280 | 190/280 | 175/280 | 184/280 |
| Spread · Ridge | 178/284 | 170/284 | 170/284 | 157/284 | 171/284 |
| Total · LogisticRegression | 169/284 | 129/284 | 140/284 | 144/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

## Isolating the 43 additional inputs

The same R268 fitted pipeline was evaluated twice, first with the original 57 fields and then with 100. Both calculations keep the same model, rank, historical quotes and questions. Counts combine repeated deadlines and venues. Gains and losses are 2025 questions on which the original and expanded input sets disagreed. A changed Week 15 pick has no known result.

| Lead model | Validation questions | Added correct | Lost correct | Net correct | Week 15 changes |
|---|---:|---:|---:|---:|---:|
| Winner | 7,597 | 198 | 129 | +69 | 15/412 |
| Spread | 7,588 | 163 | 123 | +40 | 23/412 |
| Total | 7,605 | 428 | 382 | +46 | 38/412 |

## What changed since R267

These counts compare the current lead reserve with R267. A changed line or named exchange team changes the contract, so those rows have no comparable side. A newer observation of the same contract may change the price. Only the last column holds the observation constant. Venues and deadlines reuse games.

| Market | Different contract | Same contract, newer quote | Same contract, same quote | Side changed on same contract | Side changed on same quote |
|---|---:|---:|---:|---:|---:|
| Winner | 18 | 126 | 268 | 66/394 | 40/268 |
| Spread | 0 | 144 | 268 | 157/412 | 92/268 |
| Total | 0 | 144 | 268 | 208/412 | 151/268 |

## How much difference do missing football inputs make?

These are 2025 checks of the top reserve model at each active deadline. They compare the same prices and games using the full and reduced inputs. The percentages pool repeated game questions, so they measure workload across deadlines. They do not estimate performance on independent games.

| Venue | Market | Graded questions | R268 full | R268 reduced | Change from masking | R267 reduced | Market |
|---|---|---:|---:|---:|---:|---:|---:|
| Kalshi | Winner | 2,806 | 68.6% | 62.9% | -5.7 points | 66.0% | 65.5% |
| Kalshi | Spread | 2,807 | 63.0% | 60.3% | -2.7 points | 58.3% | 59.1% |
| Kalshi | Total | 2,805 | 59.9% | 52.9% | -7.0 points | 53.7% | 50.2% |
| DraftKings | Winner | 2,540 | 68.3% | 65.3% | -3.0 points | 63.3% | 64.6% |
| DraftKings | Spread | 2,539 | 60.5% | 53.4% | -7.1 points | 52.9% | 51.8% |
| DraftKings | Total | 2,549 | 60.7% | 54.1% | -6.7 points | 51.9% | 51.0% |
| FanDuel | Winner | 2,251 | 70.5% | 67.8% | -2.7 points | 67.0% | 66.4% |
| FanDuel | Spread | 2,242 | 61.2% | 53.7% | -7.4 points | 53.9% | 53.1% |
| FanDuel | Total | 2,251 | 61.5% | 54.0% | -7.6 points | 52.6% | 50.2% |

## Do the five models contribute different views?

These are the deployable reserve models. The All-Pro Panel has a separate selection process. Different algorithms can still make identical calls. Here we count how often all five agree and how often the five split on the same quoted question.

| Market | All five agree | 4–1 | 3–2 | Distinct algorithms per active lineup |
|---|---:|---:|---:|---:|
| Winner | 283 | 68 | 61 | 1–4 |
| Spread | 137 | 136 | 139 | 2–4 |
| Total | 111 | 148 | 153 | 2–4 |

Agreement is a diagnostic only. It does not create a new pick or establish a model’s accuracy. The coverage file lists each venue, market and cutoff separately, with all 16 games accounted for.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.

## Week 15 original selections

[Every original rank and status](Week15-original-five-ledger.csv.gz) · [Supported calls](NFL-Week15-R268-Original-Picks.csv) · [All slots in the reserve CSV format](NFL-Week15-R268-Original-Top-Five.csv.gz)

The five original selections in each 2025 validation panel cover 420 active rank positions across 84 venue, market and deadline combinations. Each position may apply to several games. We recovered 129 of these positions from saved fitted models and verified every probability and decision on the corresponding 2025 validation questions. The order remains exactly as recorded in the original election. We issued no signed forecasts and assigned no grades.

The full ledger preserves all 9,600 rank slots, including elapsed deadlines, unavailable terms and unavailable fitted states. On the 1,236 questions with a valid quote and open deadline, we produced 1,924 original top-five calls. Of these, 668 are also in the R268 reserve and 1,256 come from earlier fitted releases. Do not count overlaps twice. Missing original calls remain empty. No reserve fills or displaces an original rank.

| Fitted release | Verified model roles | Week 15 calls |
|---|---:|---:|
| R262 | 14 | 199 |
| R263 | 9 | 137 |
| R264 | 7 | 91 |
| R265 | 13 | 198 |
| R266 | 20 | 304 |
| R267 | 22 | 327 |
| R268 | 44 | 668 |

## Availability by market

| Market | Eligible slots | Restored calls | Original first choices | Additional calls beyond reserve |
|---|---:|---:|---:|---:|
| Winner | 2,060 | 514 | 105 | 270 |
| Spread | 2,060 | 686 | 89 | 456 |
| Total | 2,060 | 724 | 150 | 530 |

The archive used 100 of 192 weekly fields and zero of 45 cutoff-specific fields. No current form, injury or weather values were available. The fitted pipelines applied their existing missing-value rules. The reduced-input count uses these same field groups on 2025 validation only. A forecast probability is conditional on a decisive outcome.

Read NFL-Week15-R268-Original-Picks.csv for supported calls only. NFL-Week15-R268-Original-Top-Five.csv.gz includes every slot. The separate R268 reserve uses only this edition's newly fitted pipelines. Venue, cutoff, game, model ID and rank identify each row. Polymarket US uses FanDuel 2025 exclusively for selection, with unverified US terms held.

## Top 100 preview · verified subset

[All Week 15 votes and holds](Week15-top100-votes.csv.gz)

Of 1,920 venue, market and deadline combinations, 1,236 had restored models. The remaining 684 stayed held. On the supported questions only 11–57 of 100 original validation selections were available. They represented 3–12 families. This diagnostic compares three ballots within that subset. It is separate from the full All-Pro Panel, the original five and the reserve.

Each restored model votes once. The family method gives one vote to each family with a majority. The points method retains the registered 2025 family allocations and leaves missing or tied votes unspent. Low turnout was flagged on 316 questions. A tied ballot makes no call. Model counts and points indicate agreement only. All of these previews are unsigned. Quotes were required at or before calculation and before the deadline. Raw payout records remain private.

## All-Pro Panel · recovered delegates

[Week 15 All-Pro Panel ballots and holds](Week15-All-Pro-votes.csv.gz)

We restored 29,686 of 268,415 seats across the supported questions. The panel uses the original 2025 family allocations. On each of the 1,236 supported questions it received votes from 284 to 408 delegates across 5 to 25 families. Low turnout affected 168 questions. The voting rules favored opposing sides in 128 cases. No missing seat was filled or reassigned. The three ballots are unsigned and use the same reduced inputs as the reserves.
