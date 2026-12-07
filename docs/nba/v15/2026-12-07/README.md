# NBA validation and picks · December 7, 2026

The official 2026–27 season ledger contains **336 finals**. Every final has a settled winner contract and two executable sides on both an observed spread and an observed total at exactly 15 minutes before scheduled tip. All three observed-market comparisons cover the same 336 fixtures. **No policy established 70% on spreads or totals.** The forward board includes 45 fixtures for December 7–14 Pacific. All four games today have all three picks. [Today plus seven days](upcoming.md) · [Following Monday–Sunday](following-week.md)

## Latest matched results

All 336 completed games have an observed spread and total at exactly T−15. A selected spread is proven market-wide in 257 games, and a total in 248. Each row below gives the best result seen across the available studies on the same native contract as its Kalshi comparison. Each result was chosen after inspecting this season. The earlier-season choices and all independent forward grades are recorded separately.

| Target | Highest tested | Matched Kalshi | Direct / market fallback | Model-only / market-only wins | Additional correct to reach 70% |
|---|---:|---:|---:|---:|---:|
| Winner | 230/336 (68.5%) | 223/336 | 110 / 226 | 17 / 10 | 6 |
| Spread, best observed | 191/336 (56.8%) | 182/336 | 336 / 0 | 28 / 19 | 45 |
| Spread, proven best | 148/257 (57.6%) | 146/257 | 241 / 16 | 59 / 57 | 32 |
| Total, best observed | 199/336 (59.2%) | 189/336 | 110 / 226 | 32 / 22 | 37 |
| Total, proven best | 144/248 (58.1%) | 138/248 | 233 / 15 | 63 / 57 | 30 |

The 230 winners and 199 observed totals used time-eligible early recorded score forecasts on 110 games and the market on 226. They won 72/110 and 68/110 direct decisions, respectively. Their sides were later evaluated against the actual T−15 contract. The certified spread and total leaders use chronological archive reconstructions. The observed spread leader uses the adjacent native strikes on all 336 games. Current-season model selection and the recurrence of a side on several proof levels make the underlying denominators important. Both observed 70% goals remain unmet. [All B101 leaders and timing lanes](b101_leaders.csv) · [Current leader picks by game](b101_current_leader_picks.csv.gz) · [Every completed fixture](completed-fixtures.csv) · [Missing rival quotes](target-ledger.csv.gz)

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

A rule imported from NCAA women’s basketball through NFL and FBS uses Kalshi when the forecast falls within two points of the strike. Applied to the saved NBA distributions, it improved spreads from 160 to 167 correct and totals from 165 to 176 correct on the same 336 games. The totals change corrected 24 misses and lost 13 correct calls. The gain over the original model was 3.3 percentage points (paired date-block 95% interval +0.6 to +6.2). Kalshi still had 13 more correct total calls. [Saved-distribution registration](cdf-gate-registration.json) · [Paired results](cdf-gate-results.csv)

We also tested the rule with the owner's last-ten-game NBA scoring baseline. The ungated baseline scored **186/336 spreads (55.4%)**, four above Kalshi. It used team scoring for 311 decisions and the market fallback for 25. Using Kalshi within two points reduced it to 182. On the earlier 2025–26 validation the ungated baseline trailed Kalshi, 553/1,071 against 561/1,071. On 2026–27 observed totals the rule improved that baseline from 172 to 180, still nine behind Kalshi. This replay assumes that earlier game results were available 48 hours after scheduled tip. Neither transfer earned promotion. [Registration made before grading](two-point-registration.json) · [All years, paired changes and uncertainty](two-point-validation.csv)

