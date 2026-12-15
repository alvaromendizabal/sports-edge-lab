# NBA V18 · Matched comparison tables

All selections use the 2025–26 starting-season ledger only. The 2026–27 results use the same model states, ranks and votes. Those games were previously visible. Forward issues and independently graded picks remain at zero.

A market result compares the two payouts on the same supported question. The control chooses the shorter gross payout. The model estimates the chance of a win, a home cover or an Over. A tie between ballots has no direct call. The full comparison reports the control fallback separately. Unsupported prices stay in the denominator as coverage gaps.

## Kalshi validation and exposed replay

| Panel | Timing | Graded / official | First model | Market | Direct calls | More correct for 75% |
|---|---|---:|---:|---:|---:|---:|
| 2025 · spread | T5D | 0/1322 | — | — | 0 | — |
| 2025 · spread | T2D | 4/1322 | 3/4 | 1/4 | 4 | 0 |
| 2025 · spread | T1D | 43/1322 | 25/43 | 16/43 | 43 | 8 |
| 2025 · spread | T2H | 354/1322 | 178/354 | 175/354 | 354 | 88 |
| 2025 · spread | T1H | 456/1322 | 223/456 | 226/456 | 456 | 119 |
| 2025 · spread | T45M | 484/1322 | 241/484 | 241/484 | 484 | 122 |
| 2025 · spread | T30M | 1213/1322 | 628/1213 | 611/1213 | 1213 | 282 |
| 2025 · spread | T15M | 1225/1322 | 638/1225 | 631/1225 | 1225 | 281 |
| 2025 · spread | T10M | 1226/1322 | 624/1226 | 609/1226 | 1226 | 296 |
| 2025 · spread | T5M | 1230/1322 | 632/1230 | 620/1230 | 1230 | 291 |
| 2025 · total | T5D | 0/1322 | — | — | 0 | — |
| 2025 · total | T2D | 7/1322 | 5/7 | 4/7 | 7 | 1 |
| 2025 · total | T1D | 53/1322 | 32/53 | 29/53 | 53 | 8 |
| 2025 · total | T2H | 384/1322 | 212/384 | 216/384 | 384 | 76 |
| 2025 · total | T1H | 495/1322 | 265/495 | 267/495 | 495 | 107 |
| 2025 · total | T45M | 525/1322 | 280/525 | 280/525 | 525 | 114 |
| 2025 · total | T30M | 1216/1322 | 660/1216 | 652/1216 | 1216 | 252 |
| 2025 · total | T15M | 1234/1322 | 668/1234 | 677/1234 | 1234 | 258 |
| 2025 · total | T10M | 1236/1322 | 662/1236 | 671/1236 | 1236 | 265 |
| 2025 · total | T5M | 1241/1322 | 660/1241 | 659/1241 | 1241 | 271 |
| 2026 · spread | T5D | 15/370 | — | 8/15 | 0 | — |
| 2026 · spread | T2D | 21/370 | 9/21 | 13/21 | 21 | 7 |
| 2026 · spread | T1D | 200/370 | 104/200 | 110/200 | 200 | 46 |
| 2026 · spread | T2H | 352/370 | 174/352 | 195/352 | 352 | 90 |
| 2026 · spread | T1H | 355/370 | 183/355 | 184/355 | 355 | 84 |
| 2026 · spread | T45M | 355/370 | 188/355 | 186/355 | 355 | 79 |
| 2026 · spread | T30M | 355/370 | 183/355 | 184/355 | 355 | 84 |
| 2026 · spread | T15M | 355/370 | 174/355 | 189/355 | 355 | 93 |
| 2026 · spread | T10M | 355/370 | 174/355 | 190/355 | 355 | 93 |
| 2026 · spread | T5M | 355/370 | 173/355 | 174/355 | 355 | 94 |
| 2026 · total | T5D | 15/370 | — | 6/15 | 0 | — |
| 2026 · total | T2D | 20/370 | 9/20 | 9/20 | 20 | 6 |
| 2026 · total | T1D | 202/370 | 106/202 | 110/202 | 202 | 46 |
| 2026 · total | T2H | 352/370 | 187/352 | 200/352 | 352 | 77 |
| 2026 · total | T1H | 355/370 | 192/355 | 205/355 | 355 | 75 |
| 2026 · total | T45M | 355/370 | 185/355 | 199/355 | 355 | 82 |
| 2026 · total | T30M | 355/370 | 178/355 | 202/355 | 355 | 89 |
| 2026 · total | T15M | 355/370 | 191/355 | 207/355 | 355 | 76 |
| 2026 · total | T10M | 355/370 | 191/355 | 207/355 | 355 | 76 |
| 2026 · total | T5M | 355/370 | 181/355 | 196/355 | 355 | 86 |

These records refer to reconstructed pregame prices at or before each deadline. The 75% shortfall uses the graded count only. A partial panel cannot establish full-season accuracy. Empty selections have no validation choice to carry forward. Do not compare different cutoffs using aggregate percentages as evidence of a matched gain.

## Reading the tables

The study screened 132 successful configurations. Added price rules and votes reuse each fitted law. The 35,960 policy evaluations include repeats across panels. Configuration counts exclude ensemble removals and repricing. The complete production grid is separate.

The paired interval compares the model with the control using 999 resamples of whole calendar slates. Holm adjustment covers only the displayed comparisons. The negative control repeats selection on 199 label permutations within calendar weeks in each panel. Neither procedure proves a future edge. The repeated deadlines share fixtures.

