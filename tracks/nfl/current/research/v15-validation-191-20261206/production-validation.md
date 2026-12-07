# What the December 6 owner run learned

The run that ended at 7:02 p.m. Pacific used the 191-final ledger. The two team-effect penalties and 36 settings per market all have held-out grades. Weeks 1–4 use the registered market fallback in those experiments. The earlier-week method can adapt only after earlier weeks settle. Choosing the best row after reviewing this table exposes that choice to 2026.

| Policy and target | Correct / graded | Matched Kalshi | Model only / Kalshi only correct | Direct / fallback | 95% Wilson interval | More correct for 70% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Team effects, penalty 36 · winner | 131/190 (68.9%) | 129/190 | 3 / 1 | 126 / 64 | 62.0–75.1% | 2 |
| Team effects, penalty 36 · observed spread | 105/191 (55.0%) | 99/191 | 25 / 19 | 127 / 64 | 47.9–61.9% | 29 |
| Same policy · proven-best spread | 96/177 (54.2%) | 91/177 | 24 / 19 | 120 / 57 | 46.9–61.4% | 28 |
| Earlier smaller sport-plus-market library · observed total | 106/191 (55.5%) | 101/191 | 32 / 27 | 127 / 64 | 48.4–62.4% | 28 |
| Same policy · proven-best total | 95/174 (54.6%) | 89/174 | 31 / 25 | 117 / 57 | 47.2–61.8% | 27 |

These rows describe different previously examined models. The larger, fully executed nested model library scored 122/190 winners, 91/191 spreads and 94/191 totals using its predeclared earlier-week decision among all trained candidates. Its fuller search produced fewer correct picks than the smaller library on this held-out sequence. Its sport-plus-market totals category scored 105/191. The historically earlier weekly reversal diagnostic scored 106/191 on totals, also 95/174 on the certified subset. It remains a separately registered diagnostic. Intervals describe individual policies and omit selection and within-week dependence.

## Independent checks

I recalculated all 60 nested-model scorecard cells using 3,438 individual game/market/policy records. I checked 923 graded target-view records against the signed contract terms, scheduled cutoff and official score, representing 572 distinct game/market grades. All native settlement signs and matched shorter-ask-payout directions agreed. The winner tie has no binary grade. I verified 54 team fit clocks, 234 nested weekly selection records and 208 earlier saved-policy selection records. All recorded selection or fit label clocks precede their held cutoff.

The current archive contains a valid observed pair for all 191 completed games in each spread and total market. Fourteen spreads and 17 totals still lack proof that every competing line was dominated. A missing proof keeps the observed line and its grade visible. [All validation windows and policies](matched-validation.csv) · [Audit receipt](validation-audit.json)

## NFL scoring and rest challenger

One newly registered NFL model projects paired scores from entering-game team scoring, opponent defense, rest and designated home field. Each season’s coefficients and continuous-feature transforms are frozen on previous seasons. A joint residual distribution from previous seasons estimates which side of the common spread or total will win. NFL results enter the team averages with at least a 72-hour lag. The compressed football source through 2025 agrees with the pre-Week 1 2026 snapshot, and the two 2025 historical evaluation dates have separate earlier source witnesses. These decisions are retrospective reconstructions. The negative result remains in the comparison.

| 2026 held-out market | Correct / graded | Matched Kalshi | Direct / fallback |
| --- | ---: | ---: | ---: |
| Winner | 119/190 (62.6%) | 129/190 | 190 / 0 |
| Observed spread | 86/191 (45.0%) | 99/191 | 191 / 0 |
| Proven-best spread | 81/177 (45.8%) | 91/177 | 177 / 0 |
| Observed total | 80/191 (41.9%) | 101/191 | 191 / 0 |
| Proven-best total | 74/174 (42.5%) | 89/174 | 174 / 0 |

The original 7:02 p.m. production return supplied seven 2025 grades on three fixtures. The score model fitted through 2024 scored 2/3 winners against 2/3, 2/2 spreads against 2/2 and 0/2 totals against 1/2 on that evidence. Later native recovery added Dallas–Philadelphia and Buffalo–Denver, bringing coverage to nine grades on five of 285 fixtures. The identical fitted state now scores **4/5 winners against 4/5**, including four direct and one registered market fallback, **2/2 spreads against 2/2**, and **0/2 totals against 1/2**. Dallas–Philadelphia used the direct forecast. Buffalo–Denver used the fallback because the packaged previous-score witness preceded Buffalo’s wild-card game. The 1,408 training fixture inputs were independently compared with the August 15, 2025 preseason snapshot, including kickoff times, team identities and scores. The recovered native evidence supports no two-season 2024/2025 selection. Replacing scores for four held games and all later games left their forecasts and fitted states unchanged. [Season-frozen model results](season-score-validation.csv) · [Clock and holdout tests](season-score-tests.json) · [Fit and source receipts](season-score-receipt.json)

**7:20 p.m. Pacific historical update.** The on-Space acceptance expanded the 2025 sample to 11 distinct native grades across seven fixtures. The transferred NFL recipes and separate NFL scoring/rest challenger each scored 6/7 winners, 2/2 spreads and 0/2 totals, versus Kalshi’s 6/7, 2/2 and 1/2. Four winner forecasts were direct and three used their registered fallback. Earlier samples on this page retain their original denominators. [Latest historical rows](historical-backfill.csv) · [Independent market checks](historical-backfill.json)
