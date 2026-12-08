# NFL gamebook forecasts and the 2026 Kalshi comparison

The weekly winner challenger scored **138/192 (71.88%)**. In the full registered model comparison, the best reviewed spread was **116/193 (60.10%)** and the best ordinary total was **112/193 (58.03%)**. On the same native contracts the shorter-payout side scored 130/192 winners, 100/193 spreads and 101/193 totals. These are validation results through Dallas at Seattle on December 7, 2026.

| 2026 study | Winner correct / 192 | Spread correct / 193 | Total correct / 193 |
|---|---:|---:|---:|
| Best ordinary setting across registered studies, selected in review | 139 | 116 | 112 |
| Gamebook profiles, best fixed setting in review | 128 | 97 | 96 |
| Gamebook profiles, earlier-week selector | 124 | 86 | 88 |
| Gamebooks combined with 880 archived model settings, best in review | 134 | 115 | 107 |
| Same combination, earlier-week selector | 124 | 101 | 96 |
| Pregame gamebook calibration with 2025 history, best in review | 132 | 102 | 111 |
| Same calibration, earlier-week selector | 128 | 97 | 100 |
| Fixed shorter-payout contract control | 130 | 100 | 101 |

The market-wide certified cohort contains 191 winners, 178 spreads and 175 totals. Best reviewed ordinary model and matched Kalshi counts were 138 and 129 for winners, 108 and 91 for spreads, and 101 and 89 for totals. The week-frozen winner scored 137/191. The exact-clock cohort contains 191, 192 and 192 binary grades respectively. The wider observed cohort includes two earlier subscription pairs and one earlier native pair. The Giants–Washington tie has no binary winner grade.

## The totals reversal

An earlier NFL study registered 160 inverted totals settings after its authors had seen 2026 results. We repriced all 160 against the signed Over and Under on the complete observed ledger. The best reviewed rule scored **122/193 (63.21%)** against **101/193 (52.33%)** for the matched control. It won 57 disagreements and lost 36. It needs another 14 correct decisions to reach 70% at this denominator. Selecting the setting each week using only prior settled games scored **106/193 (54.92%)**, winning 32 disagreements and losing 27. No independent forecast was originally issued by this diagnostic.

| Earlier-price policy scope | Best reviewed reversal | Earlier-week reversal | Same-contract Kalshi |
|---|---:|---:|---:|
| All observed | 122/193 | 106/193 | 101/193 |
| Native price at exactly T−15 | 122/192 | 106/192 | 101/192 |
| Entire native menu certified | 110/175 | 95/175 | 89/175 |

We checked 30,560 original-versus-inverse direct-support flags and 7,200 direct, unblended complementary probabilities. Hybrid rules use their archived votes. The initial four weeks use the fixed shorter-payout side, followed by the highest earlier-week accuracy with Brier score and identifier breaking ties. Results carry their exploratory designation. The separate independently issued Week 14 team-residual challenger has 45 pregame calls on 15 games and zero settled in this release. Six earlier independently issued calls from two policies cover three Dallas–Seattle contracts. The available forward record does not establish a best predictive policy.

## Forecasts, source and contracts

We reused the verified owner return and its signed contract ledger first. Then we extracted 2,494 pre-2026 NFL gamebooks, checking 2,867 versions against their Git blob digests. Fourteen dated editions provide the earlier-week freezes and Week 14 inputs. Gamebooks arrived at different times, so each edition contributes only the records it actually contained. The compiled ESPN team tables were absent from the early archive. The upstream NFL Game Center play and drive records supplied the football features. The source substitution and subsequent study extensions have their own timestamped registrations.

The point models use pace, passing and rushing efficiency, protection, turnovers, third downs and red-zone finishing. Four feature panels, three shrinkage penalties and a panel ensemble produced 36 chronological fits. Score errors from 570 prior held-season games preserve the paired team scores. The saved-model comparison reprices 36,960 combinations on observed, native-exact and certified contracts. The 2025 calibration uses separate 2024 residuals and 285 held score forecasts from 2025. Receiver and discrete joint-score results are published in the companion research chapter.

All reported grades use one signed two-sided contract per market. The spread and total each maximize the smaller of the two unrounded gross payouts across eligible line pairs, with no floor or cap. Each observed quote is at or before the official T−15 cutoff. Exact and market-wide certified source fields, actual quote and settlement times, original model and original side issue clocks, and every missing historical game-market are preserved in the included inputs and owner export. A reconstructed freeze records when its inputs were available. Only a timestamped pregame issuance counts toward independent coverage.

## Download and reproduce

The research archive contains the signed public inputs, source-edition index, saved score and calibration panels, per-setting results, all four sets of weekly freezes, held decisions, registration receipts and code. Python 3 can recount the outcome tables directly with standard-library modules.

```bash
unzip NFL_gamebook_validation.zip -d nfl-gamebook
cd nfl-gamebook
sha256sum -c SHA256SUMS
python3 verify_studies.py
```

For a complete reprice of the four studies, use Python 3 with NumPy and the SHA-256-checked owner executable. The study archive supplies the original signed ledgers. Running these commands creates a fresh research output directory and leaves production untouched.

```bash
python3 replay_all.py --owner ../NFL_V15_T15_THREE_MARKET_7178b26c80e7.pyz --out ./replayed
python3 verify_studies.py --owner ../NFL_V15_T15_THREE_MARKET_7178b26c80e7.pyz --results ./replayed
```

An independent reconstruction checked 47,286 held decision rows, 690 summary scorecards, 110,880 additional setting comparisons and 130 weekly freezes. Flipping all 42 graded outcomes in the final held week preserved 45,029 fixed or week-selected forecast records and every weekly freeze. The complete reprice reproduced each output file byte for byte.

[Research download](NFL_gamebook_validation.zip) · [Verification receipt](verified.json) · [Totals diagnostic](diagnostic-scores.csv) · [Owner executable guide and executable digest](../v15-release-7178b26c80e7/README.md) · [Joint-score and cross-sport studies](../v15-joint-score-grid-20261207/README.md) · [Week of game cards and official fixtures](../../upcoming-game-cards/README.md)
