# FBS historical family validation and native winner coverage

On the 901 completed 2026 games, a model selected using 2025 results got 685 winners right. On certified spreads it got 327/658, and on certified totals it got 310/606. The fixed production model scored 670/901, 330/658 and 284/606. The 2025-selected totals rule beat the matched Kalshi control by 10 calls. Its 95% week-bootstrap interval for the difference includes zero.

## Held-game results

Each row uses one signed target per eligible fixture. Week-based rules use only results settled before the held week. The prior-season column selects the rule from 56 candidates using 2025. The highest-observed column selects from the same candidates using 2026. The study was designed after the 2026 production aggregates were available. All results are retrospective. The 70% column counts extra correct calls needed at the stated denominator.

| Market and proof | Prior-season selection | Matched model / Kalshi | Extra for 70% | Highest observed in this study | Matched model / Kalshi | Extra for 70% |
|---|---:|---:|---:|---:|---:|---:|
| Winner · established | 685/901 (76.0%) | 573 / 591 on 780 | 0 | 698/901 (77.5%) | 584 / 591 on 780 | 0 |
| Spread · certified | 327/658 (49.7%) | 327 / 331 on 658 | 134 | 334/658 (50.8%) | 334 / 331 on 658 | 127 |
| Total · certified | 310/606 (51.2%) | 310 / 300 on 606 | 115 | 336/606 (55.4%) | 336 / 300 on 606 | 89 |
| Spread · observed | 444/897 (49.5%) | 444 / 458 on 897 | 184 | 458/897 (51.1%) | 458 / 458 on 897 | 170 |
| Total · observed | 450/892 (50.4%) | 450 / 444 on 892 | 175 | 469/892 (52.6%) | 469 / 444 on 892 | 156 |

Of the 243 unresolved spreads, 239 have two real asks with an uneliminated rival and four have no verified pair. Of the 295 unresolved totals, 286 have an uneliminated rival and nine lack a pair. The 1,681 disputed rival records all have cutoffs at 15, 30 or 45 minutes past the hour. An hourly closing price supplies a different timestamp. The source audit added zero certifications. Certified and observed rows overlap. V165 and the new family search have different candidate sets. The V165 production spread leader remains 354/658, while the new 2026-ranked totals result is 336/606. The 70% target across all 901 games requires 631 correct. Starting from 354 certified spreads, even 243 additional correct picks would leave 34 more needed on currently graded games. Starting from the hindsight 336 certified totals, reaching 631 solely through newly proven games would require all 295 to validate as correct. Zero of these research outcomes are independently issued live grades.

[Certified gaps and cutoff-minute audit](certified-source-gap-audit.json) · [Per-game signed contracts, selected calls and outcomes](per-game-family-decisions.csv.gz) · [560 annual scorecards with direct calls, fallback, Wilson intervals and week-bootstrap differences](FBS_V166_FAMILY_ROUTING_RESULTS.json) · [Prior-season choices and first changed calls](prior-season-comparison.json) · [Complete fixture and coverage ledger](../../current/README.md)

## Expanded winner comparison

V165 had both T−15 asks on the home winner contract for 780 of 901 finals. On 36 additional games the unique opposing-team winner contract provided both asks and independently verified complementary settlement. Each comparison uses both asks from one real contract. The forecast for the winning team was already frozen. For 85 games the benchmark still lacks a qualifying price pair. All 901 have established winner outcomes.

| 2026 winner population | Matched games | Fixed model correct | Kalshi correct |
|---|---:|---:|---:|
| Original home contract | 780 | 558 | 591 |
| Newly verified opposing contract | 36 | 29 | 29 |
| Expanded benchmark | 816 | 587 | 620 |

The tied full-season research leaders remain at 704/901. On the expanded benchmark they scored 620–621/816 against 620/816 for Kalshi. In 2025, 33 additional matches brought coverage to 538/606, with 398 fixed-model and 403 Kalshi wins.

[Independent winner regrade and negative checks](winner-control-checks.json) · [Winner registrations and precedence](winner-control-registration.json) · [Per-fixture proof, both asks, settlement and gaps](V166_WINNER_CONTROL_ROWS.csv.gz) · [Matched scorecards by policy](V166_WINNER_CONTROL_CARDS.csv.gz) · [Expanded winner summary](V166_WINNER_CONTROL.json)

## Method inventory and independent check

The study reused 58 saved policies across 13 families and tested four rules for combining family disagreements with the fixed prediction. Each rule retained all 13 families in one comparison and removed each family in turn. Across five target cohorts, this produced 280 comparisons in each season, 560 annual scorecards and 322,504 held decisions. The independent regrade rejoined the signed targets, cutoff-valid forecasts and native settlements. It checked all 358 weekly freezes and reproduced the results with exact arithmetic. The study performed zero base model refits.

The donor inventory identifies archived work, methods with an FBS test and methods still missing compatible inputs. It covers feature sets, selection and ablations, score distributions, blends, calibration and decision policies. Each market retains its own evidence standard. The production register also includes 1,485 archived spread policies, six ensemble methods, 76 feature removals, 110 score distributions, 60 weekly policies and 39,232 earlier scorecards.

[Historical features, selection, calibrations and untested work](historical-methods-inventory.md) · [Complete 74-entry donor inventory](transfer-inventory.csv) · [560 annual scorecards in CSV](family-routing-scorecards.csv) · [Routing registration](FBS_V166_FAMILY_ROUTING_REGISTRATION.json) · [2025 selection registration and exposure](FBS_V166_HISTORICAL_FAMILY_SELECTION.json) · [Independent audit](independent-regrade.json) · [Production owner and full forecasts](../../execution-latest.md) · [Pregame issues](../../forward/week.md)

## Same-rule test of separate team scoring histories

The subsequent FBS test reproduced the separate-team scoring rule from NBA and NCAA men’s basketball on the same signed total for every game. The five-game shrinkage rule got 287/606 certified totals, compared with 284 for the fixed FBS model and 300 for Kalshi. Its two sensitivity settings also trailed the matched market. All 6,207 decisions were independently checked. [Transfer results and registrations](strict-tail/strict-tail.md)
