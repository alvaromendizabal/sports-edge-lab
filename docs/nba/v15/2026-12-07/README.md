# NBA validation and picks · December 7, 2026

[Launch the newest verified NBA owner in SageMaker](../launch.md) · [Qualification results](qualified-4e4087fc8147.md)

**340 completed games · December 7–14 Pacific**

[Latest winner, spread and total picks](upcoming.md) · [All 45 games and 135 market slots, with missing inputs](full-eight-day-slate.csv) · [Current production scorecard](owner-scorecard.md) · [Most recent verified return and season ledger](../owner-runs/README.md)

[Every completed fixture and its quote coverage](validation-0417/completed-fixtures.csv) · [Matched historical choices and same-season leaders](validation-0417/matched-scorecard.csv) · [Historical methods and feature inputs](validation-0417/market-receivers.md)

The replacement owner passed cold and warm 340-game runs and a seven-game interrupted restart, with 30 steps and 288 verified files per return. [New release and test receipts](qualified-4e4087fc8147.md) · [Matched exact validation](release-147/matched-scorecard.csv) · [Coverage of all 147 registered findings](transfer-147/register-001-147.csv)

## December 7 evening update

The 10:23 p.m. Pacific edition on December 7 included 340 finals and 45 fixtures across December 7–14. Its 135 market slots comprise six fresh selections, 18 earlier selections, 12 original pregame selections for completed games and 99 specific missing inputs. [Newest published board](../owner-runs/current-board.md) · [10:23 p.m. picks, quote clocks and coverage](pregame-history/0623z-odds-api/README.md)

All 340 finals had observed subscription spread and total prices. The latest subscription snapshot was 263 or 264 seconds before the cutoff. Archived exact T−15 prices supported a matched comparison on 338 games. Across the 66,328 listed native contracts, 16,409 had an exact two-sided purchase price, 49,605 had a bound alone, and 314 lacked an exact pair and a bound. An independent reranking from the two prices reproduced all 680 subscription spread and total choices and all 676 exact best-observed choices. [Every completed fixture](validation-0417/completed-fixtures.csv) · [Every subscription game-market and clock](validation-0417/subscription-coverage.csv) · [Individual missing native prices](validation-0417/missing-native-quotes.csv.gz)

The weekly archived-model and calibration study assessed 117 scorecards using 35,828 held decisions and no new base-model fits. Its prespecified market-offset winner scored 228/338 against 225/338 for Kalshi. Its observed spread scored 182/338 against 184/338, and its observed total scored 189/338 against 193/338. [Registered procedures, controls and weekly verification](weekly-experts-0530/README.md)

The FBS prior-season calibration added 907 scorecards across its historical validation and 2026–27 evaluation. On market-wide proven spreads, its highest 2026–27 setting scored **155/259** against Kalshi’s 148/259. Its highest earlier-snapshot spread setting scored **196/340** against 183/340. The setting selected from 1,071 observed spreads in 2025–26 scored 130/259 and 165/340 on those same two current populations. [All nine comparisons and the earlier-season selections](weekly-experts-0530/fbs-132-results.md)

## Archived 04:26 UTC pregame issue

The [04:26 UTC edition](pregame-history/0426z-odds-api/README.md) covers 45 games and 135 market slots. Its six new selections were quoted at 04:25:58 UTC, issued at 04:26:07 UTC and published on GitHub at 04:28:28 UTC. [Publication receipt](pregame-history/0426z-odds-api/public-main.json)

## Earlier 337-game edition

[1,685 exact target outcomes across all 337 finals](validation-0246/exact-target-outcomes.csv)

[Latest pregame board](../owner-runs/current-board.md) · [December 7–14 picks, clocks and missing inputs](full-eight-day-slate.csv) · [337-game validation, Miami settlement and registered receiving tests](validation-0246/README.md)

