# FBS V170 validation and season coverage

The December 7 Pacific schedule includes 901 finals, 41 named future games and seven postseason positions waiting for opponents. The census covers FBS–FCS games, conference finals, bowls and the CFP. The archive scores below use completed 2026 validation games. The leading policy in each row was identified after the 2026 results were available.

| Population | Best observed football model | Correct / graded | Wrong | Accuracy (95% Wilson interval) | Matched model | Matched Kalshi | Missing for this comparison out of 901 | Additional correct for 70% on graded |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Winner, all finals | Native calibration / ridge 2020 half-book margin (tie) | 704/901 | 197 | 78.1% (75.3–80.7%) | 678/874 | 677/874 | 27 | 0 |
| Spread, observed | Frozen joint-margin model 21be93b59987 | 483/899 | 416 | 53.7% (50.5–57.0%) | 483/899 | 460/899 | 2 | 147 |
| Total, observed | Earlier-season opponent pool, ridge 2016 | 478/900 | 422 | 53.1% (49.8–56.4%) | 478/900 | 446/900 | 1 | 152 |
| Spread, certified exact T−15 | Frozen joint-margin model a57b871ec2a9 | 354/658 | 304 | 53.8% (50.0–57.6%) | 354/658 | 331/658 | 243 | 107 |
| Total, certified exact T−15 | Earlier-season disagreement, pooled opponents, ridge 2016 | 336/606 | 270 | 55.4% (51.5–59.4%) | 336/606 | 300/606 | 295 | 89 |

The first three rows use the latest eligible price evidence at or before kickoff minus 15 minutes. The observed spread and total pools combine previously saved direct native prices and observed Kalshi prices from The Odds API. A timely paired price has to be visible on one signed binary contract. On each menu we maximize the smaller gross payout across the two sides, break ties on the other payout, then the native ticker. There is no floor or cap. The last two rows additionally prove the selected strike beats every rival on the native menu at the exact cutoff. The price proof applies to the contract. The leading 2026 policies still need independently issued results to establish predictive superiority.

The fixed football series scored 670/901 winners, 447/899 observed spreads and 426/900 observed totals. On matched winners, fixed football scored 644/874 against Kalshi’s 677/874. The prior-season archive choice scored 690/901 winners, 448/899 spreads and 426/900 totals. Its winner comparison was 664/874 against 677/874. Complete 2024 native coverage is missing, which leaves the two-season canonical ranking provisional. Both the true pregame issue times and retrospective grading records retain their original labels.

[All 949 fixtures and their markets](../v168-provider-validation/coverage-by-fixture.csv) · [Every missing observed comparison](../v168-provider-validation/missing-matched-games.csv) · [Per-fixture market-wide exact proof](../v169-validation/exact-market-gaps.csv.gz) · [Historical scorecard archive](../v168-provider-validation/README.md) · [Weekly picks with quote and issue times](../../forward/week.md)

## What changed this execution

The V169 production manifest ends in `dfd52ee6`. Its GitHub headline used a narrower native-only sample of 780 matched winners, 897 spreads and 892 totals. The combined record covers 874 matched winners, 899 spreads and 900 totals. All 901 finals have an outright model decision. The earlier native-only series remains available under its own evidence class.

We reused 53,016 historical scorecards and repriced the frozen score laws before new comparisons. The 99-entry registry review added ten NFL and NCAA receiving rules. The new 2025 and 2026 study evaluated 103,700 held decisions and 160 scorecards. On 2026 observed spreads, an earlier-week disagreement rule called 469/899 against Kalshi’s 460/899. On observed totals, a rule that selected 160 comparable past forecast errors called 466/900 against 446/900. On the certified exact contracts the highest scores among these new rules were 333/658 spreads and 294/606 totals. A separately registered NFL postseason test added 13 policies and 134,810 held calls. Its best certified spread and total counts were 336/658 and 312/606 against 331/658 and 300/606 for Kalshi. In total the two new studies cover 238,510 held calls and 368 scorecards on 2025 and 2026. The earlier archive still leads both line markets. The prior registered FBS feature selection, calibration, blend, ablation, ensemble and portfolio evidence is linked below, including the policy chosen on 2025 outcomes that reached 440/900 totals.

[NFL postseason study and every held decision](../v170-receiving-validation/prior-playoff/README.md) · [Current receiving study, registrations, and per-game comparisons](../v170-receiving-validation/README.md) · [Dated play and roster features](../v169-validation/README.md) · [Independent NFL method comparisons](../v169-validation/nfl-representatives/README.md) · [Earlier registry audit](../v169-validation/ledger-93-crosswalk/README.md)

We recomputed 1,419 possible price grids. Seventy-five rival contracts lost a possible Kalshi side once we required a rival's price to beat the incumbent. This established eight additional market grades. The model’s exact full-season spread and total accuracies still have ranges because the best contract is unproven in 243 and 295 games respectively. Searching the subscription's event-specific regular and alternate lines at every five-minute request time through the preceding six hours, with earlier checkpoints to seven days, supplied no new pairs for the 27 missing winner controls or the three missing line markets.

[Per-contract price proof, joint accuracy bounds and all three line gaps](cutoff-price-proof/README.md) · [Each missing winner and its subscription requests](../v170-winner-subscription/README.md)
