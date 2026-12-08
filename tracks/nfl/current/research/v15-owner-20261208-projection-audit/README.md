# NFL owner release · December 8, 2026

[All 18 weeks](../../upcoming-game-cards/weekly-results.md) · [Current game cards](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/) · [193 completed games and their contracts](../../upcoming-game-cards/model-comparison-games.csv) · [Every regular-season validation exclusion](regular-season-coverage-exceptions.csv)

## Which model is making the pick?

The bold team, spread side and over/under on the game card are the primary selections. Fourteen Week 14 scorelines use the N231 margin distribution from proportional odds and total distribution from LightGBM, originally issued December 6 at 11:54:59 a.m. Pacific. Pittsburgh–Jacksonville uses a separate score-and-rest projection. A percentage beside a pick is that model’s probability for that contract. The reviewed and week-frozen columns identify other rules. Each has its own result and issue clock. The weekly table labels all four series separately.

Atlanta–Cleveland illustrates the distinction. The primary score is Atlanta 18.6, Cleveland 22.9. The primary calls are Cleveland, Atlanta +4.5 and Over 35.5. The reviewed calls are Cleveland, Cleveland −4.5 and Under 35.5. The sportsbook feed updated the line from 36.5. The new primary spread and total issue is 12:28:56 p.m. Pacific. Chicago–Miami’s primary calls are Chicago, Miami +16.5 and Over 42.5. The reviewed spread calls Chicago −16.5. All 14 current reviewed spread calls use the registered alternate-price fallback. The underlying Huber/Ridge archive contains no direct Week 14 vote. The Chargers–Raiders primary spread retains its original issue. A reviewed spread needs a verified contemporaneous alternate menu for that fixture.

[All 45 picks, model names, lines, prices, quote and original issue times](../../upcoming-game-cards/current-model-comparison.csv) · [All original card and challenger issues](original-forecast-roles.csv)

## Validation on the same contracts

The season has 193 completed regular-season games. The Giants–Washington tie leaves 192 binary winner grades. All 193 spread and total contracts grade in the observed population. Dallas–Seattle has an earlier eligible pair for each of its three markets. The shorter gross payout is the fixed Kalshi control on the selected contract throughout.

| Market and ordinary reviewed leader | Observed, model / control | Exact T−15, model / control | Certified, model / control | Weekly policy on exact contracts |
|---|---|---|---|---|
| Winner · team residual | 139/192 · 130/192 | 138/191 (72.25%) · 129/191 | 138/191 · 129/191 | 137/191 |
| Spread · Huber/Ridge confidence and registered fallback | 116/193 · 100/193 | 115/192 (59.90%) · 99/192 | 108/178 · 91/178 | 103/192 |
| Total · prior-season calibrated score model | 118/193 · 101/193 | 118/192 (61.46%) · 101/192 | 105/175 · 89/175 | 111/192 |

Observed uses the latest verified eligible pair at or before kickoff minus 15 minutes. Exact requires authenticated two-sided native prices at that instant. Certified also requires sufficient alternate-contract evidence to rule out a better line under the highest lower-payout rule. For each native spread or total, take the smaller of its two gross payouts, then choose the contract with the largest such value, without a payout floor or cap. Weekly model settings use only earlier settled games at their freeze. Reviewed leaders were compared after season outcomes were visible. Comparative proven best remains open in all three markets.

The N231 archive recovered from both original fitted models covers 193/193 games. Here the side comes from the two projected mean scores compared with the signed contract. Archived alternate-strike probabilities are separately identified wherever an original forecast distribution survives.

| Mean-score N231 replay | Observed · N231 / control | Exact · N231 / control | Certified · N231 / control |
|---|---|---|---|
| Winner | 126/192 · 130/192 | 125/191 · 129/191 | 125/191 · 129/191 |
| Spread | 95/193 · 100/193 | 94/192 · 99/192 | 88/178 · 91/178 |
| Total | 94/193 · 101/193 | 93/192 · 101/192 | 83/175 · 89/175 |

The two complete fitted distributions have also been recovered for all 272 fixtures. The original inference code reproduces the archived means, standard deviations and quantiles for both outputs and the away-win, home-win and tie probabilities. Pricing the actual native contract from the distribution gives **126/192 winners, 95/193 spreads and 98/193 totals**. On exact prices the counts are 125/191, 94/192 and 97/192, and on certified contracts they are 125/191, 88/178 and 87/175. The extra four observed totals relative to the mean-score rule arise from choosing the side with higher probability at the strike. All played-game probabilities are retrospective reconstructions unless the separate original issue field is populated. [All-game probabilities and actual selections](validation/n231-pmf-game-markets.csv) · [Same-contract scorecards](validation/n231-pmf-scorecards.csv)

