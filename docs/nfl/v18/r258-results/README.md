# NFL R258 results · December 15, 2026

[Compare picks and models](https://nfl.janusforecast.com/r258-full.html) · [Standalone comparison](r258-full.html) · [All 493 games](official-games.csv) · [V18 source rules](../../../../protocols/v18/venue-models.md)

The 2025 NFL season includes 272 regular-season games and 13 postseason games. R258 trained on 2020–24 with DraftKings pairs and selected its models on Kalshi in 2025. We compare the first-ranked individual model at each deadline and show the highest 2025 accuracy for each market. The final column follows **that same model and deadline** into historical replay. No 2026 result chose a model or a deadline.

| Market | Time to kickoff | 2025 Kalshi selection | Market on those questions | Additional correct for 75% | 2026 exposed replay |
| --- | --- | --- | --- | --- | --- |
| Winner | 45 minutes | 200/281 (71.17%) | 183/281 | 11 | 133/207 (64.25%) |
| Spread | 2 hours | 181/284 (63.73%) | 171/284 | 32 | 105/208 (50.48%) |
| Total | 30 minutes | 180/285 (63.16%) | 149/285 | 34 | 114/208 (54.81%) |

All 208 exposed games are accounted for, including the original 207 and the Pittsburgh–Jacksonville addition. **Zero new forward grades**. 2025 selection scores come from searching many candidates. Both years are historical. Existing weekly locks, revisions, Circa and historical leaders stay separate.

R258 attempted 295,151 configurations. 295,086 completed and 65 failed. Of 1,180,604 planned origin fits, 1,180,440 completed new, 0 were reused, 65 failed and 99 were blocked downstream. 0 remain pending. Each fit can produce multiple predictions.

R259 separates target venues. Kalshi, DraftKings and FanDuel use their own 2025 validation pairs. **Polymarket US uses FanDuel’s 2025 election** and receives only Polymarket US prices for its 2026 test. R258 comparisons on the other venues still use the original Kalshi choices.

## Quote coverage

Each season uses the same official roster for all four venues, three markets and ten cutoffs. A pair means both prices were recorded by the deadline. A later observation cannot repair a missing decision. Quote age remains visible. Reconstructed history cannot establish that a pick was issued or a displayed order could be filled.

| Venue | 2025 pairs / 8,550 | 2025 eligible before settlement | Exposed 2026 pairs / 6,240 |
| --- | ---: | ---: | ---: |
| Kalshi | 8,466 | 8,428 | 6,238 |
| DraftKings | 8,487 | 8,487 | 6,240 |
| FanDuel | 7,464 | 7,464 | 6,240 |
| Polymarket US | 0 | 0 | 1,733 |

79 of 84 late-only Kalshi validation questions opened after their deadlines. Three lacked an earlier verified pair in an active market and two lacked a verified menu. Of the 8,466 validation pairs, a further 26 lack an admissible winner predicate and 12 have schedule holds. Every validation fixture still has at least one eligible Kalshi question. The two 2026 late-only questions are Chicago at Green Bay, Week 5 spread and total at five days. The 1,733 Polymarket US questions split into 1,275 winner, 229 spread and 229 total. These cover 128 games, with all 30 questions present on 13. FanDuel has at least one eligible validation question for 251 of 285 games. The other 34 games are in Weeks 3–6. All other gaps remain excluded. The calendar also tracks pending questions outside the 208-game replay.

[Pairs and age](quote-coverage.csv) · [Unavailable questions](unavailable-questions.csv) · [Kalshi detail](kalshi-availability.csv) · [DraftKings training clocks](training-draftkings.csv)

The files named 2025-gap-report.csv and 2026-gap-report.csv describe the initial collection stage, before the playoff correction, predicate recovery and separate sportsbook and Polymarket joins. Use quote-coverage.csv and the prefit and preselection pair files for reconciled counts. A valid pair still needs a verified schedule, a valid predicate and a decisive settlement to earn a grade.

## Weather and availability

Both teams’ inactive lists were verified for 47 of 1,408 training games, 13 of 285 validation games and zero of 208 exposed games at the six deadlines from one hour to five minutes. All supported games were in the postseason. Earlier deadlines lack paired lists. Displaced workload estimates use earlier team history where available. The most recent verified prior team profiles are from 2021. Removing an availability input can also change what a model learned in earlier seasons. These comparisons cannot establish an individual player’s causal effect or the effect of confirmed 2026 inactives.

## How to read the tables

The weekly uncertainty file compares each first-ranked model and the venue control on identical questions. The eligible comparison uses the supported sample at each deadline. The common fixture comparison requires coverage at all ten deadlines. A fixture may have a different contract at each deadline. All-deadline rows count repeated questions. The 95% descriptive intervals resample complete NFL weeks 4,000 times within each season, carrying every eligible question for the week together. Fewer than five supported weeks or fewer than 3,800 nonempty resamples leave an interval blank. The intervals do not account for selection among models or deadlines. Use the separate 2026 replay for a historical comparison only.

[Weekly results](weekly-results.csv) · [Weekly uncertainty](weekly-uncertainty.csv) · [Fit accounting](fit-accounting.json)

## Selection and matched controls

- [validation-ablations.csv](validation-ablations.csv)
- [validation-across.csv](validation-across.csv)
- [validation-across_configurations.csv](validation-across_configurations.csv)
- [validation-algorithms.csv](validation-algorithms.csv)
- [validation-comparison_gaps.csv](validation-comparison_gaps.csv)
- [validation-contributions.csv](validation-contributions.csv)
- [validation-diversity.csv](validation-diversity.csv)
- [validation-failures.csv](validation-failures.csv)
- [validation-leaders.csv.gz](validation-leaders.csv.gz)
- [validation-r257_caucus_overlap.csv](validation-r257_caucus_overlap.csv)
- [validation-r257_head_to_head.csv](validation-r257_head_to_head.csv)
- [validation-r257_support.csv](validation-r257_support.csv)
- [validation-scores.csv](validation-scores.csv)
- [validation-top.csv](validation-top.csv)
- [validation-turnout.csv](validation-turnout.csv)

## Exposed replay

- [replay-across.csv](replay-across.csv)
- [replay-scores.csv](replay-scores.csv)
- [replay-turnout.csv](replay-turnout.csv)

Technical exclusions include failed configurations and blocked downstream folds. No excluded trial counts as a completed candidate. Repricing a pick does not create a new fit. The published results omit private model state, licensed raw returns and detailed recipes.
