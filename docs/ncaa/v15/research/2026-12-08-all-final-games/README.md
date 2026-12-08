# NCAA Division I basketball · all completed games, 2026–27

The December 8 return uses the signed 10:33–10:34 a.m. Pacific production checkpoints. The model comparison uses one winner, spread and total per completed game when the contract, opposing prices and result can be verified. All official games and every known full-game Kalshi listing remain in the accompanying ledgers.

| Division | Market | Best observed model or policy | Model | Kalshi on identical contracts | Weekly choice | Missing grades |
|---|---|---|---:|---:|---:|---:|
| Men | Winner | 204-feature PyTorch winner, ≤80% market-confidence gate | 1,058/1,450 (72.97%) | 1,051/1,450 (72.48%) | 1,042/1,450 (71.86%) | 564 |
| Men | Spread | Score5 agreement with alternate-line calibration | 871/1,537 (56.67%) | 850/1,537 (55.30%) | 861/1,537 (56.02%) | 477 |
| Men | Total | Saved points or earlier scores on provider lines, with Kalshi on native lines | 900/1,601 (56.21%) | 879/1,601 (54.90%) | 877/1,601 (54.78%) | 413 |
| Women | Winner | 204-feature linear margin, ≤60% market-confidence gate | 263/321 (81.93%) | 259/321 (80.69%) | 261/321 (81.31%) | 1,646 |
| Women | Spread | 204-feature linear margin, ≤55% market-confidence gate | 285/437 (65.22%) | 282/437 (64.53%) | 282/437 (64.53%) | 1,530 |
| Women | Total | Prior-season team residual selector | 332/517 (64.22%) | 326/517 (63.06%) | 315/517 (60.93%) | 1,450 |

The models, thresholds and families have been reviewed during 2026–27. The weekly column replays a fixed election every Monday at midnight Pacific using only outcomes with an earlier verified result-release clock. A tie returns Kalshi first, then the stable family, policy and archive order. This is retrospective validation. Current results establish a highest observed count among the tested policies. Predictive superiority remains unproven.

## Straight-up winner on every completed fixture

- **Men** scored 1,438/2,014 (71.40%) on all finals. 144/195 (73.85%) came from original issued scores and 3 games used the designated-home fallback. On games with a paired Kalshi price this score-only policy was 1,004/1,450 (69.24%), against Kalshi at 1,051/1,450 (72.48%).
- **Women** scored 1,418/1,967 (72.09%) on all finals. 143/176 (81.25%) came from original issued scores and 2 games used the designated-home fallback. On games with a paired Kalshi price this score-only policy was 226/321 (70.40%), against Kalshi at 259/321 (80.69%).

The score-only policy uses the original forecast when available, then the existing five-game shrinkage score reconstruction. With an unverified as-of tip it uses only scores whose latest input was available by midnight Pacific at the beginning of the official game date. The designated home team supplies an explicit fallback. Each row gives its route, outcome and available clocks.

## Full season and matched quotes

- **Men** had 2,014 finals, 1,812 Kalshi game entries and 5,165 full-game listings. 14 Kalshi games still lack a verified official game ID.
- **Women** had 1,967 finals, 1,757 Kalshi game entries and 4,791 full-game listings. 10 Kalshi games still lack a verified official game ID.

| Division | Market | Finals | With linked listing | Listed and missing grade | No linked listing or paired grade | Exact | Earlier only | Certified menu or verified winner |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Winner | 2,014 | 1,669 | 220 | 344 | 818 | 632 | 818 |
| Men | Spread | 2,014 | 1,628 | 91 | 386 | 1,189 | 348 | 198 |
| Men | Total | 2,014 | 1,628 | 27 | 386 | 1,206 | 395 | 189 |
| Women | Winner | 1,967 | 1,647 | 1,326 | 320 | 196 | 125 | 196 |
| Women | Spread | 1,967 | 1,348 | 911 | 619 | 374 | 63 | 102 |
| Women | Total | 1,967 | 1,633 | 1,116 | 334 | 377 | 140 | 71 |

A graded game can have independent contract evidence beyond the listing-to-fixture crosswalk. The listing count measures explicit directory links. An unlinked listing can still be checked individually in the full exchange ledger.

Maximum smaller gross payout chooses the spread and total within a snapshot, then the larger opposing payout, then ascending native ticker. Exact native snapshots and earlier provider observations have separate counts. Missing attributes stay explicit per fixture. The receipt time is the snapshot for a live response, and the provider archive timestamp is the snapshot for a historical response.

## Verified exact evidence

| Division | Market | Best on exact quotes | Matched control | Best on certified menus or verified winners | Matched control |
|---|---|---:|---:|---:|---:|
| Men | Winner | 592/818 (72.37%) | 586/818 (71.64%) | 592/818 (72.37%) | 586/818 (71.64%) |
| Men | Spread | 693/1,189 (58.28%) | 671/1,189 (56.43%) | 113/198 (57.07%) | 100/198 (50.51%) |
| Men | Total | 688/1,206 (57.05%) | 680/1,206 (56.38%) | 108/189 (57.14%) | 99/189 (52.38%) |
| Women | Winner | 160/196 (81.63%) | 156/196 (79.59%) | 160/196 (81.63%) | 156/196 (79.59%) |
| Women | Spread | 251/374 (67.11%) | 248/374 (66.31%) | 62/102 (60.78%) | 55/102 (53.92%) |
| Women | Total | 259/377 (68.70%) | 254/377 (67.37%) | 47/71 (66.20%) | 40/71 (56.34%) |

The certified spread/total cohort requires proof that no other listed line offered a better minimum. An exact-time quote alone establishes observed cutoff pricing. The policies are independently ranked within each column.