The standalone probability-program SHA-256 is `dadf580a71b40f2f17716d07bf5a2451e62f70f4d89e0c7eeb4061c6249019df`. Two runs in the owner Space returned identical files on the signed ledger. The same program runs automatically from the delivered offline replay command. [Probability program qualification](probability-companion-qualification.json)

Thirteen games retain original pregame probability distributions. On those 13 the original N231 forecast got 8 winners, 4 spreads and 8 totals correct. The control had identical counts. One completed game also has independent pre-cutoff side issues on all three observed contracts, Dallas–Seattle. The primary won all three, the frozen rule won the winner, and Kalshi won the winner and spread. Independent exact and certified contract grades stand at zero. Same-season retrospective selection does not establish a forward performance guarantee.

A separately registered diagnostic deliberately reverses the Extra Trees totals prediction. It scored 122/193 observed, 122/192 exact (63.54%), and 110/175 certified, against 101/193, 101/192 and 89/175 for the control. The registration designates it as a negative control. It has no original prospective totals issues on this evaluation. [Diagnostic registration and counts](totals-negative-control.csv)

The latest project and cross-sport review includes registered methods through entry 213, earlier-season calibration and feature blocks, blending, completeness and fallback ablations, committees and settled-week elections. The new receiver comparison generated 351 scorecards. Its strongest observed counts were 131/192, 102/193 and 113/193. The archived N231 comparison adds 83 scorecards covering the 2025 and 2026 observations and forecast variants. The 70% target is reached for reviewed winners. At the current exact denominator, spreads would need 20 more correct calls and totals 17.

[Validation results and evidence](validation/README.md) · [All weekly results](../../upcoming-game-cards/weekly-results.md) · [Original paid lookback for 17 retained picks](../../upcoming-game-cards/held-pair-historical-lookback.csv)

## Fixtures and provider availability

[All 272 reconstructed N231 scorelines and all 79 dated upcoming primary forecasts](272-archived-score-projections.csv) are available together. The archive carries a separate per-fixture issue field.

The fixture board lists 272 named regular-season and 49 preseason fixtures, plus 13 postseason slots awaiting participants. The native catalog lists full-game markets for 224 regular-season and 49 preseason games. The exchange inventory covers 12,604 contracts across the named fixtures. At the 12:28 p.m. Pacific paid refresh, 21 upcoming provider event IDs were listed, including six Week 15 games. All 79 outstanding regular-season fixture IDs were checked directly. In the December 8–15 window, 15 games have 45 primary picks. Of the 45, 28 had a current compatible pair and 17 retained earlier original issues. Twenty follow-up historical requests found no newer eligible pair for the retained selections. All 49 preseason paid snapshots were checked at or before the cutoff. None supplied a qualifying Kalshi pair or an archived original preseason model pick.

## Execution and progress

The 12:07 p.m. production return completed all 48 substages and 29,402/29,402 science jobs. It repriced the 579 completed market records. The old 152/786 counter counted resolved rows of the 2025 archive. There were 262 additional fixtures with three markets apiece. Of the other 634 rows, six had evidence gaps and 628 lacked a grade from that archive. This stage had zero live quote jobs. The new progress display shows the number examined, number resolved and paid-provider work independently. It also records probe counts, remaining work, cache hits and failed transport attempts.

[History and progress](history-progress.html) · [Completed 49-step progress view](terminal-progress.html) · [Release manifest and SHA-256](release-manifest.json) · [Launcher](launch-nfl-owner-7171cda3955c.sh)

Both bounded native qualifications completed 7/7 stages, 49/49 substages, 11/11 registered studies and 27,767/27,767 scientific jobs. Warm replay reused all 11 registered studies. All six compared output hashes matched. Both runs used the saved paid capture with zero live requests and preserved the production checkpoint. [Native cold and warm qualification](native-qualification.json) · [Launcher and input-change tests](input-change-tests.json)

Run the installed command in the NFL SageMaker owner Space when ready.

```bash
bash /home/sagemaker-user/launch-nfl-owner-7171cda3955c.sh
```

The launcher checks the exact executable SHA-256 before execution.

```text
7171cda3955cd41b3de9c906add20b2142b660293c5729507ebfa7631444c9f5
```

The private download also includes the native executable, plain Python source, verified production return, offline dashboard, replay program, and evidence. Extract it and run the following in the extracted directory with Python and NumPy installed.

```bash
python3 replay_validation.py --output ./replayed
```
