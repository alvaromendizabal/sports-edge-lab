# Three NFL methods and the FBS preseason selector on NCAA basketball

On the held 2026–27 NCAA contracts, the best reviewed archive-confidence settings called **113/198 men’s certified spreads** against Kalshi’s **100/198**, and **44/71 women’s certified totals** against **40/71**. The women’s best-observed spread result was **251/374** against **248/374**. Separate weekly choices used only earlier published settlements. The best fixed settings were selected after examining these games. Independent prospective grades for these new policies are zero.

| Division | Market | Evidence | Best correct / graded | Kalshi correct | Best reviewed family | Best prior-week selector correct | Model only / Kalshi only | Missing finals |
|---|---|---|---:|---:|---|---:|---:|---:|
| Men | winner | verified | 591/818 | 586 | Archive confidence gate | 586 | 8 / 3 | 1196 |
| Men | winner | provider observed | 932/1251 | 924 | Archive confidence gate | 924 | 10 / 2 | 763 |
| Men | spread | certified | 113/198 | 100 | Archive confidence gate | 103 | 23 / 10 | 1816 |
| Men | spread | observed | 687/1189 | 671 | Archive confidence gate | 671 | 113 / 97 | 825 |
| Men | spread | provider observed | 628/1128 | 620 | Archive confidence gate | 616 | 12 / 4 | 886 |
| Men | total | certified | 104/189 | 99 | Archive confidence gate | 101 | 8 / 3 | 1825 |
| Men | total | observed | 688/1206 | 680 | Archive confidence gate | 678 | 8 / 0 | 808 |
| Men | total | provider observed | 717/1359 | 710 | Team market residual | 708 | 84 / 77 | 655 |
| Women | winner | verified | 160/196 | 156 | Archive confidence gate | 156 | 4 / 0 | 1767 |
| Women | winner | provider observed | 156/180 | 154 | Archive confidence gate | 154 | 2 / 0 | 1783 |
| Women | spread | certified | 59/102 | 55 | Archive confidence gate | 55 | 7 / 3 | 1861 |
| Women | spread | observed | 251/374 | 248 | Archive confidence gate | 249 | 8 / 5 | 1589 |
| Women | spread | provider observed | 93/153 | 90 | Archive confidence gate | 90 | 5 / 2 | 1810 |
| Women | total | certified | 44/71 | 40 | Team market residual | 40 | 13 / 9 | 1892 |
| Women | total | observed | 259/377 | 254 | Archive confidence gate | 255 | 7 / 2 | 1586 |
| Women | total | provider observed | 154/263 | 147 | Team market residual | 152 | 11 / 4 | 1700 |

The upper accuracy in each row is the highest among the settings tested here. The weekly column also selects the best weekly *family* after evaluation. Each family’s own selector freezes before each held week. Missing counts use all 2,014 men’s and 1,963 women’s finals as denominators. The provider rows use the latest eligible quote at or before the official cutoff. Native certified spreads and totals require proof across the native menu. Native observed rows share games with the certified tiers. [All 16 selected policies and disagreements](best-observed.csv) · [Every scorecard for the fixed residual models and each selector](scorecards.csv) · [32 FBS portfolio scorecards](fbs-scorecards.csv)

## Forecast recovery and tests

Repricing began with 2,497 men’s and 990 women’s immutable source objects. The resulting 9,286 men’s and 3,836 women’s signed source scorecards all reproduced on direct count, direct correct and matched control correct. The forecasts include family, feature and ablation variants, calibrations, paired home/away score editions and the equal-family vote. Direct votes require matching game, target, orientation, immutable object issue and cutoff. The full archive gate test has **354,294 setting-by-cohort scorecards** and **254,345,103 applications** across 9,054 held contract rows and 22,762 named missing rows. The verifier reconstructs every fixed archive confidence grade from stored votes, purchase-price confidence and the three original fallbacks. [Signed source reconciliation](signed-archive-check.json) · [Counts per scope](registered-settings.csv) · [Independent readback](verification.json) · [All held contract keys, quote clocks and original issues](held-contracts.csv.gz) · [Every missing game-market-evidence cell](missing.csv.gz)

The previous-season recovery inspected 236 named ESPN events selected from the already sealed Kalshi prior-price ledgers. A qualifying recap had to state the numeric result and carry its own publication time, with the independently bound event and identical official score. That yielded 66 men’s and 24 women’s games with both a signed spread and a total anchor for the preseason point-error calculation. Team-market residuals could use individual historical markets and earlier 2026–27 mature settlements. The point-error fit used zero 2026–27 scores. Confidence gates used the actual source prices and retained the original shorter-payout control. Nineteen additional provider observations joined the latest signed owners. [Preseason inputs and clocks](prior-price-and-score-clocks.csv) · [Preseason coverage and checkpoint hashes](input-summary.json) · [251 original intra-family freezes](weekly-freezes.csv)

The late FBS donor was checked using one prior native semifinal per division and market. In all six native prior targets the archive, market-offset and team-error inputs had no earlier eligible native evidence or original forecast. The only eligible alternate-curve fallback matched the shorter-payout side. The preseason tie therefore returned the market. The additional FBS selector competed across all three families only after 32 eligible earlier settlements. [Every prior choice](fbs-prior-choices.csv) · [Every FBS weekly freeze](fbs-weekly-freezes.csv) · [Every FBS held decision](fbs-decisions.csv.gz) · [Receiving dispositions through register entry 148](register-dispositions.csv)

## Reproduce the counts

Run `python verify.py` with NumPy installed and the study files in one directory. Each of the 16 compressed NumPy files contains signed archive source IDs, commit times, bit-packed direct forecasts, fixed residual predictions, and the scores and coverage of every confidence gate. Rows follow [the held contract ledger](held-contracts.csv.gz). A reconstruction reads `confidence_correct[fallback, gate, archive]`, where fallback order is market, fixed-curve blend, then frozen stack; the gate limits and source IDs are supplied in each file. Each binary side is relative to the ledger’s positive side for that market. [Verifier](verify.py) · [Repricing implementation](replay.py) · [Signed input expansion](latest_inputs.py) · [FBS selectors](portfolio.py) · [Frozen registrations](registration.json) · [FBS amendment](fbs-preseason-registration.json)
