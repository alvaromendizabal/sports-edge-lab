# NBA validation and picks · December 7, 2026

The official 2026–27 season ledger contains **336 finals**. Every final has a settled winner contract and two executable sides on both an observed spread and an observed total at exactly 15 minutes before scheduled tip. All three observed-market comparisons cover the same 336 fixtures. **No policy established 70% on spreads or totals.** The forward board includes 45 fixtures for December 7–14 Pacific. All four games today have all three picks. [Today plus seven days](upcoming.md) · [Following Monday–Sunday](following-week.md)

## Highest model or challenger in the 1:15 p.m. production return

| Market | Model right / graded | Accuracy (95% Wilson interval) | Kalshi right / graded | Model-only / Kalshi-only correct |
|---|---:|---|---:|---:|
| Winner | 227/336 | 67.6% (62.4%–72.3%) | 223/336 | 5 / 1 |
| Spread, best observed line | 186/336 | 55.4% (50.0%–60.6%) | 182/336 | 77 / 73 |
| Total, best observed line | 180/336 | 53.6% (48.2%–58.8%) | 189/336 | 42 / 51 |
| Spread, proven best line | 146/257 | 56.8% (50.7%–62.7%) | 146/257 | 56 / 56 |
| Total, proven best line | 137/248 | 55.2% (49.0%–61.3%) | 138/248 | 54 / 55 |

The table includes the registered base models and the additional NBA and cross-sport challengers on the same settled games. The highest spread result used a last-ten scoring baseline. The observed total used that baseline with a two-point market fallback. Each leader was identified after comparing current-season results. The completed-fixture file preserves the base-grid leaders alongside this expanded comparison. [Each model and control decision, including unproven targets](matched-leading-decisions.csv.gz) · [Frozen prior-season choices](validation.md)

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

On the observed spread the new weekly selector graded **180/336** against **182/336** for the matched Kalshi control. On the observed total it selected the control side on every game, scoring **189/336 (56.3%)**. The strongest tested total policy that changed any control decisions remained at **180/336 (53.6%)**. The selector's certified spread and total were 141/257 and 133/248 against 146/257 and 138/248. The study registered 12 tasks across three seasons and graded 3,691 decisions. It has zero independently graded forward issues. The additional correct calls needed on 336 observed contracts are 50 for the 186-correct spread model, 56 for the 180-correct total model and 47 for the control-matching selector. [Weekly selector study](weekly-selector.md) · [Registration](weekly-selector-registration.json) · [All 12 season/target outcomes](weekly-selector-validation.csv) · [Weekly policy freezes](weekly-selector-freezes.csv)

## Contract proof

Each spread and total ranks one native contract by its smaller reciprocal buy-ask payout, then its larger payout, then ascending canonical ticker. The sealed selection uses the genuine native quote close at the cutoff. Enclosing quote bounds can rule out a rival. Seven selected spreads and 29 selected totals had at least one payout below 1.86. The uncapped rule retained them.

The cutoff books supplied exact paired asks on **6,617 of 11,088 spread contracts** and **5,458 of 9,744 total contracts**. After resolving rival bounds, 79 spreads and 88 totals still lack market-wide proof. The 1:15 p.m. Pacific owner run verified 61/61 files, reused 336/336 fixture packets, repriced 54,598 saved-policy decisions, and completed 30/30 registered tasks with 178 weekly fits and 24,024 challenger decisions. The 336 final scores, all 1,231 fixtures, 1,680 selected or unresolved target records, and 73 matched comparisons reconcile to the production return. [Verified production receipt](production-return.json) · [Exact reciprocal asks, native lines and missing rival tickers](exact-cutoff-contracts.csv.gz). [Repricing and source hashes](validation-proof.json) · [Fresh final receipts](updated-final-receipts.json) · [Settled example with terms and payouts for each market](settled-examples.csv)

## Pregame board

The December 7–14 board has **44 named winner forecasts and one NBA Cup final awaiting its teams**. All four games today have three picks. Across the eight dates, 24 fixtures have an executable winner pair and six have an executable spread and total. Each remaining row identifies its missing input. The following week has 55 team-winner forecasts and no executable native pairs.

The refreshed board was issued at **1:19:53 p.m. Pacific**. Native winner quotes were observed at 1:19:40, spread and total quotes at 1:19:32. The production owner had issued Miami +2.5 at 53¢ at 1:15:55. The refreshed selection was Miami +1.5 at 48¢. Both original decisions and prices appear in the issue archive. Of 135 fixture-markets on December 7–14, 36 produced executable picks. The missing inputs were 20 unlisted winners, 38 unlisted spreads, 38 unlisted totals and the unassigned Cup finalists for all three markets. The separate following-week scan overlaps on December 14, giving 89 unique fixtures across both windows. The paired-score model that produced these probabilities has zero settled original issues on the current-season scorecard. [All eight Pacific dates](upcoming.md) · [Quotes, prices, model clocks and issue times](upcoming-markets.csv) · [Official and native source receipts](pregame-observations.json) · [Earlier as-issued boards](pregame-history/README.md) · [Following week](following-week.md)

## Owner release and progress

The 1:15 p.m. production run finished all 5 stages and 17 substages in 28 seconds, verified the 61-file return, and exited before tipoff. The 712 timing checks recovered no eligible settled results for the latest prospective issue stream. The replacement prints the five-stage plan on startup, numbers all 17 substages, and counts fixtures, market observations, validation decisions, weekly fits and files as the work happens. Each counter names its unit and remaining work. The ETA uses the pace of the current activity. The owner prints the scores and today's picks after publication. [Complete qualification terminal transcript](qualification-terminal.txt) · [Archive replay of all 36 current picks](package-checks.json)

| Stage | Substages | Counts reported |
|---|---:|---|
| 1. Recover owner and issue picks | 6 | Verified assets, source objects, official schedule and pregame markets |
| 2. Build exact T−15 ledgers | 3 | Fixture scans, verified prior declarations and market evidence |
| 3. Reprice and validate | 3 | Original issues, sealed target rows, policy decisions and matched populations |
| 4. Test challengers and prepare reports | 2 | Completed transfer tasks, new and reused weekly fits, reported decisions |
| 5. Archive and verify | 3 | Archived source objects, reconstructed return files and verified manifest |

On the owner Space, the full cold and warm tests each covered 336/336 finals and verified 61/61 return files. The cold run computed 178 weekly fits. The warm run reused every fixture, all 30 transfer tasks and all 178 fits. Each produced 24,024 decisions in 73 comparisons. The independent seven-fixture test stopped at 4/7, displayed three remaining, and resumed with four reused and three new. The JSON compatibility test and seven fixed-clock checks passed. The complete timestamped progress journal is saved locally and verified against its S3 copy. [Verified release hashes and qualification](release-qualification.json) · [Weekly fit validation](weekly-logit.md)

This is the production launcher used at 1:15 p.m. on the Space. Both checksum checks print their result. The default opens the readable terminal display. Automated consumers can append `--log-format json`.

```bash
cd /home/sagemaker-user/sports-edge-lab-work/nba/tools/v15 && printf '%s  %s\n' 936f4aa44ebe1653de65bf8c92ac086524f1e72e52ee5f7bbb9d12b2f5a22eac RUN_NBA_V15_78a294cc8644.sh | sha256sum --check --strict - && ./RUN_NBA_V15_78a294cc8644.sh
```

The 1:15 p.m. production launcher saves the Markdown scorecard, source gaps, issue history and CSVs in the verified owner return. The dated GitHub report is published separately.
