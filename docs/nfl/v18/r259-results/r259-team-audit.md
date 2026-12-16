# R259 NFL team votes and ensembles

The seven methods beat the frozen first-ranked individual in **516 of 840** matched comparisons on the 208 exposed finals. They lost 272 and tied 52. They beat the venue control 529 times, lost 230 and tied 81. The fraction 516/840 measures how often methods led a comparison. Game accuracy uses graded predictions. Each compares one method to a benchmark on identical questions within one venue, market and deadline. Games repeat, and no result here is a verified forward issue.

On 2025 validation the methods went **24–600–6** against the selected individual. Thousands of individual candidates competed on those same grades. The highest observed score benefits from that search. The 2026 historical replay reverses much of the apparent advantage, especially on winners. It does not authorize a new choice of cutoff or model.

## Frozen 2026 replay

Each column counts panel wins, losses and ties against the 2025-selected individual, in that order. Each method has 40 comparisons per market, four venues at ten deadlines. Polymarket US used FanDuel for 2025 selection, then its own 2026 contracts for replay. FanDuel validation appears once.

| Method | Winner | Spread | Total |
|---|---:|---:|---:|
| All delegates | 34–3–3 | 27–12–1 | 14–24–2 |
| Equal family | 34–2–4 | 24–12–4 | 14–23–3 |
| Weighted vote | 35–3–2 | 22–15–3 | 13–25–2 |
| Mean probability | 35–5–0 | 18–19–3 | 25–12–3 |
| Brier blend | 34–5–1 | 20–18–2 | 24–11–5 |
| Complementary pair | 36–3–1 | 14–24–2 | 19–18–3 |
| Ridge stack | 32–7–1 | 17–22–1 | 25–9–6 |
| **All seven** | **240–28–12** | **142–122–16** | **134–122–24** |

The all-delegate vote beat the individual at 27 of 40 spread panels and the venue control at 37. On totals the ridge stack beat the individual at 25 panels and the venue at 30. A 14/18 spread replay on Polymarket US at T−2h leaves 190 finals ungraded. The 77.8% figure does not establish 75% over the season.

## Who voted

All **33 algorithm families** received seats in all 90 separate 2025 elections. Each elected 2,950–3,299 delegates, with 13–100 per family. The equal-family vote gives each family with a majority one vote. The validation-weighted vote assigned points to 31–33 families. The largest allocation was 644 of 10,000 points. Effective participation by points ranged from 26.9 to 32.8 families, calculated as one divided by the sum of squared point shares. No validation panel recorded low turnout.

The other four methods blended earlier out-of-fold probabilities using an equal mean, Brier-loss weights, a complementary pair, or a regularized linear stack. A complementary pair intentionally uses two representatives. The other blends can use one representative per eligible family. The first three methods aggregate decisions from the full elected delegations.

## Do the methods make different mistakes?

A split means at least one final decision differs after the registered fallbacks. Error correlation is the median within-panel Pearson correlation of two methods’ binary miss indicators. This measures the relationship between voting rules. Individual delegate errors are unavailable.

| Replay market | Panels with vote records | Three votes split | Mean and Brier blend split | Median error correlation of equal and weighted family votes |
|---|---:|---:|---:|---:|
| Winner | 40/40 | 61/7,485 (0.8%) | 22/7,485 (0.3%) | 1.000 |
| Spread | 40/40 | 384/6,383 (6.0%) | 165/6,383 (2.6%) | 0.961 |
| Total | 40/40 | 308/6,468 (4.8%) | 158/6,468 (2.4%) | 0.971 |

The denominators above count graded question appearances across panels. A large roster can still produce nearly identical picks. Similar inputs, shared training years and the same line can make the methods miss together. Extra votes help when they correct errors on games where the original model fails. A useful next test is to blend complementary forecasts within families and learn how much to trust each family during disagreements, using earlier training folds only.

## Audit files

- [r259-team-summary.csv](r259-team-summary.csv) — All seven methods by venue and market, with ten-deadline totals.
- [r259-team-panels.csv](r259-team-panels.csv) — Every matched score, benchmark, direct call, fallback, gain and loss.
- [r259-team-turnout.csv](r259-team-turnout.csv) — Family participation, points and effective weight concentration.
- [r259-team-families.csv](r259-team-families.csv) — Delegates and points per algorithm at each independent election.
- [r259-team-consensus.csv](r259-team-consensus.csv) — Split counts and disagreement among active delegates and family majorities.
- [r259-team-agreement.csv](r259-team-agreement.csv) — Pairwise gains, shared mistakes and error correlations.

The election manifest and exposed replay match. Public scores, turnout and family rows were checked against the manifest hashes. Every available vote vector was regraded against its sealed question set and reconciled to the published counts. The replay includes the 207 original finals plus Pittsburgh at Jacksonville. Pushes and missing questions remain outside matched accuracy.