- [panels](panels.csv) — Coverage and matched leaders in both cohorts. Each cohort has 120 panels. Blank correct counts mean no frozen model.
- [top-five-and-votes](top-five-and-votes.csv.gz) — All five slots plus three voting rules on every supported panel. Shortfalls use 66.9%, 70% and 75% in order.
- [calibration](calibration.csv) — Ten probability bands, indexed from zero. Vote shares are excluded.
- [variants](variants.csv) — Price-free training laws at the offered strike, payout blends, same-contract movement and reversed totals. Differences average paired applications of the same model. No price-aware training claim.
- [caucus-turnout](caucus-turnout.csv) — Vacancies, tied families, points, low participation and excluded candidates.
- [caucus-removals](caucus-removals.csv.gz) — One fixed family omitted in each voting rule. Weights remain frozen.
- [ablations](ablations.csv.gz) — Matched accuracy and calibration differences for one removed input group or ensemble member. A positive accuracy change favors keeping it.
- [algorithms](algorithms.csv.gz) — Best complete settings per family. Inputs are candidate groups offered before training-only feature selection. Ensemble names do not increase the algorithm count.
- [permutations](permutations.csv) — Best validation accuracy after shuffling within weeks. A favorable negative control requires further investigation.
- [intersections](intersections.csv) — All three markets on common games, plus pairwise and four-venue common contracts. Each comparison preserves the original venue payouts.
- [across](across.csv) — Fixed policies ranked by unweighted mean accuracy across supported cutoffs. Missing cutoffs stay unavailable.
- [all-policies](all-policies.csv.gz) — One validation row per successful policy and scored panel with its public identifier.
- [fit-counts](fit-counts.csv) — Eligible settings and failures by method. No test fitting.

## Sensitivity checks

[Coverage by cohort](coverage.csv) reconciles every official ID with the selection and matched control. [Ungraded reasons](ungraded-reasons.csv) keeps the original reason for each unsupported row. [Timing and postseason](timing-and-postseason.csv) distinguishes exact and earlier observations, the separate Cup final, the play-in and the playoffs. Timing groups and calendar groups overlap.

[Nearest prices](nearest-prices.csv) preserves actual later observations in a separate reconstruction. Every supported selection retains the deadline election. Repricing a later pair can change the strike, the graded side or both. This comparison does not authorize a historical issue. Rows with only a control have no earlier model election.

[Search adjustment](search-adjustment.csv) uses 999 common date-block sign flips to compare the maximum matched gain against the market in a panel and across eligible clocks within each market and venue. The calculation repeats the complete search over registered policies in the local study, keeping the control itself at a zero gain. The null assumes signs can be exchanged within slates. It is a sensitivity check after selection, especially fragile in sparse panels with few dates. A small panel can reach a high observed accuracy by chance.

[Additional finals](appended.csv) are a separate reconstruction after election. No additional game changes the original 370-game replay. No test outcome enters the model, selection or voting rule.

## Ballot audit

- [Delegate seats](delegate-seats.csv) lists the elected models, validation records and smoothed win fractions. Shared groups identify identical seated ballots within a panel. Each row gives the points assigned to that family. Count the amount once per family.
- [Ballot counts](ballot-counts.csv.gz) records support for each side on every eligible question. Positive denotes home, home against the signed spread, or Over. Each algorithm had at most 100 seats. A distinct feature set and 5% disagreement with each earlier seat were required. No family received over 2,000 of the 10,000 points. Tied families withheld their points.
- [Disagreements](disagreements.csv.gz) compares each voting rule with every selected policy and the control, including separate direct and fallback records. A vote share measures agreement only.
- [Month by month](monthly.csv) groups the replay and validation decisions by scheduled month in UTC.
- [Companion checks](companion-check.csv) shows the same elected policy on other markets at that venue and cutoff, where compatible. The reversed-total decision applies only to totals.

## Limits

In the 2025–26 validation season, 43 of 120 panels had eligible prices. Five distinct policies per supported panel produced 183,510 reconstructed selections. These are repeated evaluations of 36,702 questions on a 1,322-game schedule. In the 370-game replay, 30 panels had eligible prices and 22 had a 2025 election. Only those 22 carry model grades. Of 8,527 eligible questions, 6,851 acquired model grades. In the 11 additional games, 18 of the 24 priced panels had a 2025 election, accounting for 162 of 174 questions. The additional games stay separate. None are independent forward issues.

The 2025 Kalshi spread leader reached 75% two days before tipoff on three correct calls in four graded games. That applied to just four games from the entire schedule. On the same cutoff the frozen leader went 9/21 on the 370-game replay. The ten cutoff comparisons on Kalshi and DraftKings show no advantage over the market that survives a 5% search-adjusted threshold. Equivalent historical inputs for earlier published elections were unavailable. Those elections remain ungraded in this report.

The core comparison uses 28 scikit-learn methods. Each was evaluated in 16 spread panels, 16 total panels and 11 winner panels. The environment lacked dependencies for CatBoost, LightGBM, PyTorch, TensorFlow and XGBoost. Each had four excluded procedures with four planned training origins. The 132 complete base configurations and 116 training-fold ensemble outputs received 30,499,784 individual validation reprices. The 539,992 configurations outside this 152-configuration study remain deferred for production.

All panels use the reconstructed information and registered price timing. Historical training in this comparison lacks line and price inputs, current rotation releases and verified injury data. An earlier price can be stale. No sign-off on executable size, native settlement or live issuance is implied. The season-specific action names refer to the calendar year when the season began.