The [7:18 p.m. Pacific board](pregame-history/0318z-odds-api/README.md) records six new selections. Quotes were observed at 03:18:04 UTC, model sides were issued at 03:18:17 UTC, and the picks reached the main branch at 03:20:24 UTC. [Publication receipt](pregame-history/0318z-odds-api/public-main.json)

The archived [6:53 p.m. Pacific edition](pregame-history/0253z-odds-api/README.md) recorded 6 new picks, 18 previously priced winners, 12 frozen pre-tip originals and 99 missing selections. The [5:03 p.m. edition](pregame-history/0103z-odds-api/source.json) remains available.

[Current 337-final matched scorecard](validation-0246/matched-scorecard.md) · [All 337 completed games](validation-0246/completed-fixture-coverage.csv) · [Qualified owner release and launch command](qualified-ab55b1d0977d.md)

## Earlier 336-game validation at exact T−15

Across 336 completed 2026–27 games, two additional economically equivalent series brought the native menu to **65,668 strikes**. Historical sources verified **16,259** paired purchase asks at exactly 15 minutes before scheduled tip. All 336 games have a matched winner, spread and total. The smaller gross payout was maximized across both sides, with no floor or cap. The spread was proven best in 258 fixtures and the total in 126. Comparisons selected after inspecting the season are retrospective.

| Target | Best tested | Matched Kalshi | Direct / fallback | Model-only / market-only | Correct still needed for 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 230/336 (68.5%) | 223/336 | 110 / 226 | 17 / 10 | 6 |
| Spread · proven best | 153/258 (59.3%) | 147/258 | 258 / 0 | 60 / 54 | 28 |
| Spread · best observed | 195/336 (58.0%) | 182/336 | 336 / 0 | 82 / 69 | 41 |
| Total · proven best | 74/126 (58.7%) | 72/126 | 126 / 0 | 30 / 28 | 15 |
| Total · best observed | 200/336 (59.5%) | 192/336 | 110 / 226 | 28 / 20 | 36 |

Five best-observed total contracts changed when the alternate series entered the menu. The best-observed spread contract stayed the same in every fixture. Exact paired quotes covered 672/672 winner contracts, 6,904/11,760 spread contracts and 8,683/53,236 totals. Missing or bounded quotes still leave 164 spread rivals and 11,905 total rivals capable of changing first place. The base model scored 220/336 on winners, 145/258 and 180/336 on proven and observed spreads, and 70/126 and 180/336 on proven and observed totals. The held decisions provide no new independently issued grades.

[Complete regraded studies and registered donor results](expanded-studies/README.md) · [Every official game](all-games.md) · [All 65,668 strikes and payout ranks](exact-cutoff-strikes.csv.gz) · [1,680 selected or unresolved target rows](expanded-exact-cutoff-contracts.csv.gz) · [Matched winners, spreads and totals](expanded-matched-scorecard.csv) · [Season coverage](season-market-coverage.csv) · [Independent payout and settlement replay](exact-cutoff-rank-audit.json) · [Studio vs. independent source comparison](expanded-studio-reconciliation.json)

## Native market coverage and picks

The 00:31:06 UTC edition observed 1,676 listed contracts over the collection pass. At completion, **1,348/1,348** listed strikes still belonged to games with a future scheduled tip. Those books contained **950** positive-size purchase pairs and **30,538** positive price levels. The other 328 strikes belonged to Charlotte–Toronto, whose scheduled tip passed during collection. All 30 selected current purchase offers and their quantities were independently reconstructed from native bids and authenticated contract terms. Every remaining team with a prepared point forecast and no spread or total quote has a conditional line and forecast clock.

The 23:50 issue remains available, including Miami’s partial-clock Under 240.5, which ranked first among 25 paired markets on 121 of 291 strikes observed together. The full eight-day file separates started-game originals from current pregame issues. [All current strikes and gross payouts](pregame-all-strikes.csv) · [Missing inputs by fixture and market](pregame-market-discovery.csv) · [Current independent replay](pregame-replay-check.json) · [Native capture counts](pregame-discovery-summary.json) · [All earlier editions](pregame-history/README.md)