Two probability pools imported from FBS through NFL used the earlier performance of the NBA score forecast and Kalshi to set their weights before each Pacific week. Both scored **224/336 winners (66.7%)**, one above Kalshi. They corrected 13 market misses and lost 12 market wins. The paired 95% date-block interval for the advantage ran from −3.1 to +3.8 percentage points. In two earlier validation seasons, the expanding pool scored 41/68 and 735/1,060 winners, against 41 and 730 for Kalshi. Both current-season pools scored 172/336 observed spreads and 165/336 observed totals, behind the control on each. [Receiving registration](brier-pool-registration.json) · [Weekly pool results](brier-pool-validation.csv) · [All runnable transfer comparisons](executable-transfer-scores.csv)

The weekly NBA probability correction used only earlier native settlements when fitting each evaluation week. It scored **227/336 winners (67.6%)** against Kalshi’s **223/336 (66.4%)**, 179/336 spreads against 182, and 169/336 totals against 189. Five winner calls improved on Kalshi and one went the other way. The paired 95% interval for the winner advantage includes zero. The current-season evaluation is selection-exposed. [Registration, weekly fit receipts and matched results](weekly-logit.md)

### Weekly policy adapted from NCAA basketball

On the observed spread the new weekly selector graded **180/336** against **182/336** for the matched Kalshi control. On the observed total it selected the control side on every game, scoring **189/336 (56.3%)**. Within that study the strongest total policy that changed any control decisions was at **180/336 (53.6%)**. The selector's certified spread and total were 141/257 and 133/248 against 146/257 and 138/248. The study registered 12 tasks across three seasons and graded 3,691 decisions. It has zero independently graded forward issues. The additional correct calls needed on 336 observed contracts are 50 for the 186-correct spread model, 56 for the 180-correct total model and 47 for the control-matching selector. [Weekly selector study](weekly-selector.md) · [Registration](weekly-selector-registration.json) · [All 12 season/target outcomes](weekly-selector-validation.csv) · [Weekly policy freezes](weekly-selector-freezes.csv)

## Contract proof

Each spread and total ranks one native contract by its smaller reciprocal buy-ask payout, then its larger payout, then ascending canonical ticker. The sealed selection uses the genuine native quote close at the cutoff. Enclosing quote bounds can rule out a rival. Seven selected spreads and 29 selected totals had at least one payout below 1.86. The uncapped rule retained them.

The cutoff books supplied exact paired asks on **6,617 of 11,088 spread contracts** and **5,458 of 9,744 total contracts**. After resolving rival bounds, 79 spreads and 88 totals still lack market-wide proof. The **1:57 p.m. Pacific production run** verified **72/72 files** and published **11/11 public files** on GitHub. It processed 54,598 saved-policy decisions and reproduced 178 earlier weekly fits, 3,691 weekly-selector decisions and 11,073 score-error decisions. The issue ledger recovered 3,738 version-market records across 14 publications. The latest-issue stream has zero settled matched grades. [Production archive and original prices](../owner-runs/20261207T215654.923420Z-522e8f/README.md) · [Return manifest and progress](production-return.json) · [Exact-cutoff contracts](exact-cutoff-contracts.csv.gz). [Repricing and source hashes](validation-proof.json) · [Fresh final receipts](updated-final-receipts.json) · [Settled example with terms and payouts for each market](settled-examples.csv)

A fresh native one-minute quote check covered all 390 rivals still capable of overtaking a chosen line across 167 fixture-markets. All 82 timestamp batches returned. None of the 390 had a quote bar closing exactly at T−15. For 341 rivals, the source supplied a quote only in an adjacent minute. The certified groups therefore remain 257 spreads and 248 totals. [Independent coverage recheck and target hash](coverage-recheck.json)

## Pregame board

The December 7–14 board has **44 named winner forecasts and one NBA Cup final awaiting its teams**. All four games today have three picks. Across the eight dates, 24 fixtures have an executable winner pair and six have an executable spread and total. Each remaining row identifies its missing input. The following week has 55 team-winner forecasts and no executable native pairs.

