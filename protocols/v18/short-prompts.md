# Five V18 execution prompts

**[Kalshi coverage first](kalshi.md).** Before training or selection, recover winner, spread and total prices for every game at all ten cutoffs in 2025–26 validation and 2026–27 testing. Archive both ledgers and report gaps separately. Keep all four venues. Never select on test data.

[Use the actual line and both quoted payouts as model inputs](line-inputs.md) in training and at inference. Reprice every supported target at its cutoff. Test price-free, line-only, paired-price, movement and interaction variants chronologically. Report gaps in historical training prices separately.

[Season split and test eligibility](seasons.md) · Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Football uses season start years, including the postseason.

[Injury impact](injuries.md) · [Algorithm requirements](algorithms.md) · [Stories](stories.md)

Every prompt invokes the injury study, the 25-algorithm minimum and the approved Stories workflow. Keep results separate for each sport and market.

Choose **one** project and paste its block into the matching chat. The short prompt invokes the full owner guide. Each competition owns its data and results. Each also contributes tested ideas, failed trials and coverage repairs to the [shared exchange](exchange.md).

[Feature engineering](features.md) · [Owner guides](README.md) · [Voting rules](caucus.md) · [Full coverage](coverage.md) · [Training and cost](execution.md#workers-cost-and-launch)

You launch production by default. To delegate a specific run, replace the final ownership instruction with “You launch this run and give me the live terminal.” An infrastructure start or resize still requires authorization.

## NFL

[Owner guide](nfl/owner.md) · [Full supplement](nfl/supplement.md) · [Project prompt](nfl/run.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/nfl/owner.md

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Freeze both gap reports before fitting and refresh before selection. Show exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data. NFL validation covers 285 games including 13 postseason games. Keep the 207 exposed test finals separate and append new finals.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train only on NFL seasons 2020–2024, validate only on 2025 and test only on 2026. Keep postseason with its starting season. Use expanding training folds predicting 2022, 2023 and 2024. Fit transforms, calibration and ensembles only within training using earlier evidence. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Resume NFL only. Preserve weekly locks, flex revisions and Circa. Recover verified work in ~/Janus/nfl/. Apply V57 verified private S3 archiving, oldest eligible closed work first, targeting 1 TB free. Refresh one entry per feature before research. Keep fast exact local history and qualified lossless Parquet.

Cover every official game, all ten cutoffs and four venues. Reprice supported lines. Show gaps, direct calls and fallbacks. Separate on-time calls, reconstructions and verified forward issues.

Build new football features and interactions, including pregame weather, passing, pressure, rushing, turnovers, penalties, coaching, markets, schedule strength, common and unique opponents, matchups and prior training-fold errors. Estimate injury impact as lost and recovered production at each cutoff from replacement talent, efficiency, assignment experience, workload shifts, teammate returns, lineup continuity and opponent fit. Report matched chronological ablation changes separately for spreads and totals.

Review all five projects. Fit locally. Attempt all 28 methods. Train, tune and evaluate at least 25 distinct scikit-learn algorithms each for spreads and totals, counting variants once. Include XGBoost, LightGBM, CatBoost, PyTorch and TensorFlow separately. Resume the full 1,023-subset grid. Separate planned, new, reused, failed and pending fits from output counts. Test combinations, recombinations and out-of-fold cross-family ensembles. Publish the complete algorithm leaderboard, failures and contributions. Elect up to 100 diverse delegates per family and market on 2025 validation only. Compare popular, equal-family and validation-weighted votes with leaders and markets on identical questions at and across cutoffs. Report turnout and disagreements. Target 75% separately for spreads and totals at any cutoff. Never choose a cutoff on test outcomes.

Publish switchable top-five winner, spread and total picks to nfl.janusforecast.com, GitHub and offline. Give each model a brief feature summary in plain language. Preserve the 27 approved Week 14 graphics and all later approved Stories with team, matchup, week, season and category links. Verify live, GitHub and offline editions. Use Cutback #53 only. Default and reset to Porcelain.

Show progress every 10–15 seconds. Use up to 47 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify and upload. Return one guarded command. I launch the main. Only launch on explicit request for this run.
```

## FBS college football

[Owner guide](fbs/owner.md) · [Full supplement](fbs/supplement.md) · [Project prompt](fbs/run.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/fbs/owner.md

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Report exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Football uses start years 2020–2024 for training, 2025 for validation and 2026 for testing. Keep postseason with its starting season. Fit only on training data. Use chronological out-of-fold predictions only within training. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Resume FBS only. Include FBS–FCS, conference titles, bowls and the CFP across New Year. Recover verified work in ~/Janus/fbs/. Apply V57 verified private S3 archiving, oldest eligible closed work first, targeting 1 TB free. Refresh one entry per feature before research. Keep fast exact local history and qualified lossless Parquet.

Cover every official game, all ten cutoffs and four venues. Reprice supported lines. Show gaps, direct calls and fallbacks. Separate on-time calls, reconstructions and verified forward issues.

Build new football features and interactions, including weather, passing, pressure, rushing, turnovers and coaching, markets, common and unique opponents and training-only errors. Estimate injury impact, lost and recovered production from cutoff-time replacements, workload, returns, continuity and matchups. Report chronological ablation gains separately for spreads and totals.

Review all five projects. Fit locally within training only. Test all 28 listed methods and tune at least 25 distinct scikit-learn algorithms, counting variants once. Test combinations, recombinations and out-of-fold cross-family ensembles. Publish the complete algorithm leaderboard, failures and contributions. Elect up to 100 diverse delegates per family and market on 2025 validation only. Compare popular, equal-family and validation-weighted votes with leaders and markets on identical questions at and across cutoffs. Report turnout and disagreements. Target 75% separately for spreads and totals.

Publish switchable top-five winner, spread and total picks to cfb.janusforecast.com, GitHub and offline. Give each model a brief feature summary in plain language. Preserve approved Stories by team, matchup, week or slate, season and category. Use Cutback #53 only. Default and reset to Porcelain.

Show progress. Use up to 47 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify and upload. Return one guarded command. I launch the main. Only launch on explicit request for this run.
```

## NBA

[Owner guide](nba/owner.md) · [Full supplement](nba/supplement.md) · [Project prompt](nba/run.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/nba/owner.md

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Report exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Keep postseason with its starting season. Fit only on training data. Use chronological out-of-fold predictions only within training. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Resume NBA only. Preserve lineup clocks, the Cup and its separate final, play-in and playoffs. Recover verified work in ~/Janus/nba/. Apply V57 verified private S3 archiving, oldest eligible closed work first, targeting 1 TB free. Refresh one entry per feature before research. Keep fast exact local history and qualified lossless Parquet.

Cover every official game, all ten cutoffs and four venues. Reprice supported lines. Show gaps, direct calls and fallbacks. Separate on-time calls, reconstructions and verified forward issues.

Build new basketball features and interactions, including shot quality, rotations, travel, rest and back-to-backs, markets, common and unique opponents and training-only errors. Estimate injury impact, lost and recovered production from cutoff-time replacements, workload, returns, continuity and matchups. Report chronological ablation gains separately for spreads and totals.

Review all five projects. Fit locally within training only. Test all 28 listed methods and tune at least 25 distinct scikit-learn algorithms, counting variants once. Test combinations, recombinations and out-of-fold cross-family ensembles. Publish the complete algorithm leaderboard, failures and contributions. Elect up to 100 diverse delegates per family and market on 2025–26 validation only. Compare popular, equal-family and validation-weighted votes with leaders and markets on identical questions at and across cutoffs. Report turnout and disagreements. Target 75% separately for spreads and totals.

Publish switchable top-five winner, spread and total picks to nba.janusforecast.com, GitHub and offline. Give each model a brief feature summary in plain language. Preserve approved Stories by team, matchup, week or slate, season and category. Use Cutback #53 only. Default and reset to Porcelain.

Show progress. Use up to 47 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify and upload. Return one guarded command. I launch the main. Only launch on explicit request for this run.
```

## NCAA Division I men’s basketball

[Owner guide](ncaam/owner.md) · [Full supplement](ncaam/supplement.md) · [Project prompt](ncaam/run.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/ncaam/owner.md

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Report exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Keep postseason with its starting season. Fit only on training data. Use chronological out-of-fold predictions only within training. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Resume Division I men only. Keep separate team IDs, fits, locks and grades. Include neutral events, conference tournaments and national postseason. Recover verified work in ~/Janus/ncaam/. Apply V57 verified private S3 archiving, oldest eligible closed work first, targeting 1 TB free. Refresh one entry per feature before research. Keep fast exact local history and qualified lossless Parquet.

Cover every official game, all ten cutoffs and four venues. Reprice supported lines. Show gaps, direct calls and fallbacks. Separate on-time calls, reconstructions and verified forward issues.

Build new basketball features and interactions, including shot quality, rotations, travel, rest and back-to-backs, markets, common and unique opponents and training-only errors. Estimate injury impact, lost and recovered production from cutoff-time replacements, workload, returns, continuity and matchups. Report chronological ablation gains separately for spreads and totals.

Review all five projects. Fit locally within training only. Test all 28 listed methods and tune at least 25 distinct scikit-learn algorithms, counting variants once. Test combinations, recombinations and out-of-fold cross-family ensembles. Publish the complete algorithm leaderboard, failures and contributions. Elect up to 100 diverse delegates per family and market on 2025–26 validation only. Compare popular, equal-family and validation-weighted votes with leaders and markets on identical questions at and across cutoffs. Report turnout and disagreements. Target 75% separately for spreads and totals.

Publish switchable top-five winner, spread and total picks to ncaam.janusforecast.com, GitHub and offline. Give each model a brief feature summary in plain language. Preserve approved Stories by team, matchup, week or slate, season and category. Use Cutback #53 only. Default and reset to Porcelain.

Show progress. Use up to 47 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify and upload. Return one guarded command. I launch the main. Only launch on explicit request for this run.
```

## NCAA Division I women’s basketball

[Owner guide](ncaaw/owner.md) · [Full supplement](ncaaw/supplement.md) · [Project prompt](ncaaw/run.md)

```text
Follow https://github.com/alvaromendizabal/sports-edge-lab/blob/main/protocols/v18/ncaaw/owner.md

Kalshi first. Before training or selection, recover and archive every game at all ten cutoffs for winner, spread and total in 2025–26 validation and 2026–27 testing. Use authorized The Odds API history, alternates and native bid/ask archives. Report exact, earlier, late, missing and pending rows by source. Never substitute another venue or select on test data.

Train and predict with the actual signed spread or total and both quoted payouts. For winners use the exact predicate and quoted sides. Reprice each cutoff. Compare price-free, line-only, paired-price, movement and interaction variants chronologically. Show missing training prices.

Train on 2020–21 through 2024–25. Use 2025–26 for validation only and 2026–27 for testing only. Keep postseason with its starting season. Fit only on training data. Use chronological out-of-fold predictions only within training. Select models, policies and delegates on validation alone. Freeze all choices before opening eligible test outcomes. Never refit after selection. Report previously seen test games as historical replay only.

Resume Division I women only. Keep separate team IDs, fits, locks and grades. Include small programs, neutral events, conference tournaments and national postseason. Recover verified work in ~/Janus/ncaaw/. Apply V57 verified private S3 archiving, oldest eligible closed work first, targeting 1 TB free. Refresh one entry per feature before research. Keep fast exact local history and qualified lossless Parquet.

Cover every official game, all ten cutoffs and four venues. Reprice supported lines. Show gaps, direct calls and fallbacks. Separate on-time calls, reconstructions and verified forward issues.

Build new basketball features and interactions, including shot quality, rotations, travel, rest and back-to-backs, markets, common and unique opponents and training-only errors. Estimate injury impact, lost and recovered production from cutoff-time replacements, workload, returns, continuity and matchups. Report chronological ablation gains separately for spreads and totals.

Review all five projects. Fit locally within training only. Test all 28 listed methods and tune at least 25 distinct scikit-learn algorithms, counting variants once. Test combinations, recombinations and out-of-fold cross-family ensembles. Publish the complete algorithm leaderboard, failures and contributions. Elect up to 100 diverse delegates per family and market on 2025–26 validation only. Compare popular, equal-family and validation-weighted votes with leaders and markets on identical questions at and across cutoffs. Report turnout and disagreements. Target 75% separately for spreads and totals.

Publish switchable top-five winner, spread and total picks to ncaaw.janusforecast.com, GitHub and offline. Give each model a brief feature summary in plain language. Preserve approved Stories by team, matchup, week or slate, season and category. Use Cutback #53 only. Default and reset to Porcelain.

Show progress. Use up to 47 qualified workers solo or 42 or fewer shared. Verify $2.57/hour on ml.c7i.12xlarge. Separate elapsed compute from the $200 guard. Qualify and upload. Return one guarded command. I launch the main. Only launch on explicit request for this run.
```
