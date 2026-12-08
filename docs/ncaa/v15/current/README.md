# NCAA Division I basketball · December 7, 2026

The **9:41 p.m. Pacific issue** covers December 7 through December 14. The season ledgers include 6,087 men’s games and 5,786 women’s games, with 2,014 and 1,963 verified finals. Open the division board for picks, quote times, original issue times and game-specific missing inputs.

| Division | Eight-day issue | Announced season | Latest signed owner scorecard |
|---|---|---|---|
| Men | [319 games with quote and issue times](ncaam/picks-with-times.md) | [6,087 fixtures](ncaam/fixtures.csv.gz) | [Men’s owner results](../owner-runs/ncaam/latest/README.md) |
| Women | [279 games with quote and issue times](ncaaw/picks-with-times.md) | [5,786 fixtures](ncaaw/fixtures.csv.gz) | [Women’s owner results](../owner-runs/ncaaw/latest/README.md) |

Among 299 upcoming men’s games, 87 winners, 30 spreads and 43 totals carry prices. Among 261 upcoming women’s games, 68 winners, two spreads and three totals carry prices. All 233 priced picks have a numeric gross payout. Every other upcoming winner has a saved unpriced forecast. The women’s Kalshi feed returned an empty current event list, so the earlier verified picks keep their source clocks. The 109 refreshed men’s issues include one changed line, Green Bay at Bradley Over 132.5. Of 323 historical and upcoming quote/issue clock pairs, 87 completed-game records lacked an archived numeric payout. [Issue receipt](pregame-refresh-dec07-2136.json) · [All quote and issue clocks](pregame-quote-issue-verification-dec07-2136.csv) · [Original issues restored from the owner checkpoint](restored-owner-issues-dec07-2136.csv)

**The shared owner is ready to launch.** Seven qualification scenarios passed, including a full-size replay of 1,945/1,945 men’s tasks and 799/799 women’s tasks. The new owner retained all 233 priced issues when tested using these boards and the latest private checkpoints. Each run prints its stage and substage, completed/total, remaining, new, reused and failed items, active workers and ETA. [Launch command and stages](launch.md) · [SHA-256 and tests](release.json)

## Current-season matched validation

The lower of the two executable payouts determined the selected spread or total. There was no floor or cap. Certified rows have market-wide selection proof at T−15. Best-observed rows include the certified subset and other games with a verified pair at T−15. Kalshi takes the shorter payout on the identical contract. An official winner can have a verified settlement and lack the paired control needed for the head-to-head comparison.

| Division | Market | T−15 evidence | Graded targets / finals | Leader correct / matched | Kalshi correct / matched | Accuracy | Model only / Kalshi only | More for 70% |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Men | Winner | Verified | 1,548/2,014 | 591/818 | 586/818 | 72.2% | 8 / 3 | 0 |
| Men | Spread | Certified | 198/2,014 | 112/198 | 100/198 | 56.6% | 33 / 21 | 27 |
| Men | Spread | Best observed | 1,189/2,014 | 693/1,189 | 671/1,189 | 58.3% | 68 / 46 | 140 |
| Men | Total | Certified | 189/2,014 | 108/189 | 99/189 | 57.1% | 49 / 40 | 25 |
| Men | Total | Best observed | 1,206/2,014 | 687/1,206 | 680/1,206 | 57.0% | 133 / 126 | 158 |
| Women | Winner | Verified | 1,559/1,963 | 160/196 | 156/196 | 81.6% | 4 / 0 | 0 |
| Women | Spread | Certified | 102/1,963 | 61/102 | 55/102 | 59.8% | 12 / 6 | 11 |
| Women | Spread | Best observed | 374/1,963 | 249/374 | 248/374 | 66.6% | 14 / 13 | 13 |
| Women | Total | Certified | 71/1,963 | 43/71 | 40/71 | 60.6% | 5 / 2 | 7 |
| Women | Total | Best observed | 377/1,963 | 259/377 | 254/377 | 68.7% | 12 / 7 | 5 |

The winner leaders supplied 64 direct men’s decisions and 43 direct women’s decisions. The other matched winner calls used the registered fallback. The NFL alternate-line transfer raised men’s spreads to **112/198 certified** and **693/1,189 best observed**. Each figure is a retrospective 2026–27 validation result. The two-prior-season model champion remains unproven. [Historical validation and controls](../research/2026-12-07-regular-season/README.md)

