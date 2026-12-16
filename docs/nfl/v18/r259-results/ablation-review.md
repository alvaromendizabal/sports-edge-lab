# NFL R259 · What changed validation accuracy?

These are matched 2025 validation comparisons after training through 2024. All 1,415,979 recorded differences reconcile to the underlying model identities, counts and matched controls. No 2026 result was used. Polymarket US inherits the FanDuel selection basis and supplies no separate validation score.

**Market-error models were more promising than the availability inputs.** At every deadline on all three validation venues, the point-error approach improved average total accuracy. At Kalshi the football–market gap improved spread accuracy by 3.85 points on average, with a gain at all ten deadlines. It lost 0.68 points on DraftKings.

## Availability and injury estimates

All tables show changes in **percentage points**. Positive means the change earned more correct calls on identical graded questions. The availability contrast is the full model minus the same configuration with availability inputs removed. The raw label `no_injury` names the removed block.

| Change | Validation venue | Winner | Spread | Total |
|---|---|---:|---:|---:|
| Availability, T−1h through T−5m | Kalshi | -0.03 | -0.27 | -0.02 |
| Availability, T−1h through T−5m | DraftKings | -0.10 | -0.26 | +0.11 |
| Availability, T−1h through T−5m | FanDuel | -0.24 | -0.33 | +0.02 |
| Early check, T−5d through T−2h | Kalshi | 0.00 | 0.00 | 0.00 |
| Early check, T−5d through T−2h | DraftKings | 0.00 | 0.00 | 0.00 |
| Early check, T−5d through T−2h | FanDuel | 0.00 | 0.00 | 0.00 |

Adding the availability block reduced mean late spread accuracy on every venue. Totals changed by less than 0.12 points in either direction. The early checks were flat.

Both teams’ inactive lists were available for **47 of 1,408 training games, 13 of 285 validation games and zero of 208 exposed finals** at each of the six late deadlines. These were the same playoff games at each deadline. Only 38 training and 13 validation games had supporting prior profiles. Only 12 training and five validation games had matched prior list identities. None of the four earlier deadlines had paired lists. The early checks therefore provide no evidence about injury value.

The 34 inputs include inactive counts, prior-list changes, positional and matchup effects and conditional yardage per displaced play. A healthy scratch can be listed. Leaving a list does not confirm a return. These contrasts include every graded game, because removing columns can change fits elsewhere. The archived comparisons do not isolate the effect on the 13 games, establish individual replacement production, or measure the value of actual 2026 injury news.

## Market-error models

| Change | Validation venue | Winner | Spread | Total |
|---|---|---:|---:|---:|
| Point residual | Kalshi | +0.26 | +0.10 | +2.09 |
| Point residual | DraftKings | +0.04 | +0.07 | +2.62 |
| Point residual | FanDuel | +0.09 | +0.87 | +1.37 |
| Probability residual | Kalshi | -0.05 | +3.85 | +0.96 |
| Probability residual | DraftKings | -0.39 | -0.88 | +2.65 |
| Probability residual | FanDuel | -0.26 | +0.21 | +1.35 |
| Control error | Kalshi | +0.68 | -1.62 | +0.28 |
| Control error | DraftKings | -0.07 | -0.90 | +0.42 |
| Control error | FanDuel | +0.34 | -0.60 | -0.20 |
| Football–market gap | Kalshi | -0.20 | +3.85 | +1.00 |
| Football–market gap | DraftKings | -0.53 | -0.68 | +2.67 |
| Football–market gap | FanDuel | -0.39 | +0.45 | +1.67 |

The benchmark uses the actual line or winner predicate and both quoted payouts. The alternatives model signed point error, outcome minus implied probability, the chance the venue’s preferred side is wrong, or probability error with a football forecast gap. They also change the inputs to include earlier market mistakes. Each figure measures the combined change. For winners the point threshold is zero, so the point-residual target remains the scoring margin.

## Training source

| Change | Validation venue | Winner | Spread | Total |
|---|---|---:|---:|---:|
| FanDuel minus DraftKings | Kalshi | -0.69 | +0.30 | -0.27 |
| FanDuel minus DraftKings | DraftKings | -0.88 | +0.37 | -0.66 |
| FanDuel minus DraftKings | FanDuel | -0.76 | +0.87 | -0.45 |
| Both books minus assigned book | Kalshi | -0.30 | +0.25 | +0.11 |
| Both books minus assigned book | DraftKings | -0.23 | +0.27 | -0.33 |
| Both books minus assigned book | FanDuel | +0.52 | -0.14 | +0.26 |

Switching from DraftKings to FanDuel training lowered average winner and total accuracy and increased spread accuracy on each validation venue. No single book dominated all three markets.

The assigned book is DraftKings for Kalshi and DraftKings, and FanDuel for FanDuel. The first contrast is always FanDuel minus DraftKings, including where the raw file reports the reverse. Combined training may count two quotes for one game. Different coverage, settlement rules and prices can all contribute. Native exchange training had no authenticated eligible pairs in this release.

## How to read the comparisons

The tables use complete comparisons with all feature groups and unrestricted eligible quote age. Each method has two settings. Availability and error comparisons use each setting with DraftKings, FanDuel and both together. Source comparisons use both settings with ordinary paired prices. Each method and each deadline receive equal weight. Seven regression methods qualify for availability and error tests, except winner control error, where incomplete Huber results leave six. Source comparisons use 33 methods. Full-search sensitivities appear separately in the files.

The same games recur across settings, sources and deadlines. The means describe this model grid, with no claim of independent samples, statistical significance, improvement in a selected champion or verified forward performance.

- [ablation-balanced.csv](ablation-balanced.csv) — Method lists, deadline ranges and consistency of direction.
- [ablation-matched-panels.csv](ablation-matched-panels.csv) — Per-deadline paired gains and losses, correct-count changes and percentage points.
- [ablation-availability-coverage.csv](ablation-availability-coverage.csv) — Inactive-list, prior-profile and prior-identity coverage among graded questions.
- [ablation-all-controls.csv](ablation-all-controls.csv) — Every recorded contrast summarized separately by market, venue and deadline, including reduced inputs, freshness, weather, pricing and source checks.

The full-control file uses full minus removal for availability, weather and their joint removal. Pricing compares each variant with paired payouts. Quote-age filters compare with unrestricted eligible age. Source comparisons state their direction in the contrast name. Better, worse and tied count matched configurations.