## Model contributions and target gap

| Division | Market | Component correct/used | Kalshi on that subset | Fallback correct/used | Policies tied for best | Additional correct for 70% |
|---|---|---:|---:|---:|---:|---:|
| Men | Winner | 52/62 (83.87%) | 45/62 (72.58%) | 1,006/1,388 (72.48%) | 5 | 0 |
| Men | Spread | 664/1,146 (57.94%) | 643/1,146 (56.11%) | 207/391 (52.94%) | 1 | 205 |
| Men | Total | 220/393 (55.98%) | 199/393 (50.64%) | 680/1,208 (56.29%) | 1 | 221 |
| Women | Winner | 6/9 (66.67%) | 2/9 (22.22%) | 257/312 (82.37%) | 56 | 0 |
| Women | Spread | 15/24 (62.50%) | 12/24 (50.00%) | 270/413 (65.38%) | 5 | 21 |
| Women | Total | 97/138 (70.29%) | 91/138 (65.94%) | 235/379 (62.01%) | 2 | 30 |

The fallback column grades the shorter-payout control when the selected policy defers to it. A reconstructed model component can itself use market features. Direct support is the set on which the component supplied the decision.

## Research coverage

The two competitions were evaluated independently across 141,924 market-policy scorecards. The full sweep incorporates the 392 archived recipient and source-specific comparisons from entry 191 and the earlier component work. Reused forecast families include feature subsets and ablations, fitted distributions, calibration and ensemble choices, NFL price-confidence gates and alternate-line curves, NBA residuals and FBS phase and binary-tail policies.

- **Men** had 2,515 archive entries, 2,473 model digests and 84 identified feature sets. Each archived row records its feature arm, training window, calibration, qualification and precommitted support.
- **Women** had 991 archive entries, 592 model digests and 33 identified feature sets. Each archived row records its feature arm, training window, calibration, qualification and precommitted support.

Entry 195 contributed six odds-calibration tests per market. The NCAA receiver used three prior-fitted model forms, each tested with two forecast-timing rules. The exact historical NBA 120-minute model output was unavailable in the NCAA archive. The matched NCAA receiver and the feature-selection audit are reported separately. See [entry 195 registration](https://github.com/alvaromendizabal/sports-edge-lab/commit/a722f1d580a22f13d7bfbdb4db912c5a9f9932fc).

Entry 191 and 200 earlier source-specific checks were replayed on the matching contract, price and cutoff. The frozen archive is heterogeneous. Some reconstruction candidates have incomplete qualification. The native spread and total products were listed in November 2025. The first historical validation season therefore lacks a comparable native market for a two-season winner selection on those targets.

## Earlier price recovery

Twelve historical games had a full subscriber event response with relevant prices. Six published school start times agreed with NCAA, yielding 12 two-sided selections. The other six starts differed, yielding 16 priced selections on a separate clock. The school-clock rows are in the audit and their results are excluded from the primary comparison. Prior issue clocks remain distinct from replay times.

## Original pregame issues

The December 8 board preserves the original price, instrument and issue time for each issued market. Both women’s finals with original offers are independently graded in the [original-issue file](https://github.com/alvaromendizabal/sports-edge-lab/blob/60f3ae7149793d8291b7a70470602cd8eb0df768/docs/ncaa/v15/current/2026-12-08/quotes-1039/dec08-original-market-grades.md).

## Changes since the last production checkpoint

- **Men** compared with signed checkpoint `20261208T183408532255Z`: 6 changed game-market records (newly graded 6).
- **Women** compared with signed checkpoint `20261208T183333196743Z`: 9 changed game-market records (newly graded 7, quote or contract changed 2).

## Game and policy files

| File | Men | Women |
|---|---|---|
| Every final and each market, including reasons | [Men](ncaam/season-game-comparisons.csv.gz) | [Women](ncaaw/season-game-comparisons.csv.gz) |
| All standalone winner forecasts | [Men](ncaam/season-outright-all.csv.gz) | [Women](ncaaw/season-outright-all.csv.gz) |
| Every model and control score | [Men](ncaam/closest-season-scorecards.csv.gz) | [Women](ncaaw/closest-season-scorecards.csv.gz) |
| Market leaders, uncertainty, certified leaders and ties | [Men](ncaam/closest-season-leaders.csv) | [Women](ncaaw/closest-season-leaders.csv) |
| Weekly choices and training cutoffs | [Men](ncaam/season-weekly-elections.csv) | [Women](ncaaw/season-weekly-elections.csv) |
| Family leaders | [Men](ncaam/season-family-leaders.csv) | [Women](ncaaw/season-family-leaders.csv) |
| Campus schedules and historical alternate menus | [Men](ncaam/campus-price-audit.csv.gz) | [Women](ncaaw/campus-price-audit.csv.gz) |
| Listing and price denominators | [Men](ncaam/season-market-counts.csv) | [Women](ncaaw/season-market-counts.csv) |
| Rows changed since the checkpoint | [Men](ncaam/season-changes-since-checkpoint.csv) | [Women](ncaaw/season-changes-since-checkpoint.csv) |

[December 8–15 picks and original clocks](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/ncaa/v15/current/2026-12-08/quotes-1039/README.md) · [Full-season fixture and Kalshi directories](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/docs/ncaa/v15/current/2026-12-08/season-directory/README.md)

[Full entry 195 receiving audit, feature families and calibration controls](../2026-12-08-live-cutoff-and-transfer-195/README.md) · [Six original pregame decisions, all strict controls and six unpriced historical issues](../../current/2026-12-08/quotes-1039/dec08-original-market-grades.md)
