<!-- FBS_V15_VALIDATION -->
## FBS football · 2026 season validation

[Launch V178](owner-runs/v178-qualified/README.md) · [All-season winner comparison and model audit](research/2026-12-08-complete-season-v178/README.md) · [Every signed model leader](research/2026-12-08-observed-before-cutoff/registered-bounds/README.md) · [Latest pregame picks](forward/week.md)

[Previous V177 qualification](owner-runs/v177-qualified/README.md) · [2026 model leaders and signed game grades](research/2026-12-08-observed-before-cutoff/registered-bounds/README.md) · [Current pregame picks](forward/week.md) · [Historical feature, calibration and cross-sport model audit](research/2026-12-08-observed-before-cutoff/historical-settings/README.md)

[Latest verified owner export](owner-runs/README.md) · [Rolling pregame board](forward/week.md)

The December 8 schedule reconciliation found 901 completed games, 41 scheduled games with named teams and seven open playoff slots. [Official fixture reconciliation](forward/v177/editions/6ccc31e71d85c29fa934935df080913171e49a47345c64242ceeb5184a7fa7eb/calendar.md)

<!-- FBS_ACTIVE_COMPARISON -->
**Latest two-sided prices at or before T−15**

| Market | Fixed on matched | Highest observed on matched | Kalshi on matched | Missing finals | Extra correct for 70% (highest) |
|---|---:|---:|---:|---:|---:|
| Winner | 659/890 | 695/890 | 692/890 | 11 | 0 |
| Spread | 448/901 | 488/901 | 460/901 | 0 | 143 |
| Total | 427/901 | 480/901 | 447/901 | 0 | 151 |

Twelve registered winner settings tied at 695/890. Seven archive-confirmation settings, four confidence settings and the forecast-only preseason stack produced five distinct sets of picks. The stack was calibrated on 2025 FBS outcomes. All 65 previously unresolved comparisons that could have tied or exceeded a leader have been graded.

The highest observed policies were ranked on 2026 outcomes. Independent validation has yet to establish a best model.

On all 901 finals, native calibration and `ridge2020/half_book_margin/192` each scored **704/901** on their archived team picks. Kalshi scored **703/901** using the same last-positive-volume-trade rule in every game. The 11 games without opposing winner asks are included in this directional comparison. [All-season validation, source rule and matched disagreements](research/2026-12-08-complete-season-v178/README.md)

[All 14 leading settings and the completed comparison](research/2026-12-08-observed-before-cutoff/registered-bounds/README.md) · [All 12,482 signed leader picks and grades](research/2026-12-08-observed-before-cutoff/registered-bounds/all-leading-game-decisions.csv.gz) · [Every official fixture and active market status](current/season-active.csv) · [Validation and missing games](research/2026-12-08-observed-before-cutoff/README.md)

**V173 locked decisions and exact-price proof**

The following table preserves the contracts in the December 8 production checkpoint.
<!-- /FBS_ACTIVE_COMPARISON -->

| Market | Price evidence | Fixed model | Highest observed | Overall leader on matched | Highest matched-only | Kalshi on matched |
|---|---|---:|---:|---:|---:|---:|
| Winner | V173 locked observed | 670/901 | 704/901 | 678/874 | 680/874 | 677/874 |
| Spread | V173 locked observed | 447/899 | 488/899 | 488/899 | 488/899 | 460/899 |
| Total | V173 locked observed | 426/900 | 479/900 | 479/900 | 479/900 | 446/900 |
| Spread | Market-wide best proven at exact T−15 | 330/658 | 359/658 | 359/658 | 359/658 | 331/658 |
| Total | Market-wide best proven at exact T−15 | 284/606 | 336/606 | 336/606 | 336/606 | 300/606 |

Models are ranked retrospectively on 2026 validation. A unique model champion requires independent confirmation. Exact line certification requires proof across every eligible native contract.

At exact T−15, 816/901 winner contracts had a verified two-sided price. The fixed model had 587 correct, the high among 8,079 V166 cards was 621, and Kalshi had 620 on those same games. [All 85 missing winner controls](current/v173-exact-winner-missing.csv).

