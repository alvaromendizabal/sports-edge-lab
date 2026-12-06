# NFL • 2026 Kalshi season-to-date results

The highest retrospective winner policy reached **126/179 (70.39%)**. The strongest spread policy picked **82/135 (60.74%)**. Totals reached **99/157 (63.06%)** using an inverted-model diagnostic. The strongest totals policies using the original model direction picked **85/157 (54.14%)**. The thresholds and blends were selected after evaluating the 2026 season. Forward accuracy remains unmeasured for these choices.

[Game-by-game picks, settlements, market controls and coverage across all 272 listed fixtures](all-fixtures.csv) · [Policy categories, fallback counts, matched controls and uncertainty](policy-comparisons.csv)

| Market | Correct / graded | Wrong | 95% Wilson range | Shorter-payout control | Policy alone correct | Control alone correct | Further correct needed for 70% on same games |
|---|---:|---:|---:|---:|---:|---:|---:|
| Winner, hybrid | 126/179 | 53 | 63.3–76.6% | 122/179 (68.16%) | 9 | 5 | 0 |
| Spread, hybrid | 82/135 | 53 | 52.3–68.6% | 67/135 (49.63%) | 42 | 27 | 13 |
| Total, original-direction hybrid | 85/157 | 72 | 46.3–61.7% | 78/157 (49.68%) | 43 | 36 | 25 |
| Total, inverted diagnostic | 99/157 | 58 | 55.3–70.2% | 78/157 (49.68%) | 50 | 29 | 11 |

The winner hybrid supplied 129 direct picks, including one game that ended in a tie. It got 89 of 128 direct graded picks right. Its registered market fallback went 37/51. Both other market leaders supplied direct picks for every eligible game. The intervals describe the observed graded games and do not account for choosing the leaders from 1,760 comparisons.

## Season coverage

R11's saved results cover the schedule snapshot available to its grading stage. It retained 272 regular-season fixtures across 18 weeks. Its schedule source was observed at 11:06 a.m. Pacific on December 6, 2026. In that snapshot, 180 games were marked completed, seven in progress, and 85 scheduled. The snapshot contains no postseason fixture. Sunday finals after the schedule observation require a later reconciliation. Full-season accuracy including the remaining games is pending.

| Market | Verified targets on 180 completed games | Graded | Complete menu, no qualifying line | Selection unresolved |
|---|---:|---:|---:|---:|
| Winner | 180 (100%) | 179 | 0 | 0 |
| Spread | 135 (75.0%) | 135 | 33 | 12 |
| Total | 157 (87.2%) | 157 | 7 | 16 |

NY Giants–Washington in Week 5 ended in a tie and its native winner contract settled at $0.50. It remains visible and ungraded for the named-team winner goal. Spread and total accuracy grade native binary settlements. Each game with an incomplete menu or a missing quote that could change selection stays unresolved. Ineligible and unresolved games remain visible with their reasons in the full fixture file. The no-pick entries do not count as model misses.

## Saved-model results before the R11 policy search

On the common eligible populations, the original complete sport-only decisions scored 114/179 for winners, 81/135 for spreads, and 70/157 for totals. The earlier winner hybrid scored 118/179 including the market fallback. The original market controls scored 122/179, 67/135, and 78/157 respectively.

R11 reused 4,760 saved inferences. It completed 640 winner, 800 spread, and 320 total decision-policy comparisons with zero new fits. Its registered choices varied model weight, decision threshold, and polarity. The earlier exact-target registry contained 16 winner, 20 spread, and eight totals trials. Two predecessor programs recorded 96 and 3,338 trials on their original questions. The saved sport-only policies with tuned thresholds reached 121/179 for winners, 81/135 for spreads, and 85/157 for totals. No trained sport-plus-market entry supplied direct predictions in the R11 category ranking. Missing model inputs and registered fallbacks remain visible in the downloadable tables.

The selected spread rule blended the fitted margin model with the market in a 3:1 ratio and used a 0.50 decision threshold. The winner rule used equal weights and a 0.40 threshold. For totals the inverted diagnostic used a 0.45 threshold on the complement of the model's over probability. Its performance warrants an orientation and calibration check on previously unseen games. A standalone sport-only policy with its original direction and a 0.40 threshold tied the original-direction hybrid at 85/157.

Historical policy ranking is provisional. The return lacks matched exact-target 2024 and 2025 validation predictions, so the requested equal-weight annual ranking and alternative year-weight sensitivities are unavailable. The game-by-game replay uses the research issue time of the retrospective comparison. The saved target-side rows report no original live issues. The prior postgame Kansas City–Rams extension and 11 winner feature-clock warnings remain historical exposure records. The R11 winners on hindsight comparisons have no prospective scoring record here.

## One reconstructed native spread

San Francisco at the Los Angeles Rams was scheduled for September 10 at 5:35 p.m. Pacific. The native one-minute bar ending at exactly **5:20 p.m. Pacific (00:20:00 UTC September 11)** closed at a YES ask of **$0.52** and YES bid of **$0.51**. The exchange binary complement gives the NO buy ask of **$0.49**. Of 25 menu candidates, one qualified. YES represented **Rams −3.5**, paying **25/13 (1.923077×)**. NO represented **49ers +3.5**, paying **100/49 (2.040816×)**. Its ranking tuple was **(1/13, 75/637, KXNFLSPREAD-26SEP10SFLAR-LAR4)**. The market control selected YES. San Francisco won **27–7**, and the contract settled **NO** at 03:37:33 UTC September 11. [Native quote evidence](https://external-api.kalshi.com/trade-api/v2/historical/markets/KXNFLSPREAD-26SEP10SFLAR-LAR4/candlesticks?end_ts=1789086000&period_interval=1&start_ts=1789085940)

The independent report check re-read all 135 selected spread and 157 selected total native quote objects, checked their byte hashes, matched each selected ticker and bar end to the cutoff, and checked both purchase asks, the payout floor and exact ranking against the retained eligible candidates. It also reconstructed all three retrospective leaders’ picks and matched their correct, wrong and model-only/control-only counts. Winner target ID is `V14_T15_WINNER_ALL_VERIFIED_R1`, spread is `V14_T15_MIN186_UNCAPPED_R1`, and total is `V14_T15_TOTAL_MIN186_UNCAPPED_R1`. Winner markets carry no payout minimum. Spreads and totals require 1.86× or more on both sides at T−900 seconds with no upper limit. All market controls select the shorter gross buy-ask payout, with an exact tie selecting native NO. App-displayed payouts and fee-adjusted trading returns are unavailable in this comparison.
