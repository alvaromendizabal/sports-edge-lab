# 2026 FBS validation on historical forecasts

The shared register through entry 195 produced four new FBS policies, 120 controlled feature comparisons and no new leader. On the latest two-sided Kalshi observations at or before T−15, 12 winner settings tied at **695/890** against **692/890** for Kalshi. One spread setting scored **488/901** against **460/901**, and one total setting scored **480/901** against **447/901**. Only winners cleared 70%. Spreads would need 143 more correct calls and totals 151 more on these fixtures. Every cell compares the model and Kalshi on the same fixtures, selected strikes and settlements. [All leader IDs and 12,482 decisions](https://github.com/alvaromendizabal/sports-edge-lab/tree/5a2dd206fc69b46cab1da82d41648837e08d5b46/docs/fbs/v15/research/2026-12-08-observed-before-cutoff/registered-bounds) · [Scope of the registered model comparison](https://github.com/alvaromendizabal/sports-edge-lab/tree/5a2dd206fc69b46cab1da82d41648837e08d5b46/docs/fbs/v15/research/2026-12-08-observed-before-cutoff/historical-settings)

## What was selected using 2025 alone?

We joined **43 earlier-season family selections** to **15,578** original 2025 grades and to their 2026 held results. A 2025 selection and a later ranking of those 43 selections answer different questions. The table gives each market’s highest observed 2026 score *within* that prior-selected cohort. The 2025 outright table includes 606 known settlements and a 505-game subset with a two-sided control. [All 43 source and held comparisons](earlier-season-family-selections.csv)

| Market and selected setting | Source 2025 model | Source 2025 priced model / Kalshi | Held 2026 model / Kalshi |
|---|---:|---:|---:|
| Winner · native_calibration | 468/606 | 376 / 371 of 505 | 693 / 692 of 890 |
| Spread · s157:3,0,1:6:3:disagree_gross | 229/391 | 229 / 198 of 391 | 465 / 460 of 901 |
| Total · primary_half_native | 196/356 | 196 / 199 of 356 | 452 / 447 of 901 |

The fully prior-fixed single-choice football elections scored 469/606, 221/391 and 202/356 in 2025. On matched 2026 fixtures they scored 679/890, 449/901 and 427/901. Looking back from the 2026 overall winners, the 12 top outright rules ranged from 369 to 372 of 505 against 371 in 2025. The 2026 spread leader scored 207/391 against 198 in 2025. The total leader scored 191/356 against 199. The NFL forecast-only stack’s 372/505 is its 2025 training-set application. [Prior grades, direct attribution and selection timing](previous-season-cohorts.csv)

## What changed when the NCAA and NBA methods were run on football?

Entries 193 and 194 use the same NCAA receiving procedure for men and women. FBS applied it once to its own prior-season targets and held fixture-level ballots. Each market used a distinct 2025-only offset fit and ignored 2026 outcomes until a weekly rule had 32 strictly earlier, settled games. The first held week opened August 24, 2026. The newest training settlement was January 20, 2026. The original 27 residual settings and one stack produced **75,376** recounted primary votes and **252** reproduced scorecards. The four additional settings produced **10,768** votes and **36** scorecards on the observed, exact-native and fully certified subsets. [Registration](registration.json) · [Prior fit, prior elections and dates](prior-2025.csv) · [45 weekly freezes](weekly-freezes.csv) · [288 scorecards](scorecards.csv)

| Latest paired observations | 2025 offset intercept | 2025-fixed residual | Weekly market, residuals, reduced stack and intercept | Weekly market and 27 residuals | Kalshi |
|---|---:|---:|---:|---:|---:|
| Winner · 890 | 692 | 691 | 688 | 690 | 692 |
| Spread · 901 | 462 | 447 | 446 | 462 | 460 |
| Total · 901 | 461 | 462 | 449 | 454 | 447 |

The highest retrospective counts across those 32 settings were 693/890, 476/901 and 479/901. The 2025-only fixed residual scored 378/505, 204/391 and 196/356 on earlier-week historical replay before producing the held counts in the table. Reversing every final held week outcome left all weekly elections and new forecasts unchanged. [Validation counts and input hashes](verification.json)

Entry 195 returns the FBS historical forecast/market stack and the NCAA restricted committee to NBA. We reconciled all 18 corresponding football market/settings and transferred its controlled feature-ablation design to the V153 and V167 football archives. Each comparison fixes model family, sample period, neighborhood where applicable, outcome, settlement, target and fallback. Both arms were independently reproduced from saved 2026 ballots for **144 source scorecards**. [Eighteen FBS method cells](nba-195-existing-fbs-methods.csv) · [V153 registration](registration-195.json) · [V167 registration](registration-195-total.json)

| Market | Controlled comparisons | Feature variant improved | Tied | Worsened |
|---|---:|---:|---:|---:|
| Winner | 45 | 15 | 1 | 29 |
| Spread | 45 | 20 | 1 | 24 |
| Total | 30 | 16 | 0 | 14 |

Thirty V153 contrasts changed graph or form features within held football margin estimators. Ninety V167 contrasts removed score, favorite, bookmaker disagreement, conference or sportsbook features from otherwise fixed settings. The original V153 archive has zero total ballots for the 15 requested margin contrasts. The V167 exercise supplied all 30 planned total comparisons. Removals helped in some settings and hurt in others. These comparisons share fixtures, forecasts and market controls. [V153 paired contrasts](feature-195-comparisons.csv) · [15 unavailable total variants](feature-195-missing.csv) · [V167 paired contrasts](book-feature-195-comparisons.csv)

## Is there a registered winner comparison on all 901?

Two saved unconditional team-direction models each scored **704/901 (78.14%)** against **703/901 (78.02%)** using the latest positive-volume native trade in every fixture. The 890 two-sided-control choices plus the 11 gap trades happened to select the same 901 teams as the uniform trade rule. The native series had 771 one-minute and 130 hourly bars. A bar ending at T−15 establishes the latest retained period, while an individual execution can precede its close. The source rule chooses native NO at exactly $0.50. Six trades tied, and that rule scored 5/6. On the other 895, native_calibration scored 703 and the ridge model 699, versus 698 for the control. A trade provides a directional sensitivity with different execution evidence from a two-sided quote. [All common-panel counts](uniform-trade-scorecards.csv) · [Tie-excluded comparison](uniform-trade-tie-excluded.csv) · [Reference reconciliation](uniform-trade-comparison.json)

| Archived unconditional team call | Both correct | Model only | Kalshi only | Both wrong |
|---|---:|---:|---:|---:|
| native_calibration | 692 | 12 | 11 | 186 |
| ridge2020/half_book_margin/192 | 689 | 15 | 14 | 183 |

Both models were 693/890 on their original directions over the priced fixtures and 11/11 in the trade-only fixtures. The 2025 bookmaker-family election chose ridge2020/all/192. The separate 704/901 ridge score is a 2026 retrospective maximum. Repricing the ridge model on the nearest verified pre-cutoff contracts can change a held choice, so that model’s contract-repriced score and its original-team score have distinct labels. [All unconditional and component counts](all-901-team-scorecards.csv)

**None of the 12 conditional 695/890 rules has a historically issued 901-game ballot.** All 132 head-by-game cells in the 11 trade-only fixtures lack the inputs for a signed conditional call. Seven packed winner indexes, the signed FBS receiving tape and five forward/source ledgers were checked. Eight distinct underlying football components do have all 901 directions and scored 653–678/901. All 88 component calls on the 11 gaps were direct, correct and matched the original ticker. The full 7,208 component directions consist of 7,198 direct calls and ten registered fallback directions. Every stored component row is classified retrospective. Its source model is distinct from its price-conditioned gate. [12 policy-level coverage receipts](historical-winner-coverage.csv) · [Every missing fixture](eleven-trade-only-fixtures.csv) · [Source checks](winner-and-2025-verification.json)

The NFL forecast-only preseason stack, one of the twelve tied leaders, beat the two-sided control by three correct decisions. Its paired Pacific-week bootstrap 95% interval for accuracy difference was −0.59 to +1.32 percentage points. For the spread and total leaders those intervals were −1.05 to +6.80 and −0.95 to +8.94 points. These intervals use 10,000 resamples of 15 whole weeks with seed 17009 and do not adjust for model search. No new rule has an independently issued forward grade. The historical ranks establish observed counts over the bounded registered families. Prospective superiority remains open. [Paired intervals, discordant votes and counts](matched-uncertainty.csv)

[Shared register at the #195 cutoff](https://github.com/alvaromendizabal/sports-edge-lab/blob/5a2dd206fc69b46cab1da82d41648837e08d5b46/protocols/v15/transfer-ledger.jsonl) · [NCAA donor study](https://github.com/alvaromendizabal/sports-edge-lab/blob/5a2dd206fc69b46cab1da82d41648837e08d5b46/docs/ncaa/v15/research/2026-12-08-closest-season/evidence-and-intake191/README.md) · [NBA receiving study](https://github.com/alvaromendizabal/sports-edge-lab/blob/5a2dd206fc69b46cab1da82d41648837e08d5b46/docs/nba/v15/2026-12-08/registered-194/README.md)
