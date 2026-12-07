# NBA completed-game validation · December 7, 2026

The official NBA schedule checked at 12:41 p.m. Pacific contained **336 completed games** in the 1,231-fixture project ledger. Every final has a settled winner and a verified two-sided spread and total exactly 15 minutes before its scheduled start. The three games still live in the December 6 publication have final box scores and matching Kalshi settlements. Each policy received the same selected contract on a given game.

| Market | Graded | Kalshi shorter payout | Best trained in recovered registry | Fully sport-only leader | Kalshi 95% Wilson interval | Additional correct for Kalshi to reach 70% on these games |
|---|---:|---:|---:|---:|---:|---:|
| Winner | 336 | 223 (66.4%) | 220 (65.5%) | 220 | 61.2%–71.2% | 13 |
| Spread, best observed pair | 336 | 182 (54.2%) | 180 (53.6%) | 173 | 48.8%–59.4% | 54 |
| Spread, market-wide best proven | 257 | 146 (56.8%) | 144 (56.0%) | 133 | 50.7%–62.7% | 34 |
| Total, best observed pair | 336 | 189 (56.3%) | 179 (53.3%) | 179 | 50.9%–61.5% | 47 |
| Total, market-wide best proven | 248 | 138 (55.6%) | 137 (55.2%) | 137 | 49.4%–61.7% | 36 |

The recovered NBA registry contained 26 winner policies, 30 spread policies and 48 total policies. Ranking these policies on 2026–27 outcomes is exploratory. Market-wide proof applies to the selected contract. Predictive superiority requires independent validation. The market-assisted spread leader supplied 16 direct calls and used the registered Kalshi fallback on 320 observed games. On certified spreads it supplied 13 direct calls and used 244 fallbacks. The sport-only leaders supplied direct calls throughout.

The 2025–26 trained nominees, chosen before this current-season comparison, scored 162/336 on observed spreads and 166/336 on observed totals. The shorter-payout benchmark scored 182 and 189 on those same games. On ten settled games, two Huber variants each had an original pre-cutoff strike-contingent declaration and scored 2/10. The original-issues ledger preserves each commitment clock and predecessor target. These overlap across variants and evidence levels.

[All completed fixtures](completed-fixtures.csv) · [Full-season fixture ledger](full-season-fixtures.csv) · [Targets, proof gaps, named picks and settlements](target-ledger.csv.gz) · [Matched scorecard](scorecard.csv) · [Every registered comparison](registered-policy-validation.csv) · [Original declarations](original-issues.csv)

## Native quote evidence

Reranking the saved exact pairs reproduced every selected spread and total. Of 11,088 listed spread contracts, 6,617 had exact paired asks. Of 9,744 total contracts, 5,458 did. Rival bounds proved the selected spread on 257 games and the total on 248. The best observed contract remained unproven against one or more rivals on 79 spreads and 88 totals. Every final had at least one observed pair. Seven selected spreads and 29 selected totals had a lower gross payout below 1.86. Every one was retained.

Sacramento at Denver on December 6 illustrates the cutoff. At 5:45 p.m. Pacific the selected lines were Denver −14.5 and over/under 232.5. Denver won 115–102, so Denver won outright, Sacramento covered, and the native Over contract settled NO. Both selected lines were market-wide certified.

[Three settled examples and receipts](settled-examples.csv) · [Late-final source checks](updated-final-receipts.json) · [Local reranking and reproducibility proof](validation-proof.json)

## Independent seasons

Held-out winner validation gave the fixed shorter-payout policy 41/68 in 2024–25 and 730/1,060 in 2025–26. Equal season weighting gives 64.58%. For 2025–26, the shorter-payout control scored 561/1,071 observed spreads and 581/1,066 observed totals. Certified results were 99/179 and 110/198. No 2024–25 spread or total had verified native T−15 prices, so two-season rankings for those markets remain unavailable.

[Historical accuracy](historical-validation.csv) · [Coverage by season](historical-coverage.csv) · [Five annual weightings](historical-weights.csv)

## Registered cross-project challengers

The NFL total-direction challenger reversed the saved NBA gradient-boosting model's over probability. On observed totals it scored 171/336 versus 165 for the raw model and 189 for the shorter payout. On certified totals it fell to 120/248 versus 128 and 138. On both populations its paired date-block interval against the original model included zero.

A separate NCAA women's basketball and FBS rule took the shorter-payout side whenever the signed NBA score-distribution median was within two points of the selected threshold. On observed spreads it scored 167/336 versus 160 for raw Huber and 182 for Kalshi. On observed totals it scored 176/336 versus 165 for raw gradient boosting and 189 for Kalshi. The 11 additional total calls had a date-block 95% interval of +0.6 to +6.2 percentage points against the raw model. The same rule scored 130/257 certified spreads and 135/248 certified totals. Its NBA test was registered after the incumbent's current-season results were known. No gate settings were tuned. The predecessor validation exports contain selected-strike probabilities, with fold-specific raw medians unavailable for this gate.

[Registered inversion and calibration comparisons](total-direction-transfer.csv) · [Quote coverage transfer](native-coverage-transfer.csv) · [Score-distribution gate registration](cdf-gate-registration.json) · [Paired gate results](cdf-gate-results.csv)

## Expanded research batch

Two probability pools imported from FBS through NFL used the earlier performance of the NBA score forecast and Kalshi to set their weights before each Pacific week. Both scored **224/336 winners (66.7%)**, one above Kalshi. They corrected 13 market misses and lost 12 market wins. The paired 95% date-block interval for the advantage ran from −3.1 to +3.8 percentage points. In two earlier validation seasons, the expanding pool scored 41/68 and 735/1,060 winners, against 41 and 730 for Kalshi. Both current-season pools scored 172/336 observed spreads and 165/336 observed totals, behind the control on each. [Receiving registration](brier-pool-registration.json) · [Weekly pool results](brier-pool-validation.csv) · [All runnable transfer comparisons](executable-transfer-scores.csv)

The 12:35 p.m. Pacific owner return reproduced all 54,598 existing policy rows and preserved all 40 pre-cutoff declaration records over ten distinct games. The supplemental local batch produced 18,869 decision records and 58 season, population and method summaries. These counts include overlapping observed and certified sets. No estimator was refitted.

The 12:58 p.m. return retained the same 336 finals and all 54,598 base policy rows. The subsequent weekly fit test adds 5,155 held-out decisions to the original 18,869 transfer decisions. The 73 resulting comparisons include separate observed and proven line populations. [Weekly correction validation](weekly-logit.md)

## December 7 production verification

The 1:15 p.m. Pacific owner verified all 61 files. Its 336 finals, 1,680 market-target records and 73 challenger comparisons reconciled to the linked public data. The subsequent weekly-policy study scored 180/336 observed spreads and 189/336 observed totals. Every total decision agreed with the control. [Production checks](production-return.json) · [Additional receipts](weekly-selector-validation.csv)

The 1:36 p.m. production owner reproduced the existing 336-final target seal and all 12 receiving weekly-selector results, with the 2,937 archived version-market records kept apart from retrospective evaluations. [Full verified return](production-return.json)

The subsequent, separately registered comparable-NBA-game residual policy scored 187/336 observed spreads compared with 182/336 on the same Kalshi contracts. This exceeds the 1:36 production leader by one correctly graded game. [Validation, historical season results and uncertainty](residual-transport.md)

The 1:57 p.m. production owner reproduced the 336-final target seal and all 54 registered season/market tasks. The 3,738 previous version-market records have zero settled forward grades. [Full verified production return](production-return.json)