The final December 7 board was issued at **2:23:08 p.m. Pacific**. Kalshi winner and total quotes were observed at 2:23:06, and spreads at 2:22:54. All 36 native picks were checked against the durable original, including model probabilities, prices and per-side issue times. The 1:59:59 standalone and 1:57 production editions retain their original prices and clocks in the public history. Of 135 fixture-markets on December 7–14, 36 produced executable picks. The missing inputs were 20 unlisted winners, 38 unlisted spreads, 38 unlisted totals and the unassigned Cup finalists for all three markets. The separate following-week scan overlaps on December 14, giving 89 unique fixtures across both windows. The paired-score model that produced these probabilities has zero settled original issues on the current-season scorecard. [All eight Pacific dates](upcoming.md) · [Quotes, prices, model clocks and issue times](upcoming-markets.csv) · [Official and native source receipts](pregame-observations.json) · [Earlier as-issued boards](pregame-history/README.md) · [Following week](following-week.md)

## Owner release and progress

The prepared owner displays all **5 stages and 18 substages**. Each substage reports its position, the running count of completed substages, and a separate work counter in fixtures, markets, policy decisions, weekly fits or files. Every substage is listed at startup. When a task runs for four seconds without a progress event, the terminal reports elapsed time, workers, queue, free memory and estimated cost. The board totals cover the 45-fixture publication window separately from the 89 unique fixtures scanned across both windows. [Qualification terminal output](qualification-terminal.txt)

| Stage | Substages | Work shown |
|---|---:|---|
| 1. Recover owner and issue picks | 6 | Verify package and source assets, restore the owner, reconcile the schedule, price the upcoming markets and save both boards |
| 2. Build exact T−15 ledgers | 3 | Resolve cutoff books, grade eligible original issues and save fixture, target and settlement records |
| 3. Reprice and validate | 3 | Check original declarations, reprice frozen score laws and score matched decisions |
| 4. Test challengers and prepare reports | 2 | Evaluate registered season/market comparisons and weekly policies, then report results and quote gaps |
| 5. Archive, publish and verify | 4 | Archive authenticated source data, reconstruct return files, confirm the durable return, publish to GitHub and read the committed bytes back |

Both full Space qualification runs covered 336/336 finals and 45 upcoming fixtures. Cold qualification took 45 seconds and warm qualification took 17 seconds. Each verified 72/72 files. Across the three research panels the release completed 54/54 tasks, 38,788 policy decisions and 121 comparisons. The same game can appear in several policy and proof comparisons. The warm test reused 336 fixture scans, 30 registered transfer tasks and 178 weekly fits. It reproduced 3,691 weekly-selector decisions across 153 weekly freezes. The added score-error comparison reproduced 11,073 decisions with 36 comparisons. The warm run reused all 12 of its registered tasks. The seven-fixture interruption test resumed with 4 reused and 3 new scans. The JSON consumer check and 7 fixed-clock regression tests passed. [Qualified release and return hashes](release-qualification.json)

The 1:57 p.m. Space owner completed in **88.088 seconds**, including GitHub publication. It finished all 18 substages with zero failed, blocked or deferred work. An independent readback from the exact public commit matched all 11 expected hashes. [Production commit](https://github.com/alvaromendizabal/sports-edge-lab/commit/7c66c12a5317f8e5b6756f22c8515923c3f9d920) · [File-level readback](space-publication.json) · [Latest NBA production board](../owner-runs/README.md)

Run this command in the NBA SageMaker Space. It verifies both the versioned launcher and the executable.

```bash
cd /home/sagemaker-user/sports-edge-lab-work/nba/tools/v15 && printf '%s  %s\n' f06f800c42f56805709040be69a3de3f8b2ebf68080207ccfee16e2f306ee1cb RUN_NBA_V15_66ae1652f4b3.sh | sha256sum --check --strict - && ./RUN_NBA_V15_66ae1652f4b3.sh
```

The owner completed this version at 1:58 p.m. Pacific. The default display is human-readable. Pass `--log-format json` for structured events.