The registered NFL winner transfers reached 623/816 on both native team contracts at exact T−15. The method selected before the season scored 616/816, the weekly selection scored 618/816, and Kalshi scored 620/816.

[NCAA methods graded on FBS contracts](current/v173-ncaa-scorecards.csv).

**Picks · 2026-12-08 through 2026-12-15, Pacific**

No FBS-involved game is scheduled for 2026-12-08.

| Game | T−15 Pacific | Winner | Spread | Total | Issue |
|---|---|---|---|---|---|
| Navy vs Army | Dec 12, 11:45 AM PST | Navy 50.9% · quoted Dec 08 10:42:00 PST, issued Dec 08 10:44:58 PST | Army +1.5 51.2% · quoted Dec 08 10:42:00 PST, issued Dec 08 10:44:58 PST | Over 37.5 81.9% · quoted Dec 08 10:42:00 PST, issued Dec 08 10:44:58 PST | The Odds API / Kalshi |
| Kennesaw State vs Tulsa | Dec 15, 02:15 PM PST | Kennesaw State 53.7% · last known · quoted Dec 08 09:33:15 PST, issued Dec 08 09:33:51 PST | No reported two-sided price | No reported two-sided price | The Odds API / Kalshi |
| Buffalo vs North Texas | Dec 15, 05:45 PM PST | Buffalo 53.7% · quoted Dec 08 10:42:00 PST, issued Dec 08 10:44:58 PST | No reported two-sided price | No reported two-sided price | The Odds API / Kalshi |

**Six registered V160 challenger methods** · Best of six registered challengers on held-out games. The choice among the six uses 2026 validation outcomes.

- Spread · 328/658 (49.8%). Matched model 328/658, Kalshi 331/658.
- Total · 302/606 (49.8%). Matched model 302/606, Kalshi 300/606.

[Production feature-removal comparisons](current/held-week-ablations.json) · 76 of 76 completed on held weeks. The last recorded comparison computed 0 and reused 76.