The earlier provider tier contains 3,763 priced contracts across 6,042 completed men’s game–markets and 625 across 5,889 women’s game–markets. California beat LMU (CA) 86–61. California to win, California −12.5 and Over 139.5 each graded correct on the original pregame terms. The latest historical provider catalogs returned before the 03:15 UTC cutoff were empty at 02:00:36 UTC. All three grades therefore remain in the as-issued record. [California–LMU issues and settlement](ncaaw/as-issued-dec07-california-lmu.csv) · [Men’s earlier provider observations](ncaam/provider-scorecard.md) · [Women’s earlier provider observations](ncaaw/provider-scorecard.md)

## Historical models and paired feature checks

The archive covers 2,497 signed men’s forecast files and 990 women’s files for 2026–27. Of those, 1,027 men’s and 73 women’s files supplied a direct graded call. The release rechecked 13,122 archive scorecards, including feature selection, ablations, fitted calibrations and model families. The 128 earlier transfer scorecards were repriced on the latest 72,280 decisions. The registered NFL alternate-line study added 544 scorecards and 307,190 retrospective decisions. [Full archive and transfer scorecards](validation-2026-12-07-2020/README.md) · [Alternate-line challengers](../research/2026-12-07-alternate-lines/README.md)

For men, 1,241 feature editions matched a comparable all-source edition. On 1,457 comparisons with direct forecasts from both, the feature edition won 469, tied 416 and lost 572. These comparisons share 90 games. Women had 656 matched feature editions, with zero games where both editions issued an eligible direct prediction on the same settled contract. Each model pair retains its original clocks. [Independent feature and ablation study](../research/2026-12-07-paired-features/README.md) · [Disposition of every project and donor at the 117-entry freeze](../research/2026-12-07-alternate-lines/intake/README.md)

The 196 recovered pregame schedule witnesses are visible in both season ledgers. Each has a timestamp, source hash and outstanding contract evidence. The shared release includes the same recovery in the normal grading path. [Men’s latest signed owner handoff](ncaam/latest-owner.md) · [Women’s latest signed owner handoff](ncaaw/latest-owner.md) · [All current paired cohorts and individual gaps](paired-validation-dec07/README.md) · [Independent audit of this issue’s prices](pregame-quote-issue-verification-dec07-2136.csv)

[Season, quote and board checksum readback](verification.json) · [Two-season historical eligibility](historical.md)

[Proven contract selections and the two-season model champion status](proven-best.md)

Seven additional donor records were reviewed independently for men and women after the original 117-entry freeze. Two weekly NFL policies added 208 scorecards and 117,455 decisions. Neither changed a full-population leader. The subsequent FBS receipt covered the same two donor procedures. [Weekly expert and market-offset validation](../research/2026-12-07-alternate-lines/intake/weekly-replay/README.md) · [Later FBS receipt](../research/2026-12-07-alternate-lines/intake/later-fbs-result.md)

Four preregistered alternate-line policies were also tested against two historical tournament brackets and six regular-season dates per division. On the 2025–26 men’s regular-season spreads, the adaptive method called 51/96 correctly against Kalshi’s 43/96. In the tournament both called 17/34. The first season supplied zero executable pairs on these cohorts. [Historical results, decisions, source checks and all 2,565 missing markets](../research/2026-12-07-historical-curves/README.md)

The six newly registered nearest-strike and score-tail methods generated 96 scorecards. The women’s matched leaders reached 61/102 on certified spreads and 249/374 on best-observed spreads. In the separate provider tier, the top totals improved to 719/1,354 for men and 151/260 for women. [New methods, controls and every game](../research/2026-12-07-native-neighbors-and-score-tails/README.md)

[Six exact-T−15 native contract examples](native-contract-examples.csv)

The external register contained **134 entries** at this edition’s freeze. The FBS prior-season selector produced 16 scorecards on 9,035 matched contract rows. Each division had one exact prior native game per market against the required 25 to fit its offset. On women’s certified spreads the frozen selection scored 54/102 against Kalshi’s 55/102. The last two external records covered the previously validated weekly and postseason methods, and the outdoor weather method’s missing NCAA venue-exposure inputs. [FBS receiving test](../research/fbs172-frozen-prior-dec07/README.md) · [Final register cross-check](../research/fbs172-frozen-prior-dec07/register-133-134.csv)