The native rule text identifies two additional comparable full-game products. The total-points-range series contains 45,064 single-threshold contracts. The winning-margin series contains 684 terminal spread thresholds and 2,052 bounded intervals with a different payoff. Native menu scope affects both historical T−15 selection and which fixture qualifies for proof. The earlier 257 spread and 248 total certified populations below cover the primary spread and total series. [Threshold census and original native page fingerprints](alias-market-qualification.json)

A separate Odds API check read all 1,102 requested responses for 336 finals and 45 upcoming fixtures. Alternate spread and total quotes identified Kalshi contracts in all 336 finals. Across 211 distinct cutoff times, zero provider snapshots landed on exact T−15 and zero alternate-outcome updates matched the target clock. The nearby snapshots identified 390 of the earlier primary-series rivals on each side of the cutoff. Six upcoming fixtures had alternate offers. [All 2,868 fixture-market clock checks](odds-api-20261207.csv.gz) · [Source coverage and independent readback](odds-api-20261207.json)

## Earlier primary-series results

The completed expanded menu used **2,460/2,460 authenticated native source responses**. The source ZIP has SHA-256 `1c87a6f7ebcaae7359869887a5a53415d56b24e33948f32a4500c47e6e2b0b5f`. [Qualified release and verified command](#owner-release-and-progress)

The 23:22 UTC production scorecard certified spreads on 257 fixtures and totals on 248 within the original three native series (winner, spread and total). A second full-game total series and terminal winning-margin spreads add 44,164 comparable listings. The expanded exact-T−15 audit covers 65,668 strikes across 336 completed games. The following primary-series percentages retain their original denominators.

A post-run FBS score-transport study verified 34,621 matched calls under seven rules, with 201 earlier-week freezes and 102 scorecards in the original venue-series population. The new highest primary-series certified spread score was **152/257**, against Kalshi’s 146. The new observed spread score was **193/336**, against 182. Its inclusion leaves the earlier observed 195/336 unchanged. [Receiving study](fbs-points.md) · [Validation tables](fbs-points-validation.csv) · [Independent direct-replay proof](fbs-points-source-parity.json)

### 2:41 p.m. production and subsequent primary-series comparison

The **2:41 p.m. Pacific owner run** reproduced these comparisons across all 336 finals and all 128 registered research tasks. The production spread maxima were 191/336 observed and 148/257 proven. The post-run NFL receiving replay below improved both. The owner verified 134/134 return files and 26/26 public files, reused 178 weekly fits and all 5,808 historical model ledgers. It completed all 23 substages in 62.780 seconds. The original issue history contains 4,539 archived version-market rows across 17 prior publications. No latest-pregame issue has yet earned a matched settlement grade. [Current eight-day picks and logs](../owner-runs/current-board.md) · [Actual 2:41 p.m. production return](production-return.json) · [Immutable run and public artifacts](../owner-runs/20261207T224131.344366Z-85094f/README.md)

All 336 completed games have an observed spread and total at exactly T−15. A selected spread is proven within the primary series in 257 games, and a total in 248. Each row below gives the best result seen across the available studies on the same native contract as its Kalshi comparison. Each result was chosen after inspecting this season. The earlier-season choices and all independent forward grades are recorded separately.

| Target | Highest tested | Matched Kalshi | Direct / market fallback | Model-only / market-only wins | Additional correct to reach 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 230/336 (68.5%) | 223/336 | 110 / 226 | 17 / 10 | 6 |
| Spread, best observed | 195/336 (58.0%) | 182/336 | 336 / 0 | 82 / 69 | 41 |
| Spread, proven best | 151/257 (58.8%) | 146/257 | 257 / 0 | 57 / 52 | 29 |
| Total, best observed | 199/336 (59.2%) | 189/336 | 110 / 226 | 32 / 22 | 37 |
| Total, proven best | 144/248 (58.1%) | 138/248 | 233 / 15 | 63 / 57 | 30 |

The 230 winners and 199 observed totals used time-eligible early recorded score forecasts on 110 games and the market on 226. They won 72/110 and 68/110 direct decisions, respectively. Their sides were later evaluated against the actual T−15 contract. The certified total leader uses a chronological archive reconstruction. Both spread leaders price the contract using earlier team and league score frequencies, averaged equally with the matched native market. Their 95% Wilson intervals run from 52.7% to 63.2% on observed spreads and from 52.7% to 64.6% on proven spreads. Current-season model selection and the recurrence of a side on several proof levels make the underlying denominators important. Both observed 70% goals remain unmet. [NFL-to-NBA receiving study](nfl-tail.md) · [All B101 leaders and timing lanes](b101_leaders.csv) · [All 1,680 current leader decisions, controls and specific missing quotes](latest-leading-game-decisions.csv.gz) · [B101 leader timing lanes by game](b101_current_leader_picks.csv.gz) · [Every completed fixture](completed-fixtures.csv) · [Missing rival quotes](target-ledger.csv.gz)

### What earlier seasons selected

The new prior-season comparison chose models before looking at each held season. Across 70,421 candidate scorecards, the majority of three earlier family nominees won **219/336 winners, 168/336 observed spreads and 184/336 observed totals** against the matched market’s 223, 182 and 189. The same winner rule had scored 733/1,060 against 730/1,060 on 2025–26. A unanimous-switch rule chose 169/336 observed spreads and 189/336 totals, matching every total call from the control. These forward-in-time choices differ from the retrospective leaders above. The scalar audit reproduced all 11,751 held votes and 30 cards. [All prior-season nominees and held results](global-historical-validation.md) · [Every family ballot](global-historical-decisions.jsonl.gz)

### Recovered archive and model features

The B101 archive contained **5,808/5,808 recipes**, including 5,784 eligible contenders and 24 negative controls. Its 4,636 unique point vectors cover 37 feature groups and 28 calibration and blending policies. The replay produced 69,216 planned scorecards and 38,512 with graded observations. It refit zero models. Each held decision can be recovered from the saved YES and direct/fallback bit masks and the ordered contract file. A separate source-based regrade reproduced all **3,026/3,026** selections on the ten current-season leader scorecards. All 5,808 older recipes had been exposed during development. The historical 50/50 winner nominee scored 206/336 this season. [Recipe census](b101_recipe_inventory.csv.gz) · [Scope, hashes and bit-mask decoding](b101_summary.json) · [All 69,216 scorecards](b101_all_scorecards.csv.gz) · [Ordered contract keys](b101_contract_order.csv.gz) · [19,716 calibration comparisons](b101_calibration_contrasts.csv.gz) · [Frozen prior-season choices](b101_frozen_choices.csv) · [Independent regrade](b101-independent-grades.json) · [Cross-study and scalar checks](b101-scalar-audit.json)

The separate saved-distribution study recovered all **34/34** signed NBA recipes, including 23 additional current score matrices and 68 historical tapes. It produced 44,319 additional current direct calls and examined 174,961 historical source decisions. It matched 43,704 older direct calls without disagreement and admitted 123,973 additional historical decisions. Another 7,134 lacked an independently authenticated market-input clock and 150 lacked a matched quote. Controlled comparisons preserved the estimator, seed and ordered training and calibration inputs. Adding 242 features moved the gradient-boosted total from 165 to 172 correct, with 23 gains and 16 losses. Applying those features to ridge moved it from 166 to 149, with 27 gains and 44 losses. The 50/50 prior-season winner choice scored 219/336 against 223. The single-season line nominees scored 158/336 observed spreads and 166/336 observed totals. [Model and feature evidence, frozen choices and replays](saved-models.md)

## Earlier cross-project comparison on the same contracts

Neighboring native strikes scored **191/336 observed spreads (56.8%)**, against Kalshi’s **182/336**, and **147/257 proven spreads**, against 146/257. The strongest observed total within this transfer group that changed market calls scored **184/336** against 189/336. A saved-model agreement rule scored **140/248 on proven totals** against 138/248. None earned promotion on prior seasons. The spread needs 45 additional wins to reach 70%. Within the transfer group, the 184-correct total needs 52 and a market-matching total needs 47. [Expanded validation, cross-project inventory and held decisions](expanded-validation.md)

## Score-error challenger included in the 1:57 p.m. owner run

A registered test priced the same observed spread contracts using score errors from up to 160 comparable earlier NBA games. It scored **187/336 (55.7%)** against **182/336 (54.2%)** for Kalshi. It corrected 75 market misses and lost 70 market wins. Against the previous 186/336 model, it changed 69 picks, gaining 35 and losing 34. Reaching 70% on this population takes **49 more correct calls**. The paired date-block 95% interval for its advantage over Kalshi runs from −5.5 to +8.9 percentage points. The 2025–26 validation was 541/1,071 against 561/1,071. This selection-exposed challenger has zero independent forward grades.

The new certified spread result was 145/257 against Kalshi’s 146/257. The previous best on those proven lines remains 146/257. On observed totals, the best new variant scored 176/336 against 189/336 for Kalshi. This score-error panel’s best observed total was below its control. The separate bounded study produced 11,073 held decisions and 36 comparisons. [Results, replay inputs, weekly freezes and game-level picks](residual-transport.md)

## Highest model or challenger in the 1:57 p.m. production return

| Market | Model right / graded | Accuracy (95% Wilson interval) | Kalshi right / graded | Model-only / Kalshi-only correct |
|---|---:|---|---:|---:|
| Winner | 227/336 | 67.6% (62.4%–72.3%) | 223/336 | 5 / 1 |
| Spread, best observed line | 187/336 | 55.7% (50.3%–60.9%) | 182/336 | 75 / 70 |
| Total, best observed line · weekly selector | 189/336 | 56.3% (50.9%–61.5%) | 189/336 | 0 / 0 |
| Total, best observed line · recipe with changed calls | 180/336 | 53.6% (48.2%–58.8%) | 189/336 | 42 / 51 |
| Spread, proven best line | 146/257 | 56.8% (50.7%–62.7%) | 146/257 | 56 / 56 |
| Total, proven best line | 137/248 | 55.2% (49.0%–61.3%) | 138/248 | 54 / 55 |

The table includes the registered base models and the additional NBA and cross-sport challengers on the same settled games. The highest production spread result used residuals from up to 160 comparable earlier games. Of the total recipes that changed any control calls, the best used that baseline with a two-point market fallback. The weekly selector scored 189/336 by agreeing with all 336 control calls. Each leader was identified after comparing current-season results. The completed-fixture file preserves the base-grid leaders alongside this expanded comparison. [Each model and control decision, including unproven targets](matched-leading-decisions.csv.gz) · [Frozen prior-season choices](validation.md)

## Registered base-model results at T−15

| Market | Finals | Paired fixtures | Market-wide proof | Unresolved in this population | Graded | Best trained, right / wrong | Accuracy (95% Wilson interval) | Kalshi right / graded | More trained calls needed for 70% |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|
| Winner | 336 | 336 | Fixed team contract | 0 | 336 | 220 / 116 | 65.5% (60.2–70.4%) | 223/336 (66.4%) | 16 |
| Spread, best observed line | 336 | 336 | 257 | 0 | 336 | 180 / 156 | 53.6% (48.2–58.8%) | 182/336 (54.2%) | 56 |
| Total, best observed line | 336 | 336 | 248 | 0 | 336 | 179 / 157 | 53.3% (47.9–58.5%) | 189/336 (56.3%) | 57 |
| Spread, proven best line | 336 | 336 | 257 | 79 | 257 | 144 / 113 | 56.0% (49.9–62.0%) | 146/257 (56.8%) | 36 |
| Total, proven best line | 336 | 336 | 248 | 88 | 248 | 137 / 111 | 55.2% (49.0–61.3%) | 138/248 (55.6%) | 37 |

The trained column shows the leading trained policy in the base comparison. The expanded weekly challengers are reported below. The observed-spread policy supplied 16 model decisions and used its registered Kalshi fallback on 320 games. It gained four calls and lost six against Kalshi. The best fully sport-only fitted spread model scored **173/336**. All 336 fitted winner and total decisions were direct. Those policies gained 26 and 76 calls respectively against the control and lost 29 and 86. [All registered comparisons and issue classes](validation.md) All current-season rankings are selection-exposed.

The fixed control chose the side with the shorter gross purchase payout on the identical contract and native NO on a tie. It needed 54 more correct observed spread calls and 47 more correct observed total calls to reach 70%. The market-wide proven populations are subsets of the observed populations. A rival with an unresolved quote can prevent proof even when both asks on the selected contract are known. [Every completed fixture](completed-fixtures.csv) · [Full 1,231-fixture season ledger](full-season-fixtures.csv) · [Matched scorecards and fallback counts](scorecard.csv) · [Target ledger with individual missing quotes and rival tickers, compressed CSV](target-ledger.csv.gz)

## Validation history and issue times

The prior-season trained nominees carried forward to **162/336 spreads and 166/336 totals** on the observed 2026–27 lines. The shorter-payout control led the 2025–26 observed validation with 561/1,071 spreads (52.4%) and 581/1,066 totals (54.5%). Its winner record was 41/68 in 2024–25 and 730/1,060 in 2025–26. No authenticated spread or total target qualified in 2024–25, so a two-season line-picking champion remains unproven. [Historical validation by year, including weighting sensitivity](../2026-12-06/history/README.md)

Two Huber spread variants had original pre-cutoff conditional picks on ten unique games that matched the eventual V15 ticker and terms. Each scored **2/10**. Counting the same ten fixtures again on the certified ledger would double-count them. Original declarations used the predecessor target. The retrospective scoring of all 336 finals preserves its calculation time. New pregame picks retain their quote, forecast and issue clocks. [Original issues and commitments](original-issues.csv)

## What the transfer tests found

The source audit verified the registrations and target bindings of the six remaining partial or missing entries. It checked 5,655 original football ridge probabilities against 5,158 eligible NBA target rows across 1,587 games. No game, native ticker or target seal matched. The audit names each missing input and the receiver tests already completed. Four related methods and two methods with missing inputs retain those dispositions. [Source-level evidence for each remaining method](remaining-donor-inputs.json) · [All 70 incoming registrations](current-donor-review.json)

Two FBS records followed the 70-row production intake and the NBA score-tail entry. The NBA receiver tested the new direct-only FBS family voting rule on 92,790 archived choices. Raw-family unanimity reached **198/336 observed totals** against **189/336** for Kalshi, with 91 direct and 245 fallback calls. The second FBS record uses bowl and playoff scoring histories and a football incumbent. All 336 current NBA finals were regular-season games. The eight-day board contains 44 regular-season games and an NBA Cup championship placeholder. NBA playoff and Play-In histories have different competition rules and are recorded separately from the football donor. [FBS postseason registration](../../../fbs/v15/research/v165-validation/postseason/postseason-registration.json) All 73 incoming entries now have individual dispositions. [Direct-family votes and scores](direct-family-vote.md) · [Current donor inventory](current-donor-review.json) · [Six previously partial or missing methods and their exact input gaps](remaining-donor-inputs.json)

A rule imported from NCAA women’s basketball through NFL and FBS uses Kalshi when the forecast falls within two points of the strike. Applied to the saved NBA distributions, it improved spreads from 160 to 167 correct and totals from 165 to 176 correct on the same 336 games. The totals change corrected 24 misses and lost 13 correct calls. The gain over the original model was 3.3 percentage points (paired date-block 95% interval +0.6 to +6.2). Kalshi still had 13 more correct total calls. [Saved-distribution registration](cdf-gate-registration.json) · [Paired results](cdf-gate-results.csv)

We also tested the rule with the owner's last-ten-game NBA scoring baseline. The ungated baseline scored **186/336 spreads (55.4%)**, four above Kalshi. It used team scoring for 311 decisions and the market fallback for 25. Using Kalshi within two points reduced it to 182. On the earlier 2025–26 validation the ungated baseline trailed Kalshi, 553/1,071 against 561/1,071. On 2026–27 observed totals the rule improved that baseline from 172 to 180, still nine behind Kalshi. This replay assumes that earlier game results were available 48 hours after scheduled tip. Neither transfer earned promotion. [Registration made before grading](two-point-registration.json) · [All years, paired changes and uncertainty](two-point-validation.csv)

Two probability pools imported from FBS through NFL used the earlier performance of the NBA score forecast and Kalshi to set their weights before each Pacific week. Both scored **224/336 winners (66.7%)**, one above Kalshi. They corrected 13 market misses and lost 12 market wins. The paired 95% date-block interval for the advantage ran from −3.1 to +3.8 percentage points. In two earlier validation seasons, the expanding pool scored 41/68 and 735/1,060 winners, against 41 and 730 for Kalshi. Both current-season pools scored 172/336 observed spreads and 165/336 observed totals, behind the control on each. [Receiving registration](brier-pool-registration.json) · [Weekly pool results](brier-pool-validation.csv) · [All runnable transfer comparisons](executable-transfer-scores.csv)

The weekly NBA probability correction used only earlier native settlements when fitting each evaluation week. It scored **227/336 winners (67.6%)** against Kalshi’s **223/336 (66.4%)**, 179/336 spreads against 182, and 169/336 totals against 189. Five winner calls improved on Kalshi and one went the other way. The paired 95% interval for the winner advantage includes zero. The current-season evaluation is selection-exposed. [Registration, weekly fit receipts and matched results](weekly-logit.md)

### Weekly policy adapted from NCAA basketball

On the observed spread the new weekly selector graded **180/336** against **182/336** for the matched Kalshi control. On the observed total it selected the control side on every game, scoring **189/336 (56.3%)**. Within that study the strongest total policy that changed any control decisions was at **180/336 (53.6%)**. The selector's certified spread and total were 141/257 and 133/248 against 146/257 and 138/248. The study registered 12 tasks across three seasons and graded 3,691 decisions. It has zero independently graded forward issues. The additional correct calls needed on 336 observed contracts are 50 for the 186-correct spread model, 56 for the 180-correct total model and 47 for the control-matching selector. [Weekly selector study](weekly-selector.md) · [Registration](weekly-selector-registration.json) · [All 12 season/target outcomes](weekly-selector-validation.csv) · [Weekly policy freezes](weekly-selector-freezes.csv)

## Earlier primary-series contract proof

Each spread and total ranks one native contract by its smaller reciprocal buy-ask payout, then its larger payout, then ascending canonical ticker. The sealed selection uses the genuine native quote close at the cutoff. Enclosing quote bounds can rule out a rival. Seven selected spreads and 29 selected totals had at least one payout below 1.86. The uncapped rule retained them.

The cutoff books supplied exact paired asks on **6,617 of 11,088 spread contracts** and **5,458 of 9,744 total contracts**. After resolving rival bounds, 79 spreads and 88 totals still lack market-wide proof. The 2:41 p.m. Pacific production return verified **134/134 files** and published **26/26 artifacts**. It recovered 54,598 saved-policy decisions and integrated the full B101 and 34-recipe reviews, all five receiving procedures and matched prior research. [Production archive](../owner-runs/20261207T224131.344366Z-85094f/README.md) · [Manifest and stage progress](production-return.json) · [Every exact-cutoff contract](exact-cutoff-contracts.csv.gz). [Repricing and source hashes](validation-proof.json) · [Fresh final receipts](updated-final-receipts.json) · [Settled example with terms and payouts for each market](settled-examples.csv)

A fresh native one-minute quote check covered all 390 rivals still capable of overtaking a chosen line across 167 fixture-markets. All 82 timestamp batches returned. None of the 390 had a quote bar closing exactly at T−15. For 341 rivals, the source supplied a quote only in an adjacent minute. That earlier primary-series pass certified 257 spreads and 248 totals; the expanded results above supersede those populations. [Independent coverage recheck and target hash](coverage-recheck.json)

## Pregame board

[Open the current NBA board](../owner-runs/current-board.md) for the latest available pregame winner, spread and total. Every fixture lists its own quote and issue times, prices or specific missing inputs. The dated December 7 edition covers 45 fixtures through December 14. The following Monday–Sunday window covers 55 fixtures. [December 7–14 board](upcoming.md) · [Contract identities and clocks](upcoming-markets.csv) · [Following week](following-week.md) · [Earlier as-issued prices and source receipts](pregame-history/README.md)

The earlier **3:02:11 p.m. Pacific issue** contains 44 named winner forecasts and executable native quotes for 24 winners, six spreads and six totals. All four December 7 games have three executable sides. In the eight-day window the missing inputs were 20 unlisted winners, 38 unlisted spreads, 38 unlisted totals and an NBA Cup fixture awaiting participants for all three markets. The following 55 fixtures had no executable pair in any of their 165 market slots. Native quotes were observed at 3:02:05 for winners, 3:01:53 for spreads and 3:01:54 for totals. [3:02:11 original](pregame-history/2302z/upcoming.md) · [Native receipts](pregame-history/2302z/pregame-observations.json) · [2:59:08 original before the new Miami forecast became eligible](pregame-history/2259z/upcoming.md)

At 3:00 p.m. Pacific, the signed Miami–Indiana score distributions reached their original input time. The 2:59 issue used the earlier paired-score forecast. At 3:02 the owner priced **Miami +3.5 at 67.5%** using the newly eligible Huber distribution and **Under 234.5 at 59.3%** using the signed total distribution. It issued Miami’s winner pick at **64.3%** using the separately registered paired-score method. The original 2:59 values and each version’s input, native quote, method and issue times are preserved. [Per-market model and quote identities](upcoming-markets.csv) · [Model eligibility transition](pregame-history/2302z/forecast-transition.json) · [Six independently repriced decisions](pregame-history/2302z/independent-prices.json)

## Earlier qualified release · 80cfada589d0

The installed owner release is **qualified** on the user’s SageMaker Space. Cold, warm and interrupted/resumed runs each verified **209/209 return files** and **27/27 steps across five stages**. The cold run took 168.617 seconds, the warm run 92.313 seconds, and the resumed run 106.786 seconds. Seven fixed-clock tests passed. The qualification used isolated runs. The previous production return is still the 23:22 UTC user-launched run with manifest `c4d44a7371260947a2d2c9f101878626cbb05461eb4be01517795799efb6f805`.

The terminal lists all stages and substages at startup, then reports completed units out of total units, work remaining, reused results and elapsed time. The full cold transcript includes the preliminary board, all-strike recovery, research subtasks and final return verification. [Complete stage-by-stage terminal output](qualified-80cf-progress.txt) · [Qualification receipt](qualified-release-80cfada589d0.json) · [Base model and matched market](qualified-base-scorecard.csv) · [Signed qualification fixture table](expanded-completed-fixtures.csv) · [Eight-day slate as observed during private qualification](qualified-full-eight-day-slate.csv) · [Current published slate](full-eight-day-slate.csv)

Run the versioned launcher in the SageMaker terminal.

```bash
cd /home/sagemaker-user/sports-edge-lab-work/nba/tools/v15 && printf '%s  %s\n' 1e60df472e574ace7c86add9b635fb4a143d9162a670c798bdbc3c884e7ba3db RUN_NBA_V15_80cfada589d0.sh | sha256sum --check --strict - && ./RUN_NBA_V15_80cfada589d0.sh
```

[Exact installed guard](RUN_NBA_V15_80cfada589d0.sh) · [Every original board](pregame-history/README.md)
