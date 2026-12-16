# NFL R265 · 208 finals at every deadline

[Week 15](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D) · [Historical top five](https://nfl.janusforecast.com/#tab=latest&cp_order=replay) · [Frozen top five](https://nfl.janusforecast.com/#tab=latest&cp_order=fixed) · [Standalone results](r265-full.html) · [Stories](https://nfl.janusforecast.com/#tab=stories)

R265 completed 1,121,188 configurations with zero fit failures. The target is **156 correct out of 208** for each venue, deadline and market. The historical leaders remain below that mark. Verified independent forward grades remain at zero.

## Best replay scores by venue

The historical high is the best score found among 100 individuals after the games. The frozen first choice is the individual selected before replay on the same deadline. The graded count excludes holds. For ties, the table keeps a deadline with the most eligible grades. See [all deadlines and inputs](NFL-R265-Leaders.csv).

| Venue | Market | Before kickoff | Best historical | Graded | 2025 rank | Frozen first | Control | Historical model |
|---|---|---|---:|---:|---:|---:|---:|---|
| Kalshi | winner | T−10m | 151/208 | 207 | 59 | 134/208 | 140/208 | PyTorch |
| Kalshi | spread | T−1d | 136/208 | 208 | 90 | 120/208 | 120/208 | Huber regression |
| Kalshi | total | T−10m | 132/208 | 208 | 35 | 111/208 | 102/208 | Orthogonal matching pursuit |
| DraftKings | winner | T−10m | 151/208 | 207 | 40 | 142/208 | 139/208 | PyTorch |
| DraftKings | spread | T−2h | 125/208 | 202 | 43 | 107/208 | 102/208 | Histogram gradient boosting |
| DraftKings | total | T−5m | 125/208 | 208 | 84 | 111/208 | 103/208 | ARDRegression |
| FanDuel | winner | T−15m | 148/208 | 207 | 71 | 133/208 | 140/208 | ARDRegression |
| FanDuel | spread | T−1h | 132/208 | 205 | 79 | 103/208 | 103/208 | Histogram gradient boosting |
| FanDuel | total | T−1h | 126/208 | 208 | 19 | 102/208 | 109/208 | CatBoost |
| Polymarket US | winner | T−2h | 97/208 | 128 | 52 | 81/208 | 90/208 | RANSACRegressor |
| Polymarket US | spread | T−15m | 22/208 | 28 | 10 | 10/208 | 9/208 | Perceptron |
| Polymarket US | total | T−1h | 22/208 | 28 | 10 | 14/208 | 11/208 | Logistic regression |

Only 5 of the 120 panels had a frozen top-five model that matched the historical maximum. Across the 40 panels for each market, the highest frozen first-choice scores were 144/208 for winners, 120/208 for spreads and 115/208 for totals. These are also retrospective comparisons across deadlines. The [R262 winner record](../r262-results/) of 152/208 by DraftKings AdaBoost at 45 minutes remains in the historical record.

## Where totals moved

Every R265 comparison kept all 208 finals, the same lines, control directions, realized labels, timing categories and holds as R264. The 11,534 candidate positions common to both elections kept their scores. The remaining 466 of 12,000 slots changed occupants.

These are all first-choice changes on matched questions. A validation tie goes to the lower Brier score, which measures errors in predicted probabilities, followed by stable identity.

| Venue | Market | Time | R264 → R265 | Correct on validation | Replay gains / losses | Replay correct | Graded |
|---|---|---|---|---:|---:|---:|---:|
| DraftKings | spread | T−10m | TheilSenRegressor → Ridge | 176 → 176 of 284 | 46 / 49 | 106 → 103/208 | 202 |
| FanDuel | total | T−5m | Elastic Net → Logistic regression | 154 → 156 of 251 | 47 / 49 | 102 → 100/208 | 208 |
| Polymarket US | total | T−5m | Elastic Net → Logistic regression | 154 → 156 of 251 | 8 / 11 | 13 → 10/208 | 27 |

The earlier [R263 to R264](../r264-results/) drop at FanDuel came from two validation ties. At one hour, Ridge replaced Huber at 155/250. At five minutes, Elastic Net replaced logistic regression at 154/251. The replacements had lower probability errors, but both recorded 102/208 on replay, down from 110/208. Polymarket US used those FanDuel choices with its own quotes.

Historical highs that changed after the new election

- Polymarket US winner at T−1h moved from 94 to 96/208. Here a newly admitted candidate improved the high.
- Polymarket US winner at T−5m moved from 96 to 95/208. Here the previous leader fell outside the 100.
- Kalshi total at T−5d moved from 120 to 118/208. Here the previous leader fell outside the 100.
- Polymarket US total at T−1h moved from 21 to 22/208. Here a newly admitted candidate improved the high.
- Polymarket US total at T−45m moved from 22 to 21/208. Here the previous leader fell outside the 100.
- Polymarket US total at T−30m moved from 19 to 21/208. Here a newly admitted candidate improved the high.

## All-Pro Panel

The 90 validation elections seated all 33 families. Each election had 2,971 to 3,298 voting delegates and 77 to 96 contributors to the learned blends. Family ballots tied 6,930 times. There were 0 absent delegate calls on eligible replay questions and 0 low-turnout alerts.

The three voting methods agreed on 19,608 of 20,336 grades. All 27 collective methods agreed on 7,574 and missed 2,409 together. Adding similar models leaves those common errors unresolved.

The three new blends evaluate seasonal rank stability, discount families that share errors and reward a family’s contribution beyond its peers. Comparing the 27 methods to the original 24 on this election, the three additions raised the highest collective score in 11 of 120 panels. The strongest collective method in hindsight beat the frozen first choice in 108 panels and beat the strongest individual in hindsight in 11.

| Market | Method | Panels beating frozen first | Panels beating control |
|---|---|---:|---:|
| winner | disagreement stack | 37/40 | 25/40 |
| winner | rank floor | 36/40 | 7/40 |
| winner | shared loss | 35/40 | 9/40 |
| winner | incremental | 34/40 | 8/40 |
| spread | validation points | 24/40 | 35/40 |
| spread | rank floor | 16/40 | 23/40 |
| spread | shared loss | 17/40 | 34/40 |
| spread | incremental | 17/40 | 30/40 |
| total | ridge stack | 28/40 | 30/40 |
| total | rank floor | 25/40 | 26/40 |
| total | shared loss | 24/40 | 28/40 |
| total | incremental | 25/40 | 25/40 |

The same games recur in these comparisons. Of 3,840 paired weekly sign tests for the frozen five, three votes and 24 blends against the control, 0 passed a 5% Holm correction. These are exploratory diagnostics.

## What the new inputs added

R265 reused 1,095,855 configurations and added 25,333. Each new configuration completed three expanding folds for 2022–24 and a final fit on 2020–24. All 101,332 new fits succeeded. R265 added 100 matchup inputs, a 43-input compact set and 12 earlier-error statistics across two contexts. The search rotated all 1,023 subsets across selected algorithms, settings and sources. The complete cross-product remains open.

The following differences are the full model’s accuracy minus accuracy after changing the specified inputs. They are percentage points across matched 2025 Kalshi questions, with games repeated across configurations and cutoffs.

| Inputs changed | Winner | Spread | Total |
|---|---:|---:|---:|
| Full versus market inputs only | -3.64 | -0.84 | -0.96 |
| Full versus compact football inputs | -2.17 | -4.00 | -4.04 |
| Pressure | -0.53 | -0.04 | -0.86 |
| Coaching | -1.59 | -0.25 | -0.64 |
| Opponent comparisons | -1.41 | +0.34 | +0.36 |
| Pace | -0.50 | +0.46 | -0.07 |
| Earlier market error contexts | -0.59 | -0.20 | -0.86 |
| Contract interactions | -1.90 | -2.03 | -1.07 |
| Projected weather | +0.08 | -0.29 | -0.93 |
| Injury effects | -0.53 | -0.54 | -0.51 |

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

[Panel counts](R265-panels.csv) · [Scores and fallbacks](R265-models-and-combinations.csv) · [12,000 rankings](nfl-r265-top100.csv.gz) · [Leaders and features](NFL-R265-Leaders.csv) · [Changes from R264](R264-R265-comparison.csv) · [Family contributions](NFL-R265-Families.csv.gz) · [All-Pro comparisons](NFL-R265-All-Pro.csv) · [Input removals](R265-ablations.csv.gz) · [Pregame coverage](R265-pregame-coverage.csv) · [Audit checks](R265-public-checks.json)

## R265 Week 15 reserve

[Switch to R265](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r265) · [R263 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r263) · [R264 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=r264) · [R262 reserve](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=reserve) · [Score previews](https://nfl.janusforecast.com/#tab=week15&source=kalshi&cutoff=T1D&w15set=score)

[One day before kickoff](NFL-Week15-R265-One-Day.csv) · [All R265 previews and holds](nfl-r265-week15-reserve.csv.gz) · [Coverage by market and deadline](R265-Week15-coverage.csv) · [Validation diagnostics](R265-reserve-validation.csv) · [Changes from R264](R264-R265-Week15-comparison.csv)

The R265 reserve uses five distinct fitted models per supported question. Ranks come from each venue’s 2025 validation election among models with saved fitted pipelines. The reduced-input validation test does not change their order. The R264 reserve and the score forecasts remain distinct. No preview changes a lock, Circa entry or verified forward count.

The 16-game schedule produces 1,920 distinct game, venue, market and deadline combinations. Each has five slots. The table counts questions once, regardless of how many models are available.

| Venue | Open questions | Past deadline | Missing or unsupported | Picks |
|---|---:|---:|---:|---:|
| Kalshi | 432/480 | 48 | 0 | 2,160 |
| DraftKings | 402/480 | 48 | 30 | 2,010 |
| FanDuel | 402/480 | 48 | 30 | 2,010 |
| Polymarket US | 0/480 | 48 | 432 | 0 |

The comparison was calculated at 9:36 PM Pacific on December 15, 2026. It uses the latest compatible pairs in the checked archive as of the calculation. Kalshi observations span 9:35:49–9:35:58 PM Pacific on December 15. DraftKings and FanDuel observations are from 1:34:05–1:34:08 PM Pacific on December 14. Both sportsbook archives lack the New England at Kansas City pair across all three markets at every deadline. Check the observation time on each record. One snapshot can appear at several deadlines. It establishes no price movement and may have been superseded. The same verified game, schedule, market, signed line and two payouts are required. Polymarket US is held because verified US terms are missing. FanDuel validation cannot supply a US contract.

## How missing inputs affect these models

The Week 15 adapter recovers **96 of 192 weekly fields**. It keeps the original 57 schedule and training-season fields, adds an Eastern late-kickoff indicator and restores 38 matchup fields using 2021 profiles. These summarize coaching, drive outcomes, passing, pressure, rushing and turnovers. The penalty, rest and bye candidates were held.

Each recovered field matched every stored value and missing entry on 1,901 prior rows. The newest team profile available for Week 15 was published August 2, 2022 and was 1,596 days old at the calculation. Historical tendencies can be wrong for today's roster. The other 96 weekly inputs and all 45 timed fields use the frozen pipeline's missing-value treatment. No current form, injuries or weather observations are available.

For each active model, the audit first checks whether restoring the full feature set reproduces the original 2025 correct count. It then masks the same football inputs unavailable for Week 15. The prices and graded questions stay fixed. Reduced-input performance is diagnostic and never determines eligibility or rank.

| Kalshi one day · rank 1 | R265 full | R265 with 96 fields | R265 with 57 fields | R264 with 57 fields | Market |
|---|---:|---:|---:|---:|---:|
| Winner · BernoulliNB | 189/280 | 182/280 | 178/280 | 182/280 | 184/280 |
| Spread · Ridge | 177/284 | 177/284 | 172/284 | 168/284 | 171/284 |
| Total · Ridge | 169/284 | 151/284 | 145/284 | 144/284 | 132/284 |

All 420 active model roles were checked against their original full-input validation counts. A separate single-game call for every supported venue and market provided 45 probability and side comparisons against batch scoring. No model was refitted. All previews are unsigned. No Week 15 grade has been assigned.

## Isolating the 39 additional inputs

The same R265 fitted pipeline was evaluated twice, first with the original 57 fields and then with 96. Both calculations keep the same model, rank, historical quotes and questions. Counts combine repeated deadlines and venues. Gains and losses are 2025 questions on which the original and expanded input sets disagreed. A changed Week 15 pick has no known result.

| Lead model | Validation questions | Added correct | Lost correct | Net correct | Week 15 changes |
|---|---:|---:|---:|---:|---:|
| Winner | 7,597 | 161 | 132 | +29 | 19/412 |
| Spread | 7,588 | 585 | 466 | +119 | 110/412 |
| Total | 7,605 | 400 | 341 | +59 | 58/412 |

## What changed since R264

These counts compare the current lead reserve with R264. A changed line or named exchange team changes the contract, so those rows have no comparable side. A newer observation of the same contract may change the price. Only the last column holds the observation constant. Venues and deadlines reuse games.

| Market | Different contract | Same contract, newer quote | Same contract, same quote | Side changed on same contract | Side changed on same quote |
|---|---:|---:|---:|---:|---:|
| Winner | 9 | 135 | 268 | 57/403 | 44/268 |
| Spread | 18 | 126 | 268 | 186/394 | 120/268 |
| Total | 0 | 144 | 268 | 207/412 | 142/268 |

## How much difference do missing football inputs make?

These are 2025 checks of the top reserve model at each active deadline. They compare the same prices and games using the full and reduced inputs. The percentages pool repeated game questions, so they measure workload across deadlines. They do not estimate performance on independent games.

| Venue | Market | Graded questions | R265 full | R265 reduced | Change from masking | R264 reduced | Market |
|---|---|---:|---:|---:|---:|---:|---:|
| Kalshi | Winner | 2,806 | 67.4% | 65.3% | -2.1 points | 65.9% | 65.5% |
| Kalshi | Spread | 2,807 | 62.7% | 60.7% | -2.0 points | 58.1% | 59.1% |
| Kalshi | Total | 2,805 | 59.5% | 52.1% | -7.4 points | 53.2% | 50.2% |
| DraftKings | Winner | 2,540 | 67.0% | 64.1% | -2.9 points | 64.8% | 64.6% |
| DraftKings | Spread | 2,539 | 59.5% | 53.3% | -6.2 points | 51.3% | 51.8% |
| DraftKings | Total | 2,549 | 60.5% | 53.6% | -6.9 points | 50.5% | 51.0% |
| FanDuel | Winner | 2,251 | 68.8% | 66.2% | -2.6 points | 66.6% | 66.4% |
| FanDuel | Spread | 2,242 | 60.1% | 51.6% | -8.5 points | 54.1% | 53.1% |
| FanDuel | Total | 2,251 | 61.2% | 50.2% | -11.0 points | 52.8% | 50.2% |

## Do the five models contribute different views?

These are the deployable reserve models. The All-Pro Panel has a separate selection process. Different algorithms can still make identical calls. Here we count how often all five agree and how often the five split on the same quoted question.

| Market | All five agree | 4–1 | 3–2 | Distinct algorithms per active lineup |
|---|---:|---:|---:|---:|
| Winner | 325 | 52 | 35 | 1–5 |
| Spread | 130 | 137 | 145 | 1–5 |
| Total | 101 | 138 | 173 | 1–5 |

Agreement is a diagnostic only. It does not create a new pick or establish a model’s accuracy. The coverage file lists each venue, market and cutoff separately, with all 16 games accounted for.

The companion comparison file lists the original and reduced-input 2025 grades and Week 15 pick changes within each venue, market, deadline and rank. Totals across deadlines reuse the same games. They do not count independent outcomes or measure Week 15 accuracy.
