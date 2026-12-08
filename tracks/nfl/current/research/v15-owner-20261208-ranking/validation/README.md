# NFL 2026 validation through Week 13

The cohort contains 193 completed games and 579 signed fixture-market rows. A Giants–Washington tie leaves 578 binary grades. Dallas–Seattle supplies the last observed pre-cutoff quotes for its three contracts. Those quotes precede the exact T−15 cutoff. All rows use the fixed shorter-payout side as their matched control. Spread and total use the eligible native pairing that maximizes the lower payout across its two sides.

| Market | Highest-ranked policy | Observed | Exact T−15 | Market-wide certified | Control on exact | Exact gap to 70% |
|---|---|---:|---:|---:|---:|---:|
| Winner | Team residual, no decay, shrinkage 2, multiplier 1 | 139/192 | 138/191 (72.25%) | 138/191 | 129/191 | 0 |
| Spread | 75% calibrated Huber ridge, 0.525 price-confidence ceiling, alternate-curve fallback | 116/193 | 115/192 (59.90%) | 108/178 | 99/192 | 20 |
| Total | Inverted raw Extra Trees, 0.45 threshold, saved availability | 122/193 | 122/192 (63.54%) | 110/175 | 101/192 | 13 |

These are highest observed validation scores within a previously examined season. The enrolled ranking includes 10,264 winner, 13,908 spread and 12,056 total configurations. Those configurations produced 1,437, 4,458 and 3,600 distinct exact-contract ballots. The five displayed choices per market preserve equal-scoring alternatives with different ballots. All tied named models and identical decisions remain in the full table. Winner cleared 70% on this retrospective release. The lower 95% Wilson bound for the winning winner setting is 65.51%, before accounting for model search. Market-wide certification describes contract selection. Independent comparative model superiority remains unproven.

[Five per market](top-five.csv) · [XGBoost and weekly winner selection details](top-five-feature-notes.md) · [All configurations and matched controls](all-candidates.csv.gz) · [Every top-five decision](ranked-game-picks.csv) · [Weekly accuracy](ranked-weekly.csv) · [Population exceptions by fixture](population-exceptions.csv)

## What changes when the original fitted law is available

The unchanged archived spread policy fired its primary Huber component on 144 exact games, getting 85 right. Its alternate-price fallback got 30/48. Applying the same price gate and weights to the recovered complete score law fires on 155 and gets 86 right, with 25/37 on the fallback. Four decisions change. The result becomes **111/192**. The weekly-probability fallback at the old ceiling ties the older spread leader at 115 but produces different game decisions.

The archived inverse total gets 114/180 direct and 8/12 fallback. Applying the same inverse and threshold to all 192 exact restored head values yields **120/192**, with six changed picks. A distinct 0.515 price gate plus fixed-market fallback ties the archived leader at 122/192, with 163 direct forecasts and 29 control fallbacks. The strongest complete-law total settings get 121/192 using a 0.525 gate and weekly probability calibration. All 4,320 newly registered combinations of inverse setting, confidence ceiling and fallback are in the full table.

The total transformation uses the complement of the source probability before applying the sport/market blend and YES threshold. The 100% sport, 0.45 rule selects YES when the transformed probability exceeds 0.45. The source uses football control features, including prior team scoring, rest and travel. Fitting used 285 fixtures in 2024 and 285 in 2025. The prior source selected its model bundle on November 26. The original preselection scores stay labeled retrospective. Thirty-six hundred spread and 7,200 total setting-probability checks match saved rows to within 4 × 10⁻¹⁶. Input vectors censored to the actual quotes match all 22 original fit inputs for the 11 week-opening fixtures whose nominal feature date was kickoff. The expanded source covers every graded spread and total. The original source selection itself predates 29 of the 193 observed rows per market.

[Availability comparison](availability-scorecards.csv) · [Changed directions and component use by game](availability-per-game.csv) · [Source identities and timestamp checks](source-binding.json)

## Earlier-settled nominations and original issues

The new weekly selector ranks eligible recipes by their performance on earlier league weeks with settlements strictly before the Monday Pacific freeze. It uses the market until 32 exact grades are available. Flipping every outcome in the final held week leaves all nominations and predictions unchanged. On exact contracts it scores **136/191 winners**, **103/192 spreads** and **107/192 totals**. Individual weekly candidate names and the amount of eligible prior data are recorded for each market. The larger menu lowers weekly spread and total accuracy relative to the best-in-hindsight fixed member.

Six historical original policy directions match three observed Dallas–Seattle contracts. Two different policies each issued winner, spread and total. The saved score distribution went 3/3 and the old frozen leader went 1/3; their common price benchmark got winner and spread right. The one fixture contributes zero exact-cutoff or certified independent grades. None of these six directions belongs to the newly ranked leaderboard champions. Freshly issued future directions have no settled grades in this release.

[Original issue timestamps](independent-observed.csv) · [All underlying clocks](contract-order.csv) · [Prior-week choices](weekly-freezes.csv) · [Weekly selector scorecards](weekly-selector.csv)

## Features, calibration, transfer and coverage

The held roster covers archived team and drive feature panels, raw and calibrated distributions, model/market weights, thresholds, source confidence, alternate-price fallbacks, weekly probability stacks, fused score laws, historical residual updates, joint spread/total inference, opponent and schedule effects, listed-quarterback inputs and weather receivers. The native archive and ensemble programs reproduced the original published observed correct and participation counts before the new exact-contract projection. The preseason offensive/defensive EPA projection is provided as a separate complete replay and scored 111/191 winners, 90/192 spreads and 102/192 totals. The five leaders remain unchanged.

Transfer intake closes at source register 222. New NFL tests use the saved N231 probabilities, independent sport score/rest law, original archived families and earlier-settled market-offset ridge calibration. All 165 common certified fixtures appear once per market. For the strict T−120 three-source receiver, the full archived contributing roster has zero qualifying original issue timestamps. All decisions in that lane follow its market fallback. Nine N231 original forecast clocks qualify per market. Weekly validation checks source availability at each quote and labels reconstructed or recorded inputs. The underlying source receipts preserve the distinction.

[Transfer-by-transfer disposition](donor-intake.json) · [Later register entries and actual weekly nominations](transfer-closure.md) · [Earlier 195–213 scientific comparison](../../v15-owner-20261208-projection-audit/validation/) · [Preseason EPA decisions](epa-reprice-game-picks.csv) · [Preseason EPA summary](epa-reprice-scorecards.csv)

## Reproduction and audit

The private executable contains the signed decision capsule and full individual policy votes. The validation command accepts the capsule, the current as-of ledger and an output directory.

```sh
python rank_validation.py --capsule ranking-input.json.gz --ledger asof-t15-ledger.csv --output validated
```

The audit compares signed quote and settlement identities, both payouts, native terms, eligibility, both original issue clocks and target status before scoring. New eligible games appear in custody as additions. Changed or missing sealed targets stop this release from emitting historical results for that input. Decision tapes use one little-endian bit per contract in the supplied market order. A set bit selects YES or indicates primary source participation in the corresponding column. Older panels without an individual source-participation indicator are explicitly labeled in the scorecard.

[Every vote and primary-source bit](all-votes.csv.gz) · [Contract order](contract-order.csv) · [Cohort and checksum](custody.json) · [Ranking census](ranking-census.csv) · [Population counts](population-census.csv) · [Tie disposition](ungraded-games.csv) · [Preregistration #911](https://github.com/alvaromendizabal/sports-edge-lab/pull/911) · [Inverse-gate preregistration #912](https://github.com/alvaromendizabal/sports-edge-lab/pull/912)
