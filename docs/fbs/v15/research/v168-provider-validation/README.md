# 2026 FBS held-game validation on Kalshi markets

The December 7 Pacific census contains 949 FBS-involved fixtures and postseason slots. All 901 finals have winner forecasts. Combining saved native prices with The Odds API’s Kalshi archive gives 874 matched winner controls, 899 spreads and 900 totals. The forecast target of 70% was reached for winners. The best observed spread and total policies on these populations reached 53.7% and 53.1%.

[December 7–14 pregame picks, quote and issue times](../../forward/pregame-20261208T010302Z-kalshi/README.md) · [All 949 fixtures × three markets](coverage-by-fixture.csv) · [Every missing matched game and market](missing-matched-games.csv)

## Correct picks on identical markets

Each entry gives correct/graded. The first model is the previously fixed football forecast. The last two columns identify the best observed challenger and the number of correct calls for the shorter-paying Kalshi side on the same held games and contracts. The set of 2026 results was visible when we identified these leaders. A prospective model promotion requires independent evidence.

| Target and evidence | Fixed model | 2026 leader | Matched leader | Matched Kalshi |
|---|---:|---:|---:|---:|
| Winner, combined observations | 670/901 | 704/901 | 678/874 | 677/874 |
| Spread, combined observations | 447/899 | 483/899 | 483/899 | 460/899 |
| Total, combined observations | 426/900 | 478/900 | 478/900 | 446/900 |
| Winner, subscription observations | 559/765 | 582/765 | 582/765 | 578/765 |
| Spread, subscription observations | 312/630 | 339/630 | 339/630 | 330/630 |
| Total, subscription observations | 364/765 | 412/765 | 412/765 | 383/765 |
| Spread, market-wide best proven at exact T−15 | 330/658 | 354/658 | 354/658 | 331/658 |
| Total, market-wide best proven at exact T−15 | 284/606 | 336/606 | 336/606 | 300/606 |

On the expanded matched winner population the fixed model called 644/874 and Kalshi called 677/874. The two tied overall winner leaders each called 678/874. Some combined spread and total rows have a verified exact-time price with an unresolved rival. Proving the market-wide maximum still requires further exact-time evidence on 243 spreads and 295 totals. The historical subscription snapshots were 24 to 264 seconds before the cutoff. They added zero exact-market certifications.

[All 53,016 policy scorecards, matched disagreements and Wilson intervals](archive-reprice-cards.csv.gz) · [Leader decisions by fixture](archive-reprice-leader-decisions.csv.gz) · [Paired uncertainty by Pacific calendar week](matched-week-intervals.csv) · [Exact-cutoff proof and pick by game](verified-targets-and-picks.csv.gz) · [Fixed 2026 and historical scorecards](verified-validation-headlines.csv) · [Unresolved exact-cutoff rivals](verified-coverage-gaps.csv.gz) · [Full-season bounds on the fixed policies](verified-native-outcome-bounds.json)

## What changed in data recovery

All 901 finals were matched to a subscription event. We checked the five Kalshi markets, including alternate spreads and totals. The historical census reused 355 complete competition snapshots and 387 earlier event requests, added 750 historical event requests at 9,680 subscription credits, and inspected 66,454 alternate and 4,320 featured outcome rows. Alternates supplied a spread for one additional game and totals for five. They also changed the selected line on 71 otherwise covered spreads and 124 totals. The 2,160 selected provider outcomes each agreed with the official game score and exchange settlement. Licensed response bodies remain in the project’s private cache. The public rows carry source hashes and clocks.

The selector ranks a spread or total by the smaller of the two quoted gross payouts, then by the larger payout and the contract identifier. The two sides must refer to the same signed native contract. A displayed 1.00 payout is eligible, and the selection imposes no payout floor or cap. We recovered 47 such prices with unreported size, including 45 winner favorites. We excluded 639 prices with explicitly zero size. Displayed prices of unknown depth qualify for the observed-price series. Verified exact-time executable and full-menu evidence carries a separate label. The subscription winner comparator uses the two identified opposing outright YES contracts. In the combined board the latest qualifying pair is preferred, including saved native evidence. Both legs of a selected pair come from one source snapshot.

The three remaining gaps are Houston Christian at North Texas spread, Samford at UAB spread, and North Dakota State at Sacramento State total. At the cutoff the native catalog shows 16, 20 and 19 open strikes respectively. In 125 successful additional archived event requests, including every five minutes through the final pre-cutoff hour, the subscription returned zero prices for those markets. Saved native evidence also lacked a pair. The additional event checks cost zero credits. The standings include the official game outcome even when an exchange comparator is missing.

[Subscription coverage](provider-coverage.json) · [Raw-response digests and per-game audit](provider-source-audit.json) · [Every signed subscription target and missing row](provider-targets.csv.gz) · [Subscription-only model decisions](provider-decisions.csv.gz) · [Expanded winner history checks](extended-winner/README.md)

## Which historical work was tested

We repriced saved forecasts before evaluating challengers and reused the fitted models. Across two observed populations, 53,016 scorecards cover 42,794,639 policy–game decisions. These counts include multiple policies and evidence populations on the same 901 finals. The archived feature panels, 76 paired feature removals, 110 held-week scoring distributions, calibrations, blends, ensemble votes, 1,485 signed-margin recipes, 60 archived policies, 75 postseason policies, 45 direct votes and 280 cross-sport family comparisons contributed where eligible. Each family reports its direct and fallback counts. The newly priced cohort has 12 frozen score-model policies with 25,920 decisions. The original signed-margin implementation reproduced 2,160,675 decisions on its original inputs. An independent check recounted the 178,718 published game rows behind 222 family leaders and prior selections.

Football inputs and calls require documented pregame clocks. Historical claims lacking a saved feature state, verified clock or a usable football counterpart remain in the project inventory. The owner’s authentic 2024 native validation cohort is still missing. These constraints limit claims of an overall best model. No spread or total policy in the published populations demonstrated 70% held accuracy.

The newly transferred NBA rule selected one candidate per market from 2025 outcomes before the first 2026 held week. On the combined observations it produced winner 690/901 (664 model and 677 Kalshi on 874 matched), spread 448/899 versus 460/899, and total 426/900 versus 446/900. Each trailed its matched Kalshi control. The 2026 historical leaders remain useful research comparisons. We retained the existing forward model. 

[Earlier-season registration](earlier-selection-registration.json) · [Exact selected policies and 2025 denominators](archive-earlier-single-choice.json) · [Transfer result](receiving-transfer.json) · [Archive registration](archive-registration.json) · [Repricing code](archive168.py) · [Verification counts](verification.json) · [Historic methods inventory](../../current/historical-methods-inventory.md) · [Independent cross-sport audit](../v166-validation/README.md)

The verified V167 production return remains the recovery anchor. This research edition retains V156–V158 ancestry and publishes bounded preparation and validation separately from the next user-launched production run.
