# NFL V18 · Can weekly lines improve predictions at kickoff deadlines?

**Keep the R254 production leaders.** No new policy or voting rule beat those leaders on any of the 20 matched 2025 Kalshi panels. Neither spread nor total reached 75%. All results here are retrospective validation. No 2026 outcome entered this study and no game prediction or weekly lock changed.

At 15 minutes, blending the model with the probabilities implied by the two quoted payouts raised average spread accuracy by 5.32 percentage points and total accuracy by 1.19 points across the matched comparisons. Including a historical weekly line in training had a smaller and mixed effect. The average change was −0.46 points on spreads and +0.65 points on totals. These are averages across related specifications on the same 285 games. They do not establish an advantage over the market.

| Example panel | R254 production | New study leader | Market | Graded |
| --- | ---: | ---: | ---: | ---: |
| Spread, T−5m | 188 | 181 | 169 | 285 |
| Total, T−1h | 174 | 173 | 144 | 285 |

## What the inputs support

The 2020–24 training archive contains 1,408 final scores and 1,006 clock-qualified weekly line pairs from 2021–24. Here a weekly pair means a spread and a total, with no payout information. Team history includes the 2020 season. No authenticated 2020–24 Kalshi payout pairs qualified for training. Each transfer model learned against weekly lines in the older archive and was tested on the offered Kalshi threshold, an assumption that can fail when the venue or deadline changes. Price-free references were retained. Both offered payouts entered the market and blending rules only at inference. A separate movement rule used earlier comparable same-source quotes, with no adjustment when movement was unavailable.

The study checked the 2025 and 2026 price ledgers before fitting and again before selection. Each new score was compared with the production leader and the prior screen on the same game, signed strike, sides, observed quote and deadline. Reconstruction gaps and held schedule revisions reduce the 285-game schedule at earlier clocks. The test of old play profiles used only the 2020 and 2021 releases. Availability, weather and current assignment quality cannot be inferred from them.

## Fit and selection accounting

- Each of the 28 scikit-learn algorithms finished both markets. A total of 532 procedures produced 2,128 successful fit jobs and zero failures. Each procedure predicted 2022, 2023 and 2024 with earlier training seasons, then used the last training fit for 2025. Earlier out-of-fold forecasts trained binary calibration and cross-family blends. The five additional frameworks are covered by the separate R254 production study. They were unavailable in this offline environment.
- A separate line-error Ridge screen evaluated all 1,023 nonempty subsets of ten reduced groups with four regularization settings and two recency weights for each market. It completed 49,104 training-fold solutions. Only 63 spread and 65 total configurations advanced to final fitting. This screen is distinct from the R254 full search. No forecast count is credited as a fit.
- Rankings use correct count, Brier loss and stable identity. A vote needs distinct feature sets and at least 5% within-family disagreement. Between 115 and 154 delegates qualified per panel. Tied or empty votes use the market only for the fallback comparison. A vote tally carries no probability calibration claim.
- Removing one algorithm at a time produced 1,120 paired comparisons of mean and stacked forecasts. None survived the Holm correction at 5%. The selection controls used 499 repeated within-week shuffles and 499 random weekly sign flips of incremental correct calls. No gain over the market survived the search across all deadlines in either market.

## Results files

- [Matched decisions and uncertainty](comparison.csv) carries 240 entries including the five selected model roles, four votes, market, R254 production and the earlier R254 screen. Intervals use 2,000 resamples of whole weeks with replacement in each panel and are descriptive after selection. The distinction between a candidate’s direct calls and market fallbacks is retained.
- [Full panel rankings](validation.csv.gz) contains 40,340 rows across 20 panels. [Fixed procedures across cutoffs](across.csv) gives each cutoff equal weight. The owner mean refers to the incumbent at each cutoff. It may represent different procedures. [Leading results by algorithm](families.csv) and [fit status](fit-counts.csv) show the candidate inventory.
- [Voting participation](turnout.csv) reports seats, vacancies, tied families, issued voting points and the average cast. [Ensemble contributions](contributions.csv) reports paired gains and losses. [Selection diagnostics](search-control.csv) gives conditional randomization results. They do not forecast the probability of a successful future bet.
- [Changes by input and cutoff](change-summary.csv) and [all 14,840 paired comparisons](changes.csv.gz) compare identical questions. Adding the weekly line also changes the classification target when applicable. The compact interaction test changes both the representations and their interactions. These are pipeline comparisons.