[Held-week tests, uncertainty and transfer results](research/v160/README.md) · [Live dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [Latest verified owner export](owner-runs/README.md) · [Season scorecards](current/README.md) · [Every fixture](current/season-active.csv) · [Forward issues](forward/week.csv) · [Proof and coverage gaps](current/coverage-gaps.csv.gz)

[Current subscription prices, latest issue times and all remaining fixtures](forward/20261208T174425Z/README.md)

[10:42 a.m. market check, all 49 event listings and original issue clocks](forward/v177/editions/6ccc31e71d85c29fa934935df080913171e49a47345c64242ceeb5184a7fa7eb/README.md)
<!-- /FBS_V15_VALIDATION -->

[December 8 matched validation and cross-sport replay](research/2026-12-08-phase-validation/README.md) · [Earlier 7:45 a.m. picks and source times](research/2026-12-08-phase-validation/picks.md)

## FBS V173 qualified owner and December 7 picks

V173 restored the verified V172 production return and completed 33/33 qualification substages on the FBS Space. The new studies replayed saved football forecasts and registered NFL and NCAA methods. On verified exact T−15 price pairs, the highest observed models scored 623/816 winners, 359/658 spreads and 336/606 totals. Kalshi scored 620/816, 331/658 and 300/606 on the identical contracts. The spread rule chosen on 2025 results scored 475/899 on the broader observed panel against Kalshi’s 460/899. Its exact-price result was 338/658 against 331/658.

The eight-day board was checked at 10:48 p.m. Pacific on December 7. Navy at Army is the only fixture through December 14. The latest subscription picks are Navy, Army +1.5 and Over 36.5. The season census includes 901 finals, 41 named upcoming games and seven playoff slots awaiting participants.

[Launch V173 and see all 33 progress steps](research/v173-launch/README.md) · [Validated accuracy, matched comparisons and every missing game](research/v173-validation/README.md) · [Latest picks and issue times](forward/week.md) · [All 41 named-game projections](research/v173-upcoming-sources/game-projections.csv) · [Kalshi subscription search and native price proof](research/v173-quote-and-contract-proof/README.md)

## FBS V172 qualified handoff and December 7 picks

The V172 package passed all 28 qualification substages using V171’s verified production return. Across 901 completed games, the highest observed matched models scored 680/874 winners, 485/899 spreads and 478/900 totals. Kalshi scored 677/874, 460/899 and 446/900 on the same contracts. The football winner model with the highest overall accuracy scored 704/901. The December 7–14 board includes the original quote and issue times for Navy at Army.

[Launch V172](research/v172-validation/launch.md) · [Validation, every fixture and all coverage gaps](research/v172-validation/README.md) · [Whole-season 70% proof](research/v172-coverage/bounds/README.md) · [Current picks](forward/week.md)

## FBS V171 qualification and December 7 validation

The best observed 2026 results were 704/901 winners, 484/899 spreads and 478/900 totals. On contracts with a proven strongest payout at exact T−15, the leaders scored 355/658 spreads and 336/606 totals. The best complete matched winner policy scored 680/874 against Kalshi’s 677/874.

[Launch V171](research/v171-validation/launch.md) · [Matched scorecards and every missing game](research/v171-validation/README.md) · [December 7–14 picks and issue times](forward/week.md)

## December 7 FBS validation and pregame picks

[Launch the qualified V170 owner](research/v170-validation/launch.md) · [V170 validation on the combined and certified exact-price populations](research/v170-validation/README.md) · [Current eight-day picks and verified quote times](forward/week.md)

The season board covers all 949 fixtures and postseason slots. On the best observed contract, the highest held-game model results are 704/901 winners, 483/899 spreads and 478/900 totals. On identical matched games those models called 678/874 winners, 483/899 spreads and 478/900 totals. Kalshi called 677/874, 460/899 and 446/900 respectively. The qualified exact-time subsets comprise 658 spreads and 606 totals.

The V169 study added 252 scorecards from dated football plays and rosters and earlier-settled cross-sport comparisons. The feature rule selected on 2025 results raised the fixed model’s total from 426/900 to 440/900. The new proof narrows the fixed model's highest possible exact-target season score to 495/901 spreads and 487/901 totals.

[V169 validation and proof](research/v169-validation/README.md) · [Every missing matched game](research/v168-provider-validation/missing-matched-games.csv) · [December 7–14 picks with both quote and issue times](forward/pregame-20261208T020905Z-kalshi/README.md) · [NFL transfer on identical FBS contracts](research/v169-validation/nfl-representatives/README.md) · [FBS tests of the remaining entries in the 93-record registry](research/v169-validation/ledger-93-crosswalk/README.md) · [Guarded V169 launch and qualification](research/v169-validation/launch.md) · [Production run receipts](owner-runs/README.md)

## V168 validation on The Odds API’s Kalshi prices

The December 7 research edition includes 901 completed games, 41 named upcoming games and seven postseason slots awaiting opponents. Combining the subscription observations with saved native prices yielded 874 matched winners, 899 spreads and 900 totals. The proven market-wide exact-T−15 populations remain 658 spreads and 606 totals. V168 finished all 21 production substages on December 7 at 5:44 p.m. Pacific.

[Compare fixed, best-observed and proven-target scorecards](research/v168-provider-validation/README.md) · [Every missing matched game](research/v168-provider-validation/missing-matched-games.csv) · [Historical methods and cross-sport tests](research/v168-provider-validation/historical-methods.md) · [December 7–14 picks and issue times](forward/pregame-20261208T010302Z-kalshi/README.md) · [Executable verification and 21-substage progress](research/v168-provider-validation/qualification.json)



[Latest verified production receipt](execution-latest.md) · [All 110 score-distribution comparisons](research/v163-production/README.md) · [76 feature-removal comparisons and source audit](research/v162-production/README.md) · [Rolling pregame picks with issue clocks](forward/week.md)

# FBS 2026–27 · winner, spread and total

[Season validation and matched Kalshi controls](current/README.md) · [Every fixture](current/season-active.csv) · [Live picks for today and the next seven days](forward/week.md) · [Army–Navy picks and native receipts](forward/401862844/preview/README.md)

The 2026 season follows 949 FBS-involved fixtures and postseason slots through January 2027. The December 7 Pacific schedule has 901 finals and 48 upcoming games or slots. The exchange audit ranks T−15 contracts by their lower-paying side first, then the other side, then the native ticker. Both asks must be authentic. All prices are eligible.

The fixed model, weekly earlier-settled selection, highest observed 2026 validation results, and Kalshi’s higher-ask control are reported separately. The 2026 results are retrospective unless a particular contract-specific issue has a verified earlier timestamp. Each spread and total comparison has two populations. The certified population has a proven market-wide best pair. The observed population has at least one authentic paired contract and retains incomplete-menu games.

[Two-sided target and acceptance rules](../../../protocols/v15/fbs/owner.md) · [Validation and training-fold lineage](research/validation-receipt.json) · [2024 listing proof](research/2024-first-listing.json) · [Texas Tech–Utah three-market proof](current/texas-tech-utah.json) · [Previous V14 records](../v14/README.md)

[Five selected strikes repriced](research/changed-certified-strikes.csv) · [Paired football feature tests](research/paired-features.csv) · [Prospective totals challenger](research/forward-total-freeze.json) · [Independent grade audit](research/independent-validation.json)

[December 7 matched scorecards, settlement audit and fixture IDs](research/2026-12-07-owner-audit/README.md)

[December 7 two-point transfer test and matched controls](research/two-point-gate-20261207/README.md)

[Neighboring Kalshi strikes on the same held-out FBS fixtures](research/native-neighbors-20261207/README.md)

[December 14–20 bowl and CFP projections and decision deadlines](forward/2026-12-14-to-20/README.md)

[December 7 weekly policy test, settled-game timing checks, and matched validation](research/weekly-switch-20261207/README.md)

[Fresh native quote checks on 24 unresolved rivals](research/2026-12-07-rival-batch/README.md) · [Latest bowl and CFP picks for December 14–20](forward/2026-12-14-to-20/README.md)

[December 7 historical spread-policy, ensemble and prior-strength validation](research/v164-archive-audit/README.md)

[Immutable production editions and their public file digests](owner-runs/README.md)

[V164 cold and resumed qualification, weekly model validation and guarded owner launch](research/v164-qualification/README.md)

[V166 historical family validation, per-game choices and expanded winner control](research/v166-validation/README.md)

[V166 qualified package, guarded launch and verified stage counts](research/v166-qualification/README.md)

[December 7 pregame source refresh at 23:51:29 UTC](forward/pregame-20261207T235129Z-04646dec/README.md)

[All 41 named games with DraftKings-line picks at 23:54:39 UTC](forward/pregame-20261207T235439Z-draftkings/README.md)

[2026 historical validation on The Odds API and native Kalshi](research/v167-validation/README.md)

[V167 guarded qualification and launch](research/v167-qualification/README.md) · [79-entry historical methods audit](research/v167-validation/final-audit/README.md) · [Fresh native-source reconciliation](research/v167-validation/final-audit/native-source-reconciliation.md)

[All 41 named fixtures with native and DraftKings picks, quoted and issued December 7 at 4:02 p.m. Pacific](forward/pregame-20261208T000239Z/README.md)

[December 7 subscription edition at 5:03 p.m. Pacific](forward/pregame-20261208T010302Z-kalshi/README.md)

[All remaining fixtures, including seven open CFP slots, checked 8:34 a.m. Pacific](forward/20261208T163400Z/README.md)

[Original FBS component decisions, NBA weekly selection and every unmatched game](research/2026-12-08-original-archive/README.md)

[All 49 subscription listings and conditional CFP matchups](forward/20261208T164216Z/README.md) · [Historical register and 2026 validation](research/2026-12-08-original-archive/README.md)
